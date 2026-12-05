"""Activate a checked static delta on the website. Run on the Salon production host."""
import fcntl
import hashlib
import json
import os
import re
import shutil
import sys
import tarfile
import tempfile
import uuid
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path("/var/www/academic_saloon")
HERE = Path(__file__).resolve().parent
RELEASES = ROOT / "releases"
PREVIOUS = "release288-review75-eff549d3"
FILES = {"index.html", "home-v4.html", "guide-kursovaya-za-nedelyu.html",
         "diplomnaya-rabota.html", "razbor-zamechaniy-nauchruka.html",
         "configurator.html", "sitemap.xml"}
ASSETS = {"assets/js/search-consent-choice.js", "assets/css/search-consent-choice.css"}
ORIGIN = "https://akademsalon.ru"
RIBBON = b'<script src="/6let-ribbon.js" defer></script>'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def install_file(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(data)
        out.flush()
        os.fchmod(out.fileno(), 0o644)
        os.fsync(out.fileno())
    os.replace(out.name, path)


def switch(link, destination):
    tmp = link.with_name(".december-link-" + uuid.uuid4().hex)
    tmp.symlink_to(destination)
    os.replace(tmp, link)


def public(path):
    req = Request(ORIGIN + path, headers={"Accept-Encoding": "identity", "Cache-Control": "no-cache"})
    with urlopen(req, timeout=16) as res:
        if res.status != 200:
            raise RuntimeError(f"HTTP {res.status} for {path}")
        return res.read()


def smoke(directory, files):
    for name in sorted(files):
        raw = (directory / name).read_bytes()
        if name.endswith(".html"):
            assert raw.count(b"</body>") == 1 and RIBBON not in raw
            raw = raw.replace(b"</body>", RIBBON + b"</body>", 1)
        path = "/" if name == "index.html" else "/" + name
        assert sha(public(path)) == sha(raw), "public mismatch: " + name
    assert json.loads(public("/api/health")).get("ok") is True


def run(mode):
    plan = json.loads((HERE / "plan.json").read_text())
    commit = plan["commit"]
    assert re.fullmatch(r"[a-f0-9]{40}", commit) and mode in {"publish", "rollback"}
    assert set(plan["old"]) == FILES and set(plan["new"]) == FILES | ASSETS
    assert plan["previous"] == PREVIOUS
    parent = RELEASES / PREVIOUS
    target = RELEASES / ("release289-december-search-" + commit[:8])
    receipt = ROOT / "deployments" / (target.name + ".json")
    current = ROOT / "current"
    record = {"release": str(target), "previous": str(parent), "source_commit": commit,
              "source_branch": "codex/december-search-20261205", "sha256": plan["new"],
              "changed": sorted(plan["new"]), "workstream": "december-search"}

    def verify(path, entries):
        assert all(sha((path / name).read_bytes()) == signature for name, signature in entries.items())

    def status(value):
        record["status"] = value
        install_file(receipt, (json.dumps(record, indent=2) + "\n").encode())

    with (ROOT / ".growth-deploy.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        verify(parent, plan["old"])
        if mode == "rollback":
            assert current.resolve(strict=True) == target
            switch(current, parent)
            smoke(parent, FILES)
            status("rollback verified")
            print(json.dumps({"active": parent.name, "rollback": True}))
            return
        assert current.resolve(strict=True) == parent and parent.parent == RELEASES
        assert not any((parent / name).exists() for name in ASSETS)
        assert not target.exists()
        smoke(parent, FILES)
        with tempfile.TemporaryDirectory(dir=RELEASES, prefix=".december-search-") as tmp:
            stage = Path(tmp) / "site"
            shutil.copytree(parent, stage, symlinks=True, copy_function=os.link)
            with tarfile.open(HERE / "delta.tar") as archive:
                members = archive.getmembers()
                assert len(members) == len(plan["new"]) and {m.name for m in members} == set(plan["new"])
                for member in members:
                    dest = stage / member.name
                    assert member.isfile() and not dest.is_symlink() and dest.resolve().is_relative_to(stage)
                    data = archive.extractfile(member).read()
                    assert sha(data) == plan["new"][member.name]
                    install_file(dest, data)
            verify(stage, plan["new"])
            verify(parent, plan["old"])
            trial = Path(tmp) / "current"
            switch(trial, stage)
            verify(trial, plan["new"])
            switch(trial, parent)
            verify(trial, plan["old"])
            record["rollback_trial"] = "passed"
            stage.rename(target)
        assert current.resolve(strict=True) == parent
        status("prepared")
        switch(current, target)
        try:
            assert current.resolve(strict=True) == target
            smoke(target, FILES | ASSETS)
        except Exception:
            switch(current, parent)
            smoke(parent, FILES)
            status("automatic rollback verified")
            raise
        status("verified public bytes and health")
        print(json.dumps({"active": target.name, "http_files": len(FILES | ASSETS), "health": "ok",
                          "rollback_target_verified": parent.name}))


if __name__ == "__main__":
    run(sys.argv[1])
