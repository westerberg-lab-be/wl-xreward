# Sheets 1 and 2: packs, motor rail, small rails

Task 3 of [the schematic plan](../../../docs/superpowers/plans/2026-12-24-fast-schematic.md). **On paper only.** Figures marked [S] are simulated with `../sim/power.py`, [V] read in the maker's sheet, [C] calculated, [A] assumed.

Sheets: `1-packs-motor-rail.kicad_sch`, `2-small-rails.kicad_sch`, under the top sheet `fast.kicad_sch`. Written by `../gen/gen_top.py`; don't edit them by hand.

## Values, and why
| Where | Value | Reason |
|---|---|---|
| Main switch, on | 120 kΩ to the gate, 2 × 220 nF in series from drain to gate | Fills the 2200 µF at about 2 to 3 A; 4.3 A in the worst corner |
| Main switch, off | 4.7 kΩ and a BAT54 past the 120 kΩ | Off in 8 to 14 ms [S]. Without the BAT54: 100 ms |
| Main switch, 2 × 1 µF gate to source | | Without them a pack that snaps on pulls the switch on through the slope capacitors: about 114 A [S] |
| Supply switch | The same with 22 kΩ, no 1 µF | Rail up in 2.6 to 3.7 ms [S] |
| Both, 220 kΩ gate to source | | Switch stays off if the BAT54 is open |
| SMCJ20A at each pack | | **Added.** A pack wired the wrong way round would put −16.8 V on the LTC4414, which takes −14 V. The clamp blows the fuse instead |
| BAT54 from 9 V to its input | | **Added.** The regulator's output may stand only 0.3 V above its input [V] |
| 5 V feedback and reading | 0.1 % resistors | 4.80-5.13 V [C]. With 1 % a good rail could read outside 4.7-5.3 V. The converter must also be corrected with the chip's own reference value |
| 9 V feedback | 120 kΩ / 18 kΩ | 9.1 V, 8.7-9.5 V [C] |

PWR_BTN and SW_GATE carry up to 16.8 V; the button carries 3.6 mA.

## Simulated
ngspice, from KiCad's own netlist. The models are our own fits to the makers' sheets; threshold of the transistors ±0.5 V. Pack 60 mΩ, lead and fuse 15 mΩ and 1 µH [A]. Junction from the sheet's thermal curves.

| Case | Result | Limit |
|---|---|---|
| Main switch on, 10.5-16.8 V, nominal capacitors | at most 2.9 A; 0.33 J; junction +12 K; full after 41 to 99 ms | 8 A, +40 K |
| **The same, worst corner:** slope capacitors −36 %, 2200 µF +20 %, threshold 1 V low (hot) | **4.3 A, +16 K; supply switch 5.3 A, +17 K** | 8 A, +40 K |
| Main switch off, worst corner, capacitors at the gate +10 % | 23 ms, +7.5 K | 50 ms |
| One of the two slope capacitors shorted, at either switch | Switches on and off as before, only slower: supply switch off under 8 A +28 K; 0 V behind it after "off" with 3 A drawn | +40 K, 1 V |
| 3.3 V rising | 500 µs per volt at the fastest; 440 in the worst corner | 30 µs per volt (FRAM) |
| Main switch off under 8 A | off in 8 to 14 ms, +1.5 K | 50 ms |
| Motor rail after the permission | 95 % in 2.6 to 3.7 ms, at most 3.5 A | 10 ms |
| Supply switch, on or off under 8 A | +18 K | +40 K |
| Rail to half, healthy | 325 ms; 261 ms with the capacitor at −20 %, 394 ms at +20 % and the bleeder 1 % high; **552 ms with every error at once** (below) [S, 2026-12-25] | 60 ms to 600 ms, where the firmware acts |
| Motor rail shorted, the supply switch closes into it | **Without a cut it is overloaded:** below | 175 °C |
| A pack snapped on, one slope capacitor shorted, worst corner (independent review) | 29 to 35 A for a moment, +27 K; the pack may cut out for a moment, nothing breaks | 330 A, +40 K |
| Rail to half, 0.1 A leak, capacitor +20 % | 37 ms at 14.4 V, 43 ms at 16.8 V | 60 ms |
| Pack pulled under 8 A, and put back | 3.3 V stays at 3.30, 5 V at 4.95 V; 2200 µF at least 10.4 V | 3.1 V, 4.7 V |
| Fuller pack put back (4 to 6 V higher) | 43 to 55 A for a moment | 330 A, one pulse |
| Pack shorted at its plate | 27 A back through its transistor; 3.3 V stays | 330 A |
| Pack shorted on the board, at the terminal | **320 to 360 A for a few µs: the pack's transistor may be destroyed.** No promise; all supplies stay up | 330 A |
| Pack the wrong way round | −2.6 V at the LTC4414. **Then check the clamp D101 or D102 as well as the fuse:** the fuse needs typically 115 A²s [V], the clamp bears about 166 A²s [C] | −14 V |
| 5 V of the ports or of the status lights shorted | All others stay; 0.68 A at 14.4 V, the regulator's own limit, then its thermal limit | |
| One regulator taken out | The others stay. Without 5 V both 3.3 V go too | |
| 3.3 V above 5 V while all falls | 0.04 V; 3.3 V if 5 V is shorted | 20 V |

