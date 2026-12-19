<!-- chunk 6922.a2e0c2c67d97c47f.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /diagrams/drawing-curves/hero.png | One cubic Bezier, which is the shape the pen tool draws. The curve starts and ends on the black points and only bends towards the blue handles.

If you've ever used a vector drawing tool like Figma or Illustrator, you've probably used Bézier curves without even knowing it - they are what power the pen tool. Sometimes math is really beautiful. Like staggeringly beautiful. And the math behind Bézier curves is just so wonderfully elegant that I can't help but be in awe of it. It's not terribly complicated either, just using a series of linear {{interpolation|interpolations}} to create an almost infinite amount shapes.

---

Before we dive into drawing complicated curves with Béziers, I thought it would be interesting to take a second to understand something we sort of take for granted as being simple, rounding corners.

## Rounding corners

Even ignoring the fact that screens are made up of square pixels, drawing curves in computer graphics is quite an interesting problem. Typically we describe curves with graphs, and that is really all a circle is. It is a relationship between x and y described by a function, where `h,k` are the origin, `r` is the radius and `x,y` is any point on the circle.

::fig /diagrams/drawing-curves/circle.png | A circle is every point at a fixed distance from its centre, which is why a radius is all you need to describe it.

We only store the description of the curve, not every single co-ordinate in the curve, and then the computer can recreate it for any given set of parameters. The next question is how to use this to round the corners of a rectangle. Well, first we need the radius of the circle, which is what you're setting when you the define the corner radius in CSS or a program like Figma.

::fig /diagrams/drawing-curves/radius.png | The corner radius you type into Figma or CSS is the radius of this circle.

Next we need to find the tangent points of the circle to each of the lines that intersect at the corner point `P`. The
tangent of a circle, is a line that is perpendicular to the diameter at a given point on the circle. In our case, we actually already have the tangent lines, which are the edges of our rectangle, and we want to find the points at which
those lines intersect with a circle of a given radius.

::fig /diagrams/drawing-curves/tangent.png | The circle touches both edges at exactly one point each: the tangent points.

To do this, we work out a distance `d` from `P` with this function `d = r / tan(θ / 2)` where `θ` is the internal angle
of the two lines meeting at `P`. For a rectangle, where this angle is 90°, the distance is the same as our radius. Now we have the two tangent points, we can work out where the center of this circle should be which is just a case of subtracting the radius from one of our points. We know that the center should lie on the angle bisector of `P` so we know which direction the center lies relative to our points.

::fig /diagrams/drawing-curves/distance.png | The tangent point sits d = r / tan(theta/2) back from the corner. At 90 degrees that is just r.

Now we have everything we need to render the arc segment of this circle and effectively round our rectangle. The arcs meet the trimmed lines tangentially, which is why the corner looks continuous rather than assembled. Get the trim wrong by a fraction of a degree and the seam is visible at any zoom. Get it right and the corner reads as one shape, which is the whole point of the operation.

::fig /diagrams/drawing-curves/bisector.png | Only a centre on the angle bisector is the same distance from both edges, so there is only one place it can go.

The process is that same for a non-rectangular shape, and the only difference is that the internal angle `θ` will be different, so we cannot just use the radius. The general case therefore needs the angle between the two edges at the corner, and that angle is what decides how far back each edge has to be trimmed. It is also what makes a rounded triangle look wrong when the radius is applied without it.

A few years ago a lot of designers on twitter posted images of how to perfectly round the corners of a nested rectangle so that the curves run parallel. I think you can intuitively see how this works now - the radius of the inner circle needs to be equal to the radius of the outer circle minus the distance between the two rectangles.

::fig /diagrams/drawing-curves/arc.png | Rounding a corner, in four steps: the corner, the circle, the tangent points, the arc.

We can also round corners with an ellipse, instead of a circle. Essentially, an ellipse is just a circle that we can scale on the x and y axes separately. The main difference in this case is we have two radii values, `rx` and `ry`, and we calculate the distance for each axis. An elliptical corner is what a design tool offers when you unlock the radius, and it is why a card can be wider than it is tall and still look deliberate.

::fig /diagrams/drawing-curves/nested.png | Nested corners only run parallel when the inner radius gives up the gap between the two rectangles.

In CSS, we can now also use something called a superellipse, or a Lamè curve, which is a fantastically weird shape. A superellipse is a modified version of an ellipse, where we multiply each axis by an exponent `n` : `(|(x - h) / a|^n + |(y - k) / b|^n) = 1`. The shape is the one Apple made famous on app icons, because a superellipse turns a corner more gradually than a circle and reads as softer at small sizes.

