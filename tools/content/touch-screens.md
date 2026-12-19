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
