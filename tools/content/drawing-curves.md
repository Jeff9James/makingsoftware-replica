<!-- chunk 6922.a2e0c2c67d97c47f.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /diagrams/drawing-curves/hero.png | One cubic Bezier, which is the shape the pen tool draws. The curve starts and ends on the black points and only bends towards the blue handles.

If you've ever used a vector drawing tool like Figma or Illustrator, you've probably used Bézier curves without even knowing it - they are what power the pen tool.

Sometimes math is really beautiful. Like staggeringly beautiful. And the math behind Bézier curves is just so wonderfully elegant that I can't help but be in awe of it. It's not terribly complicated either, just using a series of linear {{interpolation|interpolations}} to create an almost infinite amount shapes.

---

Before we dive into drawing complicated curves with Béziers, I thought it would be interesting to take a second to understand something we sort of take for granted as being simple, rounding corners.

### Rounding corners

Even ignoring the fact that screens are made up of square pixels, drawing curves in computer graphics is quite an interesting problem. Typically the way we describe curves is with graphs - that's really all a circle is, a relationship between x and y described by a function where `h,k` are the origin, `r` is the radius and `x,y` is any point on the circle.

::fig /diagrams/drawing-curves/circle.png | A circle is every point at a fixed distance from its centre, which is why a radius is all you need to describe it.

We only store the description of the curve, not every single co-ordinate in the curve, and then the computer can recreate it for any given set of parameters. But how do we use this to round the corners of a rectangle? Well, first we need the radius of the circle, which is what you're setting when you the define the corner radius in CSS or a program like Figma.

::fig /diagrams/drawing-curves/radius.png | The corner radius you type into Figma or CSS is the radius of this circle.

Next we need to find the tangent points of the circle to each of the lines that intersect at the corner point `P`. The
tangent of a circle, is a line that is perpendicular to the diameter at a given point on the circle. 

In our case, we actually already have the tangent lines, which are the edges of our rectangle, and we want to find the points at which
those lines intersect with a circle of a given radius.

::fig /diagrams/drawing-curves/tangent.png | The circle touches both edges at exactly one point each: the tangent points.

To do this, we work out a distance `d` from `P` with this function `d = r / tan(θ / 2)` where `θ` is the internal angle
of the two lines meeting at `P`. For a rectangle, where this angle is 90°, the distance is the same as our radius.

Now we have the two tangent points, we can work out where the center of this circle should be which is just a case of subtracting the radius from one of our points. We know that the center should lie on the angle bisector of `P` so we know which direction the center lies relative to our points.

::fig /diagrams/drawing-curves/distance.png | The tangent point sits d = r / tan(theta/2) back from the corner. At 90 degrees that is just r.

Now we have everything we need to render the arc segment of this circle and effectively round our rectangle.

::fig /diagrams/drawing-curves/bisector.png | Only a centre on the angle bisector is the same distance from both edges, so there is only one place it can go.

The process is that same for a non-rectangular shape, the only difference is that the internal angle `θ` will be different and so we can't just use the radius.

A few years ago a lot of designers on twitter posted images of how to perfectly round the corners of a nested rectangle so that the curves run parallel. I think you can intuitively see how this works now - the radius of the inner circle needs to be equal to the radius of the outer circle minus the distance between the two rectangles.

::fig /diagrams/drawing-curves/arc.png | Rounding a corner, in four steps: the corner, the circle, the tangent points, the arc.

We can also round corners with an ellipse, instead of a circle. Essentially, an ellipse is just a circle that we can scale on the x and y axes separately. The main difference in this case is we have two radii values, `rx` and `ry`, and we calculate the distance for each axis.

::fig /diagrams/drawing-curves/nested.png | Nested corners only run parallel when the inner radius gives up the gap between the two rectangles.

In CSS, we can now also use something called a superellipse, or a Lamè curve, which is a fantastically weird shape. A superellipse is a modified version of an ellipse, where we multiply each axis by an exponent `n` : `(|(x - h) / a|^n + |(y - k) / b|^n) = 1`.

So unlike normal rounding, we have to set both the radius, which we keep the same for both axes, and the exponent. The exponent creates some interesting properties - when it's set to 0 it creates a straight line between the tangent points and when set to infinity it creates a 90° corner at point `P`. Values in between those two basically interpolate a curve from the straight line to square corner, which is why these are often called squircles.

::fig /diagrams/drawing-curves/ellipse.png | An ellipse corner has two radii. The maths is the same, computed once per axis.