`power.py plant` plants 49 faults, at least one per closing test. Each makes its test fail.

**Rail fall: the limit of 600 ms is right, 500 would be too short.** 1 kΩ and 470 µF give 325 ms, whatever the voltage. On top: capacitor +20 % when new and up to +25 % over its life [V], +5 % when warm [A], four ceramics on sheets 3a and 3b +1.4 %, bleeder +2 %, converter 2.4 %, the chip's internal clock 1.75 %. All at once 552 ms. What the limit has to find, a shorted supply switch or an open bleeder, takes seconds or never falls: 600 finds it as surely as 400.

**Motor rail shorted to ground (D107, C117, C118): the supply switch Q104 doesn't stay within its sheet unless the firmware cuts at once** [S, `power.py railshort`; safe operating area and thermal curves of the maker's sheet].

| Full pack, 60 mΩ [A] | Without a cut | Cut when the rail current reads above 10 A |
|---|---|---|
| Short of 1 to 10 mΩ | 142 to 154 A, 740 to 830 W; +223 to +246 K. The sheet allows 840 W for 1 ms, 375 W for 10 ms | 39 to 45 A, +59 to +70 K |
| The same, both packs feeding | 252 A, 1.4 kW, +454 K | 60 A, +89 K |
| Short of 0.2 Ω | 57 A, +64 K | 22 A, +38 K |

- **Allowed: 150 K from a case at 25 °C, 110 K from 65 °C.** So a hard short may destroy Q104 at the first try, long before the test after 50 ms.
- **Nothing in the circuit limits this current** but the pack, its lead and the fuse. The phase limiters lie behind the rail.
- **If Q104 fails, it most likely shorts** [A]: the short then hangs on the pack until the 10 A fuse opens, 8 to 26 ms. The other pack takes over and loses its fuse too. No juice: the motor has no supply, and the pass gates are off. The heat ends with the fuses.
- **Cure, proposed, software only:** in the first 10 ms after the permission the converter's own limit watches `IMOT`, sampled every 0.1 ms. Above 10 A its interrupt takes the permission away. Filling a healthy rail reads at most 5 A. With the 100 nF drawn at `IMOT` that is fast enough; with a cut 2 ms late the test fails.

- **No false alarm** [S, `softshort`]: a healthy start reads at most 5.7 A, with both packs, a plate contact that opens for 0.5 to 5 ms, or a full pack snapped on beside an empty one (truly up to 16 A for a moment). The 100 nF at `IMOT` do that; with 10 nF it fails.

**A soft short, 0.3 to 3 Ω, passes the test after 50 ms** [S, `softshort`]: the rail is only 0.03 to 0.4 V low. Q104 bears it, +6 to +57 K. **The shorted part doesn't:** 32 to 755 W, and below 10 A the pack's fuse never opens.

| Full pack | Rail current | Rail below 2200 µF | Pack lower by | In the short | To half after "off" |
|---|---|---|---|---|---|
| 0.3 Ω | 43 A, reads 20, the most it can | 0.35 V | 3.3 V | 9.6 J in 20 ms, 549 W | 2.9 ms |
| 1 Ω | 15 A | 0.13 V | 1.2 V | 4.2 J, 236 W | 3.2 ms |
| 3 Ω | 5.4 A | 0.04 V | 0.4 V | 1.6 J, 89 W | 3.8 ms |
| 3 Ω, weak pack 10.5 V | 3.3 A | 0.03 V | 0.55 V | 0.6 J, 32 W | 3.5 ms |

**The second reading that confirms the current is the rail's fall,** with "run" off: 2 to 4 ms with a short, at least 195 ms without one (capacitor −20 % and −25 % over its life). It has its own divider and pin, apart from the current reading. The voltages can't confirm it: 0.03 to 0.4 V drown in the 1 % of the dividers, and with two stiff packs the pack falls by only 0.1 to 1 V.

**Is the rail shorted, or is only the current reading broken?** [S, `power.py feel`] With `current` run anyway and a reading that is always high, the cut above can't be used. **One permission of a fixed time doesn't decide it:** a slow switch hardly conducts yet when a fast one is already too hot. At 13.5 V a slow one needs 0.97 ms for 0.5 V on the rail; with a 1 mΩ short and two stiff packs a fast one is at its limit after 0.90 ms. **Permissions that grow do:** the first 0.25 ms, each next one 12 % longer, 20 ms of pause, at most 25. Each is judged by two readings that have nothing to do with the current amplifier:

| Rail reaches 1 V | 10 ms later | 2200 µF sags by 0.15 V | Verdict |
|---|---|---|---|
| Yes | More than half is left | - | **Healthy:** the current reading is wrong |
| Yes | Less than half is left | - | A sign of a short |
| No | Below 0.3 V | Yes, lowest by 2 ms after the permission's end | A sign of a short |
| No | Below 0.3 V | Yes, but lowest later than that | Doesn't count: the contact of a pack opened |
| No | - | No, or the rail is above 0.3 V | The next, longer one. After the last: the switch doesn't close, `supply` |

