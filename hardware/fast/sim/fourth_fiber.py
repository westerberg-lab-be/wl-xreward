"""The messages on the fourth fiber (specification, 4.3.1): unlock and the test message.
Does an old, repeated or late message ever do anything?

Every order of five events is run through, and random orders of 60. A person's message
is made from the line as it stands. An adversary sends any earlier one again.
"""
import itertools
import random
import sys

REASONS = "extra stop stuck".split()


class Pump:
    def __init__(self, same_number=False, no_words=False, no_number=False, hello_unlocks=False):
        self.same_number, self.no_words, self.no_number = same_number, no_words, no_number
        self.hello_unlocks = hello_unlocks
        self.r = random.Random(1)
        self.lock, self.why, self.rx = 0, (), 0

    def event(self, name):
        if name in REASONS and name not in self.why:
            self.why += name,
            if self.same_number:
                self.lock = 1
            else:
                self.lock = self.r.getrandbits(32) or 1         # a new number for every reason added
        # "restart": lock, reasons and number survive it, `rx` begins again
        if name == "restart":
            self.rx = 0

    def message(self, m):
        """True if the message unlocked the pump."""
        self.rx = self.rx % 9999 + 1
        if m[0] == "HELLO":
            fits = self.hello_unlocks
        else:
            fits = (m[1] == self.lock or self.no_number) and (m[2] == self.why or self.no_words)
        if self.lock and fits:
            self.lock, self.why = 0, ()
            return True
        return False


EVENTS = [*REASONS, "restart"]
KINDS = "UNLOCK HELLO".split()


def play(steps, **k):
    """How often an old message, or a HELLO, unlocked the pump."""
    p, old, bad = Pump(**k), [], 0
    for s in steps:
        if s in EVENTS:
            p.event(s)
        elif s in KINDS:
            m = (s, p.lock, p.why)
            bad += p.message(m) and s == "HELLO"
            old.append(m)
        else:
            bad += sum(p.message(m) for m in (old if s == "all again" else old[-1:]))
    return bad


def run(**k):
    r, total, bad = random.Random(2), 0, 0
    for steps in itertools.product([*EVENTS, *KINDS, "all again"], repeat=5):
        total, bad = total + 1, bad + play(steps, **k)
    for _ in range(3000):
        steps = r.choices(EVENTS + KINDS * 2 + ["all again", "again"], k=60)
        total, bad = total + 1, bad + play(steps, **k)
    return total, bad


def late(**k):
    """An unlock for `stuck` is on its way when `extra` comes too. True: it clears both."""
    p = Pump(**k)
    p.event("stuck")
    m = ("UNLOCK", p.lock, p.why)
    p.event("extra")
    return p.message(m)


def main():
    wrong = []

    def check(name, ok):
        print(f"  {name}: {'yes' if ok else 'NO'}")
        if not ok:
            wrong.append(name)

    total, bad = run()
    print(f"{total} series: old messages, or a HELLO, that unlocked: {bad}")
    check("none", not bad)
    p = Pump()
    p.event("stuck")
    m = ("UNLOCK", p.lock, p.why)
    check("right number, wrong reason: refused", not p.message(("UNLOCK", p.lock, ("extra",))))
    check("right reason, wrong number: refused", not p.message(("UNLOCK", p.lock ^ 1, p.why)))
    p.event("restart")
    check("both right, also after a restart: accepted", p.message(m) and not p.lock)
    p.event("stuck")
    check("the same message at the next lock for the same reason: refused", not p.message(m))
    check("an unlock on its way when another reason comes: refused", not late())
    before = p.rx
    p.message(("HELLO", 0, ()))
    check("HELLO only counts", p.rx == before + 1 and p.lock)
    p.rx = 9999
    p.message(("HELLO", 0, ()))
    check("after 9999 the count goes on with 1, not 0", p.rx == 1)
    print("planted faults")
    check("the same number for every lock, found", run(same_number=True)[1] > 0)
    check("the number not looked at, found", run(no_number=True)[1] > 0)
    check("no new number for a reason that comes later, and the words not looked at, found",
          late(same_number=True, no_words=True) and not late(same_number=True) and not late(no_words=True))
    check("a HELLO that unlocks, found", run(hello_unlocks=True)[1] > 0)
    print("\n" + ("WRONG: " + "; ".join(wrong) if wrong else "all as wanted, every planted fault found"))
    return bool(wrong)


if __name__ == "__main__":
    sys.exit(main())