So unlike normal rounding, we have to set both the radius, which we keep the same for both axes, and the exponent. The exponent creates some interesting properties - when it's set to 0 it creates a straight line between the tangent points and when set to infinity it creates a 90° corner at point `P`. Values in between those two basically interpolate a curve from the straight line to square corner, which is why these are often called squircles.

::fig /diagrams/drawing-curves/ellipse.png | An ellipse corner has two radii. The maths is the same, computed once per axis.

We can also set an exponent value less than 1, which has the same effect but in the opposite direction effectively scooping out the shape.You might be wondering why we use infinity here - we don't actually need to. Very large exponent values, 10 or higher, effectively approximate a square so we can just set it to a very high value.

## Bézier curves

So we can draw curves using graphed functions easily enough with computers. That is only convenient when the curve we need is easy to graph, like circles and parabolas. An arbitrary curve is a different problem. To do this we can use an elegant piece of maths known as a Bézier curve and, weirdly, we have French cars to thank for that.

While working at Renault in the 1960s, Pierre Bézier, used them to help him create curves in the bodywork of the cars. He didn't invent the idea, that was technically another French guy called Paul de Casteljau, working at Citroën on similar stuff. Bézier popularised the idea and helped developed the notation, but the algorithm that underpins it all is called de Casteljau's algorithm. History lesson over, a {{bezier-curve|Bézier curve}} a type of parametric curve defined by a set of control points. It's used anywhere we need to define smooth arbitrary curves, from the pen tool in vector software, to fonts, SVGs, and CAD.

In the simplest form, we have two points in space, `P0` and `P1`, and we want to draw a line between these two points. Imagine doing this by hand on paper with a ruler, you would line the ruler up and draw a line starting a `P0` and ending at `P1`. When a computer does this, we call it {{lerp|linear interpolation, or `lerp`}} for short.

::interactive superellipse

The exponent is the whole trick. At `n = 2` you have an ellipse, at `n = 10` you have all but a square, and below `n = 1` the curve scoops inwards instead of out. CSS exposes it as `corner-shape`; Figma smooths corners with it; Apple has been shipping it in hardware corners for years. That single number is why a squircle looks like a rounded square rather than a circle pushed into a box.

When we lerp between two points we use a function that solves for any point on that line. The way we do this is by
defining a progress value `t` that has a range of `0-1` where `t=0` is the same as `P0` and `t=1` is the same as `P1`.
If we call the point we are trying to solve for `P`, the lerp function looks like this: `P = (1-t)  P0 + t  P1`.

::fig /diagrams/drawing-curves/lerp.png | One number, t, says where you are between two points. Every curve in this chapter is this, nested.

The magic of de Casteljau's algorithm is that we can keep nesting this idea. Say we want a curve that bends, defined by three points: a start, an end, and a control point that pulls the curve towards itself. We lerp between the first pair of points, lerp between the second pair, and then lerp between those two results. That's it - a quadratic Bézier curve is just a lerp of lerps. A cubic Bézier - the one you know from the pen tool - has two control points, and it's a lerp of lerps of lerps. No matter how many points we add, the algorithm never gets more complicated: it's linear interpolation all the way down.

```
        P0 o
            \
             \    lerp(lerp, lerp)
              o Q1 ------ o  <- the curve point at t
             / 
   control  o P1
             \
              o Q2
             /
        P2 o
```

This is genuinely one of my favorite algorithms. There is no trigonometry, no calculus, no clever trick - just the same weighted average applied recursively, and out falls the smooth curve that underpins basically every vector graphic you have ever seen. It is also why the algorithm is easy to explain in a diagram: every step is a line between two points you can draw.

And it has lovely practical properties. The curve always starts at the first point and ends at the last, while the control points act like magnets it never quite reaches. The whole curve is guaranteed to stay inside the polygon formed by its points, which makes it predictable to work with. And chaining curves end to end is how we build arbitrary paths - the `C` command in an [SVG path](/chapters/scalable-vector-graphics) is exactly one cubic Bézier.

This is also, not coincidentally, how every letter in every font is drawn. When we look at [how fonts are made](/chapters/how-to-make-a-font), we'll see that glyph outlines are nothing more than long chains of these curves. So the next time you drag a handle in Figma and the curve bends exactly the way you expect, spare a thought for the French car industry. We owe them one.

