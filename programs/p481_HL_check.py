# Problem 4.8.1: the explicit family H_L found by dpd_481_periodic.py (h=2, period 2), checked for a range of L
# with the independent verifier dpd_481_blowup_verify.py (it builds the blow-up and checks twins, diameter, DPD).
# Base tree T_L: spine s_0..s_L, and a pendant path s_k - a_k - b_k at every k.
# Marker set M_L:  a_0 ;  none at k = 1, 2 ;  for 3 <= k <= L-3: {a_k, b_k} if k is odd, {s_k, b_k} if k is even ;
#                  none at k = L-2 ;  a_{L-1} ;  s_L, a_L, b_L.
# H_L = T_L with every marker blown up into two non-adjacent twins.
import sys, json, importlib.util, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('bv',os.path.join(here,'dpd_481_blowup_verify.py')); bv=importlib.util.module_from_spec(spec); spec.loader.exec_module(bv)
def family(L):
    s=lambda k: 3*k; a=lambda k: 3*k+1; b=lambda k: 3*k+2
    E=[(s(k),s(k+1)) for k in range(L)]+[(s(k),a(k)) for k in range(L+1)]+[(a(k),b(k)) for k in range(L+1)]
    M=[a(0)]
    for k in range(3,L-2):
        M+= [a(k),b(k)] if k%2 else [s(k),b(k)]
    M+=[a(L-1),s(L),a(L),b(L)]
    return 3*(L+1),E,M
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); bad=[]
    for L in range(lo,hi+1):
        n,E,M=family(L)
        ok,diam,order=bv.verify(n,E,M)
        print('L',L,'order',order,'diam',diam,'|M|',len(M),'DPD',ok,'rho-diam >=',len(M)-diam if ok else None,flush=True)
        if not ok: bad.append(L)
    print('failures:',bad)
    assert not bad
