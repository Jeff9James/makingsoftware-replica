<!-- chunk 7112.3639f11ed9190db4.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /pixels-and-color/touch-screens/hero.png | A cross section of a touch screen display | 2400x1042

There are so many absolutely bonkers pieces of technology compressed into a smartphone that I think if you truly understood everything happening in your phone, it would drive you slightly mad. A small example of that is the touch screen.

::fig /diagrams/touch-screens/stack.png | The layers of a modern touch screen. The sensor sits between the cover glass and the display.

It's not super complicated to understand—just a bunch of layers of transparent {{electrode|electrodes}}—but the fact that a screen can be both a high-resolution display and a high-resolution input device at the same time is pretty wild.

---

If you remember stabbing your finger into an ATM screen to try to get it to work, then you, like me, are old enough to remember an era where touch screens sucked.
Probably the biggest innovation of the first iPhone is that it had a touch screen that for the very first time wasn't completely awful to use. In fact, it was actually a joy to use—super responsive and precise with multi-touch gestures like pinch to zoom.

A big part of that is that it was one of the first phones to use a capacitive touch screen, rather than a resistive one. Technically, I think that honor belongs to the LG Prada, which is not a phone that history particularly remembers otherwise. You might be forgiven for thinking that resistive touch displays must, therefore, have been invented first, but that's not true.

It's another case of the superior technology being invented too early, leaving us to use the spongy and clumsy resistive displays for decades.

### Resistive touch screens

As you can tell, I'm not a great fan of this technology but let's put my personal vendetta aside for a second and talk about how they work.

The one thing capacitive and resistive touch screens have in common is something called {{indium-tin-oxide|Indium Tin Oxide}}, which is a transparent conductive material. Being transparent is super important because it allows us to put thin layers of conductive material above the display.

::fig /diagrams/touch-screens/ito.png | Indium Tin Oxide is a rare material that is both electrically conductive and nearly transparent.

In a resistive display, there are two conductive layers, each coated with something like Indium Tin Oxide, which is resistive in nature. The top layer is made of something flexible while the bottom layer is rigid, and they are separated by small spacers placed every few millimeters that keep them from touching.

::fig /pixels-and-color/touch-screens/resistive-display.png | Resistive displays require pressure to bend the flexible top layer into contact | 2400x818

While the screen is powered on, a voltage is applied to the bottom layer. When you touch the screen, you force these two layers to touch and create a closed circuit. This is why you have to actively apply pressure when you interact with them, to make sure that the two layers touch and the circuit completes.

::fig /pixels-and-color/touch-screens/resistive-circuit.png | Applying pressure causes the layers to touch and a circuit to complete. | 2400x454

But knowing that a touch happened is only half the problem. We also need to know *where*. This is where the resistive part comes in: each layer acts like a voltage divider. A voltage is applied across the bottom layer, left to right, so the voltage at any point on it corresponds to the horizontal position. When the layers touch, the top layer picks up that voltage, and the controller measures it to get the x coordinate. Then the roles flip: a voltage is applied across the top layer, top to bottom, and the bottom layer reads it back to get the y coordinate.

::fig /diagrams/touch-screens/divider.png | A resistive layer is a voltage divider. The voltage at the touch point tells you how far across it is.
::fig /diagrams/touch-screens/xy.png | The controller measures x on one layer, then switches roles and measures y on the other.

Do this hundreds of times per second and you have a stream of coordinates. It's simple, cheap, and works with anything that can press - a finger, a stylus, a gloved hand, a credit card corner.

It's also terrible. The flexible top layer makes the whole screen feel spongy, the two layers and the air gap between them scatter light and wash out the display, and because it needs pressure, dragging feels like work. Worst of all, it can fundamentally only detect one touch point at a time. Two fingers pressing at once just average out to a phantom touch somewhere in the middle.

The resistive panel has more engineering inside it than its reputation suggests, and the versions differ in ways that matter. The simplest is four-wire, where the two layers each carry a pair of bus bars on opposite edges and the controller alternates between driving one layer and reading the other. It is cheap and it works, and it has a flaw that shows up in the field, which is that the top layer is the one being flexed millions of times, so its conductive coating cracks and the panel develops dead spots near the bus bars.

