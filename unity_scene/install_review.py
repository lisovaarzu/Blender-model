"""Install the art review into a copy of the OperationBlooming Unity project."""
import argparse
import json
from pathlib import Path
from shutil import copy2

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("project", type=Path, help="copy of OperationBlooming with Assets and ProjectSettings")
args = parser.parse_args()
project = args.project.resolve()
assets = project / "Assets"
if not (project / "ProjectSettings/ProjectVersion.txt").is_file() or not (assets / "Scenes/Laboratory_Art.unity").is_file():
    parser.error("Choose the root of the baseline OperationBlooming project.")

manifest = json.loads((here / "shared_assets.json").read_text(encoding="utf-8"))
files = {
    file.relative_to(here / "Assets"): file
    for file in (here / "Assets").rglob("*")
    if file.is_file()
}
files.update({Path(target): here.parent / source for target, source in manifest.items()})
for target, source in files.items():
    if not source.is_file():
        parser.error(f"Missing release asset: {source}")
    destination = assets / target
    if destination.exists() and destination.read_bytes() != source.read_bytes():
        parser.error(f"Existing file differs: {destination}. Use a fresh project copy.")
for target, source in files.items():
    destination = assets / target
    if not destination.exists():
        destination.parent.mkdir(parents=True, exist_ok=True)
        copy2(source, destination)
print(f"Verified or installed {len(files)} files. Open Assets/Scenes/Laboratory_ApprovedProps_Review.unity.")
