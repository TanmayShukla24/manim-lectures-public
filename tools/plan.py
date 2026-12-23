import re,sys,json,glob,os
src=sys.argv[1];chunks=int(sys.argv[2])
files=[f for f in glob.glob('src/*.py')]
keys=set()
for f in files:
    for m in re.finditer(r'^\s+def sc(\w+?)_',open(f).read(),re.M):
        pass
main=open('src/'+src).read()
mods=set(re.findall(r'^from (\w+) import',main,re.M))|{src[:-3]}
for m in mods:
    p=f'src/{m}.py'
    if os.path.exists(p):
        for k in re.findall(r'^\s+def sc(\w+?)_',open(p).read(),re.M):keys.add(k)
keys=sorted(keys)
n=min(chunks,len(keys));size=-(-len(keys)//n)
groups=[keys[i:i+size] for i in range(0,len(keys),size)]
only=set(x for x in (sys.argv[3] if len(sys.argv)>3 else '').split(',') if x)
out=[{"id":f"{i:02d}","scenes":",".join(g)} for i,g in enumerate(groups) if not only or only&set(g)]
print(json.dumps(out))
