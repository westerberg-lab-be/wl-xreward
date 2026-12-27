"""The surplus since ALIGN (specification, 5.1): does the rule find it, and leave a healthy pump alone?

Two parts, neither of them a measurement:
1. The motor model of fsm.py: how far a healthy shaft, and the healthy count at the legs, get from
   50 steps for each confirmed dose, over thousands of doses and without ever being cleared.
2. The rule itself, dose by dose, for hours: at 25 steps a stop with coasting, `moved`, and a new try through
   ALIGN after 60 s, always. It never locks, and nothing shortens the wait. The pump has no limit for a minute.
Pushed by 3, 1 or 0 steps either way, because in this model a dose that starts about 1.3 to 2.2 steps
off can lose four steps. That is a missing dose, which leads to ALIGN, and no surplus.
Not in part 1: reading delay (about 1 step) and encoder error (0.6); part 2 has them. "full" as an
argument: 24 cases for each pattern in part 1 instead of 4, which takes about six times as long.
"""
import collections
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from drive import par  # noqa: E402

LIMIT, LOCK, HEALTHY = 25, 50, 6     # LOCK: only what must not be reached
ML = 0.0652 / 50                     # one step
WAIT = 60                            # s from a stop to the next light, always
SOURCE = (pathlib.Path(__file__).parent / "fsm.py").read_text().split("P=par(")[0]


def change(old, new):
    global SOURCE
    assert SOURCE.count(old) == 1, old
    SOURCE = SOURCE.replace(old, new)


change("cache=True", "")
change("cth,treset,T):", "cth,treset,T,spring):")
change("    c=0.;v=0.;", "    ex=-1e9;lo=1e9;lx=0.;k=0;legs=0.;c=0.;v=0.;")
# at each start from rest the shaft has been pushed by `spring`: from 2 steps on the dose starts there (4.2);
# the count at the legs gets the same shift, as the four leg states show it
change("if not moving: moving=True;thbrk=th",
       "if not moving:\n"
       "                if t-tstop>=still:\n"
       "                    k+=1;push=spring if spring<9. else (-3.,1.,0.,3.,-1.)[k%5]\n"
       "                    th+=push*ST;x=th/ST-c;ex=max(ex,th/ST-50.*nr)\n"
       "                    if abs(x)>=2.: legs+=round(x);c+=round(x)\n"
       "                moving=True;thbrk=th")
change("v=max(min(v+acc*dt,fs,vs),8.);c=min(c+v*dt,goal)",
       "v=max(min(v+acc*dt,fs,vs),8.);legs-=c;c=min(c+v*dt,goal);legs+=c")
change("rises[nr]=t;nr+=1", "rises[nr]=t;nr+=1;lo=min(lo,th/ST-50.*nr);lx=max(lx,abs(legs-50.*nr))")
change("        l=abs(c-th/ST)\n", "        ex=max(ex,th/ST-50.*(nr if nr==acd else nr+1))\n        l=abs(c-th/ST)\n")
change("return rises[:nr],darks[:nd],ref,qm,lag,elm,th/ST", "return nr,ref,ex,lo,lx")
# 49.0 is enough once 10 ms have passed since the last step (4.2)
change("th/ST>=50*(nr+1)-cth and", "(th/ST>=50*(nr+1)-cth or (not moving and t-tstop>=.01 and th/ST>=50*(nr+1)-1.)) and")
space = {}
exec(SOURCE, space)
MOTOR = par("22-02PD")


def ahead(pulses, volts, load, damping, spring):
    """(confirmed, refused, most steps ahead, least at a light, most the legs are off)"""
    c = np.sort(np.asarray(pulses, float)) + 0.003
    return space["pump"](c, 250 * 200 / 60, .02, volts, 2.5, 3.5, .025, load, 2., damping, *MOTOR, .05, 16, .045,
                         .0225, .02, 15, .5, .015, c[-1] + 1.8, float(spring))


def rewards(n, count, pace, gap):
    return np.concatenate([i * (n * pace + gap) + np.arange(n) * pace for i in range(count)])


def patterns():
    r = np.random.default_rng(1)
    kiosk = [0., .06]
    while len(kiosk) < 255:
        kiosk.append(kiosk[-1] + (.1215 if len(kiosk) % 16 == 1 else r.uniform(.06, .066)))
    return {"2000 separate doses, 0.25 s apart": np.arange(2000) * .25,
            "700 rewards of 3 doses": rewards(3, 700, .0708, .2),
            "100 rewards of 21 doses": rewards(21, 100, .0708, .3),
            "8 rewards of 255 at 70.8 ms": rewards(255, 8, .0708, .3),
            "255 at 150 ms": np.arange(255) * .15,
            "8 of 255 at the kiosk: about 60 ms, 121.5 after each rest":
                np.concatenate([np.array(kiosk) + i * (kiosk[-1] + .4) for i in range(8)]),
            "2000 with disturbed gaps of 188 and 320 ms": np.cumsum(r.choice([.0708, .0708, .0708, .188, .32], 2000))}


