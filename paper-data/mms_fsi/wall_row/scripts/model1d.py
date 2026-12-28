#!/usr/bin/env python3
"""Local (wall-normal) discrete model of the collocated scheme at a wall: slowly varying along the wall, so every interior face flux error is zero.
Row 0 = wall cell. Unknown errors e_j (normal velocity) and q_j (pressure), driven by T0gp (truncation error of the pressure gradient, in the
momentum equation AND in the smoothing term of the flux) or T0v (truncation error of the other terms, momentum only). Returns, in units:
q0 - q1 = cp*T0*h, e0 = cu*T0*h^2/nu, boundary-face error follows from p_b = p_P + ..."""
import numpy as np
def solve(Tgp, Tv, N=40, h=1.0, nu=1.0, gauss=True):
    # y increases to the wall; row j at distance (j+1/2)h. n = towards the wall
    n = 2*N; A = np.zeros((n, n)); b = np.zeros(n); e = lambda j: j; q = lambda j: N + j
    a = nu*np.array([5.0] + [4.0]*(N - 1))/h**2; tau = 1/a
    def gradq(j):  # Gauss, dq/dn: (face towards the wall - face away)/h, as {col: coef}
        d = {}
        def add(c, v): d[c] = d.get(c, 0) + v
        if j == 0: add(q(0), 1/h)
        else: add(q(j - 1), .5/h); add(q(j), .5/h)
        if j == N - 1: add(q(j), -1/h)
        else: add(q(j), -.5/h); add(q(j + 1), -.5/h)
        return d
    for j in range(N - 1):     # momentum: -nu lap(e) + grad q = -T   (e_{N-1} fixed 0: far field)
        A[j, e(j)] += nu*((2 if j == 0 else 1) + 1)/h**2; A[j, e(j + 1)] -= nu/h**2
        if j: A[j, e(j - 1)] -= nu/h**2
        for c, v in gradq(j).items(): A[j, c] += v
        b[j] = -(Tgp + Tv) if j == 0 else 0
    A[N - 1, e(N - 1)] = 1
    for j in range(N - 1):     # flux of face j|j+1: (e_j+e_{j+1})/2 + interp(tau*(grad q + Tgp)) - tau_f*(q_j - q_{j+1})/h = 0
        r = N + j; A[r, e(j)] += .5; A[r, e(j + 1)] += .5
        for J in (j, j + 1):
            for c, v in gradq(J).items(): A[r, c] += .5*tau[J]*v
        tf = .5*(tau[j] + tau[j + 1]); A[r, q(j)] -= tf/h; A[r, q(j + 1)] += tf/h
        b[r] = -.5*tau[0]*Tgp if j == 0 else 0
    A[n - 1, q(N - 1)] = 1
    x = np.linalg.solve(A, b); return x[:N], x[N:]
if __name__ == "__main__":
    for nm, t in (("pressure gradient (momentum and smoothing)", (1, 0)), ("other terms (momentum only)", (0, 1)), ("smoothing only", (1, -1))):
        e, q = solve(*t); print("%-44s e0..3 %s | q0..3 (q far = 0) %s  q0-q1 %.3f" % (nm, e[:4].round(4), q[:4].round(4), q[0] - q[1]))
