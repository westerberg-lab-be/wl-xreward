"""How far is a healthy shaft ahead of 50 steps for each accepted request (specification, 5.1)?

From 25 steps the pump stops and tries again, so a healthy one must stay clearly below.
fsm.py's motor and dose logic, not a measurement: 12 and 16.8 V, light and heavy load, little
and much damping, 3 steps of drift either way. Counted from where the shaft stood at the start.
Not in it: reading delay (about 1 step), encoder error (0.6), a stop with coasting.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from drive import par  # noqa: E402

LIMIT, CLEAR = 25, 10
SOURCE = (pathlib.Path(__file__).parent / "fsm.py").read_text().split("P=par(")[0]


def change(old, new):
    global SOURCE
    assert SOURCE.count(old) == 1, old
    SOURCE = SOURCE.replace(old, new)


change("cache=True", "")
change("cth,treset,T):", "cth,treset,T,d0,over):")
change("    c=0.;v=0.;", "    ex=-1e9;c=d0;v=0.;")                     # starts at the drifted place, ends at the plan
change("    th=0.;w=0.;", "    th=d0*ST;w=0.;")
change("goal+=50.;", "goal+=50.+over;")                            # planted: steps too many in each dose
change("        l=abs(c-th/ST)\n", "        ex=max(ex,th/ST-d0-50.*acd)\n        l=abs(c-th/ST)\n")
change("return rises[:nr],darks[:nd],ref,qm,lag,elm,th/ST", "return nr,ref,ex")
space = {}
exec(SOURCE, space)
MOTOR = par("22-02PD")


def ahead(pulses, volts, load, damping, drift, over=0.0):
    """(confirmed, refused, most steps ahead of the accepted requests)"""
    c = np.sort(np.asarray(pulses, float)) + 0.003
    return space["pump"](c, 250 * 200 / 60, .02, volts, 2.5, 3.5, .025, load, 2., damping, *MOTOR, .05, 16, .045,
                         .0225, .02, 15, .5, .015, c[-1] + 1.8, float(drift), float(over))


def patterns():
    r = np.random.default_rng(1)
    kiosk = [0., .06]
    while len(kiosk) < 255:
        kiosk.append(kiosk[-1] + (.1215 if len(kiosk) % 16 == 1 else r.uniform(.06, .066)))
    return {"one dose": [0.], "255 doses at 70.8 ms": np.arange(255) * .0708, "255 at 150 ms": np.arange(255) * .15,
            "255 at the kiosk: about 60 ms, 121.5 after each rest": kiosk,
            "255 at 60 to 78 ms": np.cumsum(r.uniform(.06, .0785, 255)),
            "137 with gaps of 188 and 320 ms": np.cumsum(r.choice([.0708, .0708, .0708, .188, .32], 137))}


def main():
    worst = 0.0
    refused = 0
    for name, p in patterns().items():
        got = [ahead(p, v, load, z, d) for v in (12., 16.8) for load in (.05, .18) for z in (.02, .1) for d in (-3, 0, 3)]
        most = max(x for _, _, x in got)
        refused += sum(n for _, n, _ in got)
        worst = max(worst, most)
        print(f"{name}: at most {most:.1f} steps ahead", flush=True)
    planted = ahead(np.arange(255) * .0708, 14.4, .1, .05, 0, over=1.)[2]
    print(f"worst {worst:.1f} of {LIMIT}; refused {refused}")
    print(f"planted: one step too many in each of 255 doses: {planted:.0f} steps: {'found' if planted > LIMIT else 'NOT FOUND'}")
    return not (worst < CLEAR and not refused and planted > LIMIT)


if __name__ == "__main__":
    sys.exit(main())
