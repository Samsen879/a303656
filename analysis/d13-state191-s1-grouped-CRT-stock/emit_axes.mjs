import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const source=readFileSync("shared-replay.mjs","utf8");
const pin="aa63bd6285de89f3d047b4f82871d9434ebaf9292e535e49b79ca6e048804aba";
const marker='  return "PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106";';
if(createHash("sha256").update(source).digest("hex")!==pin||source.split(marker).length!==2) throw Error("unexpected predecessor replay");
const add='  return JSON.stringify(Object.fromEntries(Object.entries({g,H,N,A,C,E,Q,M33:M}).map(([k,v])=>[k,v.toString(16)])));';
const executable=source.replace(marker,add).replace(/^import .*;\n/gm,"");
new Function("readFileSync","createHash",executable)(readFileSync,createHash);
