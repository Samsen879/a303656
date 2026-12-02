from hashlib import sha256
from json import dumps
pins=[[0,"178b3d988e00ddd9907a34583c480c74cfda7d0d74154951ee9a00ba139a4b2f"],[1,"0ab8601c7102eeca1ebe60b355e3e662f3934e3d1fde40e8d8986bc4c79595a2"],[2,"70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9"],[3,"e5679ce2ae2d3ea8f160e050a5d951c0481a6f829232afc4885ceade8d612576"],[4,"49263556c5975eee21757790cd6bdb7fe063640101f6648a00df3bed51e93d11"],[5,"9ed87a88bcb5a1a6e472a962a13247262bf78d035f9248db1614567c6f6740a4"],[6,"411a20909abc5bc8f0dc3eaed24fe33ddd7c2fec205950b90017fc42e968a60b"],[7,"074caa548b30bbc3dc69bd8935c4e9e5fc2770aceae0d8ed9c9950f401dd0931"],[8,"a3b8a42a0d0ae2a5923b193465a2c25ec982759c518db57d316bee91f3a223d4"],[9,"f2c3834172613f31f09f162a1bb98c5d80b049cb6cfb07e35eb0fd74b4e56f22"],[10,"0b8f6c6e7b212df66fc2d0cdbb438f50e3129ed4e0f07daaa2fa09fb12b94dab"]]
assert [i for i,h in pins]==list(range(11))
one=231*11**38
assert len({h for i,h in pins})==11 and 11*one==21*11**40
rows=[[i,one,h] for i,h in pins]
for i in (8,9):
    with open(f"k9{i}_low14.out") as f:
        line=next(l for l in f if l.startswith("TOTAL14 "))
    assert line.split()[2:4]==[str(one),pins[i][1]]
assert sha256((dumps(rows,separators=(",",":"))+"\n").encode()).hexdigest()=="9dab47528f5a2420547b2021e7d4ace3dbd3c005e249738cf67e163b332f8a3d"
print("K9 only",21*11**40,flush=True)
