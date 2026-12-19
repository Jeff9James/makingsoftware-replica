<!-- chunk 2738.823d8a0f6e9d3290.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /fonts-and-vectors/scalable-vector-graphics/hero.png | An SVG viewbox. | 2400x1126

There's basically no reason to be able to read or write SVG code directly - that's a job for vector editing software like Figma or Illustrator. But I think it's still useful to understand how SVG works under the hood, especially if you ever need to tweak something that your vector editor can't do for you.

It's also an incredibly powerful format that can do way more than just static icons. You can create animations, interactive graphics, and even really complex image filters.

---

In the early days of the web, if you wanted any kind of graphic displayed on your website you used a raster file like a JPEG or a GIF. If you needed an icon, you used an image - if you remember using the internet back then you'll know that means it loaded in slowly, line by line.

The only way around this at the time was to use something like Macromedia Flash which allowed you to embed scripted vector files into your website. The bummer is that the end-user needed to install a Flash plugin in their browser to be able to view it which seems insane to say now but this is how large parts of the internet worked for ages. Flash lived on long after the invention of the SVG format and it only really died off because Apple never supported it on iOS, making devs look for alternatives.

Anyway, in the late 90s there was clearly a demand for the W3C to add a vector format to the web and a few companies, growing impatient, created their own proposals and specs. Two of the most notable were Vector Markup Language (VML), developed by Microsoft, Macromedia, HP, and Autodesk, and Precision Graphics Markup Language (PGML), developed by Adobe, IBM, Netscape, and Sun Microsystems.

::fig /diagrams/scalable-vector-graphics/timeline.png | An incomplete history of web vector graphics |

VML was designed primarily as a way to convert stuff like a Microsoft Word Document into HTML, using CSS for positioning, and was implemented in Internet Explorer already. Part of that interchange was a vector format that used a micro syntax to draw paths.

::fig /fonts-and-vectors/scalable-vector-graphics/vml-syntax.png | You can see the inspiration for the SVG path syntax in the VML syntax. | 2400x1126

PGML was based off PostScript, which is a layout and rendering engine that Adobe invented, mainly for print but later adapted for the PDF format. PGML was aimed at preserving graphical fidelity with a strict floating-point coordinate system, favoring precision over brevity or transmission size.

::fig /fonts-and-vectors/scalable-vector-graphics/pgml-syntax.png | The PGML syntax was much more verbose and complex than the VML syntax. | 2400x1126

In the end, the W3C looked at all of the submissions and said "thanks, but no thanks", choosing to develop its own spec by cherry picking the best parts of each proposal. Like with every open standard, they had to make tradeoffs when making design decisions. One of those was choosing to use XML, which prioritized interoperability over pure raw file size efficiency.

Extensible Markup Language (XML) is an open markup language that allows you to define a schema that the markup can be validated against. This is why SVGs include the `xmlns="http://www.w3.org/2000/svg"` attribute - this defines the namespace for the XML and validates it against the SVG specification.

This was an important decision - XML is a human readable text file, with nodes for each element. These nodes create nodes in the DOM which mean they are scriptable just like any other HTML element. They can also expose semantic information for screen readers so unlike other image formats, they aren't just a black box.

::fig /diagrams/scalable-vector-graphics/xmlnode.png | Why XML: a text file that becomes a tree of elements |

Initially, SVGs had to be embedded in web page with a `<object>`, `<embed>` or `<iframe>` but the spec was later added to the HTML5 parser which meant you could inline them directly in your HTML. This also enabled direct control over the styles and states with CSS rather than relying on attributes like `fill=red` or inline styles like `style="fill:red"`

::fig /diagrams/scalable-vector-graphics/embedding.png | How SVG got onto the page |

It's easy to take this all for granted now, but it was a long slow path to the full integrated vector format we have today.

One of the most powerful, and simultaneously confusing, aspects of the design of SVG is the coordinate system. It's designed to make SVGs responsive and there are two distinct concepts that make this work.

