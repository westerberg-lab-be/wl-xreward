"""The reading of the rail current has failed, and a partial short comes on top (specification, 5.1, 8).

1. Rail against phases in every movement, on the rotor model of fsm.py: does a healthy pump ever read 30 % below,
   with every error against it? The mean over 20 ms, three in a row, as in 5.1.
2. The timed fall of the rail, repeated while the reading isn't believed: how long does a short heat?
"""
import itertools
import math
import random
import sys

import numpy as np
from numba import njit

from drive import NR, ST, par

LOW = .70                                    # limit in a movement: rail over the sum of the phases
RAIL, OFFSET, PHASE = .029, .16, .035        # largest errors, as in sense_short.py
EVERY, PAUSE, DARK = 600., 1., 5.            # s: between two tests; without a request before one; dark for one
WATTS = 90, 264                              # in the short, 3 and 1 ohm at a full pack


@njit
def move(n, V, Ir, Is, load, sx, zeta, R, L, Km, J):
    """One movement of n doses. Every 0.1 ms: the rail's current, the two phases as their amplifiers read them."""
    dt = 5e-6; fs = 833.33; acc = fs / .02; goal = 50. * n; c = v = th = w = ia = ib = 0.; a0 = math.pi / 4; tend = 0.
    vis = 2 * zeta * math.sqrt(NR * Km * Ir * J); m = int((goal / fs + .08) / 1e-4); rail = np.zeros(m); seen = np.zeros(m)
    for j in range(m * 20):
        t = j * dt; togo = goal - c
        if togo > 0:
            v = max(min(v + acc * dt, fs, math.sqrt(2 * acc * togo)), 8.); c = min(c + v * dt, goal)
            if c >= goal - 1e-9: tend = t
        else: v = 0.
        if tend > 0 and t - tend > .02: return rail[:j // 20], seen[:j // 20]
        I = Is if t < .025 else Ir
        e = math.floor(c + 1e-9) * math.pi / 2 + a0; te = NR * th + a0; sn = math.sin(te); cs = math.cos(te); Vs = V - .3
        for p in range(2):
            i = ia if p == 0 else ib
            r = math.sin(e) if p == 0 else math.cos(e); s = 1. if r > 0 else -1.
            x = i * s; b = (Km * w * cs if p == 0 else -Km * w * sn) * s
            u = Vs + 1.4 if x < -1e-3 else min(max(L * (I - x) / 6e-5 + R * x + b, -.7), Vs - 1.2 * x)
            x += (u - R * x - b) / L * dt
            rail[j // 20] += x / 20; seen[j // 20] += max(x, 0.) / 20    # backwards it goes home to the rail, and the amplifier reads 0
            if p == 0: ia = x * s
            else: ib = x * s
        tq = Km * (ia * cs - ib * sn) - vis * (w - v * ST); ld = load * (sx if abs(th) < 10 * ST else 1.)
        if w == 0. and abs(tq) <= ld: a = 0.
        else:
            sg = 1. if (w > 0 or (w == 0 and tq > 0)) else -1.
            a = (tq - sg * ld) / J
        nw = w + a * dt
        if w * nw < 0: nw = 0.
        w = nw; th += w * dt
    return rail, seen


def lowest():
    """The highest of three 20 ms means in a row, at its lowest over all movements: rail over phases, every error against it."""
    R, L, Km, J = par("22-02PD"); worst = 9., None; clean = 9.
    for n, V, (Ir, Is), k, ld, sx, z in itertools.product((1, 2, 3, 16), (10.5, 14.4, 16.8), ((2.5, 3.5), (2.2, 3.)), (1., .9), (.05, .12, .18, .4), (1., 2.), (.02, .1)):
        rail, seen = move(n, V, Ir, Is, ld, sx, z, R, L, Km * k, J)
        for at in range(0, len(rail) - 600 + 1, 10):
            a, b = (x[at:at + 600].reshape(3, 200).mean(1) for x in (rail, seen))
            if b.min() < 1: continue
            clean = min(clean, (a / b).max())
            f = ((a * (1 - RAIL) - OFFSET) / (b * (1 + PHASE))).max()
            if f < worst[0]: worst = f, (n, V, ld)
    return clean, *worst


def session(r, hours=3.):
    """Movements (start, end) of one session: rewards of several sizes and paces, now and then PRIME or PURGE."""
    t, out = 5., []
    pace = r.choice((1.2, 4., 8., 20., 90.))
    while t < hours * 3600:
        long = r.uniform(5, 13) if r.random() < .01 else r.choice((1, 2, 3, 15, 137)) * .0605 + .08
        out.append((t, t + long))
        t += long + pace * r.uniform(1, 1.5)
    return out


def heats(moves, dead, short, again=True, compare=True):
    """Seconds from the short until the permission is away, None: never in the session. And how often the pump tested.
    The reading is near 0 from `dead` on; the pump was armed at 0 s, and a reading that was dead then is known."""
    known, last, tests, free = dead <= 0, 0., 0, 0.
    for i, (a, b) in enumerate(moves):
        if a < free: continue                                  # dark: the request isn't heard
        if short < dead and short < b: return .1, tests        # the reading still works: seen as usual
        if compare and dead < b - .08: known = True            # three means of 20 ms, and a little
        nxt = moves[i + 1][0] if i + 1 < len(moves) else b + 3600
        due = b + PAUSE
        while known and again:
            t = max(due, last + EVERY) if tests else due
            if t >= nxt: break
            tests += 1; last = t; free = due = t + DARK
            if short <= t: return t - short, tests
    return None, tests


def main():
    wrong = []

    def check(name, ok):
        print(f"  {name}: {'yes' if ok else 'NO'}")
        if not ok: wrong.append(name)

    clean, low, where = lowest()
    print(f"rail against phases in a movement, healthy: {clean - 1:+.0%} at the lowest, with every error against it {low - 1:+.0%} (doses, V, N m: {where})")
    check(f"never {LOW - 1:.0%}", low > LOW)
    stuck = (.3 + 0) / (2 * 2.2 * (1 - PHASE))
    print(f"a reading stuck near its resting value, up to 0.3 A: {stuck - 1:+.0%} or lower")
    check("found in every movement of a dose or more", stuck < LOW)
    r = random.Random(3)
    good, old = {}, {}
    for _ in range(4000):
        m = session(r); d = r.uniform(0, 7000); s = d + r.uniform(0, 1500)
        between = any(b - .08 > d and b < s for a, b in m)
        for again, w in ((True, good), (False, old)):
            w.setdefault(between, []).append(heats(m, d, s, again)[0])
    late, idle = (max(math.inf if h is None else h for h in good[k]) for k in (True, False))
    print("4,000 sessions of 3 hours: the reading fails, and up to 25 minutes later a short of 1 to 3 ohm begins")
    print(f"  a movement between the two: found after {late:.0f} s at most, {late * WATTS[0] / 1e3:.0f} to {late * WATTS[1] / 1e3:.0f} kJ")
    print(f"  no movement between the two: found after the next one, {idle:.0f} s at most here")
    check("found within 10 minutes, a movement of 13 s and a pause of 1 s", late <= EVERY + 13 + PAUSE)
    check("a healthy pump never tests", heats(session(random.Random(5)), 1e9, 1e9) == (None, 0))
    _, n = heats([(10. + 9 * i, 11. + 9 * i) for i in range(1200)], 0, 1e9)
    print(f"  a pump whose reading has failed, no short: {n} tests in 4 hours, dark for {n * DARK / 144:.1f} % of the time")
    print("left")
    h, _ = heats([(10. + 1.5 * i, 11. + 1.5 * i) for i in range(7000)], 0, 100)
    print(f"  a sender that never pauses for 1 s, for {7000 * 1.5 / 3600:.1f} hours: found after {h / 3600:.1f} hours, when it ends")
    print(f"  reading and short fail in one rest, and nobody asks for anything: {'found' if heats([(10, 11)], 12, 13)[0] else 'not found before the next movement'}")

    print("planted faults")
    check("no repeated test, found", None in old[True])
    check("the comparison only in `ALIGN`, found", heats([(10, 11), (20, 21)], 12, 30, compare=False)[0] is None and heats([(10, 11), (20, 21)], 12, 30)[0] is not None)
    check("a limit of 10 % below, found", low < .90)
    print("\n" + ("WRONG: " + "; ".join(wrong) if wrong else "all as wanted, every planted fault found"))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
