<!-- chunk 2738.823d8a0f6e9d3290.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /fonts-and-vectors/scalable-vector-graphics/hero.png | An SVG viewbox. | 2400x1126

There's basically no reason to be able to read or write SVG code directly - that's a job for vector editing software like Figma or Illustrator. But I think it's still useful to understand how SVG works under the hood, especially if you ever need to tweak something that your vector editor can't do for you.

It's also an incredibly powerful format that can do way more than just static icons. You can create animations, interactive graphics, and even really complex image filters.

---

## An incomplete history of SVG

In the early days of the web, if you wanted any kind of graphic displayed on your website you used a raster file like a JPEG or a GIF. If you needed an icon, you used an image - if you remember using the internet back then you'll know that means it loaded in slowly, line by line.

The only way around this at the time was to use something like Macromedia Flash which allowed you to embed scripted vector files into your website. The bummer is that the end-user needed to install a Flash plugin in their browser to be able to view it which seems insane to say now but this is how large parts of the internet worked for ages. Flash lived on long after the invention of the SVG format and it only really died off because Apple never supported it on iOS, making devs look for alternatives.

Anyway, in the late 90s there was clearly a demand for the W3C to add a vector format to the web and a few companies, growing impatient, created their own proposals and specs. Two of the most notable were Vector Markup Language (VML), developed by Microsoft, Macromedia, HP, and Autodesk, and Precision Graphics Markup Language (PGML), developed by Adobe, IBM, Netscape, and Sun Microsystems.

::fig /diagrams/scalable-vector-graphics/timeline.png | An incomplete history of web vector graphics |

VML was designed primarily as a way to convert stuff like a Microsoft Word Document into HTML, using CSS for positioning, and was implemented in Internet Explorer already. Part of that interchange was a vector format that used a micro syntax to draw paths.

::fig /fonts-and-vectors/scalable-vector-graphics/vml-syntax.png | You can see the inspiration for the SVG path syntax in the VML syntax. | 2400x1126

PGML was based off PostScript, which is a layout and rendering engine that Adobe invented, mainly for print but later adapted for the PDF format. PGML was aimed at preserving graphical fidelity with a strict floating-point coordinate system, favoring precision over brevity or transmission size.

::fig /fonts-and-vectors/scalable-vector-graphics/pgml-syntax.png | The PGML syntax was much more verbose and complex than the VML syntax. | 2400x1126

In the end, the W3C looked at all of the submissions and said *"thanks, but no thanks"*, choosing to develop its own spec by cherry picking the best parts of each proposal. Like with every open standard, they had to make tradeoffs when making design decisions. One of those was choosing to use XML, which prioritized interoperability over pure raw file size efficiency.

Extensible Markup Language (XML) is an open markup language that allows you to define a schema that the markup can be validated against. This is why SVGs include the `xmlns="http://www.w3.org/2000/svg"` attribute - this defines the namespace for the XML and validates it against the SVG specification.

This was an important decision - XML is a human readable text file, with nodes for each element. These nodes create nodes in the DOM which mean they are scriptable just like any other HTML element. They can also expose semantic information for screen readers so unlike other image formats, they aren't just a black box.

::fig /diagrams/scalable-vector-graphics/xmlnode.png | Why XML: a text file that becomes a tree of elements |

Initially, SVGs had to be embedded in web page with a `<object>`, `<embed>` or `<iframe>` but the spec was later added to the HTML5 parser which meant you could inline them directly in your HTML. This also enabled direct control over the styles and states with CSS rather than relying on attributes like `fill=red` or inline styles like `style="fill:red"`

::fig /diagrams/scalable-vector-graphics/embedding.png | How SVG got onto the page |

It's easy to take this all for granted now, but it was a long slow path to the full integrated vector format we have today.

## Viewport and viewbox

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

## Shapes and paths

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

- `M x y` - *move*: lift the pen and place it at a point, drawing nothing.

::fig /diagrams/scalable-vector-graphics/mline.png | M lifts the pen; L, H, V draw straight lines |

- `L x y` - *line*: draw a straight line to a point.

- `H x` and `V y` - horizontal and vertical lines, for when you only need one coordinate.

- `C x1 y1 x2 y2 x y` - *cubic Bézier*: draw a curve to a point, with two control points steering it.

::fig /diagrams/scalable-vector-graphics/cubic.png | C: a cubic Bezier |

- `Q x1 y1 x y` - *quadratic Bézier*: the same with one control point.

::fig /diagrams/scalable-vector-graphics/quad.png | Q: quadratic, and S: smooth continuation |

- `A rx ry rotation large-arc sweep x y` - *arc*: draw an elliptical arc to a point.

- `Z` - *close*: draw a straight line back to where the current subpath started.

::fig /diagrams/scalable-vector-graphics/closez.png | Z: close the subpath |

The curve commands should look familiar - they're exactly the Bézier curves from the [drawing curves chapter](/chapters/drawing-curves). When you write `C`, you're literally spelling out a cubic Bézier: two control points and an endpoint, and the pen's current position is the start.

::fig /diagrams/scalable-vector-graphics/smooth.png | Smooth curves with S |
::fig /diagrams/scalable-vector-graphics/use.png | Symbols and use |

```
<path d="M 10 80
         C 40 10, 65 10, 95 80
         S 150 150, 180 80
         Z" />
   move ─▶ curve ─▶ smooth curve ─▶ close
```

Capital letters use absolute coordinates; the lowercase versions are relative to where the pen currently is. This sounds like a minor convenience, but it makes relative paths *portable* - you can move the whole shape by changing one `M` at the start, without recomputing every coordinate inside it.

::fig /diagrams/scalable-vector-graphics/relabs.png | Absolute vs relative commands |

