"""Swap #2 timeline + audio command. usage: build.py ig|tt  -> timeline-<v>.json, mix-<v>.sh"""
import json,sys
V=sys.argv[1]; TT=V=='tt'; EP=json.load(open('ep.json'))
pick=[2,0,3] if TT else [0,1,2,3]
ev=[]; t=0.05
hook=[(0.0,2.44)] if TT else [(0.0,2.44),(2.72,4.74)]
for a,b in hook: ev.append(('H',a,b,t)); t+=b-a
hook2=0.05+2.44   # when "4 stronger" is said
t+=0.12; items=[]
for k,i in enumerate(pick):
    it=dict(EP['items'][i]); a,b=it.pop('w_seg'); c,d=it.pop('s_seg')
    it['start']=round(t,3); it['word_t']=round(t+0.08,3); ev.append(('S',a,b,it['word_t'])); t=it['word_t']+(b-a)+0.12
    it['sent_t']=round(t,3); ev.append(('S',c,d,t)); t+=(d-c)+(0.25 if TT else 0.4)
    it['end']=round(t,3); it['strength']=k; items.append(it)
cta=round(t,3); ev.append(('H',5.94,9.40,cta+0.1)); t=cta+0.1+3.46+(0.35 if TT else 0.8)
T=round(t,2)
json.dump({'total':T,'cta':cta,'tt':TT,'n':EP['n'],'weak':EP['weak'],'hook2':hook2,'items':items},open(f'timeline-{V}.json','w'),ensure_ascii=False,indent=1)
f=[];n=0
def add(src,at,extra=''):
    global n
    ms=int(at*1000); f.append(f'[{src}]{extra}adelay={ms}|{ms}[a{n}]'); n+=1
nS=sum(e[0]=='S' for e in ev); nH=sum(e[0]=='H' for e in ev)
fx=[('w',i['start']-.05,.45) for i in items]+[('d',i['word_t']+.05,.5) for i in items]+[('w',cta-.05,.45)]
nw=sum(x[0]=='w' for x in fx); nd=len(fx)-nw
pre=f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit={nS}"+''.join(f'[S{i}]' for i in range(nS))
pre+=f";[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit={nH}"+''.join(f'[H{i}]' for i in range(nH))
pre+=f";[2:a]aformat=channel_layouts=stereo,asplit={nw}"+''.join(f'[w{i}]' for i in range(nw))
pre+=f";[3:a]aformat=channel_layouts=stereo,asplit={nd}"+''.join(f'[d{i}]' for i in range(nd))
c={'S':0,'H':0,'w':0,'d':0}
for w,a,b,at in ev:
    add(f'{w}{c[w]}',at,f'atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.03:.3f}:d=0.03,'); c[w]+=1
for w,at,v in fx: add(f'{w}{c[w]}',max(at,0),f'volume={v},'); c[w]+=1
g=pre+';'+';'.join(f)+';'+''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0:duration=longest,apad,atrim=duration={T}[m]'
open(f'mix-{V}.txt','w').write(g)
print(V,T,cta,[(i['w'],i['word_t']) for i in items],len(g))
