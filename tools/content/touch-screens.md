<!-- chunk 7112.3639f11ed9190db4.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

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

## Capacitive touch screens

A capacitive touch screen takes a completely different approach: instead of waiting for you to physically connect two layers, it senses the electrical disturbance your finger causes just by being near the glass.

::fig /diagrams/touch-screens/grid.png | Rows and columns of transparent electrodes. Every crossing is a small capacitor.

### How the capacitor reads a finger

A capacitor is two conductors separated by an insulator, and it stores charge in the electric field between them. At each crossing, one electrode is driven with a signal and the other one listens. How much of that signal arrives depends on how strongly the field couples the two.

::fig /diagrams/touch-screens/mutual.png | With nothing nearby, the field lines couple the drive electrode to the sense electrode.

Bring a finger close and it intercepts some of that field and drains it to ground through your body. Less signal reaches the sense electrode. The change is a few percent at most, and the controller chip is built to measure exactly that.

::fig /diagrams/touch-screens/mutual2.png | A finger absorbs part of the field, so less signal reaches the sense electrode.

This works because your body is a big bag of salty water, which makes you a decent conductor. The screen is covered with a grid of transparent electrodes - our friend Indium Tin Oxide again - etched into rows and columns. Wherever a row and column cross, they form a tiny capacitor, storing a small electric charge.

When your finger gets close to one of these intersections, it steals a little of that charge, because you provide a path to ground. The change is minuscule, but measurable. The controller chip scans the grid thousands of times per second, watching for intersections whose charge dipped, and reports those as touches.

```
        row electrodes
      ┌──┬──┬──┬──┬──┐
      │  │  │  │  │  │
      ├──┼──┼──┼──┼──┤  column
      │  │  │▓▓│  │  │  electrodes
      ├──┼──┼▓▼┼──┼──┤   (same layer,
      │  │  │▓▓│  │  │    etched to
      └──┴──┴──┴──┴──┘    not touch)
            ▲ finger pulls charge
            from this intersection
```

The grid arrangement is what makes multi-touch possible. A resistive screen measures one voltage for the whole surface, but a capacitive screen has thousands of independent little sensors, so it can track five fingers, a palm, and a thumb all at once - and, crucially, *ignore* the palm while you're using the thumb. The pinch-to-zoom gesture that made the first iPhone feel like magic is just the controller watching two intersections drift apart.

::fig /diagrams/touch-screens/ghost.png | Early self-capacitance screens sensed each row and column separately, which produced ghost points with two fingers. Mutual capacitance reads every crossing individually.
::fig /diagrams/touch-screens/scan.png | The controller drives one row at a time and reads every column, then builds a full frame.

### Finding the finger

A fingertip is much larger than the gap between electrodes, so it affects several crossings at once. The controller doesn't pick the single strongest one. It computes a weighted average of the readings around the peak, a **centroid**, and that gives a position far more precise than the grid spacing.

::fig /diagrams/touch-screens/heat.png | Raw readings form a smooth blob. The weighted centre gives sub-electrode precision.

The controller also has to throw away noise. The charger, the display and even your cheek on a phone call all inject electrical interference. Firmware filters it, rejects palms and large contact areas, and tracks each finger from frame to frame so that it keeps the same identity as it moves.

There are other nice side effects. Because nothing needs to bend, the layers can be laminated directly onto the display with no air gap, which is why modern phone screens look like the pixels are painted on the glass. And because no pressure is needed, the lightest tap registers, which is why they feel so responsive.

The trade-off is that the screen needs a conductor to work. This is why a capacitive screen ignores your fingernail, your plastic stylus, and your winter gloves - none of them carry charge away. It's also why "touchscreen gloves" have conductive thread woven into the fingertips: they're basically grounding your finger through the fabric.

## From coordinates to clicks

Of course, a stream of coordinates is not yet a user interface. The rest is software: the operating system turns raw touches into gestures - tap, drag, flick, pinch - by tracking how the points move over time, and applies a pile of clever tricks on top.

My favorite of these is that your phone is quietly guessing what you *meant* to touch. The fat-finger problem is real: your fingertip covers dozens of on-screen targets at once. So the system weights its guess by what's nearby - a button beats empty space, and the keyboard predicts which letter you probably wanted next and invisibly stretches its target area. When your phone seems to read your mind while you type, this is why.