::fig /diagrams/scalable-vector-graphics/vpvb.png | Viewport vs viewbox |

First, there is the {{viewport|viewport}} which is the area that is allocated to the SVG on the page usually by CSS but also by the `width` and `height` attributes of the SVG. The common metaphor for the viewport is a window onto the SVG canvas which could conceivably be much larger than the viewport.

::fig /fonts-and-vectors/scalable-vector-graphics/viewport.png | The viewport is the area that is allocated to the SVG on the page. | 2400x1126

The viewport sets the default coordinate system for the SVG, starting from the top left corner of the viewport. If we specify a width and height, `width="40" height="24"` the viewport size will be `40 x 24` pixels and this will be the default coordinate system for the SVG.

The next concept is the viewbox which is essentially a way of overriding the default coordinate system for the SVG by creating a user space coordinate system. When you specify the viewbox you set four numbers, `viewBox="0 0 40 24"`, and those four numbers correspond to the following parameters:

1. The x coordinate of the top-left of the viewbox

::fig /diagrams/scalable-vector-graphics/vbnums.png | viewBox = min-x min-y width height |

2. The y coordinate of the top-left of the viewbox

3. The width of the viewbox

4. The height of the viewbox

Let's start with the first two - these effectively set the origin of the 'window' onto the SVG canvas by setting the x and y coordinates of the top-left corner of the viewbox in viewport units.

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-origin-offset.png | We can offset the origin of the viewbox by setting the x and y coordinates of the top-left corner of the viewbox. | 2400x1126

We can set these to be negative too, so a viewbox like this `viewBox="-3 -2 40 24"` will move the origin of the viewbox to the point `-3 -2` in viewport units.

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-origin-negative-offset.png | We can offset the origin of the viewbox by setting a negative y coordinate. | 2400x1126

If we imagine the SVG as an infinite canvas, setting the origin is like panning around the canvas which effectively crops anything outside of the viewport.

The width and height of the viewbox establish the scale of the coordinate system used by all the shapes in the SVG. In our example so far, the width and height of the viewbox have matched the width and height of the viewport. This means for every 1px of the viewport we have 1 viewbox, or user, unit.

::fig /diagrams/scalable-vector-graphics/vbscale.png | Changing the viewBox scales everything inside |

If we change the viewport size to `20px` by `12px`, each viewport unit is 2 actual screen pixels which effectively scales the SVG by a factor of 2. This is what enables SVG to be responsive, we can decouple the viewport size from the scale of the coordinate system.

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-scaled-up.png | We can scale the viewbox down by setting the width and height to be smaller than the viewport. | 2400x1126

If we shrink the viewbox size to `80px` by `48px`, each viewport unit is 0.5 screen pixels, scaling by 0.75.

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-scaled-down.png | We can scale the viewbox up by setting the width and height to be larger than the viewport. | 2400x1126

So that all makes sense because we've kept the numbers nice and simple, and more importantly we've kept the aspect ratio of the viewport and viewbox the same. If we change the aspect ratio of the viewbox to be `0 0 40 12`, you'd expect that the heart will be sort of squashed because the x-axis scale is different from the y-axis scale.

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-aspect-ratio-changed.png | Changing the aspect ratio of the viewbox doesn't have the expected effect because the viewbox is still preserving its aspect ratio. | 2400x1126

This doesn't happen because by default viewbox tries to preserve its internal aspect ratio and fit the viewbox into the viewport. This is handled with an attribute called `preserveAspectRatio` that allows us to set the anchor point and the cropping behavior. If we set this to `none`, we get the scaling behavior we expected earlier.

::fig /diagrams/scalable-vector-graphics/aspect.png | preserveAspectRatio: meet and slice |

::fig /fonts-and-vectors/scalable-vector-graphics/viewbox-aspect-ratio-squashed.png | If we set the preserveAspectRatio to none, we get the scaling behavior we expected earlier. | 2400x1126

