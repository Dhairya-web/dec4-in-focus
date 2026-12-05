from pathlib import Path
import shutil

output = Path("/output/entry.png")
output.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(Path(__file__).with_name("world.png"), output)
