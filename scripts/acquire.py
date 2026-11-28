import hashlib
import json
import os
import shutil
import subprocess
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVISION = "f615d44f2e45eb41a8faac3eb466afd5c987558d"
ARCHIVE_SHA = "a63be05c7ebb254535435c4ed5de9f0e88f6ce90aefd30d540738fe255b89b02"
URL = f"https://codeload.github.com/shenniger/rust-djinn/tar.gz/{REVISION}"


def acquire():
    source = ROOT / "source"
    source.mkdir(exist_ok=True)
    archive = source / "rust-djinn.tar.gz"
    if not archive.exists():
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Specification-Lens"}), timeout=90) as response:
            archive.write_bytes(response.read())
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE_SHA:
        raise ValueError("Native source archive differs from frozen acquisition")
    checkout = source / "checkout"
    if not checkout.exists():
        checkout.mkdir()
        with tarfile.open(archive) as bundle:
            if any(m.issym() or m.islnk() for m in bundle.getmembers()):
                raise ValueError("Unexpected archive link")
            bundle.extractall(checkout, filter="data")
    native = next(checkout.glob("*/rust-djinn"))
    verified = {}
    with tarfile.open(archive) as bundle:
        for member in bundle.getmembers():
            if member.isfile():
                data = bundle.extractfile(member).read()
                assert (checkout / member.name).read_bytes() == data, member.name
                relative = "/".join(member.name.split("/")[1:])
                verified[relative] = hashlib.sha256(data).hexdigest()
    example = native / "cargo-djinn" / "examples" / "spec_lens.rs"
    example.parent.mkdir(exist_ok=True)
    if not example.exists() or example.read_bytes() != (ROOT / "scripts/native_bridge.rs").read_bytes():
        shutil.copyfile(ROOT / "scripts" / "native_bridge.rs", example)
    subprocess.run(["cargo", "build", "--locked", "--release", "-p", "cargo-djinn", "--example", "spec_lens"],
                   cwd=native, env={**os.environ, "CARGO_BUILD_JOBS": "2"}, check=True)
    (ROOT / "analysis").mkdir(exist_ok=True)
    (ROOT / "analysis" / "native-checkout.txt").write_text(str(native.parent) + "\n")
    (ROOT / "analysis" / "native-build.json").write_text(json.dumps({
        "revision": REVISION, "archive_sha256": ARCHIVE_SHA,
        "source_files_verified": len(verified),
        "source_tree_sha256": hashlib.sha256(json.dumps(verified, sort_keys=True).encode()).hexdigest(),
        "binary_sha256": hashlib.sha256((native / "target/release/examples/spec_lens").read_bytes()).hexdigest(),
        "rustc": subprocess.check_output(["rustc", "--version"], text=True).strip(),
    }, indent=2) + "\n")
    print("Native public API bridge ready; no study outcomes computed")


if __name__ == "__main__":
    acquire()