The five-wire version fixes that by putting all four bus bars on the bottom layer, which never flexes, and using the top layer only as a probe that senses the voltage at the point of contact. The controller measures the top layer four times to get x and y and to check that the contact is real. It costs one more wire and a more complicated measurement, and it is why industrial panels and point-of-sale terminals, which get prodded far more than a phone ever did, used five-wire rather than four.

The voltage divider maths is simple enough to do by hand. Drive the bottom layer with five volts across its width, and a contact halfway along sits at two and a half volts, so the reading is a direct fraction of the position. Drive the top layer with five volts across its height and read the same way for the other axis. A ten-bit analogue to digital converter over a hundred-millimetre-wide panel gives a resolution of about a tenth of a millimetre, which is better than a fingertip needs and about what a stylus on a signature pad needs to look like handwriting.

Resistive panels survive for reasons that have nothing to do with feel. They work with a gloved hand, a pen, a fingernail or a credit card corner, because they only care about pressure. They draw almost no power, since nothing is driven when nothing is touching. They are cheap, because the whole panel is two coated sheets and a spacer dot pattern. And they keep working when the display behind them is a cheap LCD with a noisy backlight, because the measurement is a DC voltage rather than a tiny capacitance. That combination is why your car's dashboard, a hospital monitor and a factory control panel still have them, long after every phone abandoned them.

The honest comparison is that a resistive screen is a pressure sensor with a display behind it, and a capacitive screen is an electric field sensor with a display behind it. The first answers a question about force, the second answers a question about proximity, and every difference in feel follows from that.

## Capacitive touch screens

A capacitive touch screen takes a completely different approach. Instead of waiting for you to physically connect two layers, it senses the electrical disturbance your finger causes just by being near the glass. There is no moving part, no spacer dot pattern and no pressure involved, which is why the surface can be a single sheet of glass and why the display underneath it never has to bend.

::fig /diagrams/touch-screens/grid.png | Rows and columns of transparent electrodes. Every crossing is a small capacitor.

This works because your body is a bag of salty water, which makes you a decent conductor, and a conductor near a charged plate changes how much charge that plate can hold. The screen carries a grid of transparent electrodes, our friend indium tin oxide again, etched so that rows run one way and columns run the other. Wherever a row crosses a column there is a small amount of capacitance between them, and the controller measures that capacitance thousands of times a second.

When your finger approaches an intersection it steals a little of the field, because you provide a path to ground through your body and the air around you. The charge stored at that intersection drops by a fraction of a picofarad, against the hundreds of picofarads the panel holds overall. The whole engineering problem of a touch screen is measuring that fraction reliably while a display switches volts underneath it.

::fig /diagrams/touch-screens/mutual.png | With nothing nearby, the field lines couple the drive electrode to the sense electrode.

::fig /diagrams/touch-screens/mutual2.png | A finger absorbs part of the field, so less signal reaches the sense electrode.

A capacitor is two conductors separated by an insulator, and it stores charge in the electric field between them. At each crossing, one electrode is driven with a signal and the other one listens. How much of that signal arrives depends on how strongly the field couples the two, and that coupling is what a finger is able to disturb.

Bring a finger close and it intercepts some of that field and drains it to ground through your body, so less signal reaches the sense electrode. The change is a few per cent at most, and the controller chip is built to measure exactly that. Everything else in the panel, from the electrode geometry to the shielding, exists to keep that few per cent from being buried in noise.

There are two ways to make the measurement, and they behave differently. Self capacitance measures each row and each column on its own against ground, which gives a strong signal and is easy to build. It cannot tell two fingers apart when they are diagonal from each other, because it only knows that row four and column seven are both touched somewhere. Mutual capacitance drives one row and reads one column, measuring the capacitance at a single intersection, which gives a weaker signal and needs more scanning but resolves every intersection independently. A phone that can tell which of your two thumbs is which is using mutual capacitance, and a cheap panel that reports a phantom touch between two fingers is using self capacitance and guessing.

The grid arrangement is what makes multi-touch possible. A resistive screen measures one voltage for the whole surface, so two fingers average into a single point in the middle. A capacitive screen has thousands of independent intersections, so it can track five fingers, a palm and a thumb at once, and it can ignore the palm while you are using the thumb.

