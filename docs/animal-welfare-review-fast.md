# Welfare review of the fast reward pump: DRAFT

> **NOT SIGNED. A draft for the owner, Jake Westerberg, written 2026-12-24.** Nothing here is approved unless
> it stands under "What the owner has decided", with the owner's own words.
>
> The pump exists **on paper only**. Nothing has been built or measured. **It may not be used with an animal** until it
> is built, tested and weighed, and this review is finished and signed.
>
> The signed review of the slow pump, [`fiber-welfare-review.md`](fiber-welfare-review.md), is unchanged and **doesn't cover this pump**.
> Technical source: [the specification](superpowers/specs/2026-12-24-wl-xreward-fast-design.md), section numbers in brackets.

## What changes, in plain words

- A new, stronger pump gives 1 mL in about 0.92 s. The slow pump needs about 7 s [calculated: 20 doses at 2.88 a second].
- The smallest reward becomes about 0.065 mL instead of 0.05 mL. Larger rewards are made of many such doses, run together.
- **The pump has no limit on the juice over time** (the owner, 2026-12-27). **If a program keeps asking by mistake, up to about 60 mL a minute can come, until somebody stops it or the bottle is empty** [calculated]. The slow pump can't give more than about 8.6 mL in a minute. A watcher program in Xcon is to stop such a pump. **It isn't built yet, and it stops only pumping almost without a break.** See "No limit over time".
- **It locks only when the animal may have had too much juice.** After any other fault it alerts and tries again by itself. The owner's rule for this, typed: "I don't want to encounter a safety check that causes the device to be useless".
- **If a part that the pump checks breaks and stays broken, there is no juice until somebody swaps the pump** (the owner, 2026-12-27). So a tested spare must stand ready.
- **Fewer parts guard the motor:** both of its chips must agree before it turns, but nothing else in the hardware stops a pump that runs on. (A fuse in each motor phase stops a dangerous current, not a pump that turns.)
- It makes a tone while it pumps, for the staff at the box.

## The amounts

All volumes are calculated from the maker's figure for the pump head. **None has been weighed.**

| | The owner's limit | What the pump gives until it is weighed | After weighing (expected) |
|---|---|---|---|
| One dose, the smallest reward | - | about 0.065 mL | the weighed value |
| Largest single reward | 10 mL | 137 doses, about 8.9 mL | 153 doses |
| Any 60 seconds | none in the pump | about 59 mL without a pause, 66 at the largest likely dose | the same |
| One press of PRIME or PURGE | what 5 m of 2 mm tube hold: 15.7 mL | 216 quarter turns, about 14 mL, 13.0 s | the same |

- **Every pump is weighed with water once, before the first animal:** rewards of 1, 2, 3, 15 and 137 doses (1.1). Raising the largest reward to 10 mL rests on it.
- **At a tube change nothing is weighed, it is only looked at.** This is our reading of the owner's "Visual inspection only", not the owner's own words.
- **The limit per reward is kept by the program that sends the reward,** not by the pump. Nothing in the pump can be changed from Xcon.
- **There is no limit per minute, per session or per day in the pump,** by the owner's decision. The owner wants Xcon, the program that runs the sessions, to add up the juice per animal and day and to **warn only** (see "What Xcon is to do").
- **One press of PRIME doesn't quite fill 5 m of 2 mm tube:** about 14 of 15.7 mL. A longer or wider line needs a second press. The tube chosen for the pump has a 2.4 mm bore: 5 m of it hold 22.6 mL, so two presses.
- PRIME and PURGE are for filling and emptying the tube. **Never with an animal at the spout.** What they pump is counted apart from the rewards (`staff`), so it never appears as juice the animal earned.

## No limit over time

**The owner decided on 2026-12-27 that the pump has no limit per minute at all.** What is left:

- **Each reward stays under 10 mL,** if the program that asks keeps that limit.
- **The watcher:** a program of its own in Xcon that watches the pump's count and stops the pump with the stop light (the owner: "Separate watcher program in Xcon"). **Not built yet. No animal gets juice from this pump before the watcher works and has been tested.**
- **It stops at 50 mL in any minute. Amounts per hour and per day only warn.** The owner chose this on 2026-12-27, as Xcon's project reports. Asked once more, the owner kept it: "Keep only 50 mL in a minute". It counts doses: 50 mL divided by the weighed dose, never above 769 doses in 60 s. **If the real pump is slower than that, the watcher can never stop it;** so the fastest rate is measured first (list below).
- **50 mL a minute catches only pumping almost without a break** [calculated, for the nominal dose]:
  - 15 doses, 1 s pause, without end: about 28 mL a minute, 1.7 L an hour. **Only warned.**
  - 137 doses, 3 s pause, without end: about 44 mL a minute, 2.7 L an hour. **Only warned.**
  - Doses without any pause: about 59 mL a minute. Stopped.
