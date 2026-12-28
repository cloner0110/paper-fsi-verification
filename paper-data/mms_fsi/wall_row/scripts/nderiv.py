#!/usr/bin/env python3
"""Wall-normal derivative of the normal velocity at the interface faces from the exact fields: two-point against the tangential divergence of the
wall-cell gradient (newMovingWallVelocity), and the pressure jump that the local model predicts for each (k.grad p included, pMode 0)."""
import numpy as np, an, col
R = lambda q: np.sqrt((q**2).mean()); nu = .01; col.MAT = True
for n in (32, 64, 128, 256):
    a = np.loadtxt(f"runs/trunc/tilt/n{n}/trunc_0.dat").reshape(-1, n, 11)[::-1]; X = a[0, :, 0]; yP = a[0, :, 1]; hy = a[0, :, 1] - a[1, :, 1]; yb = yP + hy/2; s = np.gradient(yb, X)
    nn = np.c_[-s, np.ones(n)]/np.sqrt(1 + s*s)[:, None]; ex = lambda y: an.foamio.exact("fluid", [(x, q, .4) for x, q in zip(X, y)], "evalExactSin4")
    b, P = ex(yb), ex(yP); G = lambda e: np.stack([np.stack([e[:, 7], e[:, 9]], 1), np.stack([e[:, 8], e[:, 10]], 1)], 1)  # G[i][j] = dU_j/dx_i
    Gb, GP = G(b), G(P); nGn = np.einsum("fi,fij,fj->f", nn, Gb, nn); l = hy/2*nn[:, 1]; k = np.c_[0*X, hy/2] - l[:, None]*nn
    two = ((b[:, :2] - P[:, :2] - np.einsum("fi,fij->fj", k, Gb))*nn).sum(1)/l
    cg = -(np.trace(GP, axis1=1, axis2=2) - np.einsum("fi,fij,fj->f", nn, GP, nn)); e2, ec = two - nGn, cg - nGn; w = slice(n//16, n - n//16)
    e0 = ((b[:, :2] - P[:, :2])*nn).sum(1)/l - nGn  # as in trunc.dat: two-point without the non-orthogonal correction
    h = hy*nn[:, 1]; J = lambda d, neu: sum(col.predict("tilt", n, 0, neu, 4/3*nu*d/h)[0].values())[w, 0]
    print("n%-4d error of dUn/dn: two-point %.2e, wall-cell gradient %.2e (ratio %.2f) | predicted p jump: two-point %.2e, wall-face continuity %.2e, wall-cell gradient %.2e"
        % (n, R(e2[w]), R(ec[w]), R(ec[w])/R(e2[w]), R(J(e2 - e0, False)), R(J(-e0, True)), R(J(ec - e0, True))))