::fig /diagrams/touch-screens/gestures.png | Gestures are patterns in how touch points move over time.
::fig /diagrams/touch-screens/fatfinger.png | A fingertip covers several targets, so the system weighs the likely intended one.
::fig /diagrams/touch-screens/latency.png | The full path from your finger to the changed pixel. Every stage adds delay.

### Why latency matters

The whole trip from touch to updated pixel takes somewhere between 20 and 70 milliseconds on most phones. Under about 100 milliseconds a response feels instant. Below 20 it feels like the screen is physically attached to your finger. Faster scan rates, predictive algorithms that guess where your finger will be next frame, and higher refresh displays are all attempts to push that number down.

::fig /diagrams/touch-screens/timeline.png | Touch screens existed for decades before they became pleasant to use.

So the next time you absent-mindedly flick through a feed, spare a thought for the thousands of tiny capacitors being robbed of their charge, thousands of times a second, by a bag of salty water you happen to be carrying around.

---

## What the sensor is actually made of

Dan's sketch of the stack is the right mental model, and it is worth taking one layer at a time, because every compromise in a touch screen comes from one of them.

The top layer is chemically strengthened glass, usually about half a millimetre thick. It is not part of the sensing at all. It is there so that the thing you are poking thousands of times a day is not the thing doing the sensing. Below it sits an optically clear adhesive, then the sensor, then the display, and on an LCD a backlight under everything.

