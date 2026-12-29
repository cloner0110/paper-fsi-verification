#!/usr/bin/env python3
"""Outlet velocity gradients and mean flux from the VTK fields of finished runs (not packaged, see README).

Usage: outlet_check.py <run dir> [<run dir> ...]
Gradients: RMS over the free outlet nodes and the saved times in t = 20-70 s; d/dx is the one-sided difference
over the last cell, d/dy the central difference along the outlet.
Flux: mean over t = 20-69 s (whole lid periods, one field per second), trapezoidal rule on the nodal u_x.
"""
import glob
import json
import math
import os
import re
import struct
import sys


def velocity(path):
    raw = open(path, "rb").read()   # legacy VTK, big-endian floats
    k = raw.index(b"VELOCITY 3 ")
    eol = raw.index(b"\n", k)
    n = int(raw[k:eol].split()[2])
    v = struct.unpack(f">{3 * n}f", raw[eol + 1:eol + 1 + 12 * n])
    return [v[3 * i:3 * i + 2] for i in range(n)]


def main():
    print(f"{'run':42s} {'dux/dx':>8s} {'duy/dx':>8s} {'duy/dy':>8s} {'inlet':>9s} {'outlet':>9s} {'out/in-1':>9s}")
    for d in sys.argv[1:]:
        case = json.load(open(os.path.join(d, "case.json")))
        n, dt = case["n"], case["dt"]
        h, j0 = 1 / n, n * 7 // 8
        sq, m, flux = [0.0, 0.0, 0.0], 0, {0: [], n: []}
        for f in glob.glob(os.path.join(d, "vtk_output", "Parts_Fluid_0_*.vtk")):
            t = int(re.search(r"_(\d+)\.vtk", f).group(1)) * dt
            if t < 20 - 1e-6:
                continue
            v = velocity(f)

            def at(i, j):
                return v[j * (n + 1) + i]
            for j in range(j0 + 1, n):
                o, a = at(n, j), at(n - 1, j)
                for q, g in enumerate(((o[0] - a[0]) / h, (o[1] - a[1]) / h,
                                       (at(n, j + 1)[1] - at(n, j - 1)[1]) / (2 * h))):
                    sq[q] += g * g
                m += 1
            if t < 69 + 1e-6:
                for i in flux:
                    flux[i].append(sum(h / 2 * (at(i, j)[0] + at(i, j + 1)[0]) for j in range(j0, n)))
        g = [math.sqrt(x / m) for x in sq]
        q_in, q_out = (sum(flux[i]) / len(flux[i]) for i in (0, n))
        print(f"{os.path.basename(d.rstrip('/')):42s} " + " ".join(f"{x:8.3f}" for x in g)
              + f" {q_in:9.6f} {q_out:9.6f} {100 * (q_out / q_in - 1):+8.2f}%")


if __name__ == "__main__":
    main()
