"""The FPGA hangs, and somebody stops the pump from Xcon (specification, 4.3, 4.3.1, 5.1).

While the FPGA's heartbeat is missing, the microcontroller doesn't believe the fourth fiber.
So a stop is heard again only once the FPGA is loaded afresh. Does the stop end in a lock?
And does a pump whose FPGA dies in a PRIME get ready again? Steps of 5 ms.
"""
import sys

DT = 5                       # ms
LOCK, WAIT, LATE = 2000, 60_000, 50_000
START = 4700                 # from the loading to the light: 3.5 s dark, 1.0 s quiet line, ALIGN
REST = 50                    # a line must be at rest this long before it counts again
NOTICE = {"heart": 10, "frames": 500}   # ms until the microcontroller calls it `logic`


def run(hang, stop=None, kind="heart", prime=None, load=100, at_once=True, heals=1, end=200_000):
    """The FPGA hangs at `hang`; a sender starts its stop at `stop` (ms, or None).
    kind "heart": no heartbeat, "frames": heartbeat, but frozen frames. prime: (from, to).
    heals: which loading cures it. Returns the time of the lock, of the light, and how the sender ends."""
    alive, loading, loads, loaded, bad_since = True, None, 0, end, None
    stopped = lock = ready = None
    lit = dark = 0           # how long the believed line has been light, and dark
    calm = True              # seen at rest since it counts again
    rx = 0
    light, plan, misses, seen, sender = False, [], 0, 0, None
    if stop is not None:
        plan = [("stop", stop, stop + 3000)]
    primed = False           # a PRIME that the hang cut off: no frame shows STOPPED any more
    for t in range(min(0, hang, stop or 0), end, DT):
        # --- the FPGA
        if t == hang:
            alive = False
            bad_since = t
            primed = bool(prime and prime[0] <= t < prime[1])
        if loading is not None and t >= loading + load:
            loading, loaded = None, t
            if loads >= heals:
                alive, bad_since, primed = True, None, False
        heart = loading is None and (alive or kind == "frames")
        # --- the microcontroller
        if stopped is None and bad_since is not None and t - bad_since >= NOTICE[kind]:
            stopped, due = t, t if at_once else t + LATE
        if stopped is not None and bad_since is not None and loading is None and t >= due:
            if at_once or not primed:        # the version of cacfcf3 waits for a frame that shows STOPPED
                loading, due = t, stopped + LATE + WAIT * (loads if at_once else loads + 1)
                loads += 1
        # --- the sender: stop for 3 s, look for the lock; if it doesn't stand, HELLO; after two that don't count it ends
        if plan and t >= plan[0][2]:
            what = plan.pop(0)[0]
            if what == "stop":
                plan = [("look", t, t + 1300)]
            elif what == "look":
                if lock is not None:
                    sender = "sees the lock"
                else:
                    seen, plan = rx, [("hello", t, t + 10)]
            elif what == "hello":
                plan = [("wait", t, t + 1300)]
            elif what == "wait":
                misses = 0 if rx > seen else misses + 1
                if misses == 2:
                    sender = "gives up"
                else:
                    plan = [("stop", t, t + 3000)]
        was, light = light, bool(plan and plan[0][0] in ("stop", "hello") and t >= plan[0][1])
        # --- the fourth fiber at the microcontroller
        if heart:
            if not light:
                if was and calm and 0 < lit <= 20:
                    rx += 1
                dark, lit = dark + DT, 0
                calm |= dark >= REST
            else:
                dark, lit = 0, lit + DT
                if lit >= LOCK and lock is None:   # light that is still there counts from now on
                    lock = t
        else:
            lit = dark = 0
            calm = False
        if stopped is not None and ready is None and lock is None and alive and not light and t >= max(stopped + WAIT, loaded + START):
            ready = t
    return lock, ready, sender


def main():
    wrong = []

    def check(name, ok):
        print(f"  {name}: {'yes' if ok else 'NO'}")
        if not ok:
            wrong.append(name)

    def sweep(**k):
        lost = tot = 0
        latest = 0
        for kind in NOTICE:
            for load in (5, 100):
                for hang in [*range(-70_000, -3000, 500), *range(-3000, 6000, 25)]:
                    lock, ready, _ = run(hang + 70_000, 70_000, kind, load=load, **k)
                    tot += 1
                    if lock is None or (ready is not None and ready > 70_000):
                        lost += 1
                    else:
                        latest = max(latest, lock - 70_000)
        return lost, tot, latest

    print("a stop from Xcon while the FPGA hangs, the hang from 70 s before the stop to 6 s after its beginning")
    lost, tot, latest = sweep()
    print(f"  {tot} cases; without a lock in the end {lost}; the lock stands at the latest {latest / 1000:.1f} s after the stop began")
    check("every stop ends in the lock", not lost)
    print("the FPGA dies in a PRIME")
    for kind in NOTICE:
        _, ready, _ = run(5000, kind=kind, prime=(0, 13_000))
        check(f"no {'heartbeat' if kind == 'heart' else 'new frames'}: ready again {ready and (ready - 5000) / 1000:.1f} s later", ready is not None)
    print("left: only the second loading cures it, and somebody stops the pump meanwhile")
    lock, ready, sender = run(5000, 10_000, heals=2)
    print(f"  the sender {sender} and tells staff to switch off at the box; ready {'never' if ready is None else f'{(ready - 5000) / 1000:.0f} s after the hang'}, "
          f"lock {'none' if lock is None else 'stands'}")

    print("planted fault: loaded only 50 s after the stop (cacfcf3)")
    lost, tot, _ = sweep(at_once=False)
    print(f"  {lost} of {tot} stops lost")
    check("the lost stop is found", lost > 0)
    check("no end after a PRIME is found", all(run(5000, kind=k, prime=(0, 13_000), at_once=False)[1] is None for k in NOTICE))
    print("\n" + ("WRONG: " + "; ".join(wrong) if wrong else "all as wanted, the planted fault found"))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
