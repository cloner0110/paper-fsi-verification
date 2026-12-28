#!/usr/bin/env python3
"""an.py <series...>: L2 pressure error (all, interior), RMS over the middle 7/8 (1/16 cut at each end) of rows 0,1,2 at the interface (mean over
the interior NOT removed), interface face pressure, velocity error (all, row 0 tangential x and y); orders"""
import sys, os, numpy as np
W = os.environ.get("PW", os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W + "/mms_fsi/case"); import foamio
def load(d):
    t = sorted((x for x in os.listdir(d) if x[0] == "0" and x != "0" and os.path.isdir(d + "/" + x)), key=float)[-1]; q = d + "/" + t + "/"
    C = foamio.read_field(q + "C"); V = foamio.read_field(q + "V"); Cb = foamio.read_field(q + "C", "interface")
    ex = foamio.exact("fluid", [(x[0], x[1], float(t)) for x in C], "evalExactSin4"); eb = foamio.exact("fluid", [(x[0], x[1], float(t)) for x in Cb], "evalExactSin4")
    return dict(C=C, V=V, ep=foamio.read_field(q + "p") - ex[:, 2], eU=foamio.read_field(q + "U")[:, :2] - ex[:, :2], epb=foamio.read_field(q + "p", "interface") - eb[:, 2], Cb=Cb)
def summ(o, n):
    ep, V = o["ep"], o["V"]; m = n//2; w = n//16; E = ep.reshape(m, n)[::-1]; Vv = V.reshape(m, n)[::-1]; s = slice(w, n - w); I = (slice(w, m - w), s)
    U = o["eU"].reshape(m, n, 2)[::-1]; R = lambda q: np.sqrt((q**2).mean())
    return np.array([np.sqrt((ep**2*V).sum()/V.sum()), np.sqrt((E[I]**2*Vv[I]).sum()/Vv[I].sum()), R(E[0, s]), R(E[1, s]), R(E[2, s]), R(E[0, s] - E[1, s]), R(o["epb"][s]), np.sqrt(((o["eU"]**2).sum(1)*V).sum()/V.sum()), R(U[0, s, 0]), R(U[0, s, 1])])
if __name__ == "__main__":
    print("%-26s" % "series", "p all, p inner, row0, row1, row2, row0-row1, pface, U all, Ux row0, Uy row0")
    for s in sys.argv[1:]:
        pr = None
        for n in (32, 64, 128, 256):
            import glob
            for d in sorted(glob.glob("%s/runs/%s/n%d" % (W, s, n))):
                if not os.path.exists(d + "/DONE"): continue
                x = summ(load(d), n); r = np.log2(pr/x) if pr is not None else np.full(len(x), np.nan)
                print("%-22s n%-4d" % (s, n), " ".join("%.2e(%4.2f)" % z for z in zip(x, r))); pr = x