Like I mentioned, the first parameter of the `preserveAspectRatio` sets the anchor point for the x and y coordinate, each with three options `min`, `mid`, and `max`. If you imagine a 3 vertical lines and 3 horizontal lines drawn over the viewbox, we can move the anchor point to any intersection on this grid.

::fig /diagrams/scalable-vector-graphics/anchors.png | The nine anchor positions |

::fig /fonts-and-vectors/scalable-vector-graphics/preserve-aspect-ratio-meet.png | If we set the preserveAspectRatio to none, we get the scaling behavior we expected earlier. | 2400x1028

By default this aspect ratio anchor point is set to `XMid YMid` which is the mid point for both x and y, which means the middle of the viewbox is aligned with the middle of viewport. If we set it to the `XMax YMid`, then the right edge of the viewbox aligns to the right edge of the viewport, sort of like `right: 0` when using absolute position in CSS. Here's what each combination looks like.

The second parameter in `preserveAspectRatio` sets the scaling behavior. By default, it is set to `meet` which automatically scales the viewbox to meet the size of the viewport while preserving its aspect ratio. This is sort of like when you set an image to `fit` it's container.

::fig /fonts-and-vectors/scalable-vector-graphics/preserve-aspect-ratio-slice.png | If we set the preserveAspectRatio to none, we get the scaling behavior we expected earlier. | 2400x1028

The other option here is `slice`, which behaves more like `fill` in image terms. This scales the viewbox so that it fills the viewport while preserving the aspect ratio. In practice this allows the viewbox to be cropped by the viewport which won't happen with `meet`.

There are 7 main primitives for drawing shapes and paths with SVGs:

::fig /diagrams/scalable-vector-graphics/primitives.png | The seven SVG primitives |

1. `<rect>` - a rectangle from the top left with width and height.

2. `<circle>` - a circle with a radius from a center point.

3. `<ellipse>` - an ellipse with two radii from a center point.

4. `<line>` - a line between two points.

5. `<polygon>` - a closed shape of connected line segments.

6. `<polyline>` - an open shape of connected line segments.

7. `<path>` - an arbitrary path.

::fig /fonts-and-vectors/scalable-vector-graphics/primitives.png | The seven main primitives for drawing shapes and paths with SVGs. | 2400x896

The core shape elements are pretty straight forward, we set their coordinates and sizes with some attributes in user units which positions them in the viewbox. We can set these as absolute units or we can set them as relative percentage units so that their size is always relative to the width and height of the viewbox.

::fig /diagrams/scalable-vector-graphics/rounded.png | Rounded rectangles and circles |
::fig /diagrams/scalable-vector-graphics/polyline.png | Polyline and polygon |

::fig /fonts-and-vectors/scalable-vector-graphics/relative-vs-absolute-units.png | We can set the coordinates of the shapes as absolute units or relative percentage units. | 2400x896

The interesting element is here `<path>` which allows us to draw any shape we want. We can actually recreate any of the other shape primitives using `<path>` making it by far the most versatile element. It takes one primary attribute `d`, or data, that is a series of draw commands and the way these commands work is quite clever.

::fig /diagrams/scalable-vector-graphics/pathequiv.png | path can recreate any primitive |

Each draw command uses a letter of the alphabet, followed by a series of numbers. The letter is basically a function call, telling the renderer which command to use, and the numbers are the parameters being passed to that function. If you know a little bit about these commands, you can actually start to read SVG path data.

::table [["Command Type","SVG Command","Description"],["Move","`M / m`","Moves the pen without drawing."],["Line","`L / l`","Draws a straight line."],["Quad Curve","`Q / q`","Curve with one control point."],["Smooth Quad Curve","`T / t`","Curve with automatic control point."],["Cubic Curve","`C / c`","Curve with two control points."],["Smooth Cubic Curve","`S / s`","Curve with automatic control point."],["Arc curve","`A / a`","A curve segment of an ellipse or circle."],["Close Path","`Z / z`","Closes the shape with a straight line."]]

