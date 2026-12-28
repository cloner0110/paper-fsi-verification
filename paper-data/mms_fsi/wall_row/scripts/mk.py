#!/usr/bin/env python3
"""mk.py <case> <shape> <n> <dt> [key=value...]: fluid-only MMS case with the exact velocity on the interface patch.
shape: flat (y=1), tilt (fixed h(x,0.4)), line (fixed straight slope 0.12), mflat (moving orthogonal), mtilt (moving with h(x,t))
keys: g=exact|zero|momentum|ffp (interface/walls/inlet pressure), k=none|discrete|exact (p_b), u=none|k|continuity|exact (snGrad U),
      gp=<grad(p) scheme>, gu=<grad(U) scheme>, T=gradp,visc,conv (truncation cancelled) nT=<rows> pm=<pMode>, stock=1, c=<ddtPhiCoeff>, outer=, pc="""
import sys, os, re, subprocess
W = os.environ["PW"]; case, shape, n, dt = sys.argv[1:5]; o = dict(a.split("=", 1) for a in sys.argv[5:])
g = o.get("g", "exact"); stock = o.get("stock")
a = ["python3", W + "/mms_fsi/case/makeCase.py", case, "--coupling", "fluid", "--fluidModel", "pimpleFluid", "--variant", "sin4", "--nx", n, "--dt", dt,
     "--end", o.get("end", "0.4"), "--env", W + "/env.sh", "--nOuter", o.get("outer", "2"), "--ddtCorr", "yes", "--ddtPhiCoeff", o.get("c", "1")]
if not stock: a += ["--pimpleExtra", "fluxConsistentPatches (outlet);"]
subprocess.run(a, check=True, stdout=subprocess.DEVNULL)
def ed(f, fn):
    p = case + "/" + f; t = open(p).read(); open(p, "w").write(fn(t))
def patch(t, name, body):
    return re.sub(r"(\n\s*%s\s*\{)[^{}]*\}" % name, lambda m: m.group(1) + " " + body + " }", t, count=1)
u = o.get("u", "none")
ed("0/U", lambda t: patch(patch(t, "interface", ("type newMovingWallVelocity; value uniform (0 0 0);" + {"nmw": "", "nmwF": " faceSurfaceGradient yes;", "nmw2": " faceSurfaceGradient yes; twoPointNormalGradient yes;", "nmw2c": " twoPointNormalGradient yes;"}[u] if u[:3] == "nmw" else "type pwVelocity; mode %s; value uniform (0 0 0);" % u)), "outlet",
   "type zeroGradient;" if o.get("outlet") == "zg" else "type mmsFsiVelocityGradient; value uniform (0 0 0);"))
if g == "ffp": b = "type fixedFluxPressure; gradient uniform 0; value uniform 0;"
else: b = "type movingWallPressure; nonOrthogonalCorrection %s; value uniform 0;" % ("yes" if o.get("k") else "no") if g == "mwp" else "type pwWallPressure; mode %s; kTerm %s; gradient uniform 0; value uniform 0;" % (g, o.get("k", "none"))
def fp(t):
    for q in ("interface", "walls", "inlet"): t = patch(t, q, b if q == "interface" or g == "ffp" else "type pwWallPressure; mode exact; kTerm none; gradient uniform 0; value uniform 0;")
    return t
ed("0/p", fp)
def fs(t):
    x = "default Gauss linear;" + (" grad(p) %s;" % o["gp"] if "gp" in o else "") + (" grad(U) %s;" % o["gu"] if "gu" in o else "")
    return re.sub(r"gradSchemes \{[^}]*\}", "gradSchemes { %s }" % x, t)
ed("system/fvSchemes", fs)
if "pc" in o: ed("system/fvSolution", lambda t: re.sub(r"nCorrectors +4", "nCorrectors %s" % o["pc"], t))
libs = "pw" if stock else "pw pwS4f"
def cd(t):
    t = re.sub(r"\nlibs[^;]*;", "\nlibs (%s);" % libs, t); t = t[:t.index("functions")]
    t = re.sub(r"writePrecision *\d+", "writePrecision 14", t)
    return t.replace("solids4Foam;", "pimpleFoam;") if stock else t
ed("system/controlDict", cd)
if "T" in o:
    ed("constant/fvOptions", lambda t: t + "\ncancel { type pwTruncationSource; fields (U); terms (%s); nRows %s; pMode %s; }\n" % (o["T"].replace(",", " "), o.get("nT", "1"), o.get("pm", "1")))
dm = "dynamicFvMesh staticFvMesh;\n" if shape in ("flat", "tilt", "line") else "dynamicFvMesh pwDynamicFvMesh;\nshape %s;\n" % shape[1:]
if shape == "lap": dm = "dynamicFvMesh dynamicMotionSolverFvMesh;\nmotionSolver displacementLaplacian;\ndiffusivity quadratic inverseFaceDistance (interface);\n"
ed("constant/dynamicMeshDict", lambda t: t[:t.index("}") + 1] + "\n" + dm)
if shape != "lap" and os.path.exists(case + "/0/pointDisplacement"): os.remove(case + "/0/pointDisplacement")
if stock:
    os.makedirs(case + "/x", exist_ok=True)
    for f in ("physicsProperties", "fluidProperties"): os.rename(case + "/constant/" + f, case + "/x/" + f)
    ed("system/fvSolution", lambda t: t.replace("PIMPLE\n{", "PIMPLE\n{ correctPhi no;"))
sol = "pimpleFoam" if stock else "solids4Foam"
open(case + "/Allrun", "w").write("""#!/bin/bash
cd "${0%%/*}" || exit 1
source $PW/env.sh > /dev/null
blockMesh > log.blockMesh 2>&1
%s
%s > log.solver 2>&1 && grep -q '^End' log.solver && postProcess -funcs '(writeCellCentres writeCellVolumes)' -latestTime > log.post 2>&1 && touch DONE || touch FAILED
[ -n "$KEEP" ] || rm -rf dynamicCode
""" % ("python3 $PW/setpts.py . %s" % shape if dm.startswith("dynamicFvMesh static") else "", sol))
os.chmod(case + "/Allrun", 0o755); open(case + "/ARGS", "w").write(" ".join(sys.argv[2:]) + "\n")
