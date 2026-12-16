# compare GONC6 A10 pearl-string table with computed gap strings (uses /tmp/gaps output)
import subprocess, sys
rows=[(256,31,"DEE"),(512,153,"DEE"),(1024,415,"DEE"),(512,97,"DDEDDDE"),(512,159,"DEE"),(512,425,"DE"),
(1024,103,"DE"),(512,225,"DDE"),(512,487,"DEE"),(128,119,"DEE"),(512,255,"E"),(1024,521,"DDDE"),
(1024,127,"DEEE"),(512,257,"DDDDE"),(1024,607,"DDE"),(512,151,"DDDEE"),(512,297,"DDEDEDE"),(1024,735,"DEEE")]
def period(s):
    s=s[:-2]  # drop possibly partial tail
    for p in range(1,len(s)//3):
        if all(s[i]==s[i+p] for i in range(len(s)-p)): return s[:p]
    return None
def rot_eq(a,b): return len(a)==len(b) and a in b+b
for m,c,pat in rows:
    res=[]
    for Y in (c, c+m, c+2*m):
        out=subprocess.run(["/tmp/gaps",str(Y)],capture_output=True,text=True).stdout.split(": ")[1].strip()
        res.append(period(out))
    ok = all(r==pat for r in res)
    print(f"{m}r+{c}: printed {pat:8s} computed {res}  {'OK' if ok else ('rotation' if all(r and rot_eq(r,pat) for r in res) else 'MISMATCH')}")
