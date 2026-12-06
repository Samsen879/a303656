import runpy
from pathlib import Path
base=Path(__file__).parent
fixed=runpy.run_path(str(base/'verify_fixed.py'))
family=runpy.run_path(str(base/'verify_family.py'))
family["controls"](fixed["a6"])
print("PASS all 59 genuine plus words and both literal fixed-axis controls")
