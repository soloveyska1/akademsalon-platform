"""Activate release296-editorial-craft atomically on SaloonBot (publish / rollback / forward)."""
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
PREVIOUS = "release295-trust-tools-36a75d07"
ORIGIN = "https://akademsalon.ru"
RIBBON = b'<script src="/6let-ribbon.js" defer></script>'

SMOKE_SAMPLE = [
    "index.html",
    "diplomnaya-rabota.html",
    "nauchnaya-statya.html",
    "shop.html",
    "redaktura-posle-ii.html",
    "razbor-zamechaniy-nauchruka.html",
    "normokontrol-vkr.html",
    "guide-harakteristika-s-praktiki.html",
    "proverka-istochnikov-vkr.html",
    "audit-temy-vkr.html",
    "tools.html",
    "assets/css/december-growth.css",
    "assets/css/salon-special-v2.css",
    "assets/css/december-consent.css",
    "assets/js/december-consent.js",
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
    tmp = link.with_name(".december-editorial-link-" + uuid.uuid4().hex)
    tmp.symlink_to(destination)
    os.replace(tmp, link)


def public(path: str) -> bytes:
    req = Request(ORIGIN + path, headers={"Accept-Encoding": "identity", "Cache-Control": "no-cache"})
    with urlopen(req, timeout=20) as res:
        if res.status != 200:
            raise RuntimeError(f"HTTP {res.status} for {path}")
        return res.read()


def smoke(directory: Path, files: set[str]) -> int:
    targets = [f for f in SMOKE_SAMPLE if f in files]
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
    assert all_files == set(plan["old"])

    parent = RELEASES / PREVIOUS
    target = RELEASES / ("release296-editorial-craft-" + tag[:8])
    receipt = ROOT / "deployments" / (target.name + ".json")
    current = ROOT / "current"

    record = {
        "release": str(target),
        "previous": str(parent),
        "source_tag": tag,
        "changed_count": len(all_files),
        "stats": plan["stats"],
        "asset_versions": plan["asset_versions"],
        "workstream": "december-editorial-redesign-20261206",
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

        if mode == "rollback":
            assert current.resolve(strict=True) == target
            switch(current, parent)
            checked = smoke(parent, all_files)
            write_status("rolled_back")
            print(f"ROLLBACK OK -> {parent.name} ({checked} public files verified)")
            return

        if mode == "forward":
            assert current.resolve(strict=True) == parent
            verify(target, plan["new"])
            switch(current, target)
            checked = smoke(target, all_files)
            write_status("published")
            print(f"FORWARD OK -> {target.name} ({checked} public files verified)")
            return

        # publish
        active = current.resolve(strict=True)
        assert active == parent or active.name.startswith("release296-editorial-craft-"), f"Unexpected current symlink: {active}"
        stage = RELEASES / (".stage-" + target.name + "-" + uuid.uuid4().hex[:6])
        try:
            shutil.copytree(parent, stage, symlinks=True)
            with tarfile.open(HERE / "payload.tar.gz", "r:gz") as tar:
                for member in tar.getmembers():
                    assert member.isfile() and not member.name.startswith("/") and ".." not in Path(member.name).parts
                    data = tar.extractfile(member).read()
                    install_file(stage / member.name, data)
            verify(stage, plan["new"])
            if target.exists():
                shutil.rmtree(target)
            os.replace(stage, target)
        except Exception:
            if stage.exists():
                shutil.rmtree(stage, ignore_errors=True)
            raise

        switch(current, target)
        try:
            checked = smoke(target, all_files)
        except Exception:
            switch(current, parent)
            write_status("failed_rolled_back")
            raise
        write_status("published")
        print(f"PUBLISH OK -> {target.name} ({len(all_files)} files changed, {checked} public files verified)")


if __name__ == "__main__":
    run(sys.argv[1])
