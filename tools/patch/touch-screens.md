@@ There are so many absolutely bonkers pieces of technology
::dg stack | The layers of a modern touch screen. The sensor sits between the cover glass and the display.

@@ The one thing capacitive and resistive touch screens have in common
::dg ito | Indium Tin Oxide is a rare material that is both electrically conductive and nearly transparent.

@@ But knowing that a touch happened is only half the problem
::dg divider | A resistive layer is a voltage divider. The voltage at the touch point tells you how far across it is.
::dg xy | The controller measures x on one layer, then switches roles and measures y on the other.

@@ A capacitive touch screen takes a completely different approach
::dg grid | Rows and columns of transparent electrodes. Every crossing is a small capacitor.

@@ When your finger approaches an intersection it steals a little of the field
::dg mutual | With nothing nearby, the field lines couple the drive electrode to the sense electrode.

@@ The charge stored at that intersection drops by a fraction of a picofarad
::dg mutual2 | A finger absorbs part of the field, so less signal reaches the sense electrode.

@@ The grid arrangement is what makes multi-touch possible
::dg ghost | Early self-capacitance screens sensed each row and column separately, which produced ghost points with two fingers. Mutual capacitance reads every crossing individually.
::dg scan | The controller drives one row at a time and reads every column, then builds a full frame.

@@ That centroid is where the accuracy comes from
::dg heat | Raw readings form a smooth blob. The weighted centre gives sub-electrode precision.

@@ My favourite of these is that your phone is quietly guessing
::dg gestures | Gestures are patterns in how touch points move over time.
::dg fatfinger | A fingertip covers several targets, so the system weighs the likely intended one.
::dg latency | The full path from your finger to the changed pixel. Every stage adds delay.

@@ The history is older than the iPhone by four decades
::dg timeline | Touch screens existed for decades before they became pleasant to use.

@@ An active stylus changes the problem completely
::dg stylus | An active stylus sends its own signal, so the panel can listen for the pen and ignore the hand.

@@ On-cell and in-cell sensors put the touch electrodes inside the display
::dg incell | Where the sensor lives: a separate sheet, deposited on the glass, or built into the display.

@@ Palm rejection is worth understanding because it looks like intelligence
::dg palm | A fingertip and a palm look different in the raw grid: one small blob against one large flat one.

@@ Then there is the question of what happens when the screen is wet
::dg wet | Water couples rows to columns, so a film of it reads as one huge contact and the touch is thrown away.

