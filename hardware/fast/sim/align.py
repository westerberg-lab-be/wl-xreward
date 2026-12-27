"""`ALIGN` on a model of the rotor (specification, 3.5): both phases held at the run current, or at the start current.

The shaft stands anywhere, the load holds it. Two steps, 30 ms held, 50 ms off, then one dose. Counted: how well the
zero is known, how often the shaft hangs between two places, how often the first dose fails.
And with the zero about 2 steps off, on the model of fsm.py: how much more juice comes than was asked for.
Usage: align.py [plant]; the planted fault holds the coils still, without the two steps.
"""
import itertools
import math
import sys

import numpy as np
from numba import njit

import fsm
from drive import NR, ST, par

ML = .0725 / 50              # mL a step at the largest likely dose


@njit
def one(d0, V, Ia, Ir, Is, load, sx, zeta, R, L, Km, J, still):
    """Shaft at d0 steps from the first coil state. Returns: largest movement in ALIGN, the zero's error, where the dose ends."""
    dt = 5e-6; th = d0 * ST; w = 0.; ia = ib = 0.; a0 = math.pi / 4; c = 0.
    t1 = .0069; t2 = t1 + .0029; t3 = t2 + .030; T0 = t3 + .05
    ref = 0.; brk = th; taken = False; pk = 0.; goal = 52.; fs = 833.33; acc = fs / .02; v = 0.; tend = 0.
    vis = 2 * zeta * math.sqrt(NR * Km * 2.5 * J)
    for j in range(int(.30 / dt)):
        t = j * dt; on = True
        if t < t3:
            c = 2. if still or t >= t2 else (0. if t < t1 else 1.); I = Ia
        elif t < T0:
            on = False; I = 0.
            if not taken: taken = True; ref = 2. - th / ST; brk = th
        else:
            if t - dt < T0: brk = th
            togo = goal - c
            if togo > 0:
                v = max(min(v + acc * dt, fs, math.sqrt(2 * acc * togo)), 8.); c = min(c + v * dt, goal)
                if c >= goal - 1e-9: tend = t
            I = Is if t - T0 < .025 else Ir
            if tend > 0 and t - tend > .02: on = False
        e = math.floor(c + 1e-9) * math.pi / 2 + a0; te = NR * th + a0; sn = math.sin(te); cs = math.cos(te); Vs = V - .3
        for p in range(2):
            i = ia if p == 0 else ib
            r = math.sin(e) if p == 0 else math.cos(e); s = 1. if r > 0 else -1.
            x = i * s; b = (Km * w * cs if p == 0 else -Km * w * sn) * s
            if not on: u = (Vs + 1.4) * (1. if x < 0 else -1.) if abs(x) > 1e-2 else b + R * x
            elif x < -1e-3: u = Vs + 1.4
            else: u = min(max(L * (I - x) / 6e-5 + R * x + b, -.7), Vs - 1.2 * x)
            x += (u - R * x - b) / L * dt
            if p == 0: ia = x * s
            else: ib = x * s
        tq = Km * (ia * cs - ib * sn) - (vis * w if on else 0.)
        ld = load * (sx if abs(th - brk) < (10 * ST if t >= T0 else 1e-3) else 1.)
        if w == 0. and abs(tq) <= ld: a = 0.
        else:
            sg = 1. if (w > 0 or (w == 0 and tq > 0)) else -1.
            a = (tq - sg * ld) / J
        nw = w + a * dt
        if w * nw < 0: nw = 0.
        w = nw; th += w * dt
        if t < t3: pk = max(pk, abs(th / ST - d0))
    return pk, ref, goal - th / ST


def sweep(Ia, k, cur, loads, sxs, still):
    R, L, Km, J = par("22-02PD", k)
    start = 3.5 * (.857 if cur < 1 else 1)
    o = np.array([one(d, V, Ia, 2.5 * cur, start, ld, sx, z, R, L, Km, J, still) for ld, sx, z, V, d in
                  itertools.product(loads, sxs, (.02, .1), (10.5, 15., 16.8), np.arange(-2, 2, .1))])
    off = (o[:, 1] + 2) % 4 - 2                          # four steps are one turn of the coils: the same place
    hang = np.abs(off) > .95
    lost = np.abs(o[:, 2] - o[:, 1]) > 2
    return len(o), np.abs(off[~hang]).max(), hang.sum(), (hang & lost).sum(), (o[:, 0] < .0625).sum()


def off_zero(offs):
    """Most steps beyond what was asked, with the zero `offs` steps off, for one dose and for three."""
    most = []
    for n in (1, 3):
        m = -99.
        for V, (Ir, Is), k, ld, sx, z, x0 in itertools.product((10.5, 14.4, 16.8), ((2.5, 3.5), (2.2, 3.)), (1., .9), (.05, .12, .18), (1., 2.), (.02, .1), offs):
            R, L, Km, J = fsm.P
            m = max(m, fsm.go([.0605 * i for i in range(n)], V=V, Ir=Ir, Is=Is, load=ld, sx=sx, z=z, x0=x0, T=.0605 * n + .35, p=(R, L, Km * k, J))[6] - 50 * n)
        most.append(m)
    return most


def main(plant):
    fine = True
    print("both phases held at               motor, limiter     load, N m           cases  zero within  hangs  first dose lost  no movement")
    for name, k, cur in (("nominal", .79, 1.), ("weak, hot", .71, .88)):
        for amps in (3.5, 2.5):
            Ia = 3.5 * .857 if cur < 1 and amps == 3.5 else amps * cur
            for loads, sxs, text in (((.05, .09, .13, .18), (1., 2.), "0.05-0.18, also x2"), ((.22, .30), (1.,), "0.22-0.30")):
                n, held, hang, lost, none = sweep(Ia, k, cur, loads, sxs, plant)
                print(f"{amps} A{'':28s}{name:18s} {text:20s}{n:5d}  {held:.2f} step   {hang:5d}  {lost:15d}  {none:11d}")
                if amps == 2.5:
                    fine &= held <= .5 and hang <= (.01 if cur == 1 else .08) * n
    if not plant:
        most = off_zero((-2.3, -2., -1.7, 1.7, 2., 2.3))
        print(f"the zero 1.7 to 2.3 steps off: at most {most[0]:.2f} steps beyond one dose, {most[1]:.2f} beyond three: {max(most) * ML:.4f} mL")
        fine &= max(most) < 2.5 and most[1] < most[0] + .1
    print("in order" if fine else "NOT in order")
    if plant:
        print("the planted fault is missed" if fine else "the planted fault, no two steps, fails the test")
        return bool(fine)
    return not fine


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] == ["plant"]))