The sensor itself is a film of [indium tin oxide](/glossary#indium-tin-oxide) patterned into rows and columns. ITO is the only material that has ever been good enough at both jobs at once: it conducts well enough to carry a measurable charge, and it is transparent enough to sit in front of the pixels without visibly dimming them. It is not perfect at either. A typical film transmits about 90% of visible light, so a touch layer costs you roughly a tenth of your brightness, and its sheet resistance is orders of magnitude worse than copper, which is why the controller has to work with tiny signals and long, thin electrodes.

This is the trade that shaped every phone you have used. You can have a conductive layer, or you can have a clear one. You cannot really have both, so you get a compromise and then you design the electronics around how bad the compromise is. If you want to see how much of the light actually survives the trip to your eye, [how a screen works](/chapters/how-a-screen-works) covers the display side, and [color spaces](/chapters/color-spaces-models-and-gamuts) covers what happens to the colour once it gets there.

## Self versus mutual capacitance

There are two ways to sense a finger with a grid, and the difference between them is the reason multi-touch works.

**Self capacitance** measures each row and each column on its own, against ground. Your finger adds capacitance to whichever row and whichever column it is nearest, so the controller finds one row peak and one column peak and reports their intersection. With one finger that is accurate and cheap. With two fingers you get two row peaks and two column peaks, which is four intersections, and the controller has no way to tell which two are real. The extra two are called ghost points, and early touch screens had a habit of inventing touches in the space between your fingers.

**Mutual capacitance** measures every crossing individually. One electrode is driven with a signal, the electrode that crosses it listens, and the amount of signal that arrives depends on the electric field between them. A finger near that crossing steals part of the field, so the reading drops. Every crossing is an independent sensor, so ten fingers are ten readings and there is nothing to disambiguate.

This is why the iPhone's touch screen felt different. It was not only that capacitive sensing needed no pressure, it was that a mutual-capacitance grid could resolve several fingers at once and therefore support gestures at all. A pinch is two fingers moving relative to each other, which a sensing scheme that invents ghosts cannot report.

## A frame, in time

A touch sensor does not report a finger. It reports a picture of the whole grid, many times a second, and everything downstream is built on those frames.

The controller drives one row at a time and reads every column, then moves to the next row. A twelve-by-eight grid is a simplification; a phone has something closer to thirty rows and twenty columns, and each crossing has to be charged, settled and measured. A full frame takes somewhere between five and ten milliseconds, which puts the sensor at 100 to 200 frames per second.

That rate is not arbitrary. It has to be faster than the display, or the input would lag behind the picture by more than a frame. A 60 Hz display refreshes every 16.7 ms, a 120 Hz display every 8.3 ms, and a sensor running at 120 Hz is only just keeping up. This is one of the reasons high refresh rate phones feel so much better than their spec sheet suggests: the whole pipeline, sensor included, has to move faster.

The delay budget adds up quickly. Eight milliseconds to scan, a few more for the controller firmware to filter and centroid, a few for the operating system to route the event, then the app has to react and the compositor has to draw and the display has to refresh. Fifty milliseconds from finger to changed pixel is a good phone. Above a hundred, drawing on the glass starts to feel like writing with a wet brush.

## Finding the finger

A fingertip is about nine millimetres across, which is several times the spacing between electrodes. So a touch never lands on one crossing. It lands on a blob, with a peak somewhere near the middle and readings falling off in every direction.

::interactive grid

The controller does not pick the strongest crossing. It computes a weighted average of the readings around the peak, a **centroid**, which places the touch between electrodes and gives a position far finer than the grid spacing. That is how a sensor with four millimetre pitch reports a position to a fraction of a millimetre, and it is why a cheap grid can still feel precise.

The same blob is how the system knows how hard you are pressing on a screen that has no pressure sensor at all: a bigger contact area means a flatter finger, which correlates with a firmer press. It is a guess, not a measurement, but it is a good enough guess that a lot of interfaces rely on it.

## Noise, palms and water

The signal the controller is looking for is a change of a few percent on a capacitor that holds almost nothing, in a device that also contains a switching display, a radio transmitter and a battery charger. Everything is trying to corrupt the measurement.

Chargers are the classic offender. A cheap charger injects mains hum through your body, and because your body is the thing doing the touching, that hum arrives as a slow oscillation across the whole grid. The firmware cancels it by scanning at a rate that is not harmonically related to the noise, and by subtracting a running baseline so that a constant offset is ignored.

Palms are the other problem. A phone held in one hand has a large area of skin resting on the edge of the screen at all times, and a tablet being drawn on has a whole wrist on it. The controller flags contact areas above a threshold as palms and ignores them, and the software rejects touches that arrive in implausible places while a stylus is in use. Rain is worse than either: water on glass is conductive, moves, and looks like dozens of small fingers. Which is why phones that advertise wet-screen support are doing real work in firmware, not marketing.

## Pens

A stylus is the same problem with a much better signal. A passive stylus is just a conductive rod with a rounded tip: the screen sees a small, precise blob and reports a small, precise touch. That is enough to draw, but it cannot tell the screen how hard you are pressing or how you are holding it.

An active stylus carries a battery and a circuit, and instead of being sensed, it transmits. It drives its own signal into the sensor, coded so the controller can tell it apart from a finger, and it modulates that signal with pressure, tilt and button state. The screen becomes a receiver, and the pen becomes a tiny radio.

That is how a drawing app knows to make a line thicker when you press harder, and how it knows to lay down a broad wash when you tilt the pen flat. It is also how the screen can ignore your palm completely while the pen is in range: the pen is transmitting, so the controller knows exactly which readings to trust.

## Where the sensor lives

For years the sensor was a separate sheet laminated on top of the display, which is called out-cell. It works, and it costs you brightness, thickness and money.

On-cell moves the sensor onto the display's cover glass. In-cell builds the electrodes into the display itself, sharing layers with the pixel circuit. Every phone that feels impossibly thin is using one of the last two, because the alternative is another sheet of glass and another layer of adhesive between your finger and the picture.

::fig /diagrams/touch-screens/incell.png | Out-cell, on-cell and in-cell. The closer the sensor gets to the pixels, the thinner and brighter the panel, and the harder it is to build.

In-cell has a cost that is easy to miss: the display is now switching voltages next to the thing trying to measure a few percent of a picofarad, at the same time, in the same layers. Most of the firmware in a modern touch controller exists to separate those two jobs.

::fig /diagrams/touch-screens/stylus.png | An active stylus transmits its own coded signal, which the sensor receives instead of sensing.

## What the screen still cannot feel

A touch screen knows where you are, how many of you there are, how fast you are moving, and roughly how hard you are pressing. It does not know what the surface feels like, because it is glass, and it cannot push back.

Haptics are the workaround: a linear resonant actuator or a piezoelectric element that shakes the glass at the moment of a press. It is a lie, but it is a good one, and it is why a well-tuned phone gives you the sensation of a physical button that is not there.

Everything else is inference. A flick is a velocity estimate. A long press is a timer. A double tap is a timing window. The screen reports capacitance, and the software builds a world on top of it, which is the same trick every layer of a computer plays: measure something small and physical, then spend the rest of the stack turning it into meaning.