::fig /diagrams/touch-screens/ghost.png | Early self-capacitance screens sensed each row and column separately, which produced ghost points with two fingers. Mutual capacitance reads every crossing individually.
::fig /diagrams/touch-screens/scan.png | The controller drives one row at a time and reads every column, then builds a full frame.

Palm rejection is worth understanding because it looks like intelligence and is mostly geometry. The controller knows the size of each contact patch, the shape of it, and how it changes over a few frames. A fingertip is a small round blob with a sharp edge. A palm is a large flat blob that arrives with several contacts at once and barely moves. Throwing away the large flat one is a classification problem, and the reason it fails on some phones is that the classifier is tuned for a hand holding the phone rather than a hand resting on it.

::fig /diagrams/touch-screens/palm.png | A fingertip and a palm look different in the raw grid: one small blob against one large flat one.

## What the controller has to work out

A touch panel does not report fingers. It reports a grid of capacitance values, and everything above that is inference. The first step is to find local minima in that grid, which gives candidate contacts. The second is to compute a centroid over the pixels around each one, so the reported position is sub-pixel rather than snapped to an intersection.

That centroid is where the accuracy comes from. A panel with four-millimetre electrode pitch can report a position accurate to well under a millimetre, because the shape of the dip across several intersections carries more information than the pitch of the grid. It is the same trick a star tracker uses when it measures a star to a fraction of a pixel. It is also why a finger on a modern phone feels like it lands exactly where you meant it to.

::fig /diagrams/touch-screens/heat.png | Raw readings form a smooth blob. The weighted centre gives sub-electrode precision.

Then comes tracking. The controller keeps a list of contacts from the previous frame and matches them to the new one, which sounds trivial until two fingers cross and the assignment becomes ambiguous. Every touch stack has a rule for that case, usually something about velocity continuity, and every touch stack occasionally gets it wrong in a way that makes a photo rotate when you meant to pinch.

From the tracked contacts come the gestures. A pinch is two contacts whose distance is changing, and a rotate is two contacts whose angle is changing. A scroll is one contact moving, and a fling is a scroll whose velocity at liftoff is above a threshold. None of that is in the panel. It is all in software above the driver, which is why the same hardware can feel different on two phones with different gesture recognisers.

Latency is the number that decides whether a touch screen feels good, and it is a sum of small delays. The panel scan takes a few milliseconds, the controller's filtering takes a few more, the digitizer hands the event to the operating system, the system runs hit testing, the app draws a frame, and the display refreshes. On a phone that adds up to something between forty and eighty milliseconds, and the reason a stylus on a tablet feels better than a finger is that the whole chain has been shortened for it.

The other number is the scan rate. A panel scanned sixty times a second can report a finger position every sixteen milliseconds, which is fine for a button and marginal for drawing a line. Panels in phones that advertise a fast touch response scan at one hundred and twenty or two hundred and forty times a second, and the improvement is not about accuracy. It is about the delay between your finger moving and the line appearing under it.

Noise is the constant enemy, because a display is a large piece of glass with a switching power supply behind it. The display's own refresh couples into the sensor, so the controller synchronises its scans to the display's blanking interval and the two subsystems negotiate a timing that keeps them from talking over each other. This is why a badly shielded replacement screen can have a dead strip, and why some phones behave worse while charging, since a noisy charger changes the ground reference the whole measurement depends on.

## Where the layers go

A modern touch screen is a stack, and the order of the stack is the design. At the top is cover glass, often chemically strengthened, and under it an optically clear adhesive that has to be index-matched to the glass or you see a haze. Then the sensor, which in older designs was a separate film of indium tin oxide on a plastic substrate and in modern designs is deposited directly on the display's encapsulation layer.

That last change is the interesting one. On-cell and in-cell sensors put the touch electrodes inside the display rather than on a film above it. That removes a layer and an air gap, and it improves brightness and contrast because there is one less interface for light to reflect from. It also makes the display and the touch sensor share a substrate, which is why the noise problem gets harder as panels get thinner.

::fig /diagrams/touch-screens/incell.png | Where the sensor lives: a separate sheet, deposited on the glass, or built into the display.

