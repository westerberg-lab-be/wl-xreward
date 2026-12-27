"""The surplus since ALIGN (specification, 5.1): does the rule find it, and leave a healthy pump alone?

Three parts, none of them a measurement:
1. The motor model of fsm.py: how far a healthy shaft, and the healthy count at the legs, get from
   50 steps for each confirmed dose, over thousands of doses and without ever being cleared.
2. The rule itself, dose by dose, for hours: trigger at 25, stop with coasting, ALIGN, the sum of
   10 minutes, the lock, and the word `encoder` if the count at the legs says the motor was right.
3. The own volume count: how much a healthy pump at its limit turns in 60 s.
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

LIMIT, LOCK, WITNESS, CLEAR = 25, 50, 10, 6
ML = 0.0652 / 50                 # one step
TRIES = (5, 10, 20, 40, 60)      # s until the next try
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


Result = collections.namedtuple("Result", "found lock encoder until_lock per_hour total stops doses most")


def rule(n, gap, over=0., wrong=0., hours=4., coast=11., legs="good", clear=None, witness=True, states=True, seed=1, pace=.0708):
    """Rewards of n doses, `gap` s after each. over: steps too many in each dose. wrong: steps that the
    microcontroller's encoder reads too many in each dose. legs: "good"; "stuck", 25 of 50 steps; "both", the
    surplus comes from both phases switched at once, which the count misses, but the leg states don't. clear: "all" or "negative" at each rest (planted)."""
    r = np.random.default_rng(seed)
    t = 0.
    real = extra = read = 0.                   # surplus of the shaft since ALIGN; in all; what the encoder adds
    base = 0.
    most = -99.
    count = since = step = fitted = stops = encoder = doses = 0
    found = None
    window = collections.deque()
    while t < hours * 3600:
        shut = False
        for k in range(n):
            if k == 0:                         # at rest: the shaft may be up to 3 steps off
                rest = real + read + r.uniform(-3, 3)
                if clear == "all" or (clear == "negative" and rest - base < 0):
                    base = rest
            t += pace
            doses += 1
            since += 1
            turned = min(over, max(LIMIT + base - real - read, 0.))     # above the open dose: seen at the step itself
            real += turned
            extra += turned
            read += wrong
            light = count                                         # the legs at the last light
            count = {"good": real, "stuck": -25. * since, "both": 0.}[legs] + r.uniform(-1, 1)
            fits = legs != "both" or real == 0. or not states     # count and leg states since ALIGN
            seen = real + read - base + r.uniform(-1, 2)          # reading delay and encoder error
            most = max(most, seen)
            if real + read - base < LIMIT and seen < LIMIT:
                fitted += 1
                if fitted >= 100:
                    step = 0
                continue
            stops += 1
            found = t if found is None else found
            fitted = 0
            if witness and fits and since > 1 and abs(light) <= WITNESS and count <= WITNESS:
                encoder += 1
            else:
                extra += coast
                window.append((t, max(seen, LIMIT) + coast, real + coast))
                while window[0][0] < t - 600:
                    window.popleft()
                if sum(w[1] for w in window) >= LOCK:
                    return Result(found, t, encoder, sum(w[2] for w in window) * ML, None, extra * ML, stops, doses, most)
            t += TRIES[step]
            step = min(step + 1, 4)
            real = read = base = count = 0.                               # ALIGN
            since = 0
            shut = True
            break
        if not shut:
            t += gap
    return Result(found, None, encoder, None, extra * ML / (t / 3600), extra * ML, stops, doses, most)


def turned_in_a_minute(limit):
    """Most doses that a healthy pump turns in any 60 s: a sender keeps the queue full in one minute,
    so its doses turn 1 s late, and asks just in time in the next, so they turn at once.
    Why it can't pass the limit by more than the rests: doses turn in order, each takes the same time, and the
    275th after a dose is accepted 60 s after it or later, so it also ends 60 s after it or later."""
    most = 0.
    r = np.random.default_rng(2)
    for trial in range(40):
        fast, slow, paces = 60, 55. / (limit - 60), [.005, .066]
        if trial:
            fast, slow, paces = int(r.integers(1, 200)), float(r.uniform(.07, .25)), list(r.choice([.005, .06, .066, .0708], 4))
        accepted, starts, ends = [], [], []
        t = free = 0.
        last, row, i, minute = -9., 0, 0, 0
        while t < 190:
            if len(ends) >= 16 and ends[-16] > t:                    # 15 waiting and one turning
                t = ends[-16] + 1e-6
            if len(accepted) >= limit and t - accepted[-limit] < 60:
                t = accepted[-limit] + 60 + 1e-6
                if i > limit / 2:
                    i, minute = 0, minute + 1
                continue
            begin = max(t + .005, free)
            if begin - last >= .045:
                row = 0
            if row == 16:
                begin, row = max(begin, last + .05), 0
            accepted.append(t)
            starts.append(begin)
            last = free = begin + .060
            ends.append(last)
            row += 1
            i += 1
            t += paces[minute % len(paces)] if i < fast else slow
        s, e = np.array(starts), np.array(ends)
        for a in np.concatenate([s, e - 60]):
            most = max(most, float(np.clip((np.minimum(e, a + 60) - np.maximum(s, a)) / (e - s), 0, 1).sum()))
    return most


