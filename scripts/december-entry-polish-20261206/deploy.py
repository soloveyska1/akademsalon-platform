"""Activate release294 salon-entry unification + referat/services/about polish atomically on SaloonBot."""
from __future__ import annotations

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
PREVIOUS = "release293-special-redesign-e44eef21"
ORIGIN = "https://akademsalon.ru"
RIBBON = b'<script src="/6let-ribbon.js" defer></script>'

SMOKE_SAMPLE = [
    "diplomnaya-rabota.html",
    "diplomnaya-po-psihologii.html",
    "kursovaya-rabota.html",
    "kursovaya-po-psihologii.html",
    "otchet-po-praktike.html",
    "nauchnaya-statya.html",
    "magisterskaya-dissertaciya.html",
    "referat.html",
    "services.html",
    "about.html",
    "assets/css/december-growth.css",
    "assets/css/salon-about-dark.css",
    "sitemap.xml",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def install_file(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(data)
        out.flush()
        os.fchmod(out.fileno(), 0o644)
        os.fsync(out.fileno())
    os.replace(out.name, path)


def switch(link: Path, destination: Path) -> None:
    tmp = link.with_name(".december-entry-link-" + uuid.uuid4().hex)
    tmp.symlink_to(destination)
    os.replace(tmp, link)


def public(path: str) -> bytes:
    req = Request(ORIGIN + path, headers={"Accept-Encoding": "identity", "Cache-Control": "no-cache"})
    with urlopen(req, timeout=20) as res:
        if res.status != 200:
            raise RuntimeError(f"HTTP {res.status} for {path}")
        return res.read()


def smoke(directory: Path, files: set[str], skip_missing: set[str] | None = None) -> int:
    skip = skip_missing or set()
    targets = [f for f in SMOKE_SAMPLE if f in files and f not in skip]
    for name in targets:
        raw = (directory / name).read_bytes()
        if name.endswith(".html"):
            assert raw.count(b"</body>") == 1 and RIBBON not in raw, f"bad body in {name}"
            raw = raw.replace(b"</body>", RIBBON + b"</body>", 1)
        path = "/" if name == "index.html" else "/" + name
        assert sha(public(path)) == sha(raw), f"public mismatch: {name}"
    assert json.loads(public("/api/health")).get("ok") is True
    return len(targets)


def run(mode: str) -> None:
    plan = json.loads((HERE / "plan.json").read_text(encoding="utf-8"))
    tag = plan["tag"]
    assert re.fullmatch(r"[a-f0-9]{8,40}", tag) and mode in {"publish", "rollback", "forward"}
    assert plan["previous"] == PREVIOUS
    all_files = set(plan["new"])
    added = set(plan.get("added", []))
    assert all_files - added == set(plan["old"])

    parent = RELEASES / PREVIOUS
    target = RELEASES / ("release294-entry-polish-" + tag[:8])
    receipt = ROOT / "deployments" / (target.name + ".json")
    current = ROOT / "current"

    record = {
        "release": str(target),
        "previous": str(parent),
        "source_tag": tag,
        "changed_count": len(all_files),
        "added": sorted(added),
        "refactored_entries": plan["refactored_entries"],
        "versions": plan["versions"],
        "workstream": "december-entry-polish-20261206",
    }

    def verify(path: Path, entries: dict[str, str]) -> None:
        for name, signature in entries.items():
            actual = sha((path / name).read_bytes())
            if actual != signature:
                raise AssertionError(f"hash mismatch for {name}: {actual} != {signature}")

    def write_status(value: str) -> None:
        record["status"] = value
        install_file(receipt, (json.dumps(record, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))

    with (ROOT / ".growth-deploy.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        verify(parent, plan["old"])
        for a in added:
            assert not (parent / a).exists(), f"added file already in parent: {a}"

        if mode == "rollback":
            assert current.resolve(strict=True) == target
            switch(current, parent)
            checked = smoke(parent, all_files, skip_missing=added)
            write_status("rollback verified")
            print(json.dumps({"active": parent.name, "rollback": True, "smoke": checked}))
            return

        if mode == "forward":
            assert current.resolve(strict=True) == parent and target.exists()
            verify(target, plan["new"])
            switch(current, target)
            checked = smoke(target, all_files)
            write_status("forward restore verified")
            print(json.dumps({"active": target.name, "forward": True, "smoke": checked}))
            return

        assert current.resolve(strict=True) == parent and parent.parent == RELEASES
        assert not target.exists()
        smoke(parent, all_files, skip_missing=added)

        with tempfile.TemporaryDirectory(dir=RELEASES, prefix=".december-entry-") as tmp:
            stage = Path(tmp) / "site"
            shutil.copytree(parent, stage, symlinks=True, copy_function=os.link)
            with tarfile.open(HERE / "delta.tar") as archive:
                members = archive.getmembers()
                assert len(members) == len(all_files) and {m.name for m in members} == all_files
                for member in members:
                    dest = stage / member.name
                    assert member.isfile() and not dest.is_symlink() and dest.resolve().is_relative_to(stage)
                    data = archive.extractfile(member).read()
                    assert sha(data) == plan["new"][member.name], f"tar hash mismatch: {member.name}"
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
        write_status("prepared")
        switch(current, target)
        try:
            assert current.resolve(strict=True) == target
            checked = smoke(target, all_files)
        except Exception:
            switch(current, parent)
            smoke(parent, all_files, skip_missing=added)
            write_status("automatic rollback verified")
            raise

        write_status("verified public bytes and health")
        print(json.dumps({
            "active": target.name,
            "changed_total": len(all_files),
            "http_smoke_checked": checked,
            "health": "ok",
            "rollback_target_verified": parent.name,
        }))


if __name__ == "__main__":
    run(sys.argv[1])
