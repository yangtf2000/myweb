import os,hashlib,itertools
m={}
for d in sorted(os.listdir(".")):
    if d.endswith("_files") and os.path.isdir(d):
        ch=d[:-6]
        for f in os.listdir(d):
            p=os.path.join(d,f)
            if os.path.isfile(p):
                h=hashlib.md5(open(p,"rb").read()).hexdigest()
                m.setdefault(h,[]).append(ch+"/"+f)
for h,v in m.items():
    if len(v)>1:
        print(" | ".join(v))