We can also set an exponent value less than 1, which has the same effect but in the opposite direction effectively scooping out the shape.You might be wondering why we use infinity here - we don't actually need to. Very large exponent values, 10 or higher, effectively approximate a square so we can just set it to a very high value.

### Bézier curves

Okay, so we can draw curves using graphed functions pretty easily with computers but that's only convenient for cases where the curve we need is easy to graph, like circles, parabolas etc. What if we need to draw an arbitrary curve? To do this we can use an elegant piece of maths known as a Bézier curve and, weirdly, we have French cars to thank for that.

While working at Renault in the 1960s, Pierre Bézier, used them to help him create curves in the bodywork of the cars. He didn't invent the idea, that was technically another French guy called Paul de Casteljau, working at Citroën on similar stuff. Bézier popularised the idea and helped developed the notation, but the algorithm that underpins it all is called de Casteljau's algorithm.

History lesson over, a {{bezier-curve|Bézier curve}} a type of parametric curve defined by a set of control points. It's used anywhere we need to define smooth arbitrary curves, from the pen tool in vector software, to fonts, SVGs, and CAD.

In the simplest form, we have two points in space, `P0` and `P1`, and we want to draw a line between these two points. Imagine doing this by hand on paper with a ruler, you would line the ruler up and draw a line starting a `P0` and ending at `P1`. When a computer does this, we call it {{lerp|linear interpolation, or `lerp`}} for short.

::interactive superellipse

The exponent is the whole trick. At `n = 2` you have an ellipse, at `n = 10` you have all but a square, and below `n = 1` the curve scoops inwards instead of out. CSS exposes it as `corner-shape`; Figma smooths corners with it; Apple has been shipping it in hardware corners for years.

When we lerp between two points we use a function that solves for any point on that line. The way we do this is by
defining a progress value `t` that has a range of `0-1` where `t=0` is the same as `P0` and `t=1` is the same as `P1`.
If we call the point we are trying to solve for `P`, the lerp function looks like this: `P = (1-t) * P0 + t * P1`.

::fig /diagrams/drawing-curves/lerp.png | One number, t, says where you are between two points. Every curve in this chapter is this, nested.

The magic of de Casteljau's algorithm is that we can keep nesting this idea. Say we want a curve that bends, defined by three points: a start, an end, and a control point that pulls the curve towards itself. We lerp between the first pair of points, lerp between the second pair, and then lerp between *those two results*. That's it - a quadratic Bézier curve is just a lerp of lerps.

A cubic Bézier - the one you know from the pen tool - has two control points, and it's a lerp of lerps of lerps. No matter how many points we add, the algorithm never gets more complicated: it's linear interpolation all the way down.

```
        P0 ●
            \
             \    lerp(lerp, lerp)
              ● Q1 ────── ●  ← the curve point at t
             / 
   control  ● P1
             \
              ● Q2
             /
        P2 ●
```

This is genuinely one of my favorite algorithms. There is no trigonometry, no calculus, no clever trick - just the same weighted average applied recursively, and out falls the smooth curve that underpins basically every vector graphic you have ever seen.

And it has lovely practical properties. The curve always starts at the first point and ends at the last, while the control points act like magnets it never quite reaches. The whole curve is guaranteed to stay inside the polygon formed by its points, which makes it predictable to work with. And chaining curves end to end is how we build arbitrary paths - the `C` command in an [SVG path](/chapters/scalable-vector-graphics) is exactly one cubic Bézier.

This is also, not coincidentally, how every letter in every font is drawn. When we look at [how fonts are made](/chapters/how-to-make-a-font), we'll see that glyph outlines are nothing more than long chains of these curves. So the next time you drag a handle in Figma and the curve bends exactly the way you expect, spare a thought for the French car industry. We owe them one.

---

### The weights are the algorithm

Writing the cubic out as a sum is worth doing once, because every property you have ever noticed about Bézier curves falls out of it.

```
B(t) = (1-t)3 * P0  +  3(1-t)2 t * P1  +  3(1-t) t2 * P2  +  t3 * P3
```

Four weights, one for each point, and they always add up to one. At `t = 0` the first weight is 1 and the rest are 0, so the point is exactly `P0`. At `t = 1` it is exactly `P3`. In between the weights slide from the ends towards the middle, and the point is dragged along behind them.

Because the weights are all positive and sum to one, the point is a *weighted average* of the four control points. An average of points can never be outside the shape those points enclose, so the curve is trapped inside the polygon you would get by joining the control points in order. Designers call this the convex hull property; it is the reason you can predict where a curve will go just by looking at its handles.

