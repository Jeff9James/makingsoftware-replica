@@ There are so many absolutely bonkers pieces of technology
::dg stack | The layers of a modern touch screen. The sensor sits between the cover glass and the display.

@@ The one thing capacitive and resistive touch screens have in common
::dg ito | Indium Tin Oxide is a rare material that is both electrically conductive and nearly transparent.

@@ But knowing that a touch happened is only half the problem
::dg divider | A resistive layer is a voltage divider. The voltage at the touch point tells you how far across it is.
::dg xy | The controller measures x on one layer, then switches roles and measures y on the other.

@@ A capacitive touch screen takes a completely different approach
::dg grid | Rows and columns of transparent electrodes. Every crossing is a small capacitor.

### How the capacitor reads a finger

A capacitor is two conductors separated by an insulator, and it stores charge in the electric field between them. At each crossing, one electrode is driven with a signal and the other one listens. How much of that signal arrives depends on how strongly the field couples the two.

::dg mutual | With nothing nearby, the field lines couple the drive electrode to the sense electrode.

Bring a finger close and it intercepts some of that field and drains it to ground through your body. Less signal reaches the sense electrode. The change is a few percent at most, and the controller chip is built to measure exactly that.

::dg mutual2 | A finger absorbs part of the field, so less signal reaches the sense electrode.

@@ The grid arrangement is what makes multi-touch possible
::dg ghost | Early self-capacitance screens sensed each row and column separately, which produced ghost points with two fingers. Mutual capacitance reads every crossing individually.
::dg scan | The controller drives one row at a time and reads every column, then builds a full frame.

### Finding the finger

A fingertip is much larger than the gap between electrodes, so it affects several crossings at once. The controller doesn't pick the single strongest one. It computes a weighted average of the readings around the peak, a **centroid**, and that gives a position far more precise than the grid spacing.

::dg heat | Raw readings form a smooth blob. The weighted centre gives sub-electrode precision.

The controller also has to throw away noise. The charger, the display and even your cheek on a phone call all inject electrical interference. Firmware filters it, rejects palms and large contact areas, and tracks each finger from frame to frame so that it keeps the same identity as it moves.

@@ My favorite of these is that your phone is quietly guessing
::dg gestures | Gestures are patterns in how touch points move over time.
::dg fatfinger | A fingertip covers several targets, so the system weighs the likely intended one.
::dg latency | The full path from your finger to the changed pixel. Every stage adds delay.

### Why latency matters

The whole trip from touch to updated pixel takes somewhere between 20 and 70 milliseconds on most phones. Under about 100 milliseconds a response feels instant. Below 20 it feels like the screen is physically attached to your finger. Faster scan rates, predictive algorithms that guess where your finger will be next frame, and higher refresh displays are all attempts to push that number down.

::dg timeline | Touch screens existed for decades before they became pleasant to use.