The transmitter and receiver lines are usually diamond shaped rather than square, because a diamond tiles the plane with a shape whose edges are not parallel to the neighbouring row. That reduces the parasitic capacitance between lines that are not supposed to be coupled. The visual artefact of a sensor grid, if you can see it at all, is a faint pattern of dots under a bright light at an angle, which is the metal mesh showing through.

An active stylus changes the problem completely. Instead of sensing a passive finger, the panel switches into a mode where it transmits a beacon and the pen answers with its own signal, timed to the panel's scan. That gives the pen's position with far more precision, gives pressure and tilt from sensors in the pen, and lets the panel reject your palm entirely because the pen is the only thing it is listening for. The cost is a pen with a battery or a capacitor in it, and a panel that has to alternate between finger mode and pen mode many times a second.

::fig /diagrams/touch-screens/stylus.png | An active stylus sends its own signal, so the panel can listen for the pen and ignore the hand.

Then there is the question of what happens when the screen is wet. Water on glass is conductive, so a film of it couples the rows and columns together and looks like a very large, very flat finger. Controllers handle this by looking at the shape of the contact and rejecting anything too large and too uniform, which is why a phone with a wet screen sometimes refuses to work at all rather than working badly. It is a good example of the general rule in this chapter, which is that the sensing is easy and the deciding is hard.

::fig /diagrams/touch-screens/wet.png | Water couples rows to columns, so a film of it reads as one huge contact and the touch is thrown away.

The history is older than the iPhone by four decades, and it explains why the technology was sitting there waiting. The first capacitive touch screen was built by E.A. Johnson at the Royal Radar Establishment in 1965, for air traffic control, and it was a grid of transparent conductors on glass that reported a single touch. It worked, it was reliable, and it was expensive, which is why the world spent the next thirty years prodding resistive panels at cash machines while the better idea sat in a lab.

::fig /diagrams/touch-screens/timeline.png | Touch screens existed for decades before they became pleasant to use.

Projected capacitance, which is the version that reads through a sheet of glass rather than needing a finger on a bare conductor, was developed commercially by a company called FingerWorks in the late nineties. Apple bought FingerWorks in 2005, and the multi-touch gesture vocabulary that shipped on the first iPhone in 2007 came out of that acquisition. The hardware was not magic. The reason it felt like magic was that the software finally had a sensor good enough to build gestures on.

Indium tin oxide is the material that makes all of this possible and it is also the reason touch panels are expensive. Indium is about as common as silver in the earth's crust, which is to say rare, and most of the supply comes as a by-product of zinc mining. The oxide is transparent because its band gap is wide enough to let visible light through, and conductive because it is doped to carry electrons, and those two properties rarely live in the same material. Alternatives exist, including silver nanowire meshes, metal grids fine enough to be invisible, and conductive polymers, and they show up in cheap panels and flexible displays where indium's cost and brittleness matter more than its performance.

A flexible panel needs a different answer again, because indium tin oxide cracks when you bend it. A folding phone's touch sensor is usually a metal mesh on a colourless polyimide substrate. The mesh pitch is small enough that the eye cannot resolve it, and the lines are thin enough that they do not show as a grid under bright light. The trade is that a metal mesh has more parasitic capacitance than an oxide film, which makes the controller's job harder and the power budget worse.

The display underneath the sensor matters more than people expect, and it is why the same touch technology feels different on different screens. A liquid crystal display has a backlight, a polariser, a liquid crystal layer and a colour filter, and the sensor sits above all of it with an air gap or an adhesive layer. An OLED display emits its own light, which removes the backlight and one polariser, so the stack gets thinner and the sensor can be deposited on the encapsulation glass. A thinner stack puts the finger closer to the electrodes, which means a stronger signal, which is part of why OLED phones tend to have better touch response than the LCD phones they replaced.

Force sensing is the other axis, and it has been tried several times under different names. The idea is to measure not just where the finger is but how hard it is pressing. That can come from a strain gauge behind the display, a capacitive measurement of the gap between the cover glass and the sensor, or a small array of pressure-sensitive resistors. Apple shipped it as 3D Touch and removed it four years later, which tells you something about the economics. The hardware worked. Almost no interface knew what to do with it, and the cost and thickness were paid on every phone for a feature used by a handful of apps.