def healthy():
    worst, low, legs, refused, doses = -99., 99., 0., 0, 0
    for name, p in patterns().items():
        got = [ahead(p, v, load, z, s) for v, load, z in (((12., .18, .02), (12., .05, .02), (16.8, .05, .02), (16.8, .18, .1))
                                                               if "full" in sys.argv else ((12., .18, .02), (16.8, .05, .02)))
               for s in ((-3, -1, 0, 1, 3, 9) if "full" in sys.argv else (-3, 9))]
        print(f"  {name}: at most {max(g[2] for g in got):.1f} ahead, at a light at least {min(g[3] for g in got):.1f}, "
              f"legs off by at most {max(g[4] for g in got):.1f}", flush=True)
        worst = max(worst, *(g[2] for g in got))
        low = min(low, *(g[3] for g in got))
        legs = max(legs, *(g[4] for g in got))
        refused += sum(g[1] + len(p) - g[0] - g[1] for g in got) + sum(g[1] for g in got)
        doses += sum(g[0] for g in got)
    return worst, low, legs, refused, doses


Result = collections.namedtuple("Result", "found stops worst per_hour total stop stretch doses most pauses")


def rule(n, gap, over=0., wrong=0., hours=3., pace=.0708, coast=11., clear=None, wait=WAIT, on=None, own=True, seed=1):
    """Rewards of n doses, `gap` s after each. over: steps too many in each dose. wrong: steps that the
    microcontroller's encoder reads too many in each dose.
    on: the fault lasts this many s, then stays away for as long, and comes again.
    clear: "all" or "negative" at each rest; wait; own (all coasting belongs to its stop, not only 15 steps):
    planted faults. pauses: most steps of these stops in the sum of 10 minutes.
    worst: mL in the worst 60 minutes. stop: most mL from one ALIGN to the next. stretch: most steps above
    what was asked from one rest to the next, coasting included."""
    r = np.random.default_rng(seed)
    t = 0.
    real = extra = read = 0.                   # surplus of the shaft since ALIGN; in all; what the encoder adds
    base = begun = stop = stretch = pauses = 0.
    most = -99.
    stops = doses = 0
    found = None
    late, gone = collections.deque(), [(0., 0.)]
    while t < hours * 3600:
        shut = False
        for k in range(n):
            if k == 0:                         # at rest: the shaft may be up to 3 steps off
                drift = r.uniform(-3, 3)
                rest = real + read + drift
                begun = min(drift, 0.) + real
                if clear == "all" or (clear == "negative" and rest - base < 0):
                    base = rest
            t += pace
            doses += 1
            # above the open dose: seen at the step itself
            turned = min(over, max(LIMIT + base - real - read, 0.)) if not on or t % (2 * on) < on else 0.
            real += turned
            read += wrong
            seen = real + read - base + r.uniform(-1, 2)          # reading delay and encoder error
            most = max(most, seen)
            shut = real + read - base >= LIMIT or seen >= LIMIT
            more = turned + (coast if shut else 0.)
            if more:
                extra += more
                gone.append((t, more))
            stop = max(stop, real + (coast if shut else 0.))
            stretch = max(stretch, real - begun + (coast if shut else 0.))
            if shut:
                break
        if not shut:
            t += gap
            continue
        stops += 1
        found = t if found is None else found
        if not own and coast > 15:
            late.append((t, coast))
            while late[0][0] < t - 600:
                late.popleft()
            pauses = max(pauses, sum(c for _, c in late))
        t += wait
        real = read = base = 0.                # ALIGN
    at, much = (np.array(v) for v in zip(*gone))
    total = np.concatenate([[0.], np.cumsum(much)])
    worst = max(total[np.searchsorted(at, at + 3600, "left")] - total[:-1])
    return Result(found, stops, worst * ML, extra * ML / (t / 3600), extra * ML, stop * ML, stretch, doses, most, pauses)


