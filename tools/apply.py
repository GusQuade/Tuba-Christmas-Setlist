import sys, json, cv2, numpy as np
sys.path.insert(0,'/home/claude')
from strip import tracks, fit
from annot import FING, midi
from export import above_y
import edits
PART='euph2'
SITE={'ctih':('christmas-time-is-here',0),'home':('home-for-the-holidays',0),'santaB':('here-comes-santa-claus',0),
 'white':('white-christmas',0),'silver':('silver-bells',0),'frosty':('frosty-the-snowman',0),'rudolph':('rudolph',0),'wewish':('we-wish-you-a-merry-christmas',0),'shep':('while-shepherds',0),'gs1':('greensleeves',0),'gs2':('greensleeves',1)}
def notes_for(n):
    det=json.load(open(f'/home/claude/b4/{n}.json')); E=edits.E.get(n,{}); H=getattr(edits,'H',{}).get(n,{})
    out={}
    for s in det:
        si=s['staff']
        if si in H: out[si]=(s['x0'],list(H[si])); continue
        if n in ('shep','gs1','gs2'): continue  # score pages: skip tuba staves
        e=E.get(si,{}); lst=[]
        for i,(x,p,y,t) in enumerate(s['notes']):
            if i in e.get('drop',[]): continue
            lst.append((x,e.get('set',{}).get(i,p)))
        lst+=e.get('add',[]); out[si]=(s['x0'],sorted(lst))
    return out
def build(n):
    path=f'/home/claude/b3/{n}.jpg'; img=cv2.imread(path,0); tr,(H,W)=tracks(path)
    sc=min(1500/W,2000/H) if H>=W else min(2000/W,1500/H)
    marks=[]; sps=[]
    for si,(x0,lst) in notes_for(n).items():
        L,_=fit(tr[si],W)
        for x,p in lst:
            X=min(max(int(x0+x),0),W-1); top,bot=float(L[X,0]),float(L[X,4]); sp=(bot-top)/4; sps.append(sp)
            ps=p.split('/')[:1] if PART=='euph1' else p.split('/')[-1:];  # chords: Euph 1 top note, Euph 2 bottom note
            ps=ps; ya=max(above_y(img,X,top,bot), top-4.5*sp)
            fs=sp*1.45
            for k,q in enumerate(ps):   # k=0 top note
                f=FING[midi(q)]
                yb=bot+1.4*sp + k*fs*1.05
                yA=ya-0.45*sp - (len(ps)-1-k)*fs*1.05
                marks.append([round(X*sc,1),round(yb*sc,1),round(yA*sc,1),f])
    return {'w':round(W*sc),'h':round(H*sc),'size':round(float(np.median(sps))*1.45*sc,1),'marks':marks}
if __name__=='__main__':
    F=json.load(open('/home/claude/site/fingerings.json'))
    args=sys.argv[1:]
    if args and args[0].startswith('--part='): PART=args.pop(0).split('=')[1]
    for n in args:
        sid,pi=SITE[n]; p=build(n); F.setdefault(sid,{}).setdefault(PART,[]); L=F[sid][PART]; L+= [None]*(pi+1-len(L)); L[pi]=p
        print(n,sid,len(p['marks']),p['w'],p['h'])
    json.dump(F,open('/home/claude/site/fingerings.json','w'),separators=(',',':'))