Hover is the opposite problem, which is detecting a finger before it lands. A mutual capacitance panel can be tuned to report contacts a few millimetres above the glass, which is what Samsung's air gestures used. It costs signal-to-noise ratio on every real touch, because the threshold has to be set low enough to catch the faint approach. Most phones keep the threshold high and ignore hover, because a missed hover is invisible and a phantom touch is not.

Glove mode is a good illustration of how the whole system trades against itself. A glove adds a millimetre or two of leather or wool between the finger and the glass, which reduces the coupling by an order of magnitude, so the controller has to raise its gain and lower its threshold. That makes it more sensitive to noise and more likely to report phantom contacts, so glove mode usually comes with a slower scan and a larger contact size requirement. It works, and it is worse than not wearing gloves, which is the honest summary of most of these modes.

Calibration is the last unglamorous piece. Every panel is slightly different, because the electrodes are printed with tolerances and the display behind them is not perfectly flat, so the controller stores a baseline capacitance map at manufacture and subtracts it at runtime. That baseline drifts with temperature and with age, so it is updated continuously while the panel is idle. That is why a phone that has been in a hot car sometimes behaves strangely for a minute after it wakes up.

The last thing to say about touch screens is that the interesting engineering has moved off the panel and into the software that interprets it. A modern phone does not just report coordinates. It models the hand and predicts where the finger is going. It decides whether a touch is a tap or the start of a scroll, and it hands the app a stream of events that has already been smoothed, filtered and classified. The glass and the indium tin oxide are the part you can explain with a cross-section diagram. The part that makes a phone feel good in your hand is a stack of statistical guesses. It is the same stack that makes it feel wrong when a case, a glove or a wet finger changes the numbers underneath it.

The controller is a small chip with a harder job than it looks, and its architecture explains most of the panel's behaviour. Each intersection is measured by a charge amplifier that converts a tiny change in capacitance into a voltage. An analogue to digital converter then reads that voltage with enough resolution to see a fraction of a picofarad against a background of hundreds. The chip scans row by row, integrates several samples per intersection to beat down noise, and runs the whole grid at a rate that is a direct trade against power.

That trade is why a phone's touch controller has modes. In a pocket, with the screen off, it scans slowly and looks for any contact at all, which costs microwatts. When a touch appears it wakes the system, and once the display is on it scans fast and filters hard. The difference between a phone that lasts a day and one that does not is often not the screen brightness but how well that state machine avoids scanning a full grid at full rate when nothing is happening.

Above the driver sits the input pipeline, and this is where the numbers that matter to a person are set. Touch slop is the distance a finger has to move before a press becomes a drag, usually around eight to ten density-independent pixels, and it exists because fingers wobble. Without it, every tap would arrive as a one-pixel drag and every list would scroll a few pixels when you meant to open something. The double-tap window, the long-press delay and the fling velocity threshold are all constants of the same kind, tuned by feel rather than derived.

The coordinate spaces are worth knowing because they are where bugs live. The panel reports raw coordinates in its own space. The driver maps those to the display's space with a calibration matrix that accounts for the panel being slightly rotated or scaled against the pixels. The window manager maps that to a window, and the app maps that to its own view hierarchy. Five transforms, and a mistake in any one of them produces a touch that lands somewhere plausible but wrong, which is the hardest kind of bug to notice in testing.

Hit testing is the last transform, and it is where the invisible rules live. A tap goes to the deepest view that contains the point and is willing to receive it. A scroll gesture goes to the nearest scrollable ancestor, which is why dragging on a button inside a list scrolls the list. A press that moves outside the original view still belongs to that view until the finger lifts, which is why you can slide off a button to cancel it. None of that is in the hardware and all of it is in the gesture handling every framework reimplements.

Haptics are the part that makes a flat piece of glass feel like it has buttons, and the reason they work is a quirk of perception. Your sense of touch is slower than your sense of sight, so a tap that produces a click in your hand within about twenty milliseconds reads as one event, even though the visual feedback arrives later. A linear resonant actuator can produce that click in ten, and the entire feel of a modern phone's keyboard is a piece of glass with no travel at all plus a vibration timed to the frame.

