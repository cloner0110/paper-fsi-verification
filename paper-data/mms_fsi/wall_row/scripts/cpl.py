#!/usr/bin/env python3
"""cpl.py <runs root> <series> <dt>: rows of the fluid pressure error next to the interface, coupled runs (serial or decomposed) at t = 0.4"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, "<work directory>/pwall/mms_fsi/case"); import foamio
R, s, dt = sys.argv[1:4]; pr = None; RM = lambda q: np.sqrt((q**2).mean())
for n in (16, 32, 64, 128):
    d = f"{R}/runs/{s}/n{n}_dt{dt}"
    if not os.path.exists(d + "/DONE"): continue
    tmp = f"<work directory>/pwall/cpl/{s}/n{n}_dt{dt}"
    if not os.path.exists(tmp + "/0.4/fluid/C"):
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        subprocess.run(["bash", "-c", f"source <work directory>/pwall/env-fix.sh >/dev/null 2>&1; rsync -a --exclude '0.[1235]*' {d}/ {tmp}/; cd {tmp}; [ -d processor0 ] && reconstructPar -region fluid -time 0.4 > log.rec 2>&1; postProcess -region fluid -funcs '(writeCellCentres writeCellVolumes)' -time 0.4 > log.cc 2>&1"])
    q = tmp + "/0.4/fluid/"
    try: C = foamio.read_field(q + "C")
    except Exception as e: print(n, "no data", e); continue
    Cb = foamio.read_field(q + "C", "interface"); V = foamio.read_field(q + "V"); ex = foamio.exact("fluid", [(x[0], x[1], .4) for x in C], "evalExactSin4"); eb = foamio.exact("fluid", [(x[0], x[1], .4) for x in Cb], "evalExactSin4")
    p = foamio.read_field(q + "p"); pb = foamio.read_field(q + "p", "interface")
    E = (p - ex[:, 2]).reshape(n//2, n)[::-1]; w = max(1, n//16); S = slice(w, n - w); e = pb - eb[:, 2]
    x = np.array([np.sqrt(((p - ex[:, 2])**2*V).sum()/V.sum()), RM(E[0, S]), RM(E[1, S]), RM(E[0, S] - E[1, S]), RM(e), RM(e[S]), RM(np.r_[e[:w], e[-w:]]), abs(e).max()])
    print("%-5s n%-4d" % (s, n), " ".join("%.2e(%5.2f)" % z for z in zip(x, np.log2(pr/x) if pr is not None else x*np.nan)), "max at face", abs(e).argmax()); pr = x
    np.savetxt(tmp + "/pface.dat", np.c_[Cb[:, 0], e, E[0], E[1]])