---

## The weights are the algorithm

Writing the cubic out as a sum is worth doing once, because every property you have ever noticed about Bézier curves falls out of it. The coefficients are the Bernstein polynomials, and their symmetry is what makes the curve behave the same way from either end. The weights also sum to one, which is why the curve never leaves the box its control points describe.

```
B(t) = (1-t)3  P0  +  3(1-t)2 t  P1  +  3(1-t) t2  P2  +  t3  P3
```

Four weights, one for each point, and they always add up to one. At `t = 0` the first weight is 1 and the rest are 0, so the point is exactly `P0`. At `t = 1` it is exactly `P3`. In between the weights slide from the ends towards the middle, and the point is dragged along behind them.

Because the weights are all positive and sum to one, the point is a weighted average of the four control points. An average of points can never be outside the shape those points enclose, so the curve is trapped inside the polygon you would get by joining the control points in order. Designers call this the convex hull property; it is the reason you can predict where a curve will go just by looking at its handles.

::fig /diagrams/drawing-curves/hull.png | The curve is always a weighted average of its control points, so it cannot leave the polygon they form.

The weights also explain the asymmetry you feel when you drag a handle. Near `t = 0` the first weight dominates and the others are nearly zero, so `P2` has almost no influence on the start of the curve. Pull a handle and the curve responds most strongly in the half it belongs to. This is not a quirk of the software, it is the polynomial.

::fig /diagrams/drawing-curves/quad.png | A quadratic is the same idea with three points: lerp the first pair, lerp the second pair, lerp those two results.

::fig /diagrams/drawing-curves/cubic.png | A cubic adds one more level. Two intermediate lerps, then two more, then the point on the curve. No trigonometry anywhere.

The single most common mistake with parametric curves is assuming that `t` measures how far along the curve you are. It does not. `t` measures progress through the weights, and the speed at which the point moves depends entirely on where the control points sit. That is why a dot moving at constant t speeds up and slows down, and why the fix is an arc-length table rather than a different curve.

::fig /diagrams/drawing-curves/speed.png | These dots are evenly spaced in t. Along the curve they bunch up at the ends and spread out in the middle.

This has real consequences. If you animate a dot along a path by stepping `t` in equal increments, it will visibly speed up and slow down. If you set a dash pattern on an SVG path, the browser measures the dashes in distance and has to invert the curve to do it. If you want constant speed, you have to reparameterise by arc length, which means numerically integrating the curve to build a lookup table from distance to `t`. Every motion path in every design tool is doing that under the hood, which is why motion paths have a speed curve separate from the shape. One cubic is rarely enough. A glyph outline is dozens of them end to end, and the joins are where the visible mistakes live.

Two curves that meet at a point are continuous in position, which is called C0. That is the minimum, and it is not enough: if the incoming and outgoing directions differ, the join is a kink you can see at any zoom. If the handles on either side of the shared point lie on one straight line, the directions match too, and the join is smooth (C1). If the curvature matches as well, it is C2, which is what you need for a curve that is supposed to look like a single sweep.

::fig /diagrams/drawing-curves/chain.png | Left: the handles are not in line, so the join is a corner. Right: the handles are collinear, so the curve carries straight through.

