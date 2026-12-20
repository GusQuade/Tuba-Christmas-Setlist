import sys, json, cv2, numpy as np
sys.path.insert(0,'/home/claude')
from strip import tracks, fit, straighten, S
from det2 import detect
LET='GABCDEF'
def pname(p):  # p=0 bottom line G2
    i=p; o=2+((i+5)//7) if i>=0 else 2+((i+5)//7)
    # compute via absolute steps from C
    steps=p+4+7*2   # G2 is 4 steps above C2 -> index from C0
    letter='CDEFGAB'[steps%7]; octave=steps//7
    return letter,octave
def run(name, path, key, outdir='/home/claude/b4'):
    import os; os.makedirs(outdir,exist_ok=True)
    img=cv2.imread(path); tr,(H,W)=tracks(path)
    res=[]
    for si,t in enumerate(tr):
        L,(a,b)=fit(t,W); x0=max(0,a-20); x1=min(W,b+20)
        st,rb=straighten(img,L,x0,x1); g=cv2.cvtColor(st,cv2.COLOR_BGR2GRAY)
        hs=detect(g,rb)
        notes=[]
        for h in hs:
            if not (-6<=h['p']<=14) or h['x']<150: continue
            l,o=pname(h['p']); acc=key.get(l,'')
            notes.append([h['x'],f"{l}{acc}{o}",h['y'],h['t']])
        res.append(dict(staff=si,x0=int(x0),rb=rb,notes=notes))
        # review image
        top=int(rb-13*S/2); bot=int(rb+6*S/2)
        c=st[max(0,top):bot].copy(); can=np.full((c.shape[0]+40,c.shape[1],3),255,np.uint8); can[40:]=c
        for i,(x,nm,y,tp) in enumerate(notes):
            col=(0,0,230) if tp=='f' else (0,140,0)
            cv2.circle(can,(x,int(y)-top+40),4,col,-1)
            cv2.putText(can,str(i),(x-6,12+(i%2)*14),cv2.FONT_HERSHEY_SIMPLEX,0.38,(120,120,120),1)
            cv2.putText(can,nm.replace('b','b'),(x-12,38-(i%2)*0),cv2.FONT_HERSHEY_SIMPLEX,0.42,col,1)
        for xx in range(0,can.shape[1],50):
            cv2.line(can,(xx,can.shape[0]-1),(xx,can.shape[0]-(14 if xx%100==0 else 7)),(255,0,0),2)
            if xx%100==0: cv2.putText(can,str(xx),(xx+2,can.shape[0]-4),cv2.FONT_HERSHEY_SIMPLEX,0.45,(255,0,0),1)
        Wc=can.shape[1]; half=Wc//2+30
        A=can[:,:half]; B=can[:,Wc//2-30:]; B=np.pad(B,((0,0),(0,A.shape[1]-B.shape[1]),(0,0)),constant_values=255) if B.shape[1]<A.shape[1] else B[:,:A.shape[1]]
        out=np.concatenate([A,np.full((8,A.shape[1],3),200,np.uint8),B],0)
        out=cv2.resize(out,None,fx=0.8,fy=0.8,interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{outdir}/{name}_{si}.png',out)
    json.dump(res,open(f'{outdir}/{name}.json','w'))
    return len(tr),[len(r['notes']) for r in res]
if __name__=='__main__':
    keys={'Eb':{'B':'b','E':'b','A':'b'},'Ab':{'B':'b','E':'b','A':'b','D':'b'},'Bb':{'B':'b','E':'b'}}
    n,path,k=sys.argv[1:4]
    print(run(n,path,keys[k]))