The best analogy for the way these commands works is imagine you are drawing something by hand with a pen on paper but you are following some instructions. You start at the origin and each instruction tells you what to draw and where your pen should be at the end of that instruction. The next instruction assumes you are in the right place, so it doesn't tell you where you should be.

::fig /diagrams/scalable-vector-graphics/pen.png | A path is a set of instructions for a pen |

::fig /fonts-and-vectors/scalable-vector-graphics/path-breakdown.png | The path data for a heart shape drawn step by step. | 2400x2386

So a path is really a tiny program for a pen. And like any programming language, it only has a handful of commands:

::fig /diagrams/scalable-vector-graphics/pathanno.png | Reading a real path, command by command |

- `M x y` - move: lift the pen and place it at a point, drawing nothing.

::fig /diagrams/scalable-vector-graphics/mline.png | M lifts the pen; L, H, V draw straight lines |

- `L x y` - line: draw a straight line to a point.

- `H x` and `V y` - horizontal and vertical lines, for when you only need one coordinate.

- `C x1 y1 x2 y2 x y` - cubic Bézier: draw a curve to a point, with two control points steering it.

::fig /diagrams/scalable-vector-graphics/cubic.png | C: a cubic Bezier |

- `Q x1 y1 x y` - quadratic Bézier: the same with one control point.

::fig /diagrams/scalable-vector-graphics/quad.png | Q: quadratic, and S: smooth continuation |

- `A rx ry rotation large-arc sweep x y` - arc: draw an elliptical arc to a point.

- `Z` - close: draw a straight line back to where the current subpath started.

::fig /diagrams/scalable-vector-graphics/closez.png | Z: close the subpath |

The curve commands should look familiar - they're exactly the Bézier curves from the [drawing curves chapter](/chapters/drawing-curves). When you write `C`, you're literally spelling out a cubic Bézier: two control points and an endpoint, and the pen's current position is the start.

::fig /diagrams/scalable-vector-graphics/smooth.png | Smooth curves with S |
::fig /diagrams/scalable-vector-graphics/use.png | Symbols and use |

```
<path d="M 10 80
         C 40 10, 65 10, 95 80
         S 150 150, 180 80
         Z" />
   move -> curve -> smooth curve -> close
```

Capital letters use absolute coordinates; the lowercase versions are relative to where the pen currently is. This sounds like a minor convenience, but it makes relative paths portable - you can move the whole shape by changing one `M` at the start, without recomputing every coordinate inside it.

::fig /diagrams/scalable-vector-graphics/relabs.png | Absolute vs relative commands |

The arc command, `A`, deserves a special mention because it is famously the worst one. Instead of control points, you describe the ellipse the arc belongs to, plus two flags that answer "which of the four possible arcs did you mean?" Nobody writes arcs by hand. Everyone who tells you otherwise is lying.

::fig /diagrams/scalable-vector-graphics/arcs.png | A: one pair of points, four possible arcs |

## Paths, groups and transforms

Drawing shapes is only half of SVG. The other half is arranging them, and that is what `<g>`, the group element, is for. A group on its own draws nothing and changes nothing. It exists so a transform or a style can be applied to a set of elements at once, which is the difference between a file you can edit and a file you have to rewrite. A group bundles elements so you can move, rotate, scale or style them as one - the `transform` attribute applies to everything inside it.

::fig /diagrams/scalable-vector-graphics/groups.png | <g>: one group, many shapes, one transform |

::fig /diagrams/scalable-vector-graphics/paintorder.png | Painting order |

The elegant part is that transforms nest. Put a rotated group inside a scaled group inside a translated group and the coordinate systems stack, each child living in its parent's transformed space. If you've ever positioned an arm by rotating a shoulder, then an elbow, then a wrist, you've done exactly this. It's the same scene-graph idea that shows up in 3D graphics, just in two dimensions.