- **To go on after such a stop,** anyone signed in to Xcon presses "go on" after a look at the animal and the juicer, in person or on camera (as Xcon's project reports).
- **If the watcher is blind or not running** (as Xcon's project reports): the chair rig waits for it, or for a named person's "go on without it". **The kiosk gives no juice until the watcher sees the pump again** (the owner: "No juice while the cable is loose").
- **If the stop fiber is broken, there is only an alert, and rewards go on** (the owner: "No, only alert"). The watcher then sees too much juice and can't stop it.
- **Stopped, but only after about 50 mL have come, in about 51 s** [calculated]. If somebody presses "go on" and the fault is still there, another 50 mL can come.
- **It doesn't see PRIME, PURGE, or a pump that turns without counting.** So not a broken PRIME wire (at most 28 mL at once and 85 mL in 4 hours, or about 21 mL an hour without end), and not a pump in which both chips have failed.
- **After "go on without it" at the chair rig nothing automatic is left.** How long that holds is written down nowhere yet; Xcon's project has to say it.
- **At the kiosk the watcher runs on the same computer as the program it watches.** If that computer fails, both fail.
- **What the watcher needs:** at the chair rig its computer, the pump's second status fiber and the stop fiber. At the kiosk the kiosk's computer, the status fiber and the stop fiber.
- **If the watcher, its computer or one of these two fibers fails, nothing automatic stops the pump itself:** up to about 60 mL a minute if something keeps asking, until a person stops it or the bottle is empty. **At the kiosk nobody is there.**
- **One litre lasts about 17 minutes at that rate** [calculated]. How much the bottle holds is written down nowhere.
- The pump pauses by itself when it gets too hot, after about 3 to 11 minutes without a rest [calculated]. That protects the pump. It is no limit on the juice. But pulses that go on blindly end there, after about 180 to 650 mL [calculated], if the pump's temperature reading is right: the pump then stays dark until the pulses stop. **How warm the box gets when it is asked without end isn't measured;** the figures so far rest on an assumed 45 °C inside (list below).

## What the animal experiences

| What happens | What the animal experiences | Why |
|---|---|---|
| A normal small reward | About 0.065 mL, all at once | One quarter turn of the pump |
| A normal 1 mL reward | A steady stream for just under a second, **about seven times faster than the slow pump in continuous use** | 1.05 mL/s against 0.144 mL/s [calculated]. Against the slow pump's flow inside one dose, 0.17 mL/s, it is about six times |
| A 10 mL reward | A stream for almost 10 s, with a pause of about 0.05 s each second | The motor rests after every 16 doses |
| **Juice comes faster than the animal swallows** | **Spilling, or choking** | Not known until it is watched. Nothing in the pump can see it. **Full speed from the first session, and a person watching in each animal's first session only** (the owner). A problem that begins later could be missed |
| A request is seen twice | One extra dose, about 0.065 mL | One pulse is one dose; a doubled pulse is two |
| **The program repeats itself by mistake** | **Up to about 60 mL a minute, until somebody stops it or the bottle is empty** | Nothing in the pump limits it. The watcher in Xcon is to stop it from 50 mL a minute on, and only warns below; not built yet |
| **The reward line sticks on, or pulses go on,** with nobody asking: a fault at the kiosk, a loose plug, a dead task program, or an output of the sync box that fails on | **Sticks on:** one dose, then nothing. Sticks again and again: about 3 doses, 0.2 mL, then the pump locks. **Pulses that go on: up to about 60 mL a minute, until somebody stops it or the bottle is empty** | The pump can't tell such pulses from real requests, and it has no limit over time. **The watcher (from 50 mL a minute on, once it is built), the task software or a person has to stop it.** Lamps that flicker into an open reward port do the same: hence the cap. How to stop it: "For staff" below |
| **Another fault inside the sync box** (chair rig) | At most 8 doses, about 0.5 mL, per press of its reward button; up to 8 more with each further press | The sync box gets a stop of its own that counts the pulses. Its project reports it as reviewed and as approved by the owner there; simulated with about 69,000 pairs of failures, **not built.** It can't stop an output that fails on: the row above |
| **The supply cuts out in the middle of doses,** for example a loose battery contact | The dose under way may be missing and counts as given. The pump tries again after 5 s, then every 60 s | An alert, no lock (the owner) |
| **One dose is missing** (the motor didn't arrive) | That dose is lost, or partly given. The reward ends there. No juice for about 5 s, then the pump is ready again; from the second one on, 60 s. **The missing dose is not given later** | An alert, and a new try by itself; the dose is recorded as "unknown" and counts as given in the daily juice. The animal may have had slightly less |
| The kiosk counts too few on a healthy pump: it answered late, or saw a false flash or a flicker of the pump's light | The reward ends early, 1 or 2 doses more than it counted were given | The pump's own totals show the true amount. In simulation after late answers, after a false flash or flicker of the pump's light, or with a pump setting that isn't allowed |
| **Dose after dose is missing** (a jam, a weak battery) | **Little or no juice, for as long as nobody comes.** The pump goes on trying, in the end once a minute, without locking | **Each missing dose counts as given, also toward the daily minimum: about 4 mL an hour that the animal didn't get** [simulated]. See the next section |
| An extra dose or a stuck reward line | **No juice until a person holds CLEAR for 2 s, then lets go,** or unlocks from Xcon (agreed on paper, not built). Switching off and on doesn't help | The pump locks, so a fault can't give too much unseen |
| **A self-test, the encoder, the memory, a current or a supply of the pump fails its check** | **No juice until the check passes again. If the fault stays: no juice until somebody swaps the pump.** A wrong temperature reading only warns, and so do some wrong current readings | The pump tests again by itself, after 5 s, then every 60 s, without end, and goes on as soon as the check passes. **If the chip that turns the pump, or its own supply, has failed (`logic`, `supply`): 60 s from the first time on, and CLEAR doesn't shorten it.** An alert stands. **Nobody can pass over the check** (the owner, 2026-12-27: "Drop it completely") |
| **The supply of the pump's fiber ports fails or sags** (new) | No juice while it is gone, too low or far too high. When it is in order, the pump gets ready again by itself after about 5 s, or after 60 s if doses are cut off again and again. A dose that was turning counts as given, and the rest of that reward is lost. **Left: doses that nobody asked for, if the reward receiver reads false light while that supply hangs just below its range** (between about 4.4 and 4.75 V), **falls slowly through that range, dips for less than about 1 ms, or has been back for more than 0.05 s.** One such light gives one dose, about 0.065 mL. If it flickers, or the supply dips again and again, dose after dose, **up to about 60 mL a minute, until somebody stops it or the bottle is empty.** Nothing in the pump locks for it. **False light that lasts can also lock the pump until a person unlocks it:** 2 s on the stop fiber, or 1 s on the reward fiber three times within 10 minutes | The pump reads that supply. If it is clearly too low but not gone, the pump goes dark before a false light can become a dose [calculated, not built]. If it reads as gone, the pump only warns, because then the reading alone may be broken. **A bad joint at the reading can stop a healthy pump** until the pump is swapped. **What the receivers really read is measured before any animal. If they read false light where the pump can't notice it, no animal gets juice from the pump before that is cured** |
| **The pump doesn't hear requests:** one bad joint or part inside it (new) | **No juice, although the pump looks ready.** After three requests it warns (`input`). **But if its reward receiver itself, or the line right behind it, is broken, the pump doesn't notice and gives no warning. Only the sender's count shows it:** the kiosk alerts after a short reward; for the chair rig Xcon alerts after three requests in a row without a dose: agreed on paper, not built. Whether the rewards then stop too is still for the owner. **A bad joint can also give one dose that nobody asked for,** about 0.065 mL; then the pump locks (`extra`) until a person unlocks it. **If both resistors that hold the request line break, two faults at once,** doses can come that nobody asked for, **up to about 60 mL a minute, until somebody stops it or the bottle is empty** | It can't cure this. It goes on, because the warning could be wrong. **Swap the pump and have this one repaired** |
| **The reward fiber and the stop fiber are swapped** (their plugs fit both ports) (new) | **No juice from requests, although the pump looks ready. A stop from Xcon then gives one dose instead of stopping,** about 0.065 mL. Repeated stops give at most 3 doses in all, about 0.2 mL; then the pump locks. **Single stops more than about 5 minutes apart give one dose each, and the pump never locks** [simulated]. **PRIME and PURGE don't stop** | The pump can't tell the two fibers apart. Xcon and the kiosk send a test message in each session and after any plug was pulled, and see whether the pump has counted it. **If it isn't counted, only an alert stands, and rewards are no longer held** (the owner, 2026-12-27, as Xcon's project reports: "No, only alert"). The pump then can't be stopped from Xcon, only at the box. **Until the message has counted, Xcon sends no stop as a test,** because each one would give a dose. If far too much juice is really coming, the watcher tries the stop all the same, at most twice: at most 2 doses, about 0.13 mL. Agreed on paper in part, not built. The ports have their names beside them, and the stop fiber has a coloured sleeve |
| **The sync box's reward fiber is in the stop port** (new) | **No juice, although the pump looks ready.** If that fiber's light sticks on, the pump locks after 2 s as if somebody had stopped it (`stop`) | The pump can't tell the two fibers apart. **For staff, if the pump says `stop` and nobody stopped it:** look which fiber is in the stop port, and whether its sender is stuck |
| **The pump is ready, but its light can't be seen** (a broken light fiber, plug or lamp). **Decided by the owner on 2026-12-25; agreed on paper with Xcon's project and the sync box's. The kiosk needs a new kind of request for it, whose design the owner sees first** | **Juice goes on, one reward at a time,** and an alert stands. What the animal got is known from the pump's own count. Lost: the exact time of each dose, and one of two confirmations. **Until Xcon and the kiosk can do this, they stop and alert: no juice until a person comes. The reward button on the sync box doesn't work until the light is seen again** | The pump works, and its locks don't need the light. It can't notice this fault itself; the program that asks for the juice has to |
| Power fails, then returns | **No wait:** the pump is ready again after about 5 s. | The dose that was turning may be lost, or given and not counted; it counts as given |
| **After a power cut or a stop, a program keeps asking without a pause of 1 s** | **No juice for as long as it asks.** The pump doesn't lock, so there is no lock to alert to. Xcon is asked for an alert here too | The pump waits for a quiet request line before it starts |
| A program or a person stops the reward | Up to 2 doses (about 0.13 mL) may still come, then nothing | At most 2 doses are under way |
| The pump gets ready | At most about 0.003 mL at the spout | The motor finds its position |
| **The motor makes small movements that nobody asked for** | Up to about 0.4 mL an hour, a little at a time, **until somebody reacts** | Below one dose in 10 minutes the pump **stops the movement, warns, and gets ready again by itself;** from one dose on it locks. **Xcon alerts each time: "Swap this pump for another one"; not built. The alert stops nothing** |
| **The pump turns a little too far while rewards are running** (new). One fault in the chip that turns the pump | **More juice than was asked for: up to about 3.1 mL an hour (3.5 at the largest likely dose), 9.4 mL in three hours, with an alert each time, until somebody reacts** [simulated and calculated, not measured]. At each stop at most about 0.05 mL too much. **Also much less juice than planned:** at each stop the rest of that reward is lost, and there is no juice for 60 s. **In a busy session a tenth of the juice or less may come, and with a stronger fault hardly any: less than one dose a minute** | **Swap this pump for another one.** Nobody can repair it on the spot, and nothing else ends this fault for certain. **Until then it keeps trying,** decided by the owner on 2026-12-27: "Stop and retry, never lock", and "Keep trying". The second chip adds up everything the pump has turned too far since it last found its position. At about half a dose (0.03 mL) the pump stops, warns (`moved`), restarts the chip that turns it, which may cure the fault, and tries again 60 s after the stop. CLEAR doesn't shorten that. **It never locks for this.** Only if it turns a whole dose too far in one go does it lock; that needs a second fault, or a motor that also runs too fast. The dose that was turning counts as given, waiting ones aren't given. **The count of given doses doesn't contain the extra juice.** Xcon is to add one possible dose at each stop, toward the upper limits only. **Not noticed:** less than 0.03 mL each time the pump has found its position anew (after switching on, a stop, PRIME or a test). If only the reading of the shaft is wrong, the pump stops in the same way, but no juice came too much. In the simulation a healthy pump never stopped for this |
| **The pump's shaft is turned by hand while the pump is off** (new) | About 0.065 mL for each quarter turn, 0.26 mL for a full turn | **The pump never reports it, and no record shows it.** By the drawing the pump head lies inside the box, under the lid, with no opening to it. Whether the shaft can be turned during a tube change isn't known; it is looked at on the first pump. There is no rule for staff about it (the owner, 2026-12-27) |
| **PRIME or PURGE turns further than it may** (new) | Up to about 0.7 mL more than one press should give | The second chip stops it 10 quarter turns above the set number. The pump warns (`overrun`) and gets ready again by itself; **it doesn't lock** (the owner, 2026-12-27). Staff don't use PRIME or PURGE on it again before it is checked. An animal at the spout can't be excluded, if a broken wire pressed the button. Xcon counts 11 doses toward the upper limits only, never toward the daily minimum: agreed on paper with Xcon's project, not built |
| **The pump's shaft stands in the wrong place when a dose should start** (new) | No juice for 5 or 60 s, and the rest of that reward is lost. Nothing extra is given | More than 3 small steps off. The pump finds its position anew, warns (`moved`) and tries again by itself. If something keeps pulling at the shaft, this repeats, and there is little juice until somebody comes |
| PRIME button or its wire is stuck, and stays so; **also if a battery or motor wire touches it, because that can burn a small part to a short** | About 14 mL, once | The pump stops after its fixed count. 30 s later it ignores the button and gets ready again, with a warning |
| **PRIME's wire is broken so that it makes and breaks** (one fault) | **Up to two fills, about 28 mL, at up to 60 mL a minute.** At the next contact PRIME and PURGE stop working until CLEAR; rewards go on. The same after four fills within an hour and six within 4 hours, so **never more than 56 mL in any hour and 85 mL in any 4 hours.** **A wire that makes contact only rarely isn't caught: about 21 mL an hour,** without end. An animal may be at the spout, because nobody pressed | A press counts only after the button was released for 1 s without a break. So a wire that flickers gives nothing, but one that opens for a second or more each time does [simulated]. What PRIME gives is held by the owner's rules: CLEAR before a third fill within 10 minutes, a fifth within an hour, a seventh within 4 hours |
| **The power button's wire touches the wire of PRIME, PURGE or CLEAR** (new) | **PRIME: about 14 mL, once for each time somebody switches the power button off and on again,** or when the wires first touch. Not more than the rules in the row above allow. **PURGE: the same, but the pump runs backwards.** **CLEAR: switching the button on for 2 to 10 s and off again can clear a lock,** so the pump gives juice again although nobody has looked at the animal | The pump can't be switched off then, and its power button also works as that other button. **Take the packs off their plates.** At the build the two cables are laid apart |
| Same, and the pump's counter fails too | About 15 mL, once | The second chip counts the turns as well. Two faults at once |
| **Same, and the second chip fails too** | **Juice until somebody switches off or the bottle is empty** | Three faults at once. Until the owner's last decision a separate timer ended it after about 30 mL. No animal may be at the spout when staff press PRIME; with a broken wire nobody has pressed |
| **Both chips fail in the wrong way:** the one that turns the pump, and the one that watches it | **About 65 mL a minute, until somebody switches off or the bottle is empty** | Nothing else stops the motor. **A risk the owner accepted against the recommendation.** With a separate timer it would have been about 2.5 mL, once |
| **The tone or the pump can be heard in the booth** | A sound at every reward, which the animal may learn | See "The sound" |

## When doses are missing: what the record hides

**Two answers of the owner work together here.** The pump keeps trying after every missing dose. And a dose with an unknown result counts as given, also toward the daily minimum.

- **So an animal can look as if it had its juice when it had little.** If every dose misses, the pump tries about 62 times in the first hour and 60 times in each hour after it: **about 4 mL an hour are booked that the animal didn't get** [simulated; 4.5 mL at the largest likely dose]. Over a session of three hours that is about 12 mL.
- **The alert is the protection.** It begins with the first missing dose and stands until 100 doses in a row have come. It never goes quiet in between.
- `given` and `unknown` are always shown apart. **Whoever checks the daily minimum should look at `given` alone, when the alert has stood that day.** This is our advice, not the owner's decision.
- At the kiosk Xcon's program waits as well, side by side with the pump, so the figure doesn't double. After three short rewards in a row it gives no more until a named person presses "Pump checked" (the owner, as Xcon's project reports). **At the chair rig nothing like that is decided.**

## No juice until the pump is swapped

The owner decided on 2026-12-27 that nobody can let the pump run with a failed check any more ("Drop it completely"). Told with that choice: "The simplest pump. If any of these parts breaks and stays broken, there is no juice until someone swaps the pump, so you need a spare ready at all times."

- **A fault that passes doesn't end the session, with three exceptions that need a person: a lock; a pack that has switched itself off; and, rarely, a part that must be switched off and on once.** At the kiosk three short rewards in a row need one too. Otherwise the pump tries again by itself without end, and goes on as soon as the check passes.
- **A fault that stays does.** Until somebody swaps the pump, the animal gets nothing. At the kiosk that can take hours.
- **So a tested spare stands ready at the box before the first animal** (list below). It can be a second fast pump. Whether the slow pump can take over at once isn't promised: the programs that ask for juice talk to it in another way.
- **A single broken part on the battery side can get hot enough to burn, and a fire can't be ruled out. The pump can't notice or stop this; if the packs are on, it can also happen while the pump is switched off, and it ends only when the part burns through, a fuse opens, the packs are taken off or they are empty.** With one pack that is up to about 170 W [calculated, not measured]. **With two packs on it can be more: about 260 W at 1 Ω, and up to about 350 W at a current that the fuses carry without end** [calculated]. Most likely it is a small capacitor near the battery input that has cracked. That is rare. The part itself is destroyed within seconds, but charred board can go on conducting, and nobody can say for how long.
  - **What is done about it** (the owner, 2026-12-27: "Yes, with this fix (Recommended)"): capacitors made to resist cracking, with soft ends (the types aren't chosen yet), placed away from screws, terminals and the board's edges; and the packs come off when the pump is put away (staff steps below). **This makes the fault rarer, not impossible.**
- **A partial short in the motor's supply,** behind the battery side, is another case. It is found within 0.1 s if it is strong, and otherwise when the motor stops, within about 13 s [calculated]. **Left, two faults at once:** if the pump's reading of that current has failed too, a part in the box can heat with about 90 to 260 W for about 10 minutes, in rare cases longer [simulated; never measured]. **That part itself is destroyed within seconds, and a fire can't be excluded.** The pump tests its motor supply in the first pause and then every 10 minutes; if it finds the short, it stops until it is swapped. It takes longer if the program never pauses for a second, or if both faults come in the same rest and nobody asks for juice. The amount of juice doesn't change.
  - **What is around it:** the box is cast aluminium, and the battery packs stand outside, beside it. Inside are the circuit board, plastic plugs, cables and the pump's tube. In the trial layout one of the parts that can short stands half a millimetre beside the largest capacitor. **How these would behave in a fire is written down nowhere yet.** It is checked during the board's layout, with the parts on the battery side too, and nothing is ordered before the owner has seen the result (the owner, 2026-12-27).

## For staff: juice that nobody asked for

**When:** the reward line stays on, or pulses go on. The sync box's own stop, once built, ends most such faults, but not all: not an output that fails on, nor a fault after it, nor one at the kiosk or in the task program. These steps end them. **The order matters.**

1. **Switch the pump off** at its front. That stops the doses. **If it doesn't go off, take the battery packs off their plates.**
2. **Unplug the reward fiber and put the cap on the pump's open port, BEFORE you switch it on again.** The cap is kept at the box. It stops the task's rewards too.
3. **Don't press the reward button on that sync box,** also not while the pump is off or dark.
4. **Take the box out of use** until it is repaired.

**Why step 1 has a second half:** the power switch itself can fail. Then the button does nothing.

**Why step 2:** the fault is still there, and juice could start again about 5 s after switching on. **An open port can take room light for a request;** hence the cap.

**Why step 3:** a press while the pump is off or still dark can start the juice again. The fault stays in the box in any case. The steps have been simulated by the sync box's project, not measured.

Unplugging that fiber alone also stops it, but the doses already accepted still come: up to 16, about 1 mL. **If juice comes on with that fiber unplugged, the pump itself is broken: only step 1 helps.**

**After a lock:** look at the animal and the pump, find the cause first, then hold CLEAR for 2 s, then let go. Held for more than 10 s it does nothing: press again. If no light comes, wait at least 5 s before the next press.
- **If the CLEAR button is broken, a locked pump must be swapped,** until the switch in Xcon exists. Switching off and on doesn't help. No other button at the box clears a lock.
- **After `stuck`** (the reward line stuck three times): do the four steps above first. If the fault is still there, each unlock lets about 3 more doses through.

**After an alert about missing doses:** look at the animal, the spout, the tube, the plugs and the packs. The pump goes on trying meanwhile. The animal may have had much less than recorded. **If doses go on missing and the tube, plugs and packs are in order: switch the pump off, wait 10 s, switch it on. If they still miss, swap the pump.**

**Changing the only pack:** switch the pump off first, change the pack, switch it on again. With both packs on, one can be changed while the pump runs.

**Plug nothing into a pack's or plate's port (D-tap, USB) while the pack is in the pump:** no cable, no charger. The pack's minus is the box's 0 V, and a cable or charger there can tie it to mains earth. The pump doesn't notice it. Packs with such ports are allowed (the owner, 2026-12-27, as wl-xtilt's project reports).

**The pump is dark and sends nothing, but it is switched on, has its packs, and its status fiber is in:** first press the button on the pack (next lines). If that doesn't help, swap the pump.

**The packs** (SWIT PB-M98S, by its manual):
- **A pack that has stood for ten days switches its output off.** Press the button on the pack.
- **After an over-current the pack stays off.** Take it off, wait, and put it back.
- **Take the packs off, and unplug the supply, when the pump is put away.** Switching off isn't enough: with the packs on, a broken part can heat also while the pump is off. ("Unplug the supply" is for the version with a socket for one. This version has none.)
- **Switch the pump off after the session.** At rest it empties a full pack in about 25 to 35 hours [calculated].

**After `ports`:** the pump may not hear requests. If no juice comes, swap this pump. The stop from Xcon may not work either: switch the pump off at the box.

**After `input`, or if the pump says ready, gives no warning and no juice comes on request:** the pump doesn't hear requests, so the animal gets no juice from it. Check the reward fiber first. Then switch the pump off, wait 10 s, switch it on. If it still doesn't hear, swap it.

**After `short`, `logic`, `current`, `clock`, `encoder`, `memory` or `supply`:** the pump tries again by itself. **If the word still stands after two minutes, or comes back: switch the pump off, wait 10 s, switch it on. If the word comes back, swap it.**

**After `moved`: swap this pump for another one.** Switching it off and on doesn't help. The animal may have had a little too much, or much too little.

**After `battery`:** change the packs.

**After any other warning** (`count`, `phase`, `sensor`, `button`, `watch`, `switch`, `float`, `lost`): rewards go on. **For `lost`: if the pump was locked before, look at the animal first, as after a lock,** because the pump has forgotten the lock. For `count`: the animal may have had less than recorded. Look at the pump soon: is the bottle full, is a button stuck? If PRIME or PURGE stays stuck, switch off before an animal is at the spout. If the box is hot, switch it off at once. Have the pump checked after the session.

**A third fill within 10 minutes needs CLEAR, and so does a fifth within an hour and a seventh within 4 hours.** A purge counts as a fill.
- **Press PRIME or PURGE first and wait for the warning `fill`. Then hold CLEAR for 2 s, let go, and press again.** Not CLEAR first: without `fill` it does nothing for the buttons.
- That press may give the rest that is left, or nothing. Until CLEAR both buttons do nothing; rewards go on.
- **Four animals one after the other,** each with a fill and a purge, need one CLEAR more. So does a tube change if every fill takes two presses, as with a 5 m line of 2.4 mm bore. A single tube change, or three animals, need none.
- The count goes down by itself with time. Time with the pump switched off doesn't count.

**After any PRIME that nobody pressed,** or `fill` when nobody filled a tube: switch the pump off at once, and don't use it until the wire is repaired. A wire that flickers all the time also stops CLEAR from working.

**At every change of the pump tube:** take it only from the lab's stock, which holds this one type: Pumpsil 913.A024.016, bore 2.4 mm, wall 1.6 mm. Check the size printed on it. If it can't be read or is another, don't fit it. Then look for wear, leaks and air, and see that juice comes at the spout.

**Unlocking from Xcon, once that exists:** find out why the pump locked. Look at the animal and the juicer, in person or on camera, and confirm it with your name. On a rig without a camera, someone has to go and look. After an extra dose, think of the animal first: it may have had too much.

*Planned, not built:* a stop from Xcon on a fiber of its own, which also locks the pump if held for 2 s, and a stop inside the sync box (at most 8 doses per press). The owner said yes to both in the sync box's project, as that project reports; to be confirmed with the owner. **The four steps above stay also when both are built.**

## What the pump can't see

In these cases the record says "given", and **only looking shows the truth.**

| Fault | What the animal gets |
|---|---|
| **The drive tongue in the pump head breaks** | Too little, or nothing |
| **The wrong tube is fitted.** Right is a 2.4 mm bore | Bore 3.2 mm: 1.6 times the recorded amount. Bore 1.6 mm: about half |
| **The tube bursts or comes off** | Nothing. If the bottle stands higher than the spout, juice may run by itself |
| Empty bottle or air in the tube | Too little, or nothing |

**The owner chose:** "Visual inspection only. Weigh sensor as a revision down the road". The recommendation was to weigh at every tube change and to fit sensors. A weight sensor may come with a later version; nothing is designed for it now.

| Looking can find | Looking can't find |
|---|---|
| The size printed on the tube (if it is printed, see below), and its bore | A wrong tube, if nobody checks the size |
| Wear, cracks, a loose end, a leak | A dose that is somewhat too small or too large |
| Air in the tube, the level in the bottle | Anything that happens between two looks |
| Whether juice comes at the spout | How much comes |

**What follows from this:**
- **A broken tongue isn't found by weighing any more.** It shows only when somebody sees that no juice comes. Until then the record says the animal got it.
- **A tube with the wrong bore isn't found by weighing any more.** With 3.2 mm instead of 2.4 mm every amount above is up to 1.6 times too high, for as long as nobody notices. The owner accepts this, with one protection: **the lab stocks only the right pump tube, and staff check the size printed on it at every change.**
- **Not verified: that the size is printed on this tube.** None of our sources says so. It is looked at when the first tube arrives. If it isn't there, staff need another sure sign, such as the label on the bag or the outside diameter: 5.6 mm for the right tube, 6.4 mm for a 3.2 mm bore with the same wall [calculated].

## The sound

- **The tone comes from a small speaker at the box, only while the motor turns.** It is meant for staff. It has a volume knob that goes down to silent.
- At full volume it is about 53 dB at 1 m [calculated]. If one small part breaks, about 56 dB, and the knob hardly turns it down. Through the wall of a sound booth about 8 dB would be left, through an ordinary wall or door about 28 dB [assumed walls]. **Behind an ordinary door the animal would hear it.**
- The pump also makes a sound of its own at every reward, and no knob turns that down.
- **Either sound could become a cue the animal wasn't meant to have.**
- **Listening test before the first session (3.7):** a person with good hearing sits in the closed booth, with everything on as in a session. The knob goes up until they hear the tone, then back by a clear margin, and that position is marked as the highest allowed. They listen for the pump itself as well.
- **If the pump can be heard inside, the owner accepts it.** It is then noted as part of the setup. It could still tell the animal that a reward is coming, or disturb a hearing experiment.

## What Xcon is to do

Xcon is the program that runs the sessions. **This is what the owner wants from it.** Nothing here says that it exists or is agreed; that is for Xcon's project to say. The pump alone does none of it.

- **Daily juice:** it adds up the juice per animal and day and **warns** at the amount the owner sets for that animal. **It doesn't stop:** rewards go on past the amount until a person stops them. If nobody reacts, only the watcher is left, from 50 mL a minute on.
- **The watcher:** see "No limit over time". Not built yet.
- **A dose with an unknown result counts as given** in that total, also toward the daily minimum.
- **Missing doses:** it alerts at the first one and keeps the alert standing until the pump says that doses come again. It shows given and unknown doses apart.
- **Locked pump, nobody near:** it alerts a named person, who looks at the animal and the pump within 30 minutes. If the session can't go on, staff give fluid another way that day.
- **Our proposal, not the owner's word; Xcon's project agrees to it:** the same alert if the pump sends nothing, or isn't ready for more than about 70 s for any reason, except after a stop that somebody made on purpose.
- **A switch that clears a lock,** besides the button at the box. The signal reaches the pump on a fiber of its own; agreed on paper with Xcon's project, not built (4.3.1). It must be a person's deliberate act; no fault and no program may clear a lock.
  - **Before it unlocks:** a person looks at the animal and the juicer, in person or on camera, and confirms it with their name. The name and the reason for the lock are recorded.
  - **It may clear every lock,** also after an extra dose. There is no exception any more.
  - Xcon never unlocks by itself, nor after a restart. One confirmation clears one lock, once.

## Better than the slow pump

- After an extra dose the pump locks by itself. A power cut doesn't clear the lock.
- After a missing dose or a failed check the animal doesn't have to wait for a person: the pump tries again.
- The software that watches the pump can only stop it. It can't start a dose.
- The amount pumped by PRIME and PURGE is reported, apart from the rewards.

## Worse, or new

- **Juice comes much faster:** spilling and choking have to be watched for.
- **Much more can come by mistake:** up to about 60 mL a minute without end, against about 8.6 mL. The watcher, once built, only warns below 50 mL a minute.
- The smallest reward is larger.
- **If both chips fail, nothing stops the motor** but the power switch: about 65 mL a minute.
- **Many missing doses look like juice in the daily total** (above).
- **If a part breaks and stays broken, there is no juice until somebody swaps the pump.**
- **One broken part on the battery side can burn,** also while the pump is switched off with its packs on (above).
- **One broken PRIME wire can give up to two fills, about 28 mL, or a little again and again** (above).
- **After a lock an animal can be without juice until a person comes:** up to 30 minutes and more, once the alert exists; without it, longer.
- **A wrong tube, a broken tongue or an empty bottle can go unnoticed,** because nothing is weighed after the first time.
- A tone that the animal may hear.
- The head, the tube and the drive are new to the lab.

## Not measured yet

1. The dose by weight, alone and in long rewards.
2. How an animal takes juice at this speed.
3. The force the pump needs to start, also after a night with the tube clamped.
4. **The times of the light signal.** They are measured on the first real board, **before any animal**. The kiosk and the sync box count doses from them.
5. What is heard in the closed booth.
6. Electrical noise in the recordings. **The spout at the animal's mouth will be stainless steel, not plastic** (the owner on 2026-12-25, as the project that designs it, wl-xspectator, reports). It is a separate piece with a welfare point of its own. **Before any animal** its noise is measured with a dummy, the dose is weighed with the finished piece, and a qualified person judges the electrical safety, also the path through the juice to the grounded wall of the booth.
7. Whether every fault in section 8 of the specification really stops the pump.
8. **What the pump's light receivers read when their supply is gone, too low, or just back.** Light for 3 ms would be a dose that nobody asked for. Most important is the range just below the specified one, 4.4 to 4.75 V: there the pump can't notice it. **If they read false light there, without supply or just after its return, no animal gets juice from the pump before that is cured.**

## Before the first animal

- [ ] The pump is built, and every fault that can be provoked has been provoked.
- [ ] **The watcher in Xcon works and has been tested:** a pump that is asked without end is stopped, and a person starts it again. Then each thing it needs was taken away once, and it alerted each time. Chair rig: its computer, the second status fiber, the stop fiber. Kiosk: its computer, the status fiber, the stop fiber. Written down: place, date, name.
- [ ] **The fastest rate was counted and weighed,** without a break, with the kiosk's pacing and with requests 70.8 ms apart. It lies clearly above 769 doses in 60 s; otherwise the watcher can't stop anything. **The owner has heard the result.**
- [ ] **A tested spare pump stands ready at the box,** weighed like this one. The swap has been done once, and the first reward after it was counted right. Staff know that a pump is first switched off for 10 s and on again, and that "swap the pump" is the only way out of a fault that stays.
- [ ] **The pump was asked without end for an hour at the warmest room,** once with its temperature sensor and once with it unplugged. The air at the pump head stayed at 45 °C or below, and heat bracket, motor and the three 5 V regulators within their limits. Written down: values, date, name.
- [ ] How much the bottle holds is written down.
- [ ] The pump's number from the status line is on a label on the box.
- [ ] Doses weighed once for this pump with its tube; the largest reward set from the weighing.
- [ ] What is looked at, how often and by whom is written down: size printed on the tube, bore, wear, air, bottle, juice at the spout.
- [ ] **Only the right pump tube is in the lab's stock** (bore 2.4 mm, wall 1.6 mm); every other size that fits the pump head is gone.
- [ ] The size is printed on the tube and can be read. If not, another sure sign is agreed and written down.
- [ ] Staff know: check the tube's size at every change.
- [ ] Staff know: the packs come off when the pump is put away.
- [ ] Staff know: nothing is plugged into a pack's or plate's port while the pack is in the pump. The label beside the plates says so.
- [ ] If the switch in Xcon is used: it asks whether the person has looked at the animal and the juicer, records the name and the lock's reason, and never unlocks by itself.
- [ ] **The alert "ready but dark"** was seen to work at every place where the pump is used, with the light fiber pulled out. Written down: place, date, name.
- [ ] **Wherever a stop fiber is used:** tried with swapped fibers: the alert comes, and staff know what to do. The names stand beside the ports, and the stop fiber has its sleeve at both ends. Written down: place, date, name.
- [ ] PRIME's cable has been pulled, bent and shaken with the pump on: no juice comes.
- [ ] The alert about missing doses has been provoked, and it stands until doses come again.
- [ ] Switching off works, and taking the packs off works too (at build and once a year).
- [ ] Xcon's daily total, its warning and its alert work, and the amount for this animal is entered.
- [ ] It is settled who gets the warning about the daily amount, and that they can stop the rewards.
- [ ] The person who answers the alert is named, and somebody stands in for them.
- [ ] Light times measured on the real board.
- [ ] **Both light receivers of this pump were measured with no light in the fiber,** cold and warm: without supply, at every 0.1 V up to 4.75 V, and for 1 s after the supply came back quickly and slowly. Between 0 and 0.6 V, between 4.4 and 4.75 V and after a return, neither read light for 1 ms or longer. If one did, it was cured and measured again. Written down: values, date, name.
- [ ] Listening test done; highest knob position marked.
- [ ] A person watches the animal at the spout through its first session, looks for spilling, coughing and choking, and can stop the pump at once. **Any coughing or choking stops the session.**
- [ ] Staff know: how to stop juice that nobody asked for (in this order: off at the front, or the packs off if it doesn't go off; unplug the reward fiber and cap the port before switching on; no press on that sync box's reward button, also not while the pump is off or dark; box out of use), CLEAR (hold for 2 s, then let go; before a further fill: press first, wait for `fill`, then CLEAR), what each lock and each alert means, and that a locked pump gives nothing.
- [ ] This review finished and signed.

## What the owner has decided

On 2026-12-24, unless another date stands with the answer. "Typed" are the owner's own words; "chosen" is the answer picked in a question dialog.

| Point | The owner's words | What was said with the question |
|---|---|---|
| A faster pump | Typed: "i want a faster pump, even if it requires a different board design. now is the time to get this right, not later." | - |
| This pump | Chosen: "Yes, Watson-Marlow only" | Nothing drawn or bought until seen |
| Limit per minute | Chosen: "20 mL a minute" | **Replaced on 2026-12-27:** no limit per minute at all. Up to 20 mL could come by mistake |
| Largest reward | Typed: "the limit should go up - 10 ml" | - |
| Clearing the limit | Chosen: "A person holds a button for 2 seconds (Recommended)". **No longer needed:** that limit is gone (2026-12-27) | - |
| Doses run together | Chosen: "Run on, stop as a setting (Recommended)" | - |
| No bench test before the board is designed | Chosen: "Skip the test and design the board" | This was not the recommended answer. If the pump, noise or motor circuit fails, the board has to be redone |
| Missing dose | Chosen: "Try once more, then lock (Recommended)". **Replaced the same day,** see "When the pump locks" | Ready again after about 5 s; a second one within 100 doses locks; the dose isn't given again |
| Speaker | Typed: "can we make it so that there is a volume controlled speaker to indicate when the juicer is on?" Chosen: "While juice is being pumped (Recommended)" and "Staff, at the box (Recommended)" | - |
| PRIME and PURGE, per press | Typed: "However much 5m of 2mm tubing is" | The fast pump gives the slow pump's 20 mL in about 18 s, so there is less time to notice a mistake; the buttons are never used with an animal at the spout. "2 mm" is read as the bore, 15.7 mL. **That reading isn't the owner's own word** |
| After the weighing | Chosen: "Raise the counts to your limits (Recommended)" | **Since 2026-12-27 only for the largest reward:** the limit per minute is gone, and PRIME and PURGE stay at 14 mL. Until then the counts give about 9 and 18 mL. The owner sees the weighed figures first |
| Limit on a longer-term total | Chosen: "No, the minute limit is enough". **Since 2026-12-27 the minute limit is gone too** | The recommended answer was to add one. If two particular circuits in the sync box fail together, one press keeps juice coming at about 13 mL a minute until a person stops it; the pump wouldn't notice. Stopping it then depends on a person or on the task software. This was a decision about the pump, not about the sync box. **Since then:** that fault belongs to an earlier design of the sync box, never built; the first one made gets a stop of its own |
| First word of the status line | Chosen: "Change it to XREWARD" | This is the easiest moment, because no pump has been built |
| How the first sessions start | Chosen: "Full speed from the start" | **Not the recommended answer** (small rewards first). Rewards of 1 mL and more from the first session, with a person watching at the spout; an animal could spill or choke |
| Clearing every lock with the button | Typed: "Or a switch in xcon" | The recommended answer was the button for every lock |
| 60 s wait after a power cut | Chosen: "No, start again at once" | **Not the recommended answer.** Told: in the worst case up to about twice the limit around a power cut. Since 2026-12-27 there is no limit that a power cut could stretch |
| Faults the pump can't see | Typed: "Visual inspection only. Weigh sensor as a revision down the road" | **Not the recommended answer** (weighing at every tube change, and sensors). **Our reading, not the owner's words:** no weighing at a tube change, but the one weighing before the first animal stays. The owner has been told this reading. Not told with this question: the wide tube; asked again below |
| Total per animal and day | Chosen: "Warn only". **Final;** replaces "Xcon warns and stops (Recommended)" of the same day | **Not the recommended answer.** Rewards go on past the amount until a person stops them; if nobody reacts, only the 20 mL per minute limit remains. **That limit is gone since 2026-12-27** |
| Locked, with nobody near | Chosen: "Alert, check in 30 min (Recommended)" | A named person looks at animal and juicer within 30 minutes; if the session can't go on, staff give fluid another way that day |
| A dose with an unknown result | Chosen: "Count it as given". Asked again the same day, chosen: "Count as given". **Final** | **Not the recommended answer** (toward every upper limit, never toward the daily minimum, shown apart). The animal may have had slightly less than recorded |
| Who watches | Chosen: "First session only" | **Not the recommended answer** (the first 3). Any coughing or choking stops the session; a later problem could be missed |
| Stuck PRIME and a failed counter | Chosen: "Accept 30 mL" | **Not the recommended answer.** Asked while a 25 s timer still ended it. The later decision "Drop the timer too" changes the case: about 15 mL with these two faults, without end if the second chip fails as well. **Told and accepted on 2026-12-27,** see "Juice nobody asked for" below |
| The pump is heard in the booth | Chosen: "Accept the sound" | **Not the recommended answer.** Noted as part of the setup. The listening test stays |
| A wrong tube, checked only by eye | Chosen: "Eye check, one tube type (Recommended)" | A 3.2 mm tube instead of 2.4 mm gives up to 1.6 times the limits, about 16 mL per reward and 32 mL per minute, until someone notices. The lab stocks only the right pump tube, and staff check the size printed on it at every change. No weighing |
| Slightly more than 20 mL in a minute | Chosen: "Accept 21 mL". **No longer needed:** the limit is gone (2026-12-27) | **Not the recommended answer** (15 doses lower, exactly 20 mL). The count stays at the full limit; about 1 mL more can come within a minute in rare cases |
| Before unlocking from Xcon | Chosen: "In person or on camera (Recommended)". **Final;** replaces "Look on camera, confirm (Recommended)" of the same day | The person confirms with their name that they looked at the animal and the juicer, either there or on camera. This also works on a rig without a camera, if someone has gone to look |
| Which locks Xcon may clear | Chosen: "All from Xcon" | **Not the recommended answer** (only at the box after the minute limit or an extra dose). Told with one exception, a hardware cut-off; that no longer exists |
| The reward line sticks again and again | Chosen: "Yes, lock after the third (Recommended)" | A second rare double fault of the sync box gives one dose about every 5 s, up to about 44 mL an hour, with nobody pressing. The pump locks after the third time within 10 minutes that the reward line stays on for a second or longer. The fault then gives about 3 doses, 0.2 mL; a person is alerted; normal rewards never look like this. **Since then:** that fault belongs to an earlier design of the sync box, never built. The lock stays: it also covers the kiosk, a loose plug or a dead task program |
| The supply cuts out again and again | Chosen: "Yes, lock the second time (Recommended)". **Replaced the same day,** see "When the pump locks" | Every cut can swallow a dose that counts as given, so the animal could get less than recorded |
| **The principle for all safeguards** | Typed: "I want as many safeguards built into software, not hardware, as possible. I don't want to encounter a safety check that causes the device to be useless does that make sense?" | - |
| **When the pump locks** | Asked whether it should lock only when the animal may have had too much juice; typed: "See prev". Asked again what that meant, chosen: "Not useless: alert, keep trying (Recommended)" | The minute limit, a stuck reward line, extra movement of the pump and a deliberate stop still lock. **Since 2026-12-27 the minute limit is gone, and there is one exception:** a pump that turns a little too far while rewards are running. A second missing dose and a second power loss only alert, and the pump tries again by itself. Up to about 4 mL an hour can be recorded that the animal didn't get. **Not said with the question:** that these doses also fill the daily minimum |
| **Run anyway** | Chosen: "Yes, up to 12 hours (Recommended)". **Replaced on 2026-12-27,** see the last rows | If a self-test, a sensor or the memory fails, a named person may choose it, at the box or in Xcon, for at most 12 hours at a time. The 20 mL per minute limit stays on, and the choice is recorded. **Not said:** with a failed encoder and a blocked shaft the daily minimum can look met for 12 hours without any juice; the box can't record the name; the pump counts the 12 hours only while it has power; with a failed encoder it can't see an extra turn |
| **Run anyway while `switch` stands** (2026-12-25) | Chosen: "Yes, with the warning (Recommended)". **Replaced on 2026-12-27,** see the last rows | `switch` warns that a power switch in the pump is half on and heats with 8 to 18 W. A person may still let the pump run anyway for another fault. More heat damage in the box is possible; the amount of juice doesn't change. The other choice was "No, repair it first" |
| **Limits from Xcon** | Chosen: "Yes, from Xcon (Recommended)". **Replaced on 2026-12-27,** see the last rows | A named person enters and then confirms the new value; a fixed upper bound stays in the pump. A wrong confirmed value could give up to about 24 mL a minute |
| **PRIME and PURGE again and again** | Chosen: "Yes, CLEAR after two (Recommended)" | Without it one broken wire could give up to about 47 mL a minute; with it at most two fills, about 30 mL. Staff who need a third fill within 10 minutes hold CLEAR first. Rewards keep working meanwhile. **Corrected since:** without the rule it is about 60, not 47. **Not said:** a slower wire isn't caught by this; next row |
| **PRIME and PURGE: slower wires** (2026-12-25) | Chosen: "Yes, add both (Recommended)" | CLEAR also after four runs within an hour or six within 4 hours. Without it a broken wire that presses more slowly could pump about 170 to 190 mL an hour; with it about 20. In the simulation such a wire was stopped after at most 95 mL. About one CLEAR more on busy days, mostly if the pump is switched off after each session. Rewards keep working. A software setting that can be changed later. **To be put right:** "at most 95 mL" holds for the regular wires tried. What always holds is at most 56 mL in any hour and 85 in any 4 hours; a patient wire can go on at about 21 mL an hour without being caught |
| **The pump is ready, but its light can't be seen: may rewards go on?** (2026-12-25) | Chosen: "Yes, go on with an alert (Recommended)" | One reward at a time, counted by the pump itself. Lost: the exact time of each dose, and one of two confirmations. Until Xcon and the kiosk have built it, they stop and alert |
| **Run anyway with a broken current reading** (2026-12-25) | Chosen: "Yes, and shorten the heating (Recommended)". **Replaced on 2026-12-27,** see the last rows | If the motor's supply then gets a partial short as well, a part in the box can heat with about 90 to 260 W until the pump tests again. A fire can't be excluded. A further check in software that should shorten the heating a lot is planned. **It still has to be simulated, and measured before the first animal** |
| **Publishing this draft** with its 12 new or changed points (2026-12-25) | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** The draft stays unsigned |
| **Publishing six more changed points** (2026-12-25): what the check that shortens the heating finds and what it doesn't, the light that can't be seen, requests that aren't heard, one more condition before the first animal | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** The draft stays unsigned. Simulated or agreed on paper only |
| **Publishing nine more changed points** (2026-12-26). **One corrects a sentence that was too kind:** how long a short circuit heats while the pump runs anyway with a broken current reading | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** The draft stays unsigned. Simulated, calculated or agreed on paper only |
| **The colour of the sleeve on the stop fiber** (2026-12-26) | Chosen: "Lab magenta" | **Not the recommended answer** (red). The word STOP stands on it at both ends, so nobody depends on the colour |
| **The pump turns a little too far while rewards are running** (2026-12-27) | Asked whether the pump may cut a reward short and lock for it; chosen: "No, only warn". **Replaced the same day,** next row | **Not the recommended answer.** Told: up to about 30 mL over a thousand small rewards. **That figure was too low:** it is only what can come without any warning. With the warning standing it would have been about 64 mL |
| **The same, asked again with the right figure** (2026-12-27) | Chosen: "Stop and retry, never lock (Recommended)". Replaces "No, only warn" | At half a dose too far the pump stops, warns and tries again by itself after 5 to 60 s; the rest of that reward is lost. It adds no new lock. The longer waits after repeated stops slow the extra juice down. **Not said with the question:** up to about 3.3 mL an hour, about 10 mL in three hours, if nobody reacts. The owner was told this in writing the same day, after the answer and before this text was published. **Since then changed in the design, and told on 2026-12-27 with the question about publishing:** always 60 s of waiting. That gives up to about 3.1 mL an hour, 9.4 mL in three hours, and still less juice in a busy session |
| **PRIME or PURGE turns too far: lock, or only warn?** (2026-12-27) | Chosen: "Only warn (Recommended)" | Up to about 0.7 mL, 11 doses, that an animal at the spout could get. The pump is ready again by itself, so rewards go on. Staff don't use PRIME or PURGE on it again until it has been checked |
| **No animal at the spout while the box is open: a rule for staff?** (2026-12-27) | Chosen: "No rule" | If somebody turns the shaft by hand while the pump is off, about 0.065 mL comes with each quarter turn, and the pump can never notice or record it. This text names the risk, but gives no rule |
| **Publishing the changed points of 2026-12-27:** heating times, the test after a lost battery, small movements, the shaft out of place, and the answers of the first round. The second answer on the pump that turns too far came later | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** The draft stays unsigned |
| **Unknown doses while the encoder is run anyway** | Chosen: "Count them, but mark them". **Replaced on 2026-12-27,** see the last rows | **Not the recommended answer.** The daily minimum can look met without any juice for up to 12 hours. Xcon warns before the confirmation and marks the time as unproven |
| **Safeguards in hardware** | Chosen: "Drop the timer too" | **Not the recommended answer** (keep one timer). What stays: fuses, the motor's own current limit, both chips must agree, the power switch. Without the timer about 65 mL a minute could come if both chips fail, until someone switches off or the bottle is empty; with it about 2.5 mL once. **Not said:** without any hardware cut-off a shorted motor transistor can also heat the box. Three faults are needed for it (up to about 85 W). A fuse in each motor phase, one of the "fuses", was added since; below about 12.5 V of battery voltage it may not act |
| **A pump that turns too far: keep trying, or stay off?** (2026-12-27) | Asked first what a person would do to fix it. Then chosen: "Keep trying (Recommended)" | On the spot nobody can fix it. The pump can restart that chip by itself, which may cure it. If not, the only cure is another pump, and that is all a person has to come for |
| **The pump's limits** (2026-12-27) | Typed: "i think we should get rid of the pumpp limits, they are complex and only make things more confusing". Then chosen: "No limit per minute at all" | The limit does one job: if the software asks without stopping, the pump still can't give more than 20 mL a minute. Without it that could be nearly 60 mL a minute |
| **A simple guard instead** (2026-12-27) | Chosen: "Separate watcher program in Xcon" | With the limits gone nothing automatic stops juice over time, at the kiosk and at the chair rig: up to about 60 mL a minute until someone stops it or the bottle is empty, and the kiosk runs with nobody watching |
| **Run anyway** (2026-12-27) | Chosen: "Drop it completely" | "The simplest pump. If any of these parts breaks and stays broken, there is no juice until someone swaps the pump, so you need a spare ready at all times." **It replaces every earlier yes to "run anyway"** |
| **A second port for the status report** (2026-12-27) | Chosen: "Yes, add a second port (Recommended)" | The same report goes straight to the experiment computer, so the watcher at the chair rig needs neither the sync box nor the network |
| **Juice nobody asked for, several faults at once** (2026-12-27) | Chosen: "Yes, accept it (Recommended)" | If several parts fail at the same time, the pump could give up to about 60 mL a minute, where 20 was said before. Xcon's watcher should stop most such cases after about 50 mL. It can't see a stuck PRIME button, or a pump that turns without counting: then it runs until a person, an empty bottle or an empty battery stops it. Told with it: the watcher must work, and have been tested, before the first animal |
| **Fire, first answer** (2026-12-27). **Given on a wrong fact, and replaced by the next row** | Chosen: "Accept, but check first (Recommended)" | **Wrong in the question: "two or more". One part is enough.** Told then: If two or more particular parts inside the box fail at the same time, one part can get hot enough to burn, and a fire can't be ruled out. In most cases the pump notices within about 10 minutes and stops, but not in all. The box is cast aluminium and the batteries sit outside it. **The condition:** how the parts inside would burn is checked during the board's layout, before anything is ordered, and the owner is told the result. **Not done yet** |
| **Fire, asked again with the right fact** (2026-12-27) | Chosen: "Yes, with this fix (Recommended)" | A single broken part on the battery side can get hot enough to burn, and a fire can't be ruled out. The pump can't notice or stop this; if the packs are on, it can also happen while the pump is switched off, and it ends only when the part burns through, a fuse opens, the packs are taken off or they are empty. Told with it: the earlier "two or more parts" was wrong; one cracked capacitor near the battery input is enough, up to about 170 W, calculated; it is rare. **The fix:** capacitors made to resist cracking, away from screws and board edges; the packs off and the supply unplugged when the pump is put away. It makes this rarer, but a fire still can't be ruled out. **The condition:** the check of how the inside would burn includes these parts, and nothing is ordered before the owner has seen the result. **Not done yet.** **Then told, the same day:** 170 W is for one battery; with two full ones about 260 W, up to about 350 W in the worst case, calculated; the rest unchanged; staff could also be limited to one battery. **Chosen: "Yes, accept and publish (Recommended)".** Two packs stay allowed |
| **Publishing the version of 2026-12-27** (text and drawings), once all tests have passed | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** The draft stays unsigned. Told with it: no juice limit in the pump, no "run anyway", a second status port, new tries after 5 seconds and then every 60; a pump that turns too far always waits 60 seconds: up to 3.1 mL too much an hour, and much less juice in busy sessions, until it is swapped |
| **Publishing it with the corrected sentence about fire** (2026-12-27), once the last tests have passed | Chosen: "Yes, publish it (Recommended)" | **Not a signature.** Text and drawings only. The sentence was shown word for word |

**Answered in the sync box's project, as that project reports; to be confirmed with the owner before anything is ordered. The owner's exact words aren't here:**
- The stop from Xcon on its own fiber: yes, and a stop held for 2 s locks the pump.
- The sync box gets a stop of its own: at most 8 pulses, about 0.5 mL, per press of its button. Reviewed there; simulated, not built.
- The sync box's dose dial is **not** read back; the owner prefers to keep the spare fibers. Software compares each press with the number that staff enter.

**Decided by the owner on 2026-12-25 in Xcon's project, as that project reports, for the kiosk only:**
- After any short reward: an alert, then 60 s and until the pump is ready, then it goes on by itself.
- After three short rewards in a row, across all animals: no juice until a named person presses "Pump checked". Rewards given by hand count toward the three; one fully confirmed reward sets them back to 0.
- An alert only, when 5 of the last 20 rewards couldn't be confirmed.
- **Not decided for the chair rig.** There the pump goes on trying.

**Decided by the owner on 2026-12-27 in Xcon's project, as that project reports; the questions' full text isn't here:** the watcher stops at 50 mL in any minute, and amounts per hour and day only warn ("Keep only 50 mL in a minute"); the kiosk gives nothing while the watcher can't see the pump ("No juice while the cable is loose"); the chair rig waits or a named person goes on without it; who may press "go on"; only an alert if the stop fiber is broken ("No, only alert"). All of it stands under "No limit over time".

**Decided for the slow pump, and carried over by the design, not by the owner:** the PURGE button that stays in, "Add a button that stays in (Recommended)".

## Risks the owner has accepted against the recommendation

All these on 2026-12-24; the owner's words are in the table above. The answer of 2026-12-25 on PRIME and PURGE followed the recommendation, and so did number 13, of the same day, and numbers 14 to 16, of 2026-12-27.

1. Full speed from the first session: an animal could spill or choke.
2. A watcher in the first session only: a problem that begins later could be missed.
3. Looking only: a broken tongue, a wrong tube or an empty bottle can go unnoticed. With a wide tube every limit is up to 1.6 times too high: about 16 mL per reward. The protection, as recommended: only one tube type in stock, and its size checked at every change.
4. No limit on a longer-term total in the pump. **Since 2026-12-27 none per minute either:** a sender that keeps asking gets up to about 60 mL a minute until it is stopped or the bottle is empty. **The sync box gets a stop of its own (at most 8 doses per press), as its project reports; not built. It doesn't cover the kiosk, the task program, or an output that fails on.**
5. Up to about 30 mL once, if PRIME is stuck and the counter fails too. (In the present design about 15 mL; without end if the second chip fails as well.)
6. The pump's own sound in the booth: a possible cue.
7. A dose with an unknown result counts as given: the animal may have had slightly less.
8. *No longer applies:* about 21 mL in one minute instead of exactly 20. The limit is gone.
9. Xcon only warns at the daily amount: if nobody reacts, the animal gets more than its amount. Together with number 4, **the warning and a person who reacts are the whole protection against a slow total that is too high.** The watcher stops only from 50 mL a minute on.
10. Every lock may be cleared from Xcon, also after an extra dose, when the animal may have had too much.
11. **No hardware timer: about 65 mL a minute if both chips fail, until somebody switches off or the bottle is empty.** Each chip has its own 3.3 V supply, so one failed regulator no longer takes both. A failure of the chips' common 5 V supply still might.
12. *No longer applies:* "run anyway" with a failed encoder.
13. *No longer applies:* "run anyway" with a broken current reading. What is left of the heating stands under "No juice until the pump is swapped".
14. **A pump that turns a little too far during rewards never locks for it:** up to about 3.1 mL an hour too much, 9.4 mL in three hours, until somebody reacts to the alert. The protection is the alert and a person who reacts.
15. **Several faults at once can give up to about 60 mL a minute that nobody asked for.** The watcher should stop most cases after about 50 mL, but not a stuck PRIME button or a pump that turns without counting: then only a person, an empty bottle or an empty battery does.
16. **A single broken part on the battery side can get hot enough to burn, and a fire can't be ruled out. The pump can't notice or stop this; if the packs are on, it can also happen while the pump is switched off, and it ends only when the part burns through, a fuse opens, the packs are taken off or they are empty.** Accepted with the fix, and on the condition that nothing is ordered before the owner has seen how the parts inside would burn.

The start without a wait after a power cut was also chosen against the recommendation.

## Still open for the owner

1. **The amount of juice per day** for each animal at which Xcon warns.
2. **Who answers the alert,** and who stands in for them.
3. **To confirm:** the answers that the sync box's project reports (above).
4. **To be told, because it is worse than what was said with the questions:**
   - doses that were missing also fill the daily **minimum**, up to about 4 mL an hour;
   - 50 mL a minute, the watcher's amount, lets 1.7 to 2.7 L an hour pass with only a warning;
   - a broken PRIME wire gives up to 60 mL a minute, not 47, until the two fills are used up; **a patient one isn't caught at all: about 21 mL an hour, at most 56 in any hour and 85 in any 4 hours.** "At most 95 mL" was too good;
   - small movements below one dose in 10 minutes only warn: up to about 0.4 mL an hour, until somebody reacts to the alert.
5. *Answered:* the watcher's amount stays at 50 mL in a minute.
   *Answered on 2026-12-27, as the table above says:*
   - **"Yes, accept it (Recommended)":** up to about 60 mL a minute that nobody asked for, without end. The cases behind it: (a) the supply of the pump's fiber ports sags and the reward receiver flickers; (b) lamps flicker into an open reward port that has no cap on; (c) both resistors that hold the request line break, and the line wanders; (d) PRIME stuck and both counters failed, which no longer ends by itself, and which the watcher can't see.
   - **"Yes, with this fix (Recommended)"** (it replaces "Accept, but check first (Recommended)", which was given on a wrong fact): A single broken part on the battery side can get hot enough to burn, and a fire can't be ruled out. The pump can't notice or stop this; if the packs are on, it can also happen while the pump is switched off, and it ends only when the part burns through, a fuse opens, the packs are taken off or they are empty. **Other cases, on the motor's side,** with two or more faults: (a) a failed current reading and a partial short: 90 to 260 W for about 10 minutes, in rare cases longer, and that part is destroyed within seconds; (b) a shorted motor transistor with two more faults: the phase fuses end it within 50 s with a full battery (about 14.8 V and more), within 10 minutes above about 12.5 V, and perhaps never below that; no thermal switch is left. **Still to do: choosing the capacitors, the check during the layout, and showing the owner its result. Nothing is ordered before that.**
6. **When the kiosk may stop or unlock the pump.** The kiosk gets a sender: decided by the owner on 2026-12-26, as the kiosk's project reports; not built. Until it works Xcon can't stop PRIME or clear a lock there, **and no watcher can stop the pump there.**

## Signature

**Not signed.** To be filled in by the owner only, after the open points above are answered and the measurements are done.

| | |
|---|---|
| Name | |
| Date | |
| Text signed (commit) | |
