"""从仓库源码生成 ArkhamUI 直装包。参数为新 ZIP 的保存路径。"""
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

src = Path(__file__).resolve().parent
art = src.parents[1] / "assets" / "rhine"
if len(sys.argv) != 2:
    raise SystemExit("python src/rhine/pack.py OUTPUT.zip")
with ZipFile(sys.argv[1], "x", ZIP_DEFLATED) as archive:
    for name in ("manifest.json", "text.json", "莱茵生命调查员合集介绍.md"):
        archive.write(src / name, name)
    for file in sorted(art.rglob("*.png")):
        archive.write(file, "art/" + file.relative_to(art).as_posix())
