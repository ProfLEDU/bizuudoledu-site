import sys
from PIL import Image
import numpy as np
im=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
blk=(im.sum(2)<150)
rows=[268,299,331,362,393,424,455,486,517,548]
starts=[96,251,406,561,717]
out=[]
for q in range(1,17):
    c=(q-1)//10; r=(q-1)%10
    y=rows[r]; sc=[]
    for k in range(5):
        x=starts[c]+32+21*k
        sc.append(blk[y-5:y+6,x-5:x+6].sum())
    best=max(sc); 
    out.append(f"{q}{'ABCDE'[sc.index(best)] if best>40 else '?'}")
print(' '.join(out))