::fig /diagrams/scalable-vector-graphics/nest.png | Transforms nest |

::fig /diagrams/scalable-vector-graphics/tforder.png | Transform order matters |

::fig /diagrams/scalable-vector-graphics/transforms.png | The four basic transforms |
::fig /diagrams/scalable-vector-graphics/matrix.png | Transforms are matrices underneath |

The arc command is the one everybody avoids, and it is worth understanding because it is the only path command that does not follow from the others. It takes seven numbers: two radii, a rotation, a large-arc flag, a sweep flag, and a destination. The two flags are the interesting part. Given two endpoints and a pair of radii there are four ellipses that fit, and the flags choose between them, which is why the same endpoints with different flags draw four visibly different curves. A large-arc flag of one takes the long way round, and a sweep flag of one draws clockwise. Get either wrong and the arc bulges the wrong way, which is why hand-edited path data so often produces a shape that looks almost right.

Relative and absolute commands are the other thing worth knowing. A capital letter means the coordinates are absolute, in the user coordinate system, and a lowercase letter means they are relative to the current point. A path that is mostly relative survives being moved, because every offset is preserved, which is why exporters tend to emit relative commands. A path that is mostly absolute is easier to reason about by hand, which is why people writing SVG manually tend to use capitals.

The smooth curve commands are shorthand and nothing more. A cubic curve has two control points, and when two cubic segments meet the second one's first control point is usually the reflection of the previous segment's last control point, which keeps the join smooth. The S command does that reflection for you, so the same shape is expressible with fewer numbers. The renderer expands it back to a cubic curve before drawing, which means there is no visual difference between the shorthand and the long form.

Groups exist because transforms are inherited. A group is a container that carries a transform, and every child is drawn in the coordinate system that transform establishes. Nest two groups and the matrices multiply, which is the same composition a scene graph uses in a game engine. The matrix is written as six numbers, which encode a two by three affine transform: scale x, skew y, skew x, scale y, translate x, translate y. Rotation is not one of the six, because a rotation is a combination of scale and skew, and the renderer computes it when you write the rotate function.

Order matters in a way that catches people out. A transform list is applied right to left, so translate then rotate is not the same as rotate then translate. The first moves the shape and then spins it around the origin, and the second spins the coordinate system and then moves along the spun axis. Every bug where a rotated element ends up in the wrong place is one of those two orders being swapped, and no amount of staring at the numbers fixes it until you write the matrices out.

Transform origin is the other trap, and it is a CSS concept rather than an SVG one. An SVG transform rotates around the origin of the user coordinate system unless you tell it otherwise, so a shape drawn far from zero swings in a wide arc when you rotate it. The fix is either to translate to the pivot, rotate, and translate back, or to set a transform origin in CSS. The second only works for CSS transforms rather than the transform attribute, which is a distinction that has confused a generation of people animating logos.

Path data also has a length, and the renderer can measure it. That is what makes the classic line-drawing animation possible. Set a dash pattern whose dash is longer than the whole path and whose gap is the same, then animate the dash offset from the path length to zero. The stroke appears to draw itself, because the visible dash slides along the path. It is a trick rather than a feature, and it is the single most common use of stroke dash arrays in the wild.

The other numbers that matter are the ones about cost. A path with ten thousand segments is expensive to fill, because the renderer has to apply the fill rule to every segment, and it is expensive to stroke, because every segment needs a miter join computed against its neighbour. A map with a coastline exported at full precision can produce an SVG a hundred times larger than it needs to be. It is also a hundred times slower to paint than the same coastline simplified to a tenth of its points. Every vector pipeline has a simplification step for exactly this reason, and the visible difference after simplification is usually zero at the size the map is actually displayed.

## Fill and stroke

