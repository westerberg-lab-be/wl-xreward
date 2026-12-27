"""The longest status line (specification, 5.4): every counter full, the longest words.

Ceiling agreed with the readers: 500 bytes, line end included; their buffer has 512.
Locking words and failed checks always stand complete in one line. So does at least one
warning. Further words come only while they fit; the rest in the next line, by turns.
Every set of locks and failed checks is run through.
"""
import itertools
import sys

CEILING = 500
FULL = str(2**32 - 1)
LOCKS = "extra stop stuck".split()
FAILS = "short logic current clock encoder memory supply".split()
OTHER = "retry gate hot quiet".split()                    # `wait` stands only alone
WARN = "miss cuts moved overrun count phase sensor battery float lost button fill watch switch ports input".split()
FW, RX = 28, "9999,9999"                                  # longest `fw`: both builds together
OLD = dict(limit=330, set="330,165,260", new=f"330,165,260,{FULL}", fail=FULL, force="720x")   # gone since 2026-12-27


def line(why, warn, fw=FW, more={}):
    f = dict(pump="9F3A61C4", seq=FULL, armed=0, why=",".join(why) or "none", warn=",".join(warn) or "none",
             vbat="16.80", packs="16.80,16.80", src="packs", revs=FULL, ovf=FULL, gen=3, fw="x" * fw,
             cfg="q250s50,nofloat", conf=FULL, dose="65nom", given=FULL, refused=FULL, cancelled=FULL,
             unknown=FULL, queued=16, staff=FULL, boot=FULL, fboot=FULL, up=FULL,
             lock=FULL if any(w in LOCKS for w in why) else 0, rx=RX, **more)
    return "XREWARD " + " ".join(f"{k}={v}" for k, v in f.items()) + " *HH\r\n"


def usual():
    """The example of the specification."""
    return ("XREWARD pump=9F3A61C4 seq=1043 armed=1 why=none warn=none vbat=15.21 packs=15.21,15.34 src=packs revs=12873 ovf=0 gen=3 "
            "fw=2.0.0+abc1234 cfg=q250,float conf=57 dose=65nom given=20411 refused=3 cancelled=1 unknown=0 "
            "queued=0 staff=9120 boot=41 fboot=44 up=86213040 lock=0 rx=3,0 *HH\r\n")


def subsets(words):
    return itertools.chain.from_iterable(itertools.combinations(words, n) for n in range(len(words) + 1))


def fill(why, limit=CEILING):
    """What the firmware does: one warning, then more words while they fit."""
    why = list(why)
    todo = sorted(WARN, key=len, reverse=True)
    warn = [todo.pop(0)]
    for w in OTHER:
        if len(line(why + [w], warn)) <= limit:
            why.append(w)
    for w in todo:
        if len(line(why, warn + [w])) <= limit:
            warn.append(w)
    return why, warn


def main():
    states = list(subsets(LOCKS + FAILS))
    longest = [max(WARN, key=len)]
    must = max(len(line(why, longest)) for why in states)
    most = max(len(line(*fill(why))) for why in states)
    everything = len(line(LOCKS + FAILS + OTHER, WARN))
    print(f"as usual: {len(usual())} bytes")
    print(f"locks, failed checks and one warning, complete: at most {must} bytes")
    print(f"filled up with further words: at most {most}; ceiling {CEILING}; {most * 10 / 115.2:.0f} ms")
    print(f"every word there is, at once: {everything}")
    ok = must <= CEILING and most <= CEILING and [f.split("=")[0] for f in usual().split()] == [
        f.split("=")[0] for f in line((), ()).split()]
    unlimited = max(len(line(*fill(why, 10**6))) for why in states)
    before = len(line(LOCKS + FAILS, longest, more=OLD))
    six = (LOCKS + FAILS)[:6]
    faults = {
        f"words added without looking at the length: {unlimited}": unlimited > CEILING,
        f"the five fields that are gone, still there: {before}": before > CEILING,
        "`current` as a warning too, as before: two meanings": not set(WARN) & set(FAILS) and "current" in FAILS,
        "the old rule of six words cuts off a failed check": not set(FAILS) <= set(six),
    }
    for name, found in faults.items():
        print(f"planted: {name}: {'found' if found else 'NOT FOUND'}")
    return not (ok and all(faults.values()))


if __name__ == "__main__":
    sys.exit(main())
