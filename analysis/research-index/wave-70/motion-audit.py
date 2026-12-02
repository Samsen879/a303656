from pathlib import Path

entry = Path(__file__).resolve().parent/"sources/1293/transport/motion.py"
source = entry.read_text()
needle = r'    print(\"MOTION\",active'
assert source.count(needle) == 1
source = source.replace(needle, r'    print(\"OFFSET\",active,(i0,j0),sigma,flush=True)\n' + needle)
env = {"__name__":"__main__", "__file__":str(entry)}
exec(compile(source,str(entry),"exec"),env)
