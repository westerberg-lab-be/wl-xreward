"""The surplus since ALIGN (specification, 5.1): does the rule find it, and leave a healthy pump alone?

Three parts, none of them a measurement:
1. The motor model of fsm.py: how far a healthy shaft, and the healthy count at the legs, get from
   50 steps for each confirmed dose, over thousands of doses and without ever being cleared.
2. The rule itself, dose by dose, for hours: at 25 steps a stop with coasting, a new try through ALIGN
   after 5, 10, 20, 40, then 60 s. It never locks. The first step comes back after 100 confirmed doses in
   a row and 10 minutes without such a stop. Until then CLEAR ends a wait, but the step stays. `encoder` if the count at the legs says the motor was right.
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

LIMIT, LOCK, WITNESS, CLEAR = 25, 50, 10, 6      # LOCK: only what must not be reached
ML = 0.0652 / 50                 # one step
TRIES = (5, 10, 20, 40, 60)      # s until the next try
QUIET = 600                      # s without a stop before the first step comes back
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


Result = collections.namedtuple("Result", "found encoder stops worst per_hour total stop stretch minute doses most pauses")


def rule(n, gap, over=0., wrong=0., hours=3., pace=.0708, coast=11., limit=275, legs="good", clear=None,
         witness=True, states=True, quiet=QUIET, tries=TRIES, on=None,
         press=None, stays=True, own=True, seed=1):
    """Rewards of n doses, `gap` s after each. over: steps too many in each dose. wrong: steps that the
    microcontroller's encoder reads too many in each dose. legs: "good"; "stuck", 25 of 50 steps; "both", the
    surplus comes from both phases switched at once, which the count misses, but the leg states don't.
    on: the fault lasts this many s, then stays away until the first step has come back, and comes again.
    press: CLEAR for 2 s, every so many s, or "each": right after every stop. The next light is 5 s after it.
    clear: "all" or "negative" at each rest; witness, states, quiet, tries, stays (CLEAR leaves the step while
    the mark of the 10 minutes stands), own (all coasting belongs to its stop, not only 15 steps): planted faults.
    pauses: most steps of these stops in the sum of 10 minutes.
    worst: mL in the worst 60 minutes. stop: most mL from one ALIGN to the next. stretch: most steps above
    what was asked from one rest to the next, coasting included. minute: most doses turned in 60 s."""
    r = np.random.default_rng(seed)
    t = 0.
    real = extra = read = 0.                   # surplus of the shaft since ALIGN; in all; what the encoder adds
    base = begun = inside = 0.
    most = -99.
    count = since = step = fitted = stops = encoder = doses = 0
    stop = stretch = minute = 0.
    found, last, until = None, -1e9, on
    held, pauses, late = press if press and press != "each" else np.inf, 0., collections.deque()
    asked, made, gone = collections.deque(), collections.deque(), []
    while t < hours * 3600:
        while asked and asked[0] <= t - 60:
            asked.popleft()
        if len(asked) + n > limit:                                # the sender keeps the limit
            t = asked[len(asked) + n - limit - 1] + 60 + 1e-6
            continue
        shut = False
        for k in range(n):
            if k == 0:                         # at rest: the shaft may be up to 3 steps off
                drift = r.uniform(-3, 3)
                rest = real + read + drift
                begun = min(drift, 0.) + real
                if clear == "all" or (clear == "negative" and rest - base < 0):
                    base = rest
            asked.append(t)
            t += pace
            doses += 1
            since += 1
            while held <= t:                                      # CLEAR while the pump is ready
                if not stays or t - last > quiet:
                    step = 0
                held += press
            if on and t > until and step == 0:
                until = t + on
            # above the open dose: seen at the step itself
            turned = min(over, max(LIMIT + base - real - read, 0.)) if not on or t <= until else 0.
            real += turned
            read += wrong
            light = count                                         # the legs at the last light
            count = {"good": real, "stuck": -25. * since, "both": 0.}[legs] + r.uniform(-1, 1)
            fits = legs != "both" or real == 0. or not states     # count and leg states since ALIGN
            seen = real + read - base + r.uniform(-1, 2)          # reading delay and encoder error
            most = max(most, seen)
            shut = real + read - base >= LIMIT or seen >= LIMIT
            more = turned + (coast if shut else 0.)
            extra += more
            gone.append((t, more))
            made.append((t, 50 + more))
            inside += 50 + more
            while made[0][0] <= t - 60:
                inside -= made.popleft()[1]
            minute = max(minute, inside / 50)
            stop = max(stop, real + (coast if shut else 0.))
            stretch = max(stretch, real - begun + (coast if shut else 0.))
            if not shut:
                fitted += 1
                if fitted >= 100 and t - last > quiet:
                    step = 0
                continue
            stops += 1
            found = t if found is None else found
            fitted, last = 0, t
            encoder += bool(witness and fits and since > 1 and abs(light) <= WITNESS and count <= WITNESS)
            if not own and coast > 15:
                late.append((t, coast))
                while late[0][0] < t - 600:
                    late.popleft()
                pauses = max(pauses, sum(c for _, c in late))
            ready = t + tries[step]
            step = min(step + 1, len(tries) - 1)
            if press == "each":
                held = t
            while held + 2 <= ready:                              # CLEAR ends the wait; the way to the light takes 5 s
                ready = min(ready, held + 7)
                if not stays:
                    step = 0
                held += press if press != "each" else np.inf
            t = ready
            real = read = base = count = 0.                               # ALIGN
            since = 0
            break
        if not shut:
            t += gap
    at, much = (np.array(v) for v in zip(*gone))
    total = np.concatenate([[0.], np.cumsum(much)])
    worst = max(total[np.searchsorted(at, at + 3600, "left")] - total[:-1])
    return Result(found, encoder, stops, worst * ML, extra * ML / (t / 3600), extra * ML, stop * ML, stretch, minute, doses, most, pauses)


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

    print("The rule against a pump that turns too far, nobody reacts, 3 h:")
    busy = (1, 3.), (1, .15), (3, 1.), (3, 3.), (15, 3.), (21, 4.5), (137, 10.), (255, 40.)
    for n, gap in busy:
        for over in (1., .1):
            g = rule(n, gap, over)
            want(f"rewards of {n}, {gap} s between, {over} step too many a dose: first stop after {(g.found or 0) / 60:.1f} min, "
                 f"{g.stops} stops, {g.stop:.3f} mL at a stop, {g.worst:.2f} mL in the worst hour, {g.total:.1f} mL in all, "
                 f"{100 * g.doses / rule(n, gap).doses:.0f} % of the doses", g.found)
    faults = [(n, gap, float(o)) for n, gap in busy for o in np.geomspace(.02, 49, 40)]
    r = np.random.default_rng(3)
    faults += [(int(r.choice([1, 3, 21, 137, 255])), float(r.uniform(.15, 60)), float(10 ** r.uniform(-2.5, 1.69))) for _ in range(600)]
    for coast in (11., 15.):
        got = [rule(*f, coast=coast, seed=i) for i, f in enumerate(faults)]
        want(f"{len(got)} faults, coasting {coast:.0f}: at a stop at most {max(g.stop for g in got):.3f} mL, {max(g.worst for g in got):.2f} mL "
             f"in the worst hour, {max(g.total for g in got):.1f} mL in 3 h", max(g.worst for g in got) < .056 * 65)
        want(f"  one stretch: at most {max(g.stretch for g in got):.1f} steps too many, {LOCK} would lock `extra`", max(g.stretch for g in got) < LOCK)
        want(f"  60 s: at most {max(g.minute for g in got):.1f} doses turned at a limit of 275, 280 would lock `limit`", max(g.minute for g in got) < 280)
    for limit in (306, 330):
        top = max(rule(n, gap, o, coast=15., limit=limit, hours=1.).minute for n, gap in ((1, .01), (15, .1), (137, .5)) for o in np.geomspace(.02, 49, 30))
        want(f"  the same at a limit of {limit}: at most {top:.1f}, {limit + 5} would lock", top < limit + 5)
    for coast in (18.,):
        got = [rule(*f, coast=coast, hours=1., seed=i) for i, f in enumerate(faults[::4])]
        want(f"coasting {coast:.0f}, more than allowed: nothing in the sum of 10 minutes, one stretch at most {max(g.stretch for g in got):.1f}",
             not any(g.pauses for g in got) and max(g.stretch for g in got) < LOCK)
    for over in (.1, .5, 1., 3., 10., 25.):
        share = [100 * rule(n, gap, over).doses / rule(n, gap).doses for n, gap in ((1, .15), (15, 3.), (21, 4.5), (137, 10.))]
        print(f"  busy sessions, {over} steps too many a dose: {min(share):.1f} to {max(share):.1f} % of the doses come")
    print("  CLEAR, coasting 15, worst hour of the faults:")
    hard = [(n, gap, o) for n, gap in ((1, .15), (15, 3.), (137, 10.)) for o in (.2, .4, 1., 5., 25., 49.)]
    for press, name in ((None, "never"), (1800, "every 30 minutes"), (600, "every 10 minutes"), (300, "every 5 minutes"), (60, "every minute"), ("each", "right after every stop")):
        new, old = ([rule(*f, coast=15., press=press, stays=stays) for f in hard] for stays in (True, False))
        a, b = (max(g.worst for g in v) for v in (new, old))
        text = f"  {name}: {a:.1f} mL; if CLEAR also brought the first step back {b:.1f}; {max(g.minute for g in new):.1f} doses turned in 60 s"
        if press in (600, 300, 60):
            want(text + " (planted fault)", b > a)
        else:
            print("    " + text.strip())
    print("  It comes and goes, and stays away just until the first step is back; coasting 15:")
    for on in (1., 20., 80., 300., 1800.):
        g = max((rule(n, gap, o, coast=15., on=on) for n, gap in ((1, .15), (15, 3.)) for o in (.2, 1., 5., 49.)), key=lambda g: g.worst)
        want(f"  for {on:.0f} s each time: at most {g.worst:.2f} mL in the worst hour, {g.stops} stops in 3 h", g.worst < .056 * 65)

    print("A reading that is wrong, or a count that is:")
    for n, gap, wrong in ((1, 3., 1.), (3, 3., .5), (21, 4.5, 1.), (255, 40., 3.), (21, 4.5, 20.)):
        g = rule(n, gap, wrong=wrong)
        want(f"rewards of {n}, encoder reads {wrong} too many: {g.stops} stops, `encoder` at {g.encoder}", g.encoder == g.stops > 0)
    for over in (1., 40.):
        g = rule(21, 4.5, over, legs="stuck")
        want(f"the pump turns {over:.0f} too far and the count at the legs is stuck: {g.stops} stops, `moved` at each", g.stops and not g.encoder)
    for n, gap, over in ((1, 3., 2.), (3, 3., 2.), (21, 4.5, 1.), (255, 40., 2.)):
        g = rule(n, gap, over, legs="both")
        want(f"both phases at once, {over} steps in each dose, rewards of {n}: {g.stops} stops, not taken for a wrong encoder", g.stops and not g.encoder)
    print("  left: an encoder that reads 30 too many in the first dose after ALIGN: `moved`, not `encoder`, "
          f"at {rule(21, 4.5, wrong=30.).stops} stops")

    print("Planted faults, each must show:")
    g = max((rule(1, .15, float(o), quiet=0.) for o in np.geomspace(.1, .5, 20)), key=lambda g: g.worst)
    want(f"the first step comes back after 100 doses alone: {g.worst:.1f} mL in the worst hour, {g.stops} stops in 3 h", g.worst > 4)
    g = rule(1, .15, 49., tries=(5,))
    want(f"no growing intervals: {g.worst:.0f} mL in the worst hour", g.worst > 10)
    g = rule(15, 3., 1., clear="all")
    want(f"cleared at each rest: rewards of 15, 3 s between, give {g.per_hour:.0f} mL an hour, {g.stops} stops", g.per_hour > 10)
    g = rule(1, 3., clear="negative")
    want(f"only a negative value cleared at each rest: a healthy pump reads up to {g.most:.1f} at a light instead of 2", g.most > 3)
    g = rule(1, 3., 2., legs="both", states=False)
    want(f"the leg states aren't asked: both phases at once is taken for a wrong encoder {g.encoder} times", g.encoder)
    g = rule(1, .15, 49., coast=18., own=False)
    want(f"only 15 steps of coasting belong to the stop: 18 give {g.pauses:.0f} steps in the sum of 10 minutes, {LOCK} lock `extra`", g.pauses >= LOCK)
    want("the count at the legs isn't asked: a wrong encoder says `moved`", not rule(21, 4.5, wrong=1., witness=False).encoder)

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
