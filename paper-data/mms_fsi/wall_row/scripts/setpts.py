#!/usr/bin/env python3
"""setpts.py <case> flat|tilt|tilt1|h04flat : scale y of the blockMesh points (ascii) to a fixed shape.
tilt: top = h(x, 0.4) of the exact solution (sin4); tiltN: straight wall, slope 0.24, top 0.88 + 0.12 x; flatT: top = 1 + 0.1 r(0.4)(...)"""
import sys, re, math
c, s = sys.argv[1:3]; f = c + "/constant/polyMesh/points"; t = open(f).read()
w = 2*math.pi; r = math.sin(w*0.4/2)**4
top = {"tilt": lambda x: 1 + .1*math.sin(math.pi*x/2)**2*r*(1 + .5*math.sin(math.pi*x - w*.4)),
       "line": lambda x: 0.88 + 0.12*x, "flat": lambda x: 1.0, "flatT": lambda x: 1 + .1*r*(1 + .5*math.sin(w*.4))}[s]
def g(m):
    x, y, z = map(float, m.group(1).split()); return "(%.16g %.16g %.16g)" % (x, y*top(x), z)
open(f, "w").write(re.sub(r"\((-?[\d.eE+-]+ -?[\d.eE+-]+ -?[\d.eE+-]+)\)", g, t))
