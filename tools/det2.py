import cv2, numpy as np
from scipy import ndimage
def detect(g, rb, S=32):
    bg=cv2.medianBlur(g,61)
    diff=cv2.subtract(bg,g)
    bw=(diff>45).astype(np.uint8)
    # filled heads: survive an elliptical opening that wipes out lines, stems and thin flags
    head=cv2.morphologyEx(bw,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,13)))
    # hollow heads: fill enclosed holes of head size first
    bw2=(diff>30).astype(np.uint8)
    bw2=cv2.morphologyEx(bw2,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
    holes=(ndimage.binary_fill_holes(bw2)&~bw2.astype(bool))
    lab,_=ndimage.label(holes); hol=[]
    for i,s in enumerate(ndimage.find_objects(lab)):
        h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if 6<=w<=26 and 3<=h<=16 and w>=h*0.9: hol.append(((s[1].start+s[1].stop)/2,(s[0].start+s[0].stop)/2))
    out=[]
    lab,_=ndimage.label(head)
    for i,s in enumerate(ndimage.find_objects(lab)):
        h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
        if w<20 or w>44 or h<14: continue
        fill=(lab[s]==i+1).sum()/(w*h)
        if fill>0.86 and w>h*1.3: continue   # half/whole rest block
        cx=(s[1].start+s[1].stop)/2
        k=1 if h<44 else int(round(h/26))
        for j in range(k):
            cy=s[0].start+h*(j+0.5)/k
            out.append(dict(x=int(cx),y=int(cy),p=int(round((rb-cy)/(S/2))),t='f'))
    for cx,cy in hol:
        if any(abs(cx-o['x'])<14 and abs(cy-o['y'])<12 for o in out): continue
        out.append(dict(x=int(cx),y=int(cy),p=int(round((rb-cy)/(S/2))),t='h'))
    out=sorted(out,key=lambda d:(d['x'],-d['p']))
    ded=[]
    for o in out:
        if any(abs(o['x']-q['x'])<10 and abs(o['p']-q['p'])<=1 for q in ded): continue
        ded.append(o)
    return ded