The arc command, `A`, deserves a special mention because it is famously the worst one. Instead of control points, you describe the ellipse the arc belongs to, plus two flags that answer "which of the four possible arcs did you mean?" Nobody writes arcs by hand. Everyone who tells you otherwise is lying.

::fig /diagrams/scalable-vector-graphics/arcs.png | A: one pair of points, four possible arcs |

## Groups and transforms

Drawing shapes is only half of SVG. The other half is arranging them, and that's what `<g>`, the group element, is for. A group bundles elements so you can move, rotate, scale or style them as one - the `transform` attribute applies to everything inside it.

::fig /diagrams/scalable-vector-graphics/groups.png | <g>: one group, many shapes, one transform |

::fig /diagrams/scalable-vector-graphics/paintorder.png | Painting order |

The elegant part is that transforms nest. Put a rotated group inside a scaled group inside a translated group and the coordinate systems stack, each child living in its parent's transformed space. If you've ever positioned an arm by rotating a shoulder, then an elbow, then a wrist, you've done exactly this. It's the same scene-graph idea that shows up in 3D graphics, just in two dimensions.

::fig /diagrams/scalable-vector-graphics/nest.png | Transforms nest |

::fig /diagrams/scalable-vector-graphics/tforder.png | Transform order matters |

::fig /diagrams/scalable-vector-graphics/transforms.png | The four basic transforms |
::fig /diagrams/scalable-vector-graphics/matrix.png | Transforms are matrices underneath |

## Fill and stroke

Every shape has two paintable parts: its *fill* (the inside) and its *stroke* (the outline). You set them independently, and the stroke has its own bag of tricks - width, rounded or square caps on line ends, corner styles, and dashes. The humble `stroke-dasharray` is behind a disproportionate share of the "line drawing itself" animations you see on the web: set the dashes as long as the path, then animate the offset so the line appears to chase its own tail.

::fig /diagrams/scalable-vector-graphics/fillstroke.png | Every shape has a fill and a stroke |

::fig /diagrams/scalable-vector-graphics/linecaps.png | Stroke tricks: caps, joins and dashes |

One subtlety: the stroke is painted *centered* on the path's edge, half inside and half outside the shape. If your exported icon looks mysteriously fatter than it did in the design tool, this is usually why.

::fig /diagrams/scalable-vector-graphics/strokecenter.png | The stroke is centered on the path edge |

::fig /diagrams/scalable-vector-graphics/joins.png | Stroke joins: miter, round, bevel |
::fig /diagrams/scalable-vector-graphics/miterlimit.png | Miter limit |
::fig /diagrams/scalable-vector-graphics/dash.png | Dash arrays |
::fig /diagrams/scalable-vector-graphics/dashoffset.png | Drawing a line on with dashoffset |

Fill has its own famous gotcha, which we already met in the [rasterisation chapter](/chapters/rasterisation-and-anti-aliasing): the `fill-rule` attribute chooses between even-odd and winding-number rules for deciding what's "inside" a self-overlapping path. Two shapes can have identical path data and different holes purely because of this one attribute.

::fig /diagrams/scalable-vector-graphics/fillrule.png | fill-rule: nonzero vs evenodd |

::fig /diagrams/scalable-vector-graphics/gradients.png | Linear and radial gradients |
::fig /diagrams/scalable-vector-graphics/clip.png | Clip paths and masks |
::fig /diagrams/scalable-vector-graphics/currentcolor.png | currentColor and CSS theming |

## The viewBox, or: the whole point

Here's the thing that makes SVG *scalable* rather than just vector. An SVG doesn't have to declare a size at all - instead it declares a `viewBox`, which is just the rectangle of its internal coordinate space that should be visible.

::fig /diagrams/scalable-vector-graphics/zoom.png | One icon, three sizes |

The renderer's job is then to map that rectangle onto whatever space the SVG is given. An icon authored in a 24x24 viewBox renders crisply at 16 pixels, 64 pixels, or on a billboard, because the renderer re-runs the whole drawing program at the new resolution. The file doesn't get bigger and nothing gets blurry - the path commands are resolution-independent instructions, and pixels only appear at the very last moment, through [rasterisation](/chapters/rasterisation-and-anti-aliasing).

::fig /diagrams/scalable-vector-graphics/crisp.png | One icon at any size |

This is the deep difference from a PNG. A raster image stores the *answer*; an SVG stores the *question* - and lets the renderer solve it fresh for every size.

::fig /diagrams/scalable-vector-graphics/qa.png | A raster stores the answer. An SVG stores the question |

## When not to use SVG

For all its elegance, SVG is not a universal image format, and the reason is baked into everything above: it's a document made of elements, and every element costs the renderer work. A logo is a few dozen paths and renders instantly. A detailed illustration can be tens of thousands of elements, and at some point you're shipping a small program that has to execute every time the image is drawn - compare that to a raster image, which is just... already done.

::fig /diagrams/scalable-vector-graphics/bytes.png | Where SVG wins and loses on size |

::fig /diagrams/scalable-vector-graphics/nodecost.png | Cost grows with element count |

There's also no compression-friendly noise: photographs are millions of unrelated pixel values, and describing them as vector shapes would take more bytes than the pixels themselves. SVG is for things that were *drawn*; rasters are for things that were *captured*.

::fig /diagrams/scalable-vector-graphics/convert.png | Which format for which content |

Used where it belongs - icons, logos, diagrams, charts, interface art - it's still one of the best formats on the web: tiny, sharp at every size, stylable with CSS, animatable, and, if you squint, readable. It's an image format you can open in a text editor. We could use more of those.

::fig /diagrams/scalable-vector-graphics/recap.png | SVG in one table |
