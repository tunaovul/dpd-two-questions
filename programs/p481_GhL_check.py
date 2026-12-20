# Problem 4.8.1, ratio family G(h,L), h >= 4, L even >= 6.
# Spine with pendant paths: spine s_0..s_L, at s_k a pendant path of length h, vertex (k,x) at depth x (x = 0 is s_k).
# q = floor(h/2), h' = 2q. Marked depths: column 0 {h'}, column 1 {2,4,...,h'-2}, columns 2..L {2,4,...,h'}.
# G(h,L) = blow-up of the markers. Claim: rho = L*q, diam = L + 2h.
# Uses the independent verifier dpd_481_blowup_verify.py (explicit blow-up, twin check, diameter, injectivity).
import sys, os, importlib.util
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('bv',os.path.join(here,'dpd_481_blowup_verify.py')); bv=importlib.util.module_from_spec(spec); spec.loader.exec_module(bv)
def build(h,L):
    q=h//2; hp=2*q; idx=lambda k,j:k*(h+1)+j
    E=[(idx(k,0),idx(k+1,0)) for k in range(L)]+[(idx(k,j),idx(k,j+1)) for k in range(L+1) for j in range(h)]
    C=lambda k: [hp] if k==0 else (list(range(2,hp-1,2)) if k==1 else list(range(2,hp+1,2)))
    M=[idx(k,j) for k in range(L+1) for j in C(k)]
    return (L+1)*(h+1),E,M
if __name__=='__main__':
    hs=list(map(int,sys.argv[1].split(','))); Ls=list(map(int,sys.argv[2].split(','))); bad=[]
    for h in hs:
        for L in Ls:
            n,E,M=build(h,L); ok,diam,order=bv.verify(n,E,M)
            assert len(M)==L*(h//2) and diam==L+2*h
            if not ok: bad.append((h,L))
            print('h',h,'L',L,'order',order,'diam',diam,'rho',len(M) if ok else None,'ratio',round(len(M)/diam,3) if ok else None,flush=True)
    print('failures',bad)
    assert not bad
