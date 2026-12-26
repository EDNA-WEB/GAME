import numpy as np
z=np.load('/home/claude/g/duvet.npz');f=z['f'][-1];U,W=int(z['U']),int(z['W']);g=f.reshape(W,U,3)
for j in(0,2,6):print(j,[tuple(np.round(g[j,i],2)) for i in(0,10,20,30,38,45)])
