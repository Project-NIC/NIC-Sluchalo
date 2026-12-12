"""64 microphones scattered over a square, 16 a quadrant, by layout.py's own search; the camera's
middle 30 mm as on the propeller.    python3 scatter_sq.py <side_cm> <seed> <steps> <out.npy>"""
import sys, importlib.util as u, numpy as np
s=u.spec_from_file_location('L','layout.py'); L=u.module_from_spec(s); s.loader.exec_module(L)
L.PER=16; L.N=64; L.HOLE=0.030          # 64 microphones, 16 a quadrant; the camera's middle 30 mm as the propeller's
w=float(sys.argv[1])/100; seed=int(sys.argv[2]); steps=int(sys.argv[3])
xy=L.search(w,w,seed,steps); wx,wy,g=L.judge(xy,201)
d=np.linalg.norm(xy[:,None]-xy[None],axis=-1); d[d==0]=9
print(f'square {w*100:.0f} x {w*100:.0f} cm, 64 scattered (seed {seed}, {steps} steps): spot {wx*1000:.0f} x {wy*1000:.0f} cm, ghost {g:.1f} dB, nearest {d.min()*1000:.1f} mm')
np.save(sys.argv[4],xy)
