"""The octopus unwound into a square: the same 8 Archimedean arms, the same twist per metre as
on the 18 cm disc, each arm running on until it meets the square's edge (into the corners too),
its 8 microphones evenly from its start to there; the starts, the sideways shifts and the whole
pattern's turn searched for the lowest ghost, judged by layout.py as before.
    python3 spiral_sq.py <side_m> <per_arm> <seed> <steps> [out.npy]"""
import sys, importlib.util as u, numpy as np
s=u.spec_from_file_location('L','layout.py'); L=u.module_from_spec(s); s.loader.exec_module(L)
A=float(sys.argv[1]); per=int(sys.argv[2]); seed=int(sys.argv[3]); steps=int(sys.argv[4])
M=8; B=A/2-0.004; r0=0.015; k=3.06/(0.09-0.004-r0)   # the disc's twist per metre
rng=np.random.default_rng(seed)
def place(rin,jit,phi):
    pts=[]
    for a in range(M):
        rs=np.linspace(rin[a],0.14,600); th=phi+2*np.pi*a/M+k*(rs-r0)
        ins=(np.abs(rs*np.cos(th))<=B)&(np.abs(rs*np.sin(th))<=B)
        re=rs[np.argmin(ins)-1] if not ins.all() else rs[-1]
        r=np.linspace(rin[a],re,per)
        th=phi+2*np.pi*a/M+k*(r-r0)+jit[a]/np.maximum(r,1e-3)
        pts.append(np.c_[r*np.cos(th),r*np.sin(th)])
    return np.vstack(pts)
def cost(xy):
    if np.abs(xy).max()>B: return 99,None
    d=np.linalg.norm(xy[:,None]-xy[None],axis=-1); d[d==0]=9
    if d.min()<0.006: return 99,None
    wx,wy,g=L.judge(xy); return g,(wx,wy)
rin=rng.uniform(r0,0.040,M); jit=rng.normal(0,0.004,(M,per)); phi=rng.uniform(0,np.pi/4)
best,_=cost(place(rin,jit,phi))
for i in range(steps):
    r2=rin.copy(); j2=jit.copy(); p2=phi; q=rng.random()
    if q<0.25: a=rng.integers(M); r2[a]=np.clip(r2[a]+rng.normal(0,0.004),r0,0.045)
    elif q<0.35: p2=phi+rng.normal(0,0.05)
    else:
        a=rng.integers(M); b=rng.integers(per)
        j2[a,b]=np.clip(j2[a,b]+rng.normal(0,0.003),-0.008,0.008)
    c,_=cost(place(r2,j2,p2))
    if c<=best: best,rin,jit,phi=c,r2,j2,p2
xy=place(rin,jit,phi); wx,wy,g=L.judge(xy,201)
d=np.linalg.norm(xy[:,None]-xy[None],axis=-1); d[d==0]=9
print(f'square {A*100:.0f} cm, the octopus unwound, 64 (seed {seed}): spot {wx*1000:.0f} x {wy*1000:.0f} cm, '
      f'ghost {g:.1f} dB, nearest {d.min()*1000:.1f} mm')
if len(sys.argv)>5: np.save(sys.argv[5],xy)
