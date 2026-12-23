import sys,glob,subprocess,os,re,json
name,title=sys.argv[1],sys.argv[2]
parts=sorted(glob.glob('parts/*/part_*.mp4'))
def dur(p):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode())
def tparse(t):
    h,m,r=t.split(':');s,ms=r.split(',');return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
def tfmt(x):
    h=int(x//3600);m=int(x%3600//60);s=int(x%60);ms=int(round((x-int(x))*1000))
    if ms==1000:s+=1;ms=0
    return "%02d:%02d:%02d,%03d"%(h,m,s,ms)
off=0.0;out=[];n=1;lst=[];ducks=[];scenes=[]
for p in parts:
    d=dur(p);srt=p[:-4]+'.srt'
    if os.path.exists(srt):
        for blk in open(srt).read().strip().split('\n\n'):
            ls=blk.split('\n')
            if len(ls)<3:continue
            a,b=ls[1].split(' --> ')
            out.append("%d\n%s --> %s\n%s\n"%(n,tfmt(tparse(a)+off),tfmt(tparse(b)+off),' '.join(ls[2:])));n+=1
    dj=p[:-4]+'.ducks.json'
    if os.path.exists(dj):
        for a_,b_ in json.load(open(dj)):ducks.append([round(a_+off,2),round(b_+off,2)])
    sj=p[:-4]+'.scenes.json'
    if os.path.exists(sj):
        for k_,t_ in json.load(open(sj)):scenes.append([k_,round(t_+off,2)])
    off+=d;lst.append("file '%s'\n"%os.path.abspath(p))
json.dump(ducks,open(name+'.ducks.json','w'))
json.dump(scenes,open(name+'.scenes.json','w'))
open('list.txt','w').write(''.join(lst));open(name+'.srt','w').write('\n'.join(out))
subprocess.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','list.txt','-c','copy','all.mp4'])
subprocess.check_call(['ffmpeg','-y','-v','error','-i','all.mp4','-i',name+'.srt','-map','0:v','-map','0:a','-map','1','-c','copy','-c:s','srt','-metadata','title='+title,'-metadata:s:s:0','language=eng','-metadata:s:s:0','title=English','-disposition:s:0','default',name+'.mkv'])
print('total seconds',off,'parts',len(parts))