This is exactly what the `S` command in an SVG path does for you: it mirrors the previous control point so you do not have to think about it. And it is why a [glyph](/glossary#glyph) in a font is stored as alternating on-curve and off-curve points, with the off-curve ones placed to keep the joins smooth. The shorthand exists because the smooth join is the common case, and writing the mirrored handle by hand is the sort of arithmetic a person gets wrong.

The circle is the easy case because it has a closed form. Every point on it is a fixed distance from the centre, so drawing one is a matter of walking an angle and computing a sine and cosine. Almost nothing else in a drawing tool has a closed form, which is why the rest of this chapter is about the curve that does not need one.

::fig /diagrams/drawing-curves/fourcubics.png | A circle drawn as four cubic segments, which is what every vector format does. | 2400x760

A rectangle with rounded corners is really four straight lines and four quarter circles, and the drawing tool builds it by trimming the lines back by the radius and joining the ends with arcs. That is why the radius cannot be larger than half the shorter side. Once it is, the arcs overlap and the shape has to decide what to do, and different tools make different choices, which is why a card with a very large radius looks different in Figma, CSS and Illustrator.

A Bezier curve is defined by control points, and the reason it is the standard is that it is easy to evaluate, easy to split, easy to join and easy to bound. Those four properties matter more than any aesthetic, and a curve family that has three of them and not the fourth tends not to survive in a drawing tool.

The cubic has four points: a start, an end and two handles. The curve starts at the first point heading towards the second, and ends at the last point arriving from the third. The handles are not on the curve, which is the part that confuses everyone at first. They are directions and distances, and moving one changes the shape without the curve ever passing through it.

De Casteljau's algorithm is the clearest way to evaluate one, and it is nothing but repeated linear interpolation. Take the three lines between the four points, and put a point at the same fraction along each. That gives three points. Take the two lines between those and put a point at the same fraction along each. That gives two points. Take the line between those two and put a point at the same fraction, and that is the point on the curve. Do it for every fraction between zero and one and you have the curve.

::fig /diagrams/drawing-curves/decasteljau.png | Three levels of interpolation, and the last one lands on the curve. | 2400x900

The algorithm is worth knowing because it explains three things at once. It explains why the curve is smooth, since every step is a linear interpolation and linear interpolations do not introduce corners. It explains why the curve stays inside the shape formed by its control points, since every interpolated point is between two points that were already inside. And it explains how to split a curve, since the intermediate points from one evaluation are exactly the control points of the two halves.

The polynomial form is what the hardware actually evaluates. The same curve is written as a weighted sum of the four control points, where the weights are the Bernstein polynomials, and the weights for a given fraction sum to one. That is the form a shader uses, because it is four multiplies and three adds rather than six interpolations, and it is the form the SVG specification describes.

::fig /diagrams/drawing-curves/bernstein.png | The four Bernstein weights over the whole curve. They sum to one at every t. | 2400x800

Quadratic curves have three points and are what a TrueType font uses for its outlines. Cubic curves have four and are what PostScript, SVG and every modern design tool uses. The reason the cubic won is that a quadratic cannot represent an S shape with a single segment, so a font needs more segments to describe a letter and a designer needs more clicks to draw a curve.

::fig /diagrams/drawing-curves/quadvcubic.png | One quadratic and one cubic with the same endpoints. Only the cubic can make an S. | 2400x820

Continuity is the property that makes a chain of curves look like one curve. Two segments meeting at a point are continuous in position, which is called C zero. They are continuous in direction if the incoming and outgoing handles are collinear, which is called C one and is what a pen tool enforces when you drag through a point. They are continuous in curvature if the handles also have the right lengths, which is called C two and is what a spline solver arranges automatically.

::fig /diagrams/drawing-curves/continuity.png | Three joins with three amounts of continuity. | 2400x760

That distinction explains a lot of what looks wrong in a drawing. A shape made of C zero joins looks like a series of straight-ish segments with visible corners in the shading, even when the outline seems smooth. A shape made of C one joins looks smooth in the outline and still has a subtle kink in the curvature, which shows up as a highlight that changes direction abruptly. Only a C two join is smooth in every derivative, and that is why a font designer spends so much time on handle lengths.

::fig /diagrams/drawing-curves/comb.png | A curvature comb. A spike is a tight bend, and a jump in the comb is a C1 join. | 2400x800

Arc length is the property that a Bezier does not have. There is no closed form for the length of a cubic, so every tool that needs one approximates it. The usual approach is to sample the curve at many points and sum the segments, or to split it into pieces small enough that a straight line is a good enough approximation. That is why an animation that travels along a path at constant speed needs a lookup table of arc lengths rather than a formula.

::fig /diagrams/drawing-curves/arclength.png | Equal steps in t bunch up where the curve is slow. | 2400x820

Offsetting is the other property a Bezier does not have. The curve parallel to a Bezier at a fixed distance is not a Bezier, so a stroke of a given width around a curve cannot be described exactly by the same four control points. Every renderer approximates it, which is why a thick stroke around a tight curve has slightly uneven width at the tightest point. It is also why a design tool's outline stroke feature sometimes produces a shape with more points than you started with.

::fig /diagrams/drawing-curves/offset.png | The offset of a Bezier is not a Bezier, and a tight bend is where it shows. | 2400x800

Joins and caps are where a stroke's character comes from. A miter join extends the two edges until they meet, which gives a sharp corner and can shoot off to infinity at a shallow angle, which is why every graphics API has a miter limit. A round join fills the gap with an arc, a bevel join cuts it with a straight line, and the choice is visible at any corner in a logo. The cap at the end of an open path has the same three options, and a round cap is why a line drawn with a pen tool looks like it was drawn with a pen.

::fig /diagrams/drawing-curves/joins.png | The four join types, and what the miter limit does to a shallow corner. | 2400x700

The pen tool is a UI built on top of those facts. Clicking places a corner point, which is a C zero join. Clicking and dragging places a smooth point and sets the two handles symmetrically, which is a C one join. Alt-dragging breaks the symmetry and gives you a cusp, which is what you need to draw a corner that is also curved on one side. Every pen tool in every application is that same three-gesture vocabulary.

::fig /diagrams/drawing-curves/pentool.png | The pen tool is three gestures and nothing else. | 2400x760

Font outlines are the place where all of this matters most, because a glyph is a set of contours. Every contour is a chain of curves whose joins have to survive being scaled from eight pixels to eight hundred. That is why a font is designed on a grid with integer coordinates and hinted. It is also why a type designer cares about where the extremes of a curve fall, since those are the points where the outline's direction is horizontal or vertical and where the rasteriser has the least room for error.

Easing curves in CSS and animation are cubic Beziers with the two endpoints fixed at zero and one. The four control points are written as two, because the endpoints are implied, and `cubic-bezier(0.4, 0, 0.2, 1)` is a curve whose handles decide how the animation accelerates and decelerates. That is why the same curve vocabulary appears in a design tool and in a stylesheet, and why a designer can hand an engineer four numbers and get the motion they drew.

Splines are what you use when the curve has to pass through its points rather than near them. A Catmull-Rom spline is defined by the points it passes through, and it is converted to Beziers by computing handles from the neighbouring points. That is why a charting library can draw a smooth line through data with a handful of arithmetic. The conversion is exact for the curve family and is the standard trick for going from data points to a drawable path.

::fig /diagrams/drawing-curves/spline.png | A Catmull-Rom spline through five points, with handles computed from the neighbours. | 2400x760

NURBS are the industrial version, and they add a weight to each control point so that a curve can represent a circle exactly. That exactness is why CAD software uses them and why a drawing tool does not, since a designer does not need a circle to be a single segment and an engineer does. A rational curve with the right weights is a conic section, and the whole family of shapes a mechanical part needs falls out of that. None of this is visible when you drag a handle, and all of it is what makes the drag feel predictable. The tool is a thin layer over an algorithm that has been stable for sixty years, and the reason it has been stable is that the properties it needs are the properties the curve already had.

The reason the pen tool feels like drawing rather than like programming is that the handle positions are a local edit. Moving one handle changes the curve near that end and leaves the other end almost untouched, which is the property that makes direct manipulation possible. A curve defined by sampled points would jump everywhere when you moved one, and that is why nobody draws with polylines.

There is one more piece of vocabulary worth having, which is the difference between a curve and a path. A curve is a single segment with its own control points. A path is a list of segments with a fill rule and a stroke, and every drawing format is a path rather than a curve. The path is what the renderer flattens into a polygon, and the flattening tolerance is what decides how many straight lines a curve becomes before it is filled.

::fig /diagrams/drawing-curves/pathsegs.png | A path is segments with a fill rule and a stroke. | 2400x760

Flattening is where the abstract maths meets the pixel grid. A renderer samples the curve at intervals small enough that the straight line between two samples is within half a pixel of the true curve, and then fills the resulting polygon. A tight tolerance means more samples and a smoother edge, a loose one means fewer samples and a visible faceting on a shallow curve. That tolerance is a quality setting in some tools and a fixed constant in others, and it is why the same shape can look different in two renderers at the same size.

::fig /diagrams/drawing-curves/flatten.png | The same curve flattened at two tolerances. | 2400x820

The joins between segments are also where a fill can go wrong. A path that crosses itself needs a fill rule to decide what counts as inside, and the two rules, nonzero and even-odd, disagree exactly where the path overlaps. A star drawn as five crossing lines is a hole in the middle under one rule and a solid shape under the other, which is why every vector format lets you choose.

 ::fig /diagrams/drawing-curves/fillrule.png | One path, two fill rules, two different shapes. | 2400x760

None of this is exotic to anyone who has written an SVG by hand, and all of it is invisible to someone who has only dragged a pen tool. The tool is a good one precisely because it hides the arithmetic without hiding the control, and the arithmetic is what the rest of this chapter has been about. Learn the four control points and the tool stops being a magic pen and becomes a way of writing the numbers down.

The practice of drawing well with a pen tool comes down to placing points where the curve's direction changes rather than where the curve is, and putting the handles along the direction the curve travels at that point. A curve that changes direction sharply needs a point there; a long gentle arc needs two points at its ends and nothing in between. Most badly drawn vector art is a curve with too many points, each one fighting the others.

That is also why tracing a bitmap by hand produces better vectors than the automatic trace, and why the automatic trace produces files with thousands of points. An algorithm that follows every pixel has no idea which points matter, so it puts a point everywhere, and the result is a shape that looks right at one size and wrong at every other.

The reverse operation, simplifying a path, is the same judgement applied backwards. A simplification algorithm removes points whose removal changes the shape by less than a tolerance, which is exactly the flattening tolerance in reverse. Run it too hard and the corners round off; run it too gently and the file stays bloated. Designers argue about the tolerance for the same reason engineers do, which is that it is a judgement about what the shape is for.

Curvature is the quantity that makes those judgements precise, and it is worth knowing what it means even if you never compute it. Curvature is one over the radius of the circle that best fits the curve at a point, so a straight line has zero curvature and a tight corner has a large one. A curve whose curvature changes smoothly looks like a machined edge, and a curve whose curvature jumps looks like two shapes glued together even when the outline is continuous.

That is the visual reason for everything in the second half of this chapter. C one continuity gives you a continuous outline, C two continuity gives you continuous curvature, and only the second one survives being rendered with a highlight on it. A car body, a phone case and a letterform all need the second, which is why the tools that design them think in curvature combs rather than in control points.

One last piece of the picture is how a curve gets from a file into a pixel, because that handover is where most of the surprising behaviour lives. The renderer flattens the path, fills the polygon, and then antialiases the edges by computing how much of each pixel the shape covers. A curve that is nearly horizontal along a pixel row produces a long shallow edge, and that edge is where the coverage estimate has the most room to be wrong. It is why a circle at small sizes looks lumpy in some renderers and smooth in others, and why the same logo can look different in a browser and in a print pipeline.

The maths in this chapter has not changed since the 1960s, and the reason it is still what every tool uses is that it hits a sweet spot nobody has improved on. It is simple enough to evaluate in a shader, rich enough to describe any shape a designer draws, and stable enough that a file written in 1990 still opens correctly today. That is a rare combination, and it is why the pen tool has looked the same for thirty years.

## Where you meet them

::fig /diagrams/drawing-curves/glyph.png | A letter is a closed path of curves. The filled points are on the curve, the rest are controls that pull it into shape.

Every vector format you use is a list of these curves and nothing else. An SVG path is a short string of commands and numbers, and reading it is just reading the construction back. A logo is a few hundred numbers, and the reason it scales to a billboard without losing an edge is that the numbers describe the shape rather than the pixels.

```
M 40 200
C 140 40 260 340 360 180
S 460 20 560 160
Q 660 320 760 160
L 900 160
Z
```

::fig /diagrams/drawing-curves/path.png | Move, draw, smooth, close. Every path you have ever exported is this, with more numbers.

That path is four segments: a cubic, a smooth cubic, a quadratic and a line, closed back to the start. Nothing in it is a pixel. When the browser draws it, it [rasterises](/chapters/rasterisation-and-anti-aliasing) those curves into the pixel grid, which is a separate problem with its own chapter, and when a [font](/chapters/how-to-make-a-font) renders a letter it does the same thing with [hinting](/glossary#hinting) on top. If you want to read further in this direction, [Scalable Vector Graphics](/chapters/scalable-vector-graphics) is where the file format lives, and [How to make a font](/chapters/how-to-make-a-font) is where the same curves have to survive being drawn at eleven pixels tall. The widget below is the algorithm, running. Drag the two blue control points and watch the curve; slide `t` and watch the three levels of lerp collapse to a single point.

::interactive bezier

The pink point is the point on the curve at `t`. The cyan and purple segments are the lerps that produced it: one level for the quadratic, two for the cubic. Nothing is drawn from a formula; the whole curve is the set of results you get by sliding `t` from 0 to 1 and keeping every point. Drag any of the handles and the whole construction updates, which is the clearest way to see that the control points are weights rather than waypoints.

Change a control point and the shape changes, but the construction never does. That is the whole reason this algorithm is in every drawing program ever written: it is trivial to implement, it is numerically stable, and it degrades gracefully. Subdivide a curve and you get two smaller curves that are exactly the same shape. Clip it, chop it, animate it, and the same four points are all you need.
