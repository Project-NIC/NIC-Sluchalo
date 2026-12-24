"""traces.py - the widths of the Báze's 50, 90 and 100 ohm traces, by the field between them.

JLC04161H-3313, an outer layer over its ground: prepreg 0.0994 mm, er 4.1, copper 35 um, solder mask
1.2 mil on the board and 0.6 mil on the trace, er 3.8 (jlcpcb.com/impedance).
Run: python3 traces.py > traces.out
"""
import numpy as np
E0=8.854e-12; C0=2.998e8
def cap(ws, gaps, volt, er_on, h=0.0994, t=0.035, d=0.005):
    side=0.8; tot=sum(ws)+sum(gaps); W=tot+2*side; H=h+t+0.8
    nx=int(round(W/d))+1; ny=int(round(H/d))+1
    eps=np.ones((ny-1,nx-1)); y=(np.arange(ny-1)+.5)*d; x=(np.arange(nx-1)+.5)*d
    fix=np.zeros((ny,nx),bool); V=np.zeros((ny,nx)); fix[0]=True; fix[-1]=True; fix[:,0]=True; fix[:,-1]=True
    if er_on:
        eps[y<h]=4.1; eps[(y>=h)&(y<h+0.0305)]=3.8
    xs=side
    conds=[]
    for w,g,v in zip(ws,gaps+[0],volt):
        a,b=int(round(xs/d)),int(round((xs+w)/d)); lo,hi=int(round(h/d)),int(round((h+t)/d))
        if er_on:
            m=np.zeros_like(eps,bool); m[hi:hi+3, max(0,a-6):b+6]=True; eps[m]=3.8
        fix[lo:hi+1,a:b+1]=True; V[lo:hi+1,a:b+1]=v; conds.append((lo,hi,a,b)); xs+=w+g
    # link coefficients between nodes from the four cells round each link
    ex=np.zeros((ny,nx-1)); ex[1:-1]=(eps[:-1]+eps[1:])/2; ex[0]=eps[0]; ex[-1]=eps[-1]
    ey=np.zeros((ny-1,nx)); ey[:,1:-1]=(eps[:,:-1]+eps[:,1:])/2; ey[:,0]=eps[:,0]; ey[:,-1]=eps[:,-1]
    free=~fix
    diag=np.zeros((ny,nx)); diag[:,:-1]+=ex; diag[:,1:]+=ex; diag[:-1]+=ey; diag[1:]+=ey
    def A(p):
        r=diag*p; r[:,:-1]-=ex*p[:,1:]; r[:,1:]-=ex*p[:,:-1]; r[:-1]-=ey*p[1:]; r[1:]-=ey*p[:-1]; return r
    b=-A(V); b[fix]=0; X=np.zeros_like(V); r=b.copy(); z=r/diag; p=z.copy(); rz=(r*z).sum(); r0=rz
    for k in range(4000):
        q=A(p); q[fix]=0; al=rz/(p*q).sum(); X+=al*p; r-=al*q; z=r/diag; rn=(r*z).sum()
        if rn<r0*1e-12: break
        p=z+rn/rz*p; rz=rn
    V=V+X; Q=A(V); W2=(V*Q).sum()  # energy*2/eps0
    return W2*E0
def z(ws,gaps,volt):
    c=cap(ws,gaps,volt,True); c0=cap(ws,gaps,volt,False); k=(max(volt)-min(volt)) if len(volt)>1 else 1
    c/=k*k; c0/=k*k
    return 1/(C0*np.sqrt(c*c0))
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('single',[w],[],[1.0]) for w in (0.14,0.15,0.16,0.17,0.18)]
    J+=[('pair',[w,w],[g],[0.5,-0.5]) for w,g in ((0.10,0.10),(0.10,0.13),(0.10,0.15),(0.11,0.15),(0.12,0.15),(0.12,0.20),(0.13,0.15),(0.13,0.13),(0.14,0.15),(0.14,0.20))]
    with Pool() as p: R=p.starmap(z,[(a,b,c) for _,a,b,c in J])
    for (n,a,b,c),r in zip(J,R): print(n,a,b,f'{r:.1f} ohm')
