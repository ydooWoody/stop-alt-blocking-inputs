"""Verify the original Openplanet distribution. Never re-sign or repackage it."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import tomllib
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
URL = "https://openplanet.dev/plugin/stop-alt-blocking-inputs/download"
DIGEST = "240137aeb11481c66e408f64134a85db4e6d30e3c8997ef7b761b91311fdc633"

def check(condition, name):
    if not condition:
        raise SystemExit("Failed verification of " + name)

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archive", type=Path, nargs="?", help="verify this file offline")
args = parser.parse_args()
if args.archive:
    data = args.archive.read_bytes()
else:
    with urlopen(URL, timeout=20) as response:
        check(response.url.startswith("https://cdn.openplanet.dev/"), "official CDN")
        data = response.read(3649)

check(len(data) == 3648 and sha256(data).hexdigest() == DIGEST, "official archive")
with ZipFile(BytesIO(data)) as z:
    check(z.testzip() is None and z.read(".manifest").startswith(b"OSG2"), "archive integrity and signature marker")
    for script in ("Main.as", "MemPatch.as", "Pattern.as"):
        check(z.read(script) == (ROOT / "upstream" / "src" / script).read_bytes(), script)
    check(z.read("LICENSE") == (ROOT / "LICENSE").read_bytes(), "Unlicense")
    manifest = tomllib.loads(z.read("info.toml").decode())
    check(manifest["meta"].pop("siteid") == 513, "site ID")
    check(manifest == tomllib.loads((ROOT / "upstream" / "info.toml").read_text("utf-8")), "source manifest")

if not args.archive:
    path = Path("stop-alt-blocking-inputs.op")
    if path.exists():
        check(path.read_bytes() == data, "existing output")
    else:
        with path.open("xb") as output:
            output.write(data)
print("Verified XertroV's 0.1.0 package against the pinned SHA-256 and source. Openplanet validates the signature when loading.")
