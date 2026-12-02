import pathlib
import shutil

src = pathlib.Path(__file__).resolve().parent / "assets" / "kitten.png"
out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out / "entry.png")