- **After a sign of a short the same length again. Four signs in a row: `short`.** Anything else in between starts the count afresh; a permission put off or not counted leaves it as it is.
- **A look before each permission:** the 2200 µF is watched through the pause, from 5 ms after the last permission's end. If it falls by more than 0.05 V, the permission is put off to the next slot.
- **20 permissions put off or not counted, together: `supply`.** So a contact that never rests ends after 1 s at most, and the pump tries again later.
- The sag is taken from the mean of three readings, one each 0.1 ms, before the permission, and the lowest such mean up to 4 ms after it.

Tried at 10.5, 13.5 and 16.8 V, healthy and with 1 mΩ also at 12 and 15 V; two stiff packs (40 mΩ each), a weak one (165 mΩ), one of 0.6 Ω; threshold −1 V with slope capacitors −36 %, +0.5 V with +10 % and electrolytics +20 %, the same with the 2200 µF at 80 %; both filters 10 % high. **The right verdict in every case.** "Below 0.3 V" is spare: no case here needs it while the other limits hold. With 0.06 V of sag and one sign instead of four it alone keeps a healthy pump from `short`.

| | Q104 warms by, worst case | Told by |
|---|---|---|
| Healthy | 2.5 K | the rail; the 2200 µF sags by 0.11 V at most (0.6 Ω, 10.5 V) |
| Short of 1 to 10 mΩ | 40 K (110 allowed); up to about 64 K if noise hides the first signs [the reviewer's run, with the mark raised to 0.3 V] | the sag |
| 50 mΩ | 35 K | the sag |
| 0.3 to 3 Ω | 21 K | the rail's fall, or the sag |

**The only pack's contact opens** [S, `power.py loose`]. The small rails draw about 0.25 A from the 2200 µF, 0.11 V each ms.

| Contact | A healthy pump is judged |
|---|---|
| Open for 4 ms at each of the first 8 permissions, from 6 ms before to 2 ms after its start; 2, 3 or 10 ms from its start | healthy, 8 or 9 put off or not counted |
| Open for 1 ms at each of the first 8, for 1.8 ms at the first 2 | healthy, none put off |
| Open for 4 of every 10 ms, or at random for 1 to 6 ms, for good (6 patterns) | `supply`; never `short` |
| At random, and the rail shorted by 1 mΩ, 0.3 or 3 Ω | `supply`; never healthy |

**A look of the permission's own length and 0.3 V alone didn't do:** 18 of 26 cases with an opening contact still ended as `short`, because it opened after the look had ended. The moment of the lowest reading tells the two apart: a short's sag ends with the permission, an open contact's goes on.
**Left:** an opening of about 1.7 to 2.2 ms, at four permissions in a row, beginning with the permission or up to 0.5 ms before it, still ends as `short` [S, also by the reviewer]; at two in a row it doesn't. The pump then tries again by itself. **`supply` from this test, run anyway:** the test is repeated at every arming, and without a healthy verdict the switch stays open.

**A soft short that comes while `current` is run anyway** [S, `power.py sag`; noise, drift and the packs' recovery assumed]. 1 to 3 Ω take 88 to 264 W from full packs. The current reading is out, but the 2200 µF sags with the packs, so its reading is compared **with itself over time;** then the divider's 1 % doesn't count.

- **Reading:** mean over the last 20 ms before a movement begins, or every 0.25 s at rest; at least 40 ms after a movement. The median of the last 32. **So it works between doses too,** and needs no longer pause.
- **Reference:** follows the median, down by 1 mV/s at most, up by 10 mV/s at most.
- **Alarm:** the median is below the reference by more than 1.2 times the sag of the pump's own doses, and by 50 mV at least. The pump then arms anew and times the fall. **The first step of that takes the permission away, which already ends the heat.** If the fall is healthy: new reference, and no new alarm for 60 s.

**The times count from the end of a movement.** Within a run, PRIME or PURGE there is no reading, because the motor doesn't rest. `sag` has single doses only; runs are in `runs`, below. The reviewer's own model comes close to it: 3 Ω found at the latest after 5.8 s with rewards of 1.5 s, 8.7 s with rewards of 4 s, 20 s with 16 s of turning.

| | Sag, short of 3 Ω | 1 Ω | Sag in a dose | Alarm after, at the latest |
|---|---|---|---|---|
| One full pack | 0.43 V | 1.26 V | 0.12 V | 3.8 s |
| Two stiff full packs, 40 mΩ each | 0.13 V | 0.40 V | 0.04 V | 4.0 s |
| Two stiff ones, 10.5 V | 0.09 V | 0.25 V | 0.06 V | 5.3 s |
| One weak pack, 165 mΩ, 10.5 V | 0.56 V | 1.52 V | 0.43 V | 4.0 s |

600 shorts each, with rare doses, with many (240 a minute) and in turns. No false alarm in 1200 simulated hours for each row; each would cost 5 s in the dark.

- **Assumed [A], to be measured on the first pump:** 15 mV rms of noise in one 20 ms mean; a drift of ±50 mV in an hour; a pack that recovers from a load by a third of its resistance in 1 s and by two thirds in 60 s; 25 W from the rail in a dose.
- **What it bears:** noise up to 30 mV rms. **At 35 W in a dose the weak pack's 3 Ω was found after 22 s, with two stiff packs at 10.5 V not at all; at 45 W neither;** the short then takes only about 35 W, less than a dose does.
- **What it doesn't find:** a short that takes less than about 1.2 times a dose's power; one that grows by less than 1 mV/s at the 2200 µF; one during a run, PRIME or PURGE, until it ends. The first two wait for the next arming.
- **A fire still can't be excluded:** 264 W for 4 s are about 1 kJ in one small part.

**The same when the short begins while the motor turns** [S, `power.py runs`; 1, 2 and 3 Ω, the five kinds of pack above, 200 shorts each, the same assumptions; a run takes 0.8 to 1.3 times the usual dose's power [A]]. The motor doesn't rest in a run, so nothing is read there. The rule needs 17 of its 32 readings at rest, about 4 s.

| The short begins in | Found after, latest | Heat in the short until then, at most (1 Ω, 264 W) | If each dose were read (prepared option, below) |
|---|---|---|---|
| Rewards of 1.5 s, one every 5 s | 6.8 s | 1.7 kJ | 4.0 s, 0.9 kJ |
| Rewards of 1.5 s, 0.3 s apart, up to the minute limit | 16 s | 3.8 kJ | 5.8 s, 1.0 kJ |
| Rewards of 4 s, one every 15 s | 8.1 s | 2.0 kJ | 4.5 s, 1.0 kJ |
| Rewards of 4 s, 0.3 s apart, up to the minute limit | 20 s | 5.0 kJ | 6.0 s, 1.0 kJ |
| PRIME or PURGE of 16 s | 20 s | 5.2 kJ | 6.5 s, 1.0 kJ |
| PRIME, 3.5 s dark, PURGE | 36 s | 9.3 kJ | 6.5 s, 1.0 kJ |
| Single doses at the minute limit, one every 0.22 s | 4.1 s | 0.9 kJ | 2.4 s, 0.5 kJ |
| 265 doses in a row with the queue always full, or 255 paced, then one every 8 s | 22 s | 5.8 kJ | 45 s (3 Ω, 10.5 V; median 1.1 s), 1.6 kJ |

No false alarm in 200 simulated hours for each row. The pack's fuse isn't counted; it may open earlier.

**Rows of doses too close for a reading, then PRIME and PURGE** [S, `runs`; the same shorts and packs]. A reading needs 60 ms of rest; at 0.10 to 0.147 s from dose to dose none is counted. The independent review calculated the same without noise: 42, 54 and 72 s. PRIME and PURGE with 15 s each, the longest that the microcontroller lets 240 quarter turns run.

| The short begins with | Found after, latest | Heat, 1 Ω at 264 W |
|---|---|---|
| 274 doses, 0.10 s apart | 31 s | 8.2 kJ |
| 274 doses, 0.14 s apart | 42 s | 11 kJ |
| 274 doses, 0.147 s apart | 44 s | 12 kJ |
| 274 doses at 70.8 ms, PRIME, 3.5 s dark, PURGE | 53 s | 14 kJ |
| The same at 0.14 s | 72 s | 19 kJ |
| **The same at 0.147 s** | **74 s** | **19 kJ** |

**A pack taken off** [S, `power.py packoff`]. The voltage steps down to the other pack. By the voltage alone it can't be told from a short: with stiff packs 0.1 V set the check off in 50 to 90 % of the sessions, 0.2 V always; with weak ones 0.5 V in up to 44 %, 1 V always. **The pack's own reading tells it:** it falls below 7 V within 70 ms, at 0.05 and at 1 V, at rest and in a dose, while a short of 1 Ω leaves even a weak pack at 9 V. **So: a pack reading that goes or comes starts the 32 readings, the reference and the usual sag in a dose afresh.** No false alarm then, from 0.05 to 1 V.
**The price:** the check then needs about 8 s of rest before it can compare again, and a short that is there by then becomes part of the reference. **So the change also forces the test** (arming anew, about 5 s dark) while `current` is run anyway, as 10 minutes without a test do. **At most one in 10 minutes because of packs;** a further change waits until these are over. Changes before or during the test ask for no second one, so a pack that bounces on counts once.

**When a test that is due begins** [K]; the same for the one after a pack's change and for the regular one after 10 minutes:
- **The regular test after 10 minutes:** in the first pause of 10 s; after 60 s of waiting, in the next 90 ms with nothing turning, nothing waiting and no new request.
- **The test after a pack that goes:** in the first such 90 ms at once, counted from the last change at the earliest. A short can take a pack away, so it is looked for at once.
- **The test after a pack that is put on** waits like the regular one. A short can't put a pack on, but it can come seconds after. At once, the test would be over before that short, which then becomes part of the reference: found after up to 658 s if it comes 2 s after the pack, instead of 75 s [S, `packon`, requests without a pause of 10 s; 3 Ω].
- "Nothing waiting" alone isn't enough: at 70.8 ms from pulse to pulse the queue is empty for a few ms again and again within a reward, and the motor rests after 16 doses. With 90 ms no test cut a reward paced at 70.8 ms to 0.173 s.
- **Such 90 ms always come.** The minute limit of 275 doses leaves the motor still for at least 36 s of any 60, in at most 275 pieces: one of them has 130 ms or more [C]. With the limit at its upper bound of 330, 98 ms. So don't make the 90 ms longer.
- **The longest without such 90 ms is 62 s:** 274 doses 0.173 s apart, then PRIME of 15 s. **So a regular test waits 122 s at most** [C]; simulated 121 s, with 270 doses at 0.12 s 106 s, at 0.17 s 120 s [S, `regular`]. The 3.5 s of dark after PRIME always have room for it.
- **What it can cut:** a reward whose pulses are more than about 0.17 s apart. The pump can't tell that from single doses.

| [S, `power.py packon`, `packlost`; the same assumptions] | Result |
|---|---|
| A healthy pump, a pack put on, up to 1 V higher, or lower | No false alarm. One test, also when it bounces for 90 ms |
| A short of 3 Ω 20 s after a pack was put on | Found after 8 s at the latest. Without a look at the pack readings, in some cases not within 15 minutes |
| **A short opens one pack's fuse or protection, the other pack goes on feeding it.** 1 and 3 Ω; the pack goes 0.1 to 60 s after the start; pauses of 10 s come | Found 16 s after the pack went at the latest; up to 5.2 kJ |
| The same, requests never pause for 10 s, six patterns without PRIME | Found 18 s after the pack went at the latest; up to 5.8 kJ |
| The same, five patterns with PRIME after a row | **Found 62 s after the pack went at the latest, 103 s after the short began;** 122 s by calculation. Up to 16 kJ. If this test waited like the regular one: 122 s after the pack went and 166 s after the short began, 43 kJ |
| A healthy pump, a pack that goes in any of these patterns | No reward cut. The test comes within 1 s with single doses and short rewards, 17 s in a row of 265, 60 s with PRIME after the slowest row |
| A short of 3 Ω 2 to 8 s after a pack was put on, requests never pause for 10 s | Found after 75 s at the latest |
| One pack taken off, another put on 5, 20 or 60 s later, healthy | No false alarm. One test, after the first change |
| `power.py regular`: a short that the comparison doesn't see, requests never pause for 10 s | Found by the regular test after 706 s at the latest; by calculation after 722 s. If it takes 264 W, that is about 190 kJ [C] |
| `regular`, healthy, requests never pause for 10 s | 25 to 27 s of dark an hour (0.75 %), 5 s about every 11 minutes. A sender that doesn't watch the light loses 6 to 115 of about 16,000 requests an hour; no reward was cut |
| A contact that comes and goes every 2, 7 or 20 s, for 20 minutes, healthy | Dark for 0.8 % of the time. Without the limit 25 to 75 %: useless. With three tests in 10 minutes 2.5 % |
| A short of 3 Ω while the contact does that | With changes every 2 or 7 s only by the next test: after up to 10 minutes and the wait above, about 50 kJ at 16.8 V. Every 20 s: after 4 s, or after up to 10 minutes with rewards of 4 s |

**The longest times if a named person raises both limits to their fixed bounds,** 330 doses a minute and 260 quarter turns a press (16.2 s) [S]:

| | Today's limits | At the bounds |
|---|---|---|
| Row at 0.147 s, PRIME, 3.5 s dark, PURGE: short found after | 74 s, 19 kJ | 84 s, 22 kJ |
| A pack lost to the short: found after the pack went | 62 s | 73 s |
| The same, after the short began | 103 s; 122 s by calculation | 133 s; 141 s by calculation |
| Heat of that case | 16 kJ | 34 kJ |
| Wait of a regular test | 121 s | 133 s |
| Found by the regular test alone | 706 s; 722 s by calculation | 722 s; 733 s by calculation |

**What stays unfound, then:** a short that begins within about 8 s of rest after a test, or after a change of pack that gets no test of its own, or while a contact keeps coming and going, until the next test: up to 10 minutes and the wait above. **After a swap, one pack off and another on 5 to 60 s later, the one test in 10 minutes goes to the first change** [S, notes of `packon`; 3 Ω]:

| | One test in 10 minutes, as decided | Two, asked for only by packs that go |
|---|---|---|
| A short 3 s after the second pack was put on | found after up to 652 s | the same; no second test is asked for |
| A short 60 s after that, which takes a pack with it | found after up to 553 s | 18 s |
| Dark for a healthy pump with a bad contact | 0.8 % | 1.7 % |

It takes a broken current reading, a swap and a short within 10 minutes of it. "At most about 12 minutes" covers it.
The remaining pack's fuse isn't counted; at 1 Ω it carries about 15 A and may open.

**A prepared option, not built in: read each dose of a run too** [S, the notes of `runs`]. The mean over the last 20 ms of a dose's steps, plus the usual sag in a dose, goes into the same list of 32; reference and limit stay. PRIME and PURGE count as doses. The table above has the times: found after 1 to 2 s in the median and within 7 s, with at most 1.0 kJ. One exception: a 3 Ω short at 10.5 V (36 W) in a row of 255 doses and more took up to 50 s, 1.8 kJ.

| Noise of one reading | False alarms with it | With the rule as it is |
|---|---|---|
| 15 mV [A] | none | none |
| 30 mV | one in 40 hours | none |
| 45 mV | up to 1.7 an hour | up to 0.1 an hour |

Three kinds of pack, rewards of 4 s and PRIME. **It rests on two things nobody has measured:** the noise while the motor turns, and that no run takes more than about 1.3 times the usual power. **Both are measured on the first pump, long runs and PRIME included; only then is it decided.** A false alarm would cut a reward.

**Two capacitors in series at each switch** because one 100 nF that fails short from drain to gate turned the transistor into a heater: about 2.7 V across it, 8 W at 3 A and 17 to 18 W at 6 A, and the switch no longer went off (found by the independent review). Now one short only halves the slope.

**For the firmware, from readings that exist already:** under load, more than about 1 V between the higher pack and VBUS_SENSE, or between VBUS_SENSE and VMOT_SENSE, means a switch that is half on and heats: the warning `switch` (specification, 5.1). Healthy it is below 0.1 V at 6 A.

**The TPS7A45 gives less current at a high voltage across it:** typically 1.9 A up to 7.5 V, 0.7 A at 14 V, 0.4 A at 19 V at 125 °C (its figure 20). **Corrected 2026-12-27:** this text said that the model had it and that all starts and gaps pass with it. That was untrue when written: ngspice read one term of the model otherwise than meant, and the limit stood at 1.0 A, whatever the voltage. Now it follows the sheet, and all starts, gaps and shorts of the small rails pass. `power.py models` tests every limit of every model alone against its sheet; the old mistake is one of its planted faults.

**Shorted is not the same as missing.** A short on **one** 3.3 V pulls 5 V down to 1.9 V within 0.1 ms, and the other 3.3 V with it, below 3.0 V after 0.3 to 0.4 ms: both chips go off, the motor stands. 5 V goes first, so the AND gates are dead before the second chip is. For the bench test "each 3.3 V taken away" open the rail, don't short it.

**Can a rail hang in the limit?** Not with our loads [S]: after a short is taken away at 16.8 V, with the limit 20 % low, a rail comes back with up to 0.38 A of load and hangs at 0.5 V with 0.45 A. The most any 5 V rail carries is 0.17 A.

**The only pack taken off and put back with the button on.** With all three lights on without a break, the worst case, since 2026-12-27. With two lights at 60 mA the 3.3 V held for 119 ms; normal use lies between.
| Off for | 2200 µF | Surge | 3.3 V |
|---|---|---|---|
| 50 ms | 7.9 V | 78 A | stays |
| 78 to 98 ms | about 4 to 2 V | | dips, not to 0 |
| 100 ms and more | under 2 V | 3 A | 0 V, a clean start |

**In between, 3.3 V sags without reaching 0:** gaps of 78 to 98 ms from a full pack, 43 to 62 ms from one at 10.5 V [S], with the capacitors of all sheets and every light on. With less load the window comes later: 119 to 145 and 65 to 90 ms. The FPGA then doesn't get the 200 µs at 0 V its sheet asks for. Looked at and not drawn:
| Cure | Result |
|---|---|
| 100 Ω from 3.3 V to ground | Window 16 instead of 20 ms; bridges 72 instead of 78 ms; 0.11 W |
| 100 Ω from the 2200 µF to ground | Window 19 ms; bridges only 63 ms; 2.8 W for good |
| The 5 V regulator's enable on a divider | It switches on at up to 2.0 V and off anywhere from 0.25 to 0.75 V [V]. Set to be on for certain at 8.5 V, it goes off at 1.1 to 3.2 V: later than 3.3 V fails |
| A voltage detector on that enable | 3.3 V then falls in about 2 ms: the window shrinks and stays. One more part that can keep the pump off |

So the start covers it: **after every start of its own the microcontroller pulls `FPGA_RESTART` once,** which makes the FPGA load itself again whatever its supply did. And staff switch off before they change the only pack.
**When the only pack comes back after about 0.1 s, the motor rail jumps without a permission: to 4.3 V, to about 7.5 V in the worst corner, to 10.6 V with one capacitor shorted too** (the independent review's simulation). Harmless, because the pass gates are off, and no fault: the firmware must not lock or alert on it, at no voltage.

## 60 µF at the FPGA's 3.3 V
[S], with 80 % of the capacitors' value.
- **Stable:** the regulator asks for at least 10 µF with 3 Ω or less; more is allowed, and bypass capacitors at the chips count too [V, TPS7A45, 9.1.1].
- **Starting current:** at most 0.5 A into the capacitors instead of 0.33; the 5 V regulator ahead of it gives about 0.9 A with 12 V across it, 0.14 A of which others draw. The rail rises without a dip, 127 µs per volt at its steepest.
- **When the supply goes, the FPGA's 3.3 V now falls later than the microcontroller's.** That is the right way round: the permissions go first.

## Load on the small rails
| On 5 V | Largest, mA |
|---|---|
| **Ports:** ready light, HFBR-1414 | 86 [C, sheet 7] |
| **Status:** two lights, HFBR-1414, both lit without a break | 171 [C, sheet 7] |
| **Ports:** two receivers | 16 [V] |
| Encoder | 16 [V] |
| 5 V logic with 3.3 V at its inputs | about 15 [C] |
| Sounder's amplifier, small amplifiers | about 6 [A] |
| FPGA, its clock and buffer | about 27 [A] |
| Microcontroller, its clock, memory, buffer | about 27 [A] |
| **Sum** | **about 370 with every light on; in use far less, the status lights are lit in their 0 bits only** |

9 V: about 10 mA, 0.08 W.

### Heat of the 5 V regulators: three of them
Target: the largest load plus 25 %, 16.8 V, 60 °C in the box, junction at most 125 °C, both lights on together. Worst output of 4.80 V; 10 mA for the regulator itself, the sheet's figure at 500 mA. Thermal resistance from the sheet's Table 4: still air, 1 oz copper, 2500 mm² on the back; on top 125 / 1000 / 2500 mm² give 33 / 25 / 23 K/W [V].

| | Load + 25 % | Heat | 125 mm² | 1000 mm² | 2500 mm² |
|---|---|---|---|---|---|
| (a) one regulator, more copper | 288 mA | 3.6 W | 180 °C | 151 °C | **143 °C** |
| (b) chips, logic, encoder | 114 mA | 1.5 W | 111 °C | **99 °C** | 95 °C |
| (b) the first plan: four fiber ports together | 170 mA | 2.2 W | 133 °C | 115 °C | 111 °C |

**As drawn since 2026-12-27, everything at its worst, nothing added** [C, `../gen/check_ports.py`]:

| | Load | Heat | 1000 mm² |
|---|---|---|---|
| `+5V_PORTS`: ready light, both receivers | 102 mA | 1.3 W | **94 °C** |
| `+5V_STATUS`: both status lights stuck on | 171 mA | 2.2 W | **114 °C** |
| All five ports on one regulator | 273 mA | 3.4 W | 145 °C |

**(a) can't do it even with the largest copper in the sheet. Three are drawn:** `+5V` for the chips and all else, `+5V_PORTS` for the ready light and both receivers, `+5V_STATUS` for the two status lights.
- **Why a third (2026-12-27):** with the second status line one regulator for all ports would reach 145 °C if both lines stick on. 12 Ω ahead of it would cool it, but with the rail shorted they would take 15 to 18 W, and the regulator's thermal limit would no longer step in. The third one also keeps a fault at a status light away from the receivers' 5 V.
- **Not from 9 V:** that regulator limits at 220 mA at the least [V], and a shorted status rail would pull down the gates' supply.
- **Nothing reads `+5V_STATUS`.** If it is missing, both status lines go silent, the watcher is blind, and the pump goes on.

**Condition for the layout: each of the three gets at least 1000 mm² on top and 2500 mm² below of its own, and they stand apart;** shared copper would heat both. **For `+5V_STATUS` it is narrow:** the placement trial finds 12.1 cm² on top and 25.9 cm² below, before any track. With 20 cm² below it would reach about 125 °C with both lights stuck on: no figure in the sheet, reckoned with 1 K/W more for each cm² less, as on the top side [A].

- **Sheet 7 shows the states** ([`ports.md`](ports.md)): with +5V gone and the ports' 5 V there, light and status stay dark; the transmitters' transistors bear 5 V at the gate with their own supply missing.
- **Its reading: `V5P_SENSE`, PA4 of the microcontroller,** behind 47 and 2.2 kΩ, both 0.1 % (sheet 6, [`chips.md`](chips.md)). Without +5V_PORTS the light is dark, which the other side sees; the status lines go on; the receivers read "no request, no stop"; the pump keeps `ports` for later.

## One regulator passing its input on
**5 V of the chips at up to 16.8 V** (+5V_PORTS the same way destroys only the ports; a receiver destroyed like that can put its voltage on the reward input of both chips, so sheet 7 has a transistor as clamp there, [`ports.md`](ports.md))
| Part on 5 V | Takes | Then |
|---|---|---|
| Both TPS7A4533 | 20 V | Hold; 3.3 V stays. About 0.6 W each |
| INA180A2 | 6 V | Destroyed; its output can put up to 9 V behind the divider, through 5.5 kΩ, on the microcontroller's pin |
| SN74HCT08, SN74AHCT14, TLV9001, receivers | 7 V | Destroyed |
| Encoder | made for 4.5 to 5.5 V | Destroyed |
| Lights | their series resistor sets the current | About 5 times the current |
| V5_SENSE | | 2.8 V: read, safe for the pin |

Through 1 kΩ then come up to (16.8 − 3.6) V / 1 kΩ = 13 mA per line; the microcontroller's sheet allows 5 mA per pin at most.

**One 3.3 V at 5.1 V**
| Part | Takes |
|---|---|
| Microcontroller | 4.0 V: destroyed, possibly |
| FPGA | 3.75 V: destroyed, possibly |
| FRAM | 5.0 V: just above it |
| Clocks | made for up to 3.6 V |
| SN74LVC541A | 6.5 V: holds |

- **FPGA's rail high:** the microcontroller's 5 V tolerant pins take it while it has its own supply.
- **Microcontroller's rail high:** up to 5.1 V reach the FPGA's inputs, above their 3.75 V. **The 1 kΩ limits the current only where the pin has a clamp, and the FPGA has clamps on its bottom side only.** So on other pins it does not protect the FPGA.

**A clamp on the microcontroller's 3.3 V: no.** With its regulator shorted, 5 V feed the rail with up to about 1.9 A. The clamp would have to stay off at 3.5 V and hold below 4.0 V at 1.9 A, at every temperature. No plain Zener or transient clamp is that sharp; one that is safe against false tripping lets more than 4 V through. A circuit that shorts the rail can do it, but it can trip falsely and then keeps the pump off. The dividers at the FPGA protect the second chip without either risk; the microcontroller itself may be lost.

## Main switch bridged: what stays on
Everything behind it: 9 V, 5 V, both 3.3 V, both chips, the lights, all readings. The pump goes on answering rewards. The motor rail still follows the motor permission. **The power button does nothing.** Text for staff: "The pump doesn't go off: take **both** packs off their plates."
After that the 2200 µF hold the supplies up for about 0.15 s.

## Voltage on every part at 16.8 V
Transistors, diodes and circuits. All capacitors and resistors are in `../gen/check_power.py --table`; the nearest is 16.8 V on the 35 V capacitors, and 60 of 125 mW on the two 4.7 kΩ. The Zeners at the gates conduct there on purpose, at under 1 mA.

| Part | What | V | Limit |
|---|---|---|---|
| D101 | SMCJ20A, stand-off, PACK_A | 16.8 | 20 (stand-off voltage) |
| D102 | SMCJ20A, stand-off, PACK_B | 16.8 | 20 (stand-off voltage) |
| D103 | BAT54, reverse, GATE_MAIN | 16.8 | 30 (reverse voltage) |
| D105 | BAT54, reverse, GATE_SW | 16.8 | 30 (reverse voltage) |
| D107 | SMCJ20A, stand-off, VMOT | 16.8 | 20 (stand-off voltage) |
| Q101 | SQM120P04-04L, drain to source, PACK_A | 16.8 | 40 (abs. max) |
| Q101 | SQM120P04-04L, gate to source, GATE_A | 9 | 20 (abs. max; Zener 12 V, LTC4414 9 V) |
| Q102 | SQM120P04-04L, drain to source, PACK_B | 16.8 | 40 (abs. max) |
| Q102 | SQM120P04-04L, gate to source, GATE_B | 9 | 20 (abs. max; Zener 12 V, LTC4414 9 V) |
| Q103 | SQM120P04-04L, drain to source, VBUS | 16.8 | 40 (abs. max) |
| Q103 | SQM120P04-04L, gate to source, GATE_MAIN | 12.6 | 20 (abs. max; Zener 12 V, LTC4414 9 V) |
| Q104 | SQM120P04-04L, drain to source, VMOT_SW | 16.8 | 40 (abs. max) |
| Q104 | SQM120P04-04L, gate to source, GATE_SW | 12.6 | 20 (abs. max; Zener 12 V, LTC4414 9 V) |
| U101 | LTC4414, VIN, PACK_A | 16.8 | 36 (in use; 40 abs. max) |
| U101, U102 | LTC4414, SENSE, VPACKS | 16.8 | 36 (in use; 40 abs. max) |
| U102 | LTC4414, VIN, PACK_B | 16.8 | 36 (in use; 40 abs. max) |
| U103 | INA180A2, inputs, VMOT_SW | 16.8 | 26 (abs. max) |
| U103 | INA180A2, supply, +5V | 5.13 | 5.5 (in use; 6 abs. max) |
| D201 | BAT54, reverse, VBUS | 16.8 | 30 (reverse voltage) |
| U201, U202, U206 | TPS7A4501, input, VBUS | 16.8 | 20 (abs. max) |
| U201, U202, U206 | TPS7A4501, input to output, VBUS | 16.8 | 20 (abs. max) |
| U201, U202, U206 | TPS7A4501, ~SHDN, VBUS | 16.8 | 20 (abs. max) |
| U203 | TPS7A4901, input, VBUS | 16.8 | 35 (in use; 36 abs. max) |
| U203 | TPS7A4901, EN, VBUS | 16.8 | 35 (in use) |
| U203 | TPS7A4901, output, +9V | 9.5 | 33 (abs. max) |
| U204, U205 | TPS7A4533, input, +5V | 5.13 | 20 (abs. max) |
| U204, U205 | TPS7A4533, ~SHDN, +5V | 5.13 | 20 (abs. max) |

**The rail clamp and the INA180: no change needed.** The clamp alone could let the rail go to 32.4 V, the INA180 takes 26 V. But the supply switch's own body diode leads from the rail back to the 2200 µF, also when it is off. With 117 mJ pushed back at 12 A (both coils at 6.2 A, more than three times the largest inertia at 250 rpm) and a full pack the rail reaches **19.5 V** and the 2200 µF 18.9 V, below the 20 V of the 5 V regulators [S]. Without that diode the clamp holds 23.3 V [S], with a clamp at the top of its tolerance up to about 26.5 V [C]; but a switch that has burnt open feeds no motor either. The independent review found the same: 18.9 V with 0.1 J, 20.8 V with 0.2 J. **So the real limit here is the 20 V of the 5 V regulators, not the 26 V of the INA180,** and 0.14 J is the most that may come back, with capacitors at −20 % (0.16 J give 20.2 V); rotor and coils hold about 0.05 J.
Not taken: a resistor at the INA180's inputs. To hold its current to the 5 mA the sheet allows at 32.4 V it needs 1.3 kΩ, and already 10 Ω cost 0.9 % of the reading [V]. If more room is ever wanted: SMCJ18A, 29.2 V at 51 A, same footprint.