There is one more piece of the puzzle that is invisible until it is missing, which is palm rejection on a tablet you are drawing on. A pen resting on the screen and a palm resting on the screen produce the same kind of capacitance change, and the only way to tell them apart is to know that the pen is transmitting. That is why a tablet with an active stylus can ignore a hand lying flat on the glass while the same hand on a phone would register as five separate touches.

The pattern across all of it is the same one the rest of this site keeps coming back to. The sensor is a simple physical effect, the electronics are a careful measurement of a small number, and the product is a stack of decisions about what those numbers probably mean. A touch screen is not a device that knows where your finger is. It is a device that makes a very good guess, several hundred times a second, and hides the guessing so well that you never think about it until the guess is wrong.

Manufacturing is the part nobody writes about, and it explains a lot of the cost. A sensor grid is a sheet of patterned conductor with a few thousand crossings, and a single short between a row and a column makes an entire row and column unusable. Panels are tested before assembly, and the controller's firmware carries a map of dead crossings that it interpolates around. That is why a phone that has taken a knock sometimes keeps working with a slightly less responsive band across the screen. The panel does not heal. It just stops believing one part of itself.

The same logic applies to the display under the sensor. A dead pixel is a manufacturing defect that the panel can hide, because a neighbouring pixel can borrow its signal, and a dead touch crossing is handled the same way. Both are examples of a general habit in consumer electronics, which is to ship a part that is imperfect and put the correction in software where it can be updated after the fact.

What made the first iPhone feel different was therefore not one component. It was a capacitive panel with mutual capacitance and a controller fast enough to scan the grid at video rate. It was also a processor that could run gesture recognition without dropping frames, and an interface designed around fingers rather than a stylus. Take away any one of those and the same hardware feels like the resistive screens it replaced. That is the real lesson of the touch screen, and it is the same lesson as the rest of this site. The interesting engineering is never the sensor on its own. It is the agreement between the sensor, the maths above it, and the thing a person is trying to do.

The sensor has to be invisible, and that is a separate engineering problem from being touch sensitive. A grid of metal lines over a display produces moire patterns where the grid pitch beats against the pixel pitch, and it produces visible specks where the lines catch a reflection. The fix is to make the lines thinner than the eye can resolve at reading distance. The grid is also angled slightly against the pixel grid, so the beat pattern moves out of the visible range. And the material's refractive index is matched to the glass around it, so the lines stop catching the light. None of that shows up in a specification, and all of it is why a cheap panel looks slightly grey under a lamp while a good one looks like nothing is there.

What the operating system exposes to an app is a filtered version of all this. A modern platform hands over pointer events with a position, a pressure estimate, a contact size and a timestamp. It also hands over coalesced events for every sample since the last frame, and a predicted event for where the finger will be at the next refresh. Apps that draw ink use the coalesced ones, because a stylus sampled at two hundred and forty hertz produces four samples per frame and throwing three of them away makes the line look like a polygon. Apps that just move a button ignore all of it and take the latest position.

Accessibility is the last thing the stack has to answer for, and it changes the numbers. A touch target has to be at least forty-four points on iOS and forty-eight density-independent pixels on Android, not because fingers are that big but because the reported position has error and the user's aim has more. Someone with a tremor needs a bigger target than that, which is why switch access and voice control exist as alternatives to touching the screen at all. The panel can resolve a tenth of a millimetre, and the interface above it deliberately ignores most of that precision, because a target you can hit reliably beats a target you can only hit when you are paying attention.

My favourite of these is that your phone is quietly guessing about you all the time. It guesses whether the thing on the glass is a finger or a cheek, and whether the two contacts are a pinch or a scroll. It guesses whether a fast movement is a flick you meant or a slip you did not. All of that happens in the few milliseconds between your finger landing and the frame appearing. When it guesses right you never notice. When it guesses wrong you blame the phone, and you are right to, because the guess is the product.

::fig /diagrams/touch-screens/gestures.png | Gestures are patterns in how touch points move over time.
::fig /diagrams/touch-screens/fatfinger.png | A fingertip covers several targets, so the system weighs the likely intended one.
::fig /diagrams/touch-screens/latency.png | The full path from your finger to the changed pixel. Every stage adds delay.
