#!/usr/bin/env python3
"""col.py <flat|tilt> <run series> <pMode> [n...]: column-by-column prediction of the pressure jump p_err(row0)-p_err(row1) next to the interface from the truncation
errors of the exact fields (trunc_<pm>.dat, face_<pm>.dat), and comparison with the solver. Local model: equations in the wall-normal direction only,
quasi-steady, zero flux error through every face; unknown errors e_j (velocity) and q_j (pressure) of each cell row, both walls included."""
import sys, os, numpy as np, an
W = os.path.dirname(os.path.abspath(__file__)); nu = 0.01; MAT = 'MAT' in os.environ
def ops(m, h, dx, v, neumann=False):
    """v: velocity through the cell rows towards the interface (convection of the error)"""
    A = np.zeros((2*m, 2*m)); G = np.zeros((m, m)); L = np.zeros((m, m))
    for j in range(m):   # row 0 at the interface; d/dn towards the interface
        G[j, j] += (1/h if j == 0 else .5/h) - (1/h if j == m-1 else .5/h)
        if j: G[j, j-1] += .5/h
        if j < m-1: G[j, j+1] -= .5/h
        L[j, j] = -((2 if j == 0 else 1) + (2 if j == m-1 else 1))/h**2
        if j: L[j, j-1] = 1/h**2
        if j < m-1: L[j, j+1] = 1/h**2
    C = np.zeros((m, m))
    for j in range(m):
        if j: C[j, j] += .5*v/h; C[j, j-1] += .5*v/h
        if j < m-1: C[j, j] -= .5*v/h; C[j, j+1] -= .5*v/h
    a = nu*(-np.diag(L) + 2/dx**2) + np.diag(C); tau = 1/a
    if neumann: L[0, 0] += 2/h**2   # prescribed normal derivative: the wall cell is not tied to the wall value
    A[:m, :m] = C - nu*L; A[:m, m:] = G
    S = np.zeros((m-1, m))
    for j in range(m-1):
        r = m + j; A[r, j] = A[r, j+1] = .5; tf = .5*(tau[j] + tau[j+1])
        A[r, m:] += .5*(tau[j]*G[j] + tau[j+1]*G[j+1]); A[r, m+j] -= tf/h; A[r, m+j+1] += tf/h
    A[2*m-1, m:] = 1   # level
    return np.linalg.inv(A), tau
def predict(shape, n, pm, neumann=False, extra=None):
    a = np.loadtxt(f"{W}/runs/trunc/{shape}/n{n}/trunc_{pm}.dat").reshape(-1, n, 11)[::-1]; f = np.loadtxt(f"{W}/runs/trunc/{shape}/n{n}/face_{pm}.dat"); m = n//2
    fU = f[:, 2].reshape(m-1, n)[np.argsort(f[::n, 0])]; fS = f[:, 3].reshape(m-1, n)[np.argsort(f[::n, 0])]
    top = np.interp(a[0, :, 0], a[0, :, 0], a[0, :, 1] + (a[0, :, 1] - a[1, :, 1])/2); slope = np.gradient(top, a[0, :, 0]); 
    e = an.foamio.exact("fluid", [(x, y, .4) for x, y in zip(a[0, :, 0], top)], "evalExactSin4"); VN = (e[:, 1] - slope*e[:, 0])/np.sqrt(1 + slope**2)*(0 if MAT else 1)
    c = {k: np.zeros((n, 2)) for k in ("gradp", "visc", "conv", "Uinterp")}
    for i in range(n):
        s = (np.arange(m, 0, -1) - .5)/m*slope[i]; nx, ny = -s/np.sqrt(1 + s*s), 1/np.sqrt(1 + s*s); h = (a[0, i, 1] - a[1, i, 1])*ny[0]
        Ai, tau = ops(m, h, 2/n, VN[i], neumann); q = lambda j: nx*a[:, i, j] + ny*a[:, i, j+1]
        for k, Tm, ff in (("gradp", q(3), fS[:, i]), ("visc", q(7), None), ("conv", q(9), None), ("Uinterp", None, fU[:, i])):
            b = np.zeros(2*m)
            if Tm is not None: b[:m] = -Tm
            if k == 'visc' and extra is not None: b[0] += extra[i]
            if k == "gradp": b[m:2*m-1] = -.5*(tau[:-1] + tau[1:])*ff
            if k == "Uinterp": b[m:2*m-1] = -ff
            x = Ai @ b; c[k][i] = x[m] - x[m+1], x[0]
    return c, a[0, :, 0]
if __name__ == "__main__":
    shape, ser, pm = sys.argv[1:4]; R = lambda q: np.sqrt((q**2).mean())
    for n in [int(x) for x in sys.argv[4:]] or (64, 128):
        c, X = predict(shape, n, pm); tot = sum(c.values()); o = an.load(f"{W}/runs/{ser}/n{n}"); E = o["ep"].reshape(n//2, n)[::-1]; w = slice(n//16, n - n//16)
        d = E[0] - E[1]; dU = o["eU"][:, 1].reshape(n//2, n)[::-1][0]
        print("%-10s n%-4d measured jump %.2e | predicted %.2e, corr %.3f, RMS(diff)/RMS %.2f | parts " % (ser, n, R(d[w]), R(tot[w, 0]), np.corrcoef(d[w], tot[w, 0])[0, 1], R(d[w] - tot[w, 0])/R(d[w]))
            + " ".join("%s %.2e" % (k, R(v[w, 0])) for k, v in c.items()) + " | Un row0 meas %.2e pred %.2e" % (R(dU[w]), R(tot[w, 1])))