def main():
    good = True

    def want(text, ok):
        nonlocal good
        good &= bool(ok)
        print(f"{'ok ' if ok else 'BAD'} {text}", flush=True)

    print("Healthy shaft in the motor model, never cleared, pushed by up to 3 steps at each rest:")
    worst, low, legs, refused, doses = healthy()
    want(f"{doses} doses: at most {worst:.1f} of {LIMIT} ahead, refused or missing {refused}", worst < HEALTHY and not refused)
    print(f"    the count at the legs is off by at most {legs:.1f}")

    print("The rule, healthy, 12 h each: a healthy pump never pays the 60 s:")
    for n, gap in ((1, .15), (1, 3.), (3, 1.), (21, 4.5), (255, 40.), (1000, 0.)):
        got = [rule(n, gap, hours=12, seed=s) for s in range(4)]
        want(f"rewards of {n}, {gap} s between: {sum(g.doses for g in got)} doses, stops {sum(g.stops for g in got)}",
             not any(g.stops for g in got) and max(g.most for g in got) < 2.01)

    print("The rule against a pump that turns too far, nobody reacts, 3 h:")
    busy = (1, 3.), (1, .15), (3, 1.), (3, 3.), (15, 3.), (21, 4.5), (137, 10.), (255, 40.), (1000, 0.)
    for n, gap in busy:
        for over in (1., .1):
            g = rule(n, gap, over)
            want(f"rewards of {n}, {gap} s between, {over} step too many a dose: first stop after {(g.found or 0) / 60:.1f} min, "
                 f"{g.stops} stops, {g.stop:.3f} mL at a stop, {g.worst:.2f} mL in the worst hour, {g.total:.1f} mL in all, "
                 f"{100 * g.doses / rule(n, gap).doses:.0f} % of the doses", g.found)
    faults = [(n, gap, float(o)) for n, gap in busy for o in np.geomspace(.02, 49, 40)]
    r = np.random.default_rng(3)
    faults += [(int(r.choice([1, 3, 21, 137, 255])), float(r.uniform(0, 60)), float(10 ** r.uniform(-2.5, 1.69))) for _ in range(600)]
    for coast in (11., 15.):
        got = [rule(*f, coast=coast, seed=i) for i, f in enumerate(faults)]
        want(f"{len(got)} faults, coasting {coast:.0f}: at a stop at most {max(g.stop for g in got):.3f} mL, {max(g.worst for g in got):.2f} mL "
             f"in the worst hour, {max(g.total for g in got):.1f} mL in 3 h", max(g.worst for g in got) < .0522 * 61)
        want(f"  one stretch: at most {max(g.stretch for g in got):.1f} steps too many, {LOCK} would lock `extra`", max(g.stretch for g in got) < LOCK)
    got = [rule(*f, coast=18., hours=1., seed=i) for i, f in enumerate(faults[::4])]
    want(f"coasting 18, more than allowed: nothing in the sum of 10 minutes, one stretch at most {max(g.stretch for g in got):.1f}",
         not any(g.pauses for g in got) and max(g.stretch for g in got) < LOCK)
    for over in (.1, .5, 1., 3., 10., 25.):
        share = [100 * rule(n, gap, over).doses / rule(n, gap).doses for n, gap in ((1, .15), (15, 3.), (21, 4.5), (137, 10.))]
        print(f"  busy sessions, {over} steps too many a dose: {min(share):.1f} to {max(share):.1f} % of the doses come")
    for n, gap in ((1, 3.), (15, 3.), (21, 4.5)):
        print(f"  first hour, rewards of {n}, {gap} s between: " + ", ".join(
            f"{o} steps {100 * rule(n, gap, o, hours=1.).doses / rule(n, gap, hours=1.).doses:.1f} %" for o in (.1, 1., 10., 25.)))
    print("  It comes and goes, away as long as it lasts; coasting 15:")
    for on in (1., 20., 80., 300., 1800.):
        g = max((rule(n, gap, o, coast=15., on=on) for n, gap in ((1, .15), (15, 3.)) for o in (.2, 1., 5., 49.)), key=lambda g: g.worst)
        want(f"  for {on:.0f} s each time: at most {g.worst:.2f} mL in the worst hour, {g.stops} stops in 3 h", g.worst < .0522 * 61)
    g = rule(21, 4.5, wrong=1.)
    want(f"only the reading of the shaft runs ahead, by 1 step a dose: {g.stops} stops, {g.total:.1f} mL too much, all of it coasting", g.stops)

    print("Planted faults, each must show:")
    g = rule(1, .15, 49., wait=5)
    want(f"5 s instead of 60: {g.worst:.0f} mL in the worst hour", g.worst > 10)
    g = rule(15, 3., 1., clear="all")
    want(f"cleared at each rest: rewards of 15, 3 s between, give {g.per_hour:.0f} mL an hour, {g.stops} stops", g.per_hour > 10)
    g = rule(1, 3., clear="negative")
    want(f"only a negative value cleared at each rest: a healthy pump reads up to {g.most:.1f} at a light instead of 2", g.most > 3)
    g = rule(1, .15, 49., coast=18., own=False)
    want(f"only 15 steps of coasting belong to the stop: 18 give {g.pauses:.0f} steps in the sum of 10 minutes, {LOCK} lock `extra`", g.pauses >= LOCK)
    print("all as wanted, every planted fault found" if good else "NOT as wanted")
    return not good


if __name__ == "__main__":
    sys.exit(main())
