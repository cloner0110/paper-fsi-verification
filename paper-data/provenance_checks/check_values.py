#!/usr/bin/env python3
"""Recompute the check values quoted in the provenance tables from the data archived here.

Usage: python3 check_values.py      (standard library only; run from anywhere)
"""
import csv
import lzma
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(name):
    path = HERE / name
    with (lzma.open(path, "rt") if path.suffix == ".xz" else open(path)) as fh:
        return list(csv.DictReader(fh))


def column(rows, key):
    return [float(r[key]) for r in rows]


def largest(a, b, scale=None):
    """Largest |a - b| relative to scale (default: the largest |a|)."""
    return max(abs(x - y) for x, y in zip(a, b)) / (scale or max(map(abs, a)))


print("Ring: removal of the gradient mean against the flux treatment, of the peak displacement")
r = table("ring_flux_treatment.csv")
for c in ("ux", "uy"):
    print(f"  {c}: {largest(column(r, f'flux_{c}_m'), column(r, f'meanRemoved_{c}_m')):.2e}")

print("FSI3 L1: effect of the viscous term (wall-cell operator), last two periods before t = 6.05 s")
q = {x["name"]: x for x in table("fsi3_l1_viscous_term/qoi.csv")}
for k in ("ux_midrange", "ux_amplitude", "uy_midrange", "uy_amplitude", "drag_midrange", "drag_amplitude",
          "lift_midrange", "lift_amplitude", "frequency"):
    a, b = float(q["no"][k]), float(q["yes"][k])
    extra = f"  ({100 * (b - a) / float(q['no']['lift_amplitude']):+.3f}% of the lift amplitude)" if k == "lift_midrange" else ""
    print(f"  {k}: {100 * (b / a - 1):+.3f}%{extra}")
h = {n: table(f"fsi3_l1_viscous_term/history_{n}.csv.xz") for n in ("acceleration_only", "full")}
print(f"  largest u_y in the histories: {max(column(h['acceleration_only'], 'uy_m')):.6f}, {max(column(h['full'], 'uy_m')):.6f} m")

print("FSI3 L1: effect of the one-sided viscous term at sharp edges")
q = {x["name"]: x for x in table("fsi3_l1_sharp_edge.csv")}
for k in ("ux_midrange", "ux_amplitude", "uy_midrange", "uy_amplitude", "drag_midrange", "drag_amplitude", "lift_midrange",
          "lift_amplitude", "frequency"):
    a, b = float(q["off"][k]), float(q["on"][k])
    print(f"  {k}: {100 * (b / a - 1):+.3f}%")

print("3-D tube: effect of the viscous term on the displacement of point A (% of peak magnitude)")
r = table("tube3d_viscous_term.csv")
for k in ("rn", "iqn"):
    print(f"  {k}: {100 * largest(column(r, f'{k}_acc_mag_m'), column(r, f'{k}_full_mag_m')):.4f}")

print("3-D tube: all tolerances tightened (relative change; c_p averaged over 0.4 ms)")
sys.path.insert(0, str(HERE.parent / "3dtube_axisymmetric/scripts"))
import cp_averaged  # noqa: E402
T = HERE / "tube3d_tolerances"
cp = {}
for level in ("L1", "L2"):
    a, b = (next(csv.DictReader(open(T / f"{level}_{k}_qoi.csv"))) for k in ("base", "tight"))
    for q in ("ur_max_A_m", "uz_min_A_m", "t_arrival_A_s", "wave_speed_wall_m_s"):
        print(f"  {level} {q}: {float(b[q]) / float(a[q]) - 1:+.1e}")
    p = [cp_averaged.read_openfoam(str(T / f"{level}_{k}_axis_pressure.p.xz")) for k in ("base", "tight")]
    cp[level] = [cp_averaged.c_p(h, 4e-4)[0] for h in p]
    print(f"  {level} c_p: {cp[level][0]:.4f} to {cp[level][1]:.4f} m/s, {cp[level][1] / cp[level][0] - 1:+.3%}")
    print(f"  {level} axis pressure: {max(abs(y[1] - x[1]) for u, v in zip(*p) for x, y in zip(u, v)) / cp_averaged.P_IN:.2%} of the inlet pressure")

L3 = 4.668903  # ../3dtube_stvk/results/cp_averaged.csv
for k, name in enumerate(("base", "tight L1 and L2")):
    print(f"  order of c_p, L1-L3, {name}: {math.log2((cp['L1'][k] - cp['L2'][k]) / (cp['L2'][k] - L3)):.2f}")

print("Beam: full condition against zero gradient, u_x of the tip")
r = table("beam_viscous_term.csv")
for m in ("x1", "x2"):
    for k in ("iqn", "rn"):
        a, b = column(r, f"{m}_zero_ux_m"), column(r, f"{m}_{k}_full_ux_m")
        print(f"  mesh {m}, {k}: at 1 s {100 * (b[-1] / a[-1] - 1):+.2f}%, maximum {100 * (max(b) / max(a) - 1):+.2f}%")

print("Beam: steps at the coupling iteration limit (corrected inflow)")
for x in table("beam_coupling_limit.csv"):
    if x["inflow_peak_m_s"] == "0.2":
        print(f"  {x['level']}: {x['steps_at_limit']} of {x['steps_in_log']}, from t = {x['first_time_at_limit_s'] or '-'} s")

print("Blob: coupling tolerance 1e-6 against 1e-8 on L4")
r = {(x["coupling_tolerance"], x["factor"]): x for x in table("blob_coupling_tolerance.csv")}
for k in ("ux_t1_m", "ux_steady_m", "uy_steady_m"):
    print(f"  {k}: {100 * (float(r['1e-6', '4.0'][k]) / float(r['1e-8', '4.0'][k]) - 1):+.3f}%")