Every shape has two paintable parts: its fill (the inside) and its stroke (the outline). You set them independently, and the stroke has its own bag of tricks - width, rounded or square caps on line ends, corner styles, and dashes. The humble `stroke-dasharray` is behind a disproportionate share of the "line drawing itself" animations you see on the web: set the dashes as long as the path, then animate the offset so the line appears to chase its own tail.

::fig /diagrams/scalable-vector-graphics/fillstroke.png | Every shape has a fill and a stroke |

::fig /diagrams/scalable-vector-graphics/linecaps.png | Stroke tricks: caps, joins and dashes |

One subtlety: the stroke is painted centred on the path's edge, half inside and half outside the shape. That is why a one-pixel border on a rectangle at an integer coordinate looks slightly soft, and why designers nudge a box by half a pixel when they want a crisp edge. If your exported icon looks mysteriously fatter than it did in the design tool, this is usually why.

::fig /diagrams/scalable-vector-graphics/strokecenter.png | The stroke is centered on the path edge |

::fig /diagrams/scalable-vector-graphics/joins.png | Stroke joins: miter, round, bevel |
::fig /diagrams/scalable-vector-graphics/miterlimit.png | Miter limit |
::fig /diagrams/scalable-vector-graphics/dash.png | Dash arrays |
::fig /diagrams/scalable-vector-graphics/dashoffset.png | Drawing a line on with dashoffset |

Fill has its own famous gotcha, which we already met in the [rasterisation chapter](/chapters/rasterisation-and-anti-aliasing). It is worth restating here because it bites in SVG more often than anywhere else: the `fill-rule` attribute chooses between even-odd and winding-number rules for deciding what's "inside" a self-overlapping path. Two shapes can have identical path data and different holes purely because of this one attribute.

::fig /diagrams/scalable-vector-graphics/fillrule.png | fill-rule: nonzero vs evenodd |

::fig /diagrams/scalable-vector-graphics/gradients.png | Linear and radial gradients |
::fig /diagrams/scalable-vector-graphics/clip.png | Clip paths and masks |
::fig /diagrams/scalable-vector-graphics/currentcolor.png | currentColor and CSS theming |

Fill and stroke are where most of the surprises live, because the properties look simple and the rules are not. A fill is computed with a fill rule, and the rule decides whether a point is inside a shape made of several contours. The nonzero rule counts signed crossings and treats a point as inside when the total is not zero, so two nested contours drawn the same direction are solid all the way through. The even-odd rule counts crossings and ignores direction, so the same two contours produce a hole. The same path means two different shapes depending on that attribute, which is the entire subject of the boolean operations chapter arriving in the middle of a graphics format.

Stroke is drawn as a band centred on the path, which means half of it lies outside the geometry you specified. A rectangle stroked with a width of ten extends five units beyond its own coordinates on every side, which is why a stroked box meant to sit flush inside a container has to be inset by half the stroke width. That single fact accounts for a large share of the misaligned borders in hand-written SVG.

The stroke join and cap properties decide what happens at the ends and corners. A miter join extends the corner until the two edges meet. A miter limit caps how far it may extend before the renderer switches to a bevel, which is what stops a sharp angle from producing a spike that shoots off the shape. Round joins and caps draw arcs, and butt caps stop dead at the endpoint. These are the details that make an icon look deliberate rather than approximate, and they are the first thing a designer notices in a badly exported file.

Dash arrays are more useful than they look. The attribute takes a list of lengths and alternates them along the path, so a dash of four and a gap of two gives a dotted line. Animating the dash offset makes the pattern march along the path, which is the basis of every animated route line on every map you have ever seen, and it costs one number changing per frame.

Vector effects are the escape hatch from scaling. By default a stroke scales with the shape, so a line that is one unit wide on a map becomes twenty pixels wide when you zoom in. Setting a non-scaling stroke tells the renderer to compute the stroke in screen space instead, so the line stays one pixel wide at every zoom level. Every map renderer and every diagramming tool uses this, and the reason a hand-written SVG map looks wrong when zoomed is usually that it does not.