::fig /diagrams/drawing-curves/hull.png | The curve is always a weighted average of its control points, so it cannot leave the polygon they form.

The weights also explain the asymmetry you feel when you drag a handle. Near `t = 0` the first weight dominates and the others are nearly zero, so `P2` has almost no influence on the start of the curve. Pull a handle and the curve responds most strongly in the half it belongs to. This is not a quirk of the software, it is the polynomial.

::fig /diagrams/drawing-curves/quad.png | A quadratic is the same idea with three points: lerp the first pair, lerp the second pair, lerp those two results.

::fig /diagrams/drawing-curves/cubic.png | A cubic adds one more level. Two intermediate lerps, then two more, then the point on the curve. No trigonometry anywhere.

### T is not distance

The single most common mistake with parametric curves is assuming that `t` measures how far along the curve you are. It does not. `t` measures progress through the *weights*, and the speed at which the point moves depends entirely on where the control points sit.

::fig /diagrams/drawing-curves/speed.png | These dots are evenly spaced in t. Along the curve they bunch up at the ends and spread out in the middle.

This has real consequences. If you animate a dot along a path by stepping `t` in equal increments, it will visibly speed up and slow down. If you set a dash pattern on an SVG path, the browser measures the dashes in distance and has to invert the curve to do it. If you want constant speed, you have to reparameterise by arc length, which means numerically integrating the curve to build a lookup table from distance to `t`. Every motion path in every design tool is doing that under the hood, which is why motion paths have a speed curve separate from the shape.

### Joining curves

One cubic is rarely enough. A glyph outline is dozens of them end to end, and the joins are where the visible mistakes live.

Two curves that meet at a point are *continuous* in position, which is called C0. That is the minimum, and it is not enough: if the incoming and outgoing directions differ, the join is a kink you can see at any zoom. If the handles on either side of the shared point lie on one straight line, the directions match too, and the join is smooth (C1). If the curvature matches as well, it is C2, which is what you need for a curve that is supposed to look like a single sweep.

::fig /diagrams/drawing-curves/chain.png | Left: the handles are not in line, so the join is a corner. Right: the handles are collinear, so the curve carries straight through.

This is exactly what the `S` command in an SVG path does for you: it mirrors the previous control point so you do not have to think about it. And it is why a [glyph](/glossary#glyph) in a font is stored as alternating on-curve and off-curve points, with the off-curve ones placed to keep the joins smooth.

### Where you meet them

::fig /diagrams/drawing-curves/glyph.png | A letter is a closed path of curves. The filled points are on the curve, the rest are controls that pull it into shape.

Every vector format you use is a list of these curves and nothing else. An SVG path is a short string of commands and numbers, and reading it is just reading the construction back:

```
M 40 200
C 140 40 260 340 360 180
S 460 20 560 160
Q 660 320 760 160
L 900 160
Z
```

::fig /diagrams/drawing-curves/path.png | Move, draw, smooth, close. Every path you have ever exported is this, with more numbers.

That path is four segments: a cubic, a smooth cubic, a quadratic and a line, closed back to the start. Nothing in it is a pixel. When the browser draws it, it [rasterises](/chapters/rasterisation-and-anti-aliasing) those curves into the pixel grid, which is a separate problem with its own chapter, and when a [font](/chapters/how-to-make-a-font) renders a letter it does the same thing with [hinting](/glossary#hinting) on top.

If you want to read further in this direction, [Scalable Vector Graphics](/chapters/scalable-vector-graphics) is where the file format lives, and [How to make a font](/chapters/how-to-make-a-font) is where the same curves have to survive being drawn at eleven pixels tall.

### Try it

The widget below is the algorithm, running. Drag the two blue control points and watch the curve; slide `t` and watch the three levels of lerp collapse to a single point.

::interactive bezier

The pink point is the point on the curve at `t`. The cyan and purple segments are the lerps that produced it: one level for the quadratic, two for the cubic. Nothing is drawn from a formula; the whole curve is the set of results you get by sliding `t` from 0 to 1 and keeping every point.

Change a control point and the shape changes, but the construction never does. That is the whole reason this algorithm is in every drawing program ever written: it is trivial to implement, it is numerically stable, and it degrades gracefully. Subdivide a curve and you get two smaller curves that are exactly the same shape. Clip it, chop it, animate it, and the same four points are all you need.