def main():
    good = True

    def want(text, ok):
        nonlocal good
        good &= bool(ok)
        print(f"{'ok ' if ok else 'BAD'} {text}", flush=True)

    print("Healthy shaft in the motor model, never cleared, pushed by up to 3 steps at each rest:")
    worst, low, legs, refused, doses = healthy()
    want(f"{doses} doses: at most {worst:.1f} of {LIMIT} ahead, refused or missing {refused}", worst < CLEAR and not refused)
    want(f"the count at the legs is off by at most {legs:.1f}, {WITNESS} allowed", legs < WITNESS)

    print("The rule, healthy, 12 h each:")
    for n, gap in ((1, .15), (1, 3.), (3, 1.), (21, 4.5), (255, 40.)):
        got = [rule(n, gap, hours=12, seed=s) for s in range(4)]
        want(f"rewards of {n}, {gap} s between: {sum(g.doses for g in got)} doses, stops {sum(g.stops for g in got)}",
             not any(g.stops for g in got) and max(g.most for g in got) < 2.01)

    print("The rule against a pump that turns too far:")
    for n, gap in ((1, 3.), (1, .15), (3, 3.), (21, 4.5), (255, 40.)):
        for over in (1., .1):
            g = rule(n, gap, over)
            amount = f"{g.until_lock:.2f} mL" if g.lock else f"{g.per_hour:.2f} mL an hour"
            want(f"rewards of {n}, {gap} s between, {over} step too many a dose: first stop after {g.found or 0:.0f} s, "
                 f"{'locked after %.0f s, ' % g.lock if g.lock else 'not locked, '}{amount}", g.found)
    r = np.random.default_rng(3)
    lock, hour = [], []
    for i in range(3000):
        n = int(r.choice([1, 3, 21, 137, 255]))
        g = rule(n, float(r.uniform(.15, 60)), float(10 ** r.uniform(-2.5, 1.69)), hours=4, coast=15., seed=i)
        (lock if g.lock else hour).append(g.until_lock if g.lock else g.per_hour)
    want(f"3000 random faults, coasting 15: {len(lock)} lock, after at most {max(lock):.2f} mL in 10 minutes; "
         f"the others at most {max(hour):.2f} mL an hour", max(lock) < .16 and max(hour) < .45)

    print("A reading that is wrong, or a count that is:")
    for n, gap, wrong in ((1, 3., 1.), (3, 3., .5), (21, 4.5, 1.), (255, 40., 3.), (21, 4.5, 20.)):
        g = rule(n, gap, wrong=wrong)
        want(f"rewards of {n}, encoder reads {wrong} too many: `encoder` {g.encoder} times in 4 h, never locked", g.encoder and not g.lock)
    g = rule(21, 4.5, 1., legs="stuck")
    want("the pump turns too far and the count at the legs is stuck: locked", g.lock)
    want("the same, 40 steps too many already in the first dose: locked", rule(21, 4.5, 40., legs="stuck").lock)
    for n, gap, over in ((1, 3., 2.), (3, 3., 2.), (21, 4.5, 1.), (21, 4.5, 2.), (255, 40., 2.)):
        g = rule(n, gap, over, legs="both")
        want(f"both phases at once, {over} steps in each dose, rewards of {n}: locked, "
             f"{g.until_lock or 0:.2f} mL, not taken for a wrong encoder", g.lock and not g.encoder)
    want("left: an encoder that reads 30 too many in the first dose after ALIGN locks", rule(21, 4.5, wrong=30.).lock)

    print("Planted faults, each must show:")
    for n, gap in ((1, 3.), (3, 3.), (21, 4.5)):
        g = rule(n, gap, 1., clear="all")
        want(f"cleared at each rest: 1 step too many in rewards of {n} gives {g.total:.1f} mL in {(g.lock or 14400) / 3600:.1f} h, not 0.09",
             g.total > .5)
    g = rule(1, 3., clear="negative")
    want(f"only a negative value cleared at each rest: a healthy pump reads up to {g.most:.1f} at a light instead of 2", g.most > 3)
    g = rule(15, 3., 1., clear="all")
    want(f"cleared at each rest: rewards of 15, 3 s between, give {g.per_hour or 0:.0f} mL an hour, stopped {g.stops} times", not g.lock and g.per_hour > 10)
    g = rule(1, 3., 2., legs="both", states=False)
    want(f"the leg states aren't asked: both phases at once is never locked, `encoder` {g.encoder} times", not g.lock and g.encoder)
    want("the count at the legs isn't asked: a wrong encoder locks", rule(21, 4.5, wrong=1., witness=False).lock)

    print("Own volume count, healthy, the sender asks as fast as it can:")
    for limit in (275, 306, 330):
        most = turned_in_a_minute(limit)
        want(f"limit {limit}: at most {most:.1f} doses turned in 60 s; {limit + 5} lock", most < limit + 1.5)
    most = turned_in_a_minute(275) + 216
    want(f"planted: a PRIME counted too gives {most:.0f}: a healthy pump would lock", most > 280)
    print("all as wanted, every planted fault found" if good else "NOT as wanted")
    return not good


if __name__ == "__main__":
    sys.exit(main())