Filters are the other half of what SVG can do, and they are a full image-processing pipeline hiding in an XML attribute. A filter element declares a chain of primitives, each taking an input and producing an output: a Gaussian blur, a colour matrix, a composite, a displacement map generated from turbulence. Chaining them gives you drop shadows, glows, paper textures and the gooey blob effect that every landing page had for a while. The cost is that a filter is evaluated per pixel at render time. A filter on a large element can cost more than the rest of the page put together, and on a low-end phone it can drop frames on its own.

Animation has three separate answers in SVG and the format is worse for it. SMIL is the original declarative animation, written as elements inside the SVG, and it works everywhere except where it does not, because Chrome deprecated it once and then un-deprecated it. CSS animation is the modern answer, and it works on presentation attributes that are also CSS properties, which is most of the ones you want. JavaScript is the third, and it is the only one that can read the path length and animate along it without hacks. In practice a shipping SVG animation uses CSS for anything simple and JavaScript for anything that needs geometry.

Then there is the security question, which surprises people who think of SVG as an image. An SVG file is a document that can contain script, and it can be loaded in a context where that script runs. Serving user-uploaded SVG from your own domain is therefore equivalent to letting users run code on your site, and the standard mitigation is to serve it from a separate origin or to sanitise it on upload. It is the same class of problem as a PDF that carries JavaScript, and it is worth knowing before you let anyone upload an icon.

## The viewBox, or: the whole point

What makes SVG scalable rather than just vector is a different attribute. An SVG does not have to declare a size at all. That is unusual for an image format, and it is the source of most of its flexibility - instead it declares a `viewBox`, which is just the rectangle of its internal coordinate space that should be visible.

::fig /diagrams/scalable-vector-graphics/zoom.png | One icon, three sizes |

The renderer's job is then to map that rectangle onto whatever space the SVG is given. An icon authored in a 24x24 viewBox renders crisply at 16 pixels, 64 pixels, or on a billboard, because the renderer re-runs the whole drawing program at the new resolution. The file doesn't get bigger and nothing gets blurry - the path commands are resolution-independent instructions, and pixels only appear at the very last moment, through [rasterisation](/chapters/rasterisation-and-anti-aliasing).

::fig /diagrams/scalable-vector-graphics/crisp.png | One icon at any size |

This is the deep difference from a PNG, and it is why the two formats will never replace each other. A raster image stores the answer, because every pixel already knows its colour and only has to be looked up. An SVG stores the question, and the renderer answers it fresh at every size - and lets the renderer solve it fresh for every size.

::fig /diagrams/scalable-vector-graphics/qa.png | A raster stores the answer. An SVG stores the question |

The viewBox is the concept that separates people who can read SVG from people who can only edit it. A viewport is the rectangle the SVG occupies on the page, and a viewBox is the rectangle of its own coordinate space that gets mapped onto that viewport. Change the viewBox and you pan and zoom the drawing without touching a single shape, which is why a logo can be dropped into a hundred layouts at a hundred sizes and still look right.

The four numbers are min x, min y, width and height, in the SVG's own units. Setting the min x and min y to negative values moves the origin, which is the equivalent of panning an infinite canvas. Setting the width and height establishes the scale, because the renderer maps that rectangle onto the viewport. A viewBox of zero zero twenty-four twenty-four means the drawing thinks in a twenty-four-unit square, and the same file can then render at sixteen pixels or at sixteen hundred without changing a coordinate.

Aspect ratio is where the surprises come from. The viewport and the viewBox rarely have the same shape, so the renderer has to decide what to do with the difference, and the preserveAspectRatio attribute is that decision. The default is meet, which scales the drawing until it fits inside the viewport and leaves empty space on the sides. Slice scales until the viewport is covered and crops the overflow. Neither is wrong, and choosing the wrong one is why a diagram sometimes has a band of white around it and sometimes has its labels cut off.

