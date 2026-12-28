#!/usr/bin/env python3
"""Truncation tables: RMS over the middle (1/8..7/8 of the length) of rows 0 (interface), 1, 2 and an interior band"""
import sys, numpy as np
def rows(a, n):
    c = a.reshape(-1, n, a.shape[1])[::-1]; s = slice(n//8, 7*n//8); return c[:, s]
R = lambda q: np.sqrt((q**2).mean())
pm = sys.argv[2] if len(sys.argv) > 2 else "1"
prev = None
for n in (32, 64, 128, 256):
    try: a = rows(np.loadtxt(f"{sys.argv[1]}/n{n}/trunc_{pm}.dat"), n)
    except OSError: continue
    out = []
    for k in (0, 1, None):
        q = a[k] if k is not None else a[n//16:-(n//16)]
        out += [R(q[..., j]) for j in (3, 4, 7, 8, 9, 10)]
    f = np.loadtxt(f"{sys.argv[1]}/n{n}/face_{pm}.dat")
    for k in (0, 1, n//8):
        q = f[(f[:, 0] == k) & (f[:, 1] > .25) & (f[:, 1] < 1.75)]; out += [R(q[:, 2]), R(q[:, 3])]
    out = np.array(out); o = np.log2(prev/out) if prev is not None else np.full(len(out), np.nan)
    if prev is None: print("%-5s" % "n", " | ".join(s for s in ("row0: gpx gpy viscx viscy convx convy", "row1: same", "interior: same", "faces 0,1,int: U interp, smoothing")))
    for i, nm in ((0, "row0 "), (6, "row1 "), (12, "inner"), (18, "faces")):
        print("n%-4d %s" % (n, nm), " ".join("%.2e(%5.2f)" % z for z in zip(out[i:i+6], o[i:i+6])))
    prev = out
