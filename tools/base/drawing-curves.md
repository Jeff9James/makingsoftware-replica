<!-- chunk 6922.a2e0c2c67d97c47f.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::unknown Symbol(xm) 

If you've ever used a vector drawing tool like Figma or Illustrator, you've probably used Bézier curves without even knowing it - they are what power the pen tool.

Sometimes math is really beautiful. Like staggeringly beautiful. And the math behind Bézier curves is just so wonderfully elegant that I can't help but be in awe of it. It's not terribly complicated either, just using a series of linear {{interpolation|interpolations}} to create an almost infinite amount shapes.

---

Before we dive into drawing complicated curves with Béziers, I thought it would be interesting to take a second to understand something we sort of take for granted as being simple, rounding corners.

### Rounding corners

Even ignoring the fact that screens are made up of square pixels, drawing curves in computer graphics is quite an interesting problem. Typically the way we describe curves is with graphs - that's really all a circle is, a relationship between x and y described by a function where `h,k` are the origin, `r` is the radius and `x,y` is any point on the circle.

::unknown Symbol(xK) 

We only store the description of the curve, not every single co-ordinate in the curve, and then the computer can recreate it for any given set of parameters. But how do we use this to round the corners of a rectangle? Well, first we need the radius of the circle, which is what you're setting when you the define the corner radius in CSS or a program like Figma.

::unknown Symbol(xR) 

Next we need to find the tangent points of the circle to each of the lines that intersect at the corner point `P`. The
tangent of a circle, is a line that is perpendicular to the diameter at a given point on the circle. 

In our case, we actually already have the tangent lines, which are the edges of our rectangle, and we want to find the points at which
those lines intersect with a circle of a given radius.

::unknown Symbol(xR) 

To do this, we work out a distance `d` from `P` with this function `d = r / tan(θ / 2)` where `θ` is the internal angle
of the two lines meeting at `P`. For a rectangle, where this angle is 90°, the distance is the same as our radius.

Now we have the two tangent points, we can work out where the center of this circle should be which is just a case of subtracting the radius from one of our points. We know that the center should lie on the angle bisector of `P` so we know which direction the center lies relative to our points.

::unknown Symbol(xR) 

Now we have everything we need to render the arc segment of this circle and effectively round our rectangle.

::unknown Symbol(xR) 

The process is that same for a non-rectangular shape, the only difference is that the internal angle `θ` will be different and so we can't just use the radius.

A few years ago a lot of designers on twitter posted images of how to perfectly round the corners of a nested rectangle so that the curves run parallel. I think you can intuitively see how this works now - the radius of the inner circle needs to be equal to the radius of the outer circle minus the distance between the two rectangles.

::unknown Symbol(xl) 

We can also round corners with an ellipse, instead of a circle. Essentially, an ellipse is just a circle that we can scale on the x and y axes separately. The main difference in this case is we have two radii values, `rx` and `ry`, and we calculate the distance for each axis.

::unknown Symbol(xj) 

In CSS, we can now also use something called a superellipse, or a Lamè curve, which is a fantastically weird shape. A superellipse is a modified version of an ellipse, where we multiply each axis by an exponent `n` : `(|(x - h) / a|^n + |(y - k) / b|^n) = 1`.

So unlike normal rounding, we have to set both the radius, which we keep the same for both axes, and the exponent. The exponent creates some interesting properties - when it's set to 0 it creates a straight line between the tangent points and when set to infinity it creates a 90° corner at point `P`. Values in between those two basically interpolate a curve from the straight line to square corner, which is why these are often called squircles.

::unknown Symbol(xM) 

We can also set an exponent value less than 1, which has the same effect but in the opposite direction effectively scooping out the shape.You might be wondering why we use infinity here - we don't actually need to. Very large exponent values, 10 or higher, effectively approximate a square so we can just set it to a very high value.

### Bézier curves

Okay, so we can draw curves using graphed functions pretty easily with computers but that's only convenient for cases where the curve we need is easy to graph, like circles, parabolas etc. What if we need to draw an arbitrary curve? To do this we can use an elegant piece of maths known as a Bézier curve and, weirdly, we have French cars to thank for that.

While working at Renault in the 1960s, Pierre Bézier, used them to help him create curves in the bodywork of the cars. He didn't invent the idea, that was technically another French guy called Paul de Casteljau, working at Citroën on similar stuff. Bézier popularised the idea and helped developed the notation, but the algorithm that underpins it all is called de Casteljau's algorithm.

History lesson over, a {{bezier-curve|Bézier curve}} a type of parametric curve defined by a set of control points. It's used anywhere we need to define smooth arbitrary curves, from the pen tool in vector software, to fonts, SVGs, and CAD.

In the simplest form, we have two points in space, `P0` and `P1`, and we want to draw a line between these two points. Imagine doing this by hand on paper with a ruler, you would line the ruler up and draw a line starting a `P0` and ending at `P1`. When a computer does this, we call it {{lerp|linear interpolation, or `lerp`}} for short.

::unknown Symbol(xm) 

When we lerp between two points we use a function that solves for any point on that line. The way we do this is by
defining a progress value `t` that has a range of `0-1` where `t=0` is the same as `P0` and `t=1` is the same as `P1`.
If we call the point we are trying to solve for `P`, the lerp function looks like this: `P = (1-t) * P0 + t * P1`.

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