The alignment part of the attribute sets where the leftover space goes, with nine options from top left to bottom centre. A common pattern for icons is to set the viewBox tightly around the artwork and let the layout decide the size. That is why a well made icon set has every file with the same viewBox dimensions even when the shapes inside differ wildly.

Symbols and use are the reuse mechanism, and they are the reason icon systems scale. A symbol is a definition that draws nothing until it is referenced, and a use element instantiates it with its own position and size. One file can hold two hundred icons as symbols and render only the twelve a page needs, and the browser parses the definitions once. The trade is that a use element is shadow DOM, so styling the inside of an instance from outside needs custom properties rather than ordinary selectors. That is the detail that trips up everyone building an icon system for the first time.

Then there is how the file gets onto the page, which has more consequences than it looks. An SVG in an img tag is isolated: no script runs, no external CSS reaches inside it, and the browser caches it like any other image. An inline SVG is part of the document, so it inherits currentColor, can be styled by the page's CSS, and can be animated by the same code as the rest of the interface. A background image sits in between. The choice decides whether you can recolour the icon with a text colour change. It also decides whether the file is a security surface, which is why the safe default for user-uploaded art is an img tag and the safe default for your own icon set is inline.

Precision is the last practical lever. Coordinates are written as decimal numbers, and an exporter that emits six decimal places is emitting five more than a screen can show. Rounding to two decimals typically halves the file size with no visible difference, and rounding the control points of a curve rather than the points on the curve is the trick that keeps shapes looking identical after the trim. Every production vector pipeline does this, and the reason hand-optimised icons are so much smaller than exported ones is almost entirely decimal places nobody needed.

There is one more thing to know about the format, which is that it is a document rather than a picture. That means it has a tree, the tree can be queried, and every element can be given an id. A diagram in a manual can therefore link to a specific part of itself, and a page can highlight one component of an illustration by id without re-exporting anything. That property is unique among image formats, and it is the reason SVG is the right choice for anything explanatory rather than decorative.

The last thing worth saying is about where the format stops being the right tool, and it is a question of intent rather than of capability. SVG can hold gradients, filters, patterns, masks and clipping paths, and a designer can build an entire illustration in it. What it cannot do is store a photograph, animate a character rig, or render a scene with lighting, and the attempts to make it do those things produced filters that are slow and animations that are fragile. Knowing where that line is saves you from fighting the format, which is a better use of an afternoon than reading the specification twice.

## When not to use SVG

For all its elegance, SVG is not a universal image format, and the reason is baked into everything above: it's a document made of elements, and every element costs the renderer work. A logo is a few dozen paths and renders instantly. A detailed illustration can be tens of thousands of elements, and at some point you're shipping a small program that has to execute every time the image is drawn - compare that to a raster image, which is just... already done.

::fig /diagrams/scalable-vector-graphics/bytes.png | Where SVG wins and loses on size |

::fig /diagrams/scalable-vector-graphics/nodecost.png | Cost grows with element count |

There is also no compression-friendly noise, which is the property that kills SVG for photography. A photograph is millions of nearly unrelated pixel values, and no amount of geometry compresses them. Describing a face as a set of curves is possible in principle and hopeless in practice, because the curve count needed to match a photograph is larger than the photograph. Describing them as vector shapes would take more bytes than the pixels themselves. SVG is for things that were drawn; rasters are for things that were captured.

::fig /diagrams/scalable-vector-graphics/convert.png | Which format for which content |

Used where it belongs, which is icons, logos, diagrams, charts and interface art, it is still one of the best formats on the web. It is also the one with the fewest surprises once you know the rules above. Every one of those rules is written down in a specification you can read in an afternoon. Most image formats cannot say the same, which is why so much of what people know about them is folklore. It's an image format you can open in a text editor. We could use more of those.

::fig /diagrams/scalable-vector-graphics/recap.png | SVG in one table |
