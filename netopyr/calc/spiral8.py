"""Eight Archimedean spiral arms, Fluke's way: each arm starts at its own radius, the microphones
spaced evenly along it to the rim and shifted a little sideways; the starts and the shifts searched
for the lowest ghost.
    python3 spiral8.py <diameter_m> <per_arm> <seed> <steps> [out.npy | out.csv]
Netopýr's head Ucho: python3 spiral8.py 0.18 8 1 2000 ucho18.csv > spiral8.out"""
import sys, importlib.util as u, numpy as np
D=float(sys.argv[1]); per=int(sys.argv[2]); seed=int(sys.argv[3]); steps=int(sys.argv[4])
s=u.spec_from_file_location('L','layout.py'); L=u.module_from_spec(s); s.loader.exec_module(L)
M=8; R=D/2-0.004; r0=0.015; turn=3.06          # Fluke's arms turn ~3.06 rad from start to rim
rng=np.random.default_rng(seed)
def place(rin,jit):
    pts=[]
    for a in range(M):
        r=np.linspace(rin[a],R,per); k=turn/(R-r0)
        th=2*np.pi*a/M+k*(r-r0)+jit[a]/np.maximum(r,1e-3)   # a sideways shift in metres
        pts.append(np.c_[r*np.cos(th),r*np.sin(th)])
    return np.vstack(pts)
def cost(xy):
    d=np.linalg.norm(xy[:,None]-xy[None],axis=-1); d[d==0]=9
    if d.min()<0.006: return 99,None
    wx,wy,g=L.judge(xy); return g,(wx,wy)
rin=rng.uniform(r0,0.040,M); jit=rng.normal(0,0.004,(M,per))
best,sp=cost(place(rin,jit))
for i in range(steps):
    r2=rin.copy(); j2=jit.copy()
    if rng.random()<0.3: a=rng.integers(M); r2[a]=np.clip(r2[a]+rng.normal(0,0.004),r0,0.045)
    else:
        a=rng.integers(M); b=rng.integers(per)
        j2[a,b]=np.clip(j2[a,b]+rng.normal(0,0.003),-0.008,0.008)
    c,s2=cost(place(r2,j2))
    if c<=best: best,sp,rin,jit=c,s2,r2,j2
xy=place(rin,jit); wx,wy,g=L.judge(xy,201)
d=np.linalg.norm(xy[:,None]-xy[None],axis=-1); d[d==0]=9
print(f'D={D*100:.0f} cm {M*per} on 8 staggered arms (seed {seed}): '
      f'spot {wx*1000:.0f} x {wy*1000:.0f} cm '
      f'ghost {g:.1f} dB, nearest {d.min()*1000:.1f} mm, '
      f'starts {np.round(np.sort(rin)*1000).astype(int)} mm')
if len(sys.argv)>5:                              # .csv: the places for the board, else .npy
    o=sys.argv[5]
    if o.endswith('.csv'):
        with open(o,'w') as f:
            f.write('mic,petal,chip,line,select,x_mm,y_mm\n')     # the line: 0-15 of its chip
            for i,(x,y) in enumerate(xy):
                a=i//per; k=(a%4)*(per//2)+(i%per)//2
                f.write(f'MK{i+1},{a+1},{"U10" if a<4 else "U13"},{k},'
                        f'{"GND" if i%2==0 else "MICVDD"},{x*1000:.2f},{y*1000:.2f}\n')
    else: np.save(o,xy)
