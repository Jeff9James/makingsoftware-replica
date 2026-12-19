<!-- chunk 8954.39a5e05f9f213008.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /fonts-and-vectors/boolean-operations/hero.png | A table showing the results of different Boolean operations on two overlapping shapes. | 2400x922

Have you ever wondered what actually happens when you combine two shapes in Figma or Illustrator? And the difference between a union and an exclusion is not obvious until you have drawn both. These are all examples of Boolean operations, which are a fundamental part of how vector graphics work. They are called Boolean operations because they are based on the principles of {{boolean-algebra|Boolean algebra}}, which is a branch of mathematics that deals with logical operations. They are actually the very same operations that make your computer work at a fundamental level.

::fig /diagrams/boolean-operations/fourways.png | Two shapes, four ways to combine them |

---

## Boolean algebra

I'm no mathematician, so forgive me for what might end up being a bit of a ham fisted explanation but Boolean algebra is a branch of algebra that deals with sets. You can think of sets as classes of things - the actual things don't matter as much as the fact that they all share some fundamental property that groups them together. In traditional algebra we care about numbers or quantities but in Boolean algebra we really only care about membership to a set. Imagine for a second, a parking lot full of cars, we can divide the cars into different sets based on some quality they share. We can put all the electric cars into set `E`, all the petrol (gas, if you are American) cars into set `P` and all the hybrids into set `H`.

::fig /diagrams/boolean-operations/venn.png | Sets as overlapping shapes |

::fig /diagrams/boolean-operations/lotunion.png | Union: e + p  =  every electric or petrol car (e = electric, p = petrol) |

::fig /fonts-and-vectors/boolean-operations/parking-lot.png | A parking lot acting as a metaphor for a finite set. | 2400x750

We can also divide them on other qualities - all the front-wheel drive cars in set `F`, all the rear-wheel drive in set `R` and the all-wheel drive cars into set `A`. Of course, they can have different colors too but we can imagine they are all yellow `Y` or blue `B`. In traditional algebra when we use the `+` operator we add quantities together but in Boolean algebra `+` creates {{union|unions}} of sets. So if we want to find all the cars with some form of electrification we can write `E + H`.

::fig /diagrams/boolean-operations/lotinter.png | Intersection: p x y  =  yellow petrol cars (y = yellow, b = blue) |

::fig /fonts-and-vectors/boolean-operations/parking-lot-union.png | A union of two sets. | 2400x750

The `x` operator finds {{intersection|intersections}} between sets, or put differently it finds where two sets overlap. It is the same operator as `AND` in a search filter, and it is the one that gets smaller as you add more conditions. So to find all the
yellow petrol cars we can create an intersection with `P x Y` or `PY` for short.

::fig /diagrams/boolean-operations/lotsub.png | Subtraction from the universe: 1 - y  =  blue cars |

::fig /fonts-and-vectors/boolean-operations/parking-lot-intersection.png | An intersection of two sets. | 2400x750

Somewhat unintuitively, if we want to represent all of the cars in the parking lot, or the universe of cars, we use the number 1 in the equation, so `Y + B = 1`. The 1 is not a count of cars. It is the universe, the set of everything we are allowed to talk about, and every other set is a piece of it. To subtract a set we use the `-` operator, so if we want all the yellow cars we could write `1 - B`. That reads as the universe minus the blue cars, which is every car that is not blue.

::fig /diagrams/boolean-operations/lotempty.png | Empty set: b x y = 0 (no car is both blue and yellow) |

::fig /fonts-and-vectors/boolean-operations/parking-lot-subtraction.png | A subtraction of one set from the universe. | 2400x750

Of course, we can have some mutually exclusive sets and to represent an empty set we use 0. Because all our cars are either blue or yellow the intersection of those two sets is empty, `B x Y = 0`. In some ways this behaves like normal algebra. The intersection of no cars and yellow cars is no cars, `0 x Y = 0`, and the intersection of all cars and yellow carsars is yellow cars `1 x Y = Y`.

But other times it behaves differently, for instance the union of all cars and yellow cars is all cars `1 + Y = 1`. This makes sense when you think about it, you can't exceed the number of cars in the parking lot. Similarly the intersection of yellow cars and yellow cars is, well, yellow cars `Y x Y = Y`. Again, it makes sense in Boolean algebra but looks a little weird. If you're a programmer, you already recognize these concepts because they are deeply ingrained in the way programming works. The main difference is programming doesn't use these operators, they would obviously conflict with traditional algebra, and instead we use the terms like `AND`, `OR`, and `NOT`. If we treat our parking lot like a database where we want to fetch the registration plates of cars that meet our search criteria, we can use these terms to describe our query. `OR` is a union, so to fetch all the blue cars and all the rear-wheel drive cars we would return `B OR R`.

::fig /diagrams/boolean-operations/identities.png | Algebra that behaves like arithmetic, and that does not |

::fig /diagrams/boolean-operations/names.png | The same operations, four names |

::fig /fonts-and-vectors/boolean-operations/parking-lot-OR.png | A union of two sets is often expressed with the term OR. | 2400x750

`AND` is an intersection, so `B AND R` would fetch only cars that are blue and rear-wheel drive. Every row has to satisfy both conditions at once, and a row that satisfies only one of them is thrown away. That is the same operator a database calls a join condition and a search engine calls a filter. It is also the operator that makes a shopping site show you only the shoes that are both your size and in stock.

::fig /fonts-and-vectors/boolean-operations/parking-lot-AND.png | An intersection of two sets is often expressed with the term AND | 2400x750

And `NOT` can be used as a subtraction, so to fetch all the blue cars we can return `NOT Y`. The complement is the only one of the four that needs a universe to make sense, because it has to know what counts as everything before it can say what is missing. Union, intersection and exclusive or can be computed from the shapes in front of them. Negation cannot.

::fig /fonts-and-vectors/boolean-operations/parking-lot-NOT.png | We tend to describe the subtraction of a set with a NOT operator. | 2400x750

We can combine these filters together using parentheses to indicate the order the operations should take place. So to fetch all the front-wheel drive cars with some electrification that aren't yellow we can write `((E OR H) AND F) NOT Y`. Read it inside out. The union of electric and hybrid gives every car with a plug or a battery. Intersecting that with front-wheel drive narrows it to the ones that also drive the front axle. Subtracting yellow removes the last group. Change the brackets and you get a different set of cars from the same four letters, which is the whole reason the notation exists.

::fig /diagrams/boolean-operations/venn3.png | Three sets, seven regions |

::fig /fonts-and-vectors/boolean-operations/parking-lot-combined.png | We can combine operators using parenthesis to dictate the order they are applied in. | 2400x750

There is an easier way to visualise these operations. If we think of membership of a set as either being true or false, we can describe the `OR` (union) operator in this table. Each row is one combination of the two inputs, and the output column is the answer for that combination. A car that is electric only comes out true, a car that is petrol only comes out true, and a car that is somehow both comes out true as well.

::fig /diagrams/boolean-operations/tor.png | tor |

::fig /fonts-and-vectors/boolean-operations/OR-table-1.png | A union of two sets represented by an OR truth table. | 2400x682

There are four possible states for the output, depending on the value of the input. The output is true when either of the inputs are true and false when neither of the inputs is true. This is, of course, a union. We can substitute true and false with 1 and 0 respectively to slightly alter the table. The result is now 1 when both the inputs are 1 and 0 if either input is 0.

::fig /fonts-and-vectors/boolean-operations/OR-table-2.png | We can substitute true and false with 1 and 0. | 2400x484

The `AND` (intersect) operator table looks as follows, where the output is 1 only when both of the inputs are 1 and for all other cases it is 0. The last two operations follow the same pattern. `XOR` - exclusive or, sometimes called exclude - outputs 1 when the inputs are different and 0 when they match. And `NOT` is the odd one out: it takes a single input and just flips it, turning the shape into everything except itself. These four little tables - union, intersect, exclude, and the loner NOT - are the entire vocabulary of boolean operations. Every "combine these shapes" button in every design tool you've ever used is one of them, and the algorithms we're about to look at are just ways of computing them for arbitrary vector geometry.

::fig /diagrams/boolean-operations/tand.png | tand |

::fig /diagrams/boolean-operations/txor.png | txor |

::fig /diagrams/boolean-operations/tnotb.png | tnotb |

::fig /diagrams/boolean-operations/tnot.png | Not: the only operation with one input |

::fig /diagrams/boolean-operations/xorderiv.png | XOR as union minus intersection |

::fig /diagrams/boolean-operations/demorgan.png | De Morgan's law |

The algebra that the operations are named after was written by George Boole in 1854, as a way of expressing logic in symbols. His rules for and, or and not were a curiosity for eighty years, until Claude Shannon noticed in 1937 that they described relay circuits exactly. A closed relay was true, an open relay was false, and a network of relays computed a boolean function. That observation is the foundation of every digital circuit built since, and it is why the same three words appear in a logic gate and in a drawing tool.

Sets are the other half of the vocabulary. A union is everything in either set, an intersection is everything in both, and a difference is everything in the first that is not in the second. Exclusive or is the fourth, and it is the one that people use without naming: the parts of two shapes that do not overlap. For sets of points the rules are trivial, and for shapes made of curves they are anything but, because the answer is not a set of points you can enumerate. It is a new shape whose outline has to be computed.

The first thing a boolean operation has to do is find the intersections between the two outlines, and that is where most of the difficulty lives. Two curves can cross at one point, at several, or lie on top of each other along a segment. Two vertices can coincide exactly. An edge can touch another edge without crossing it. Each of those cases needs a decision, and a routine that handles the general case and not the special ones will produce a result that looks right in a demo and fails on the first real drawing.

Once the intersections are known, the outlines are split at those points, and each resulting segment is classified as inside or outside the other shape. That classification is the actual operation, and it needs a point-in-polygon test that works for a shape with holes and with several contours. The two standard tests are ray casting, which counts how many times a ray from the point crosses the outline, and the winding number, which adds up the signed angles around the point. They disagree exactly where a shape overlaps itself, which is why the fill rule matters.

Floating point arithmetic is the reason the special cases are hard. Two points that should be identical are often not, and an intersection that should lie exactly on a vertex lands a fraction of a pixel away. The result is a sliver, a degenerate triangle with almost no area, that no human can see and that every later operation has to handle. Robust geometry libraries deal with this by using exact arithmetic for the predicates that decide the topology and floating point for the coordinates that do not, which is slower and correct.

The alternative to exact arithmetic is snapping, where every intersection is rounded to a grid fine enough that the slivers disappear. It is fast and it is what most drawing tools do, and its cost is that a shape can move by a tiny amount when it is combined with another. A designer who combines two shapes and finds a corner has shifted by a thousandth of a millimetre has met the trade, and the usual reaction is to zoom in and combine again.

A boolean operation on a path produces a path, which means the result has to be a set of closed contours with no self-intersections. That is harder than it sounds, because the natural output of the algorithm is a set of segments that need stitching back into loops. A mistake in the stitching produces a shape with a hole where there should be none, or a contour that winds the wrong way. Every bug report about a boolean operation is really a report about the stitching.

Subtract is the operation that matters most in practice, and it is the one that reveals the seams. A hole in a shape is a subtract, a cut-out in a panel is a subtract, and the inner contour of a letter is a subtract. The reason it is harder than union is that the result has two boundaries rather than one. Both of them have to be wound in the right direction for the fill rule to treat the inner one as a hole.

::fig /diagrams/boolean-operations/winding.png | Holes: same direction fills, opposite direction cuts |

Text is the everyday case of all of this. A letter is a set of contours, the counter of an O is a hole, and a font's outline is only correct if the winding direction distinguishes the two. That is why a glyph that looks right in one renderer can appear filled in another. It is also why a designer who converts text to outlines and then combines it with a shape can end up with a solid blob where the counters used to be.

The 3D version of the same idea is called constructive solid geometry, and it is used in CAD and in modelling tools where a part is defined as a series of additions and subtractions. The algorithms are different because the surfaces are not polygons in a plane, and the failure modes are the same: coincident faces that z-fight, slivers that break the mesh, and a result that is topologically correct and visually wrong.

The practical advice is to do boolean operations on shapes that are aligned to the pixel grid and to avoid stacking many of them. Each operation introduces a small error, and ten operations in a row introduce ten times as much. A designer who needs a complex shape is usually better off drawing it once than building it from a stack of subtractions, which is a lesson that every vector artist learns the hard way.

## From logic to geometry

::fig /diagrams/boolean-operations/bitmap.png | The same logic on pixels |

Intersecting two vector shapes takes three steps, and every implementation of it is one of those steps done badly. The tables tell us what the answer should mean - a point is in the result if it's in both shapes, say - but vectors aren't made of points, they're made of paths. We need a procedure. The classic approach, going back to the Greiner-Hormann algorithm, works in three stages: 1. Find the crossings. Walk the edges of both shapes and compute every intersection point between an edge of shape A and an edge of shape B. Split the paths at those points, so every segment is now entirely inside or outside the other shape. 2. Classify the segments. For each segment the question is whether that piece of boundary is inside the other shape or outside it. A quick point-in-shape test on the segment's midpoint answers that - the same inside/outside question the [scanline fill](/chapters/rasterisation-and-anti-aliasing) has to answer.

::fig /diagrams/boolean-operations/stage1.png | Stage 1: find every crossing |

::fig /diagrams/boolean-operations/stage2.png | Stage 2: is each piece inside or outside the other shape? |

::fig /diagrams/boolean-operations/pip.png | Point-in-shape test: count crossings on a ray |

::fig /diagrams/boolean-operations/crossparity.png | Inside or outside: count crossings |

3. Keep the right segments. Now the boolean tables do their work. For a union, keep the segments that are outside the other shape - they form the outer boundary. For an intersection, keep the ones inside. For a difference, keep A's outside segments plus B's inside segments, traversed backwards. Stitch the kept segments together and you have your new path. That's really it. The intersection of two shapes is made of the pieces of their outlines that happened to wander inside each other. Once you see it, you can't unsee it in every rounded boolean icon.

::fig /diagrams/boolean-operations/stage3.png | Stage 3: keep the right pieces |

::fig /diagrams/boolean-operations/results.png | The resulting outlines |

::fig /diagrams/boolean-operations/compound.png | Results can have holes and several pieces |

## Why it's harder than it sounds

::fig /diagrams/boolean-operations/degen.png | Degenerate cases: where the tidy algorithm breaks |

If that sounded suspiciously tidy, welcome to computational geometry, where everything is 10% algorithm and 90% edge cases. The real world throws degeneracy at you relentlessly. Edges overlap exactly, intersections land precisely on a vertex, and shapes touch at a single point. Curves graze each other tangentially. Then there is the silent killer, which is floating point rounding that makes an intersection land a hair inside one shape and a hair outside the other, depending on which direction you computed it from.

A robust boolean library spends most of its code on this: snapping near-misses together, deciding consistently which shape owns a shared edge, and guaranteeing that "inside" and "outside" are computed the same way everywhere. Get it wrong and the output path has a crack in it - which the [fill algorithm](/chapters/rasterisation-and-anti-aliasing) will find for you, at render time, in production. The curved versions are worse. Our edges so far have been [Bézier curves](/chapters/drawing-curves), and intersecting two cubics means solving for where two parametric curves cross - a ninth-degree polynomial with no closed-form solution. In practice we subdivide the curves into tiny pieces until the intersections can be found numerically. Beautiful maths, endless patience. All four operations earn their place, but subtract is quietly the most useful of them, for a reason that has nothing to do with geometry: holes.

::fig /diagrams/boolean-operations/nearmiss.png | Near-misses: are these edges the same? |

::fig /diagrams/boolean-operations/curves.png | Curves can cross many times |

::fig /diagrams/boolean-operations/tangent.png | Tangent shapes |

::fig /diagrams/boolean-operations/bezierints.png | Curve and curve intersections |

::fig /diagrams/boolean-operations/subtractab.png | Subtract is not symmetric |

A letter like "O" is a donut - an outer contour with a hole in it. We met this problem in fonts and in [SVG's fill rules](/chapters/scalable-vector-graphics), where holes are handled by winding direction. But a hole is really just subtraction: the outer shape minus the inner one. Icons, logos, compound shapes of any complexity - they all reduce to adding and subtracting simple forms until only the idea is left.

::fig /diagrams/boolean-operations/donut.png | Subtract makes holes |

Which is the real lesson of boolean operations. Nobody designs a complex shape by placing every point. You start with a circle, knock a rectangle out of it, union on a triangle, and chip away until the shape appears. It's less like drawing and more like sculpture - the same trick the [diffusion models](/chapters/generating-images) pull with noise, except here you're the one holding the chisel.

::fig /diagrams/boolean-operations/order.png | Order matters for subtract |

::fig /diagrams/boolean-operations/build.png | Building a shape by operations |

::fig /diagrams/boolean-operations/live.png | Live operations versus flattened results |

::fig /diagrams/boolean-operations/recap.png | The whole idea in four lines |

::fig /diagrams/boolean-operations/crescent.png | Subtract as a design tool |

---

Before a program can union two shapes it has to answer something simpler, which is whether a point is inside a shape. For a circle, that is a distance comparison. For the shapes people actually draw, it is not. A path in a vector file is a set of curves that may cross themselves, may run in either direction, and may consist of several separate loops. Whether a given point counts as inside depends on a rule, and there are two rules in common use.

The non-zero winding rule counts how many times the path wraps around the point. Draw a line from the point out to infinity and count each time the path crosses it: add one for a crossing in one direction, subtract one for a crossing in the other. If the total is not zero, the point is inside. This is the rule most vector editors use by default. It is why a shape drawn as two nested circles in the same direction is solid all the way through, while the same two circles drawn in opposite directions has a hole. The even-odd rule just counts crossings and ignores direction: odd is inside, even is outside. It gives you the hole automatically, without caring which way the loops were drawn. The same path can mean two different shapes depending on the rule, and the rule is a property of the fill, not of the geometry. If you have ever opened an SVG and found a hole where you expected solid colour, or the reverse, this is almost always why. Union, intersection and difference are the ones in the menu. The fourth is exclusive or, and it is the one that makes the set complete: everything in either shape but not both. In logic it is XOR; in geometry it is the shape you get when you subtract each shape from the other and union the results. All four are defined the same way: take the boundary of each shape, split every curve at every point where the two boundaries cross, keep the pieces that satisfy the rule, and stitch them back into closed loops. That is the entire algorithm, and it is called boundary evaluation. Everything hard about booleans lives in the second step. Splitting curves at intersections is a root-finding problem, and root-finding on cubic Béziers has no closed form. Programs solve it numerically, which means they solve it approximately, which means two curves that should cross at exactly one point can produce two intersections a nanometre apart, or none at all. The failure mode of a boolean operation is almost never a wrong shape. It is a correct shape with a bad seam.

When two edges are nearly parallel and nearly touching, the intersection routine has to decide whether they cross, and the answer can flip with the last bit of a float. Get it wrong and you produce a sliver: a degenerate loop with zero area, or a pair of edges that run alongside each other and then diverge. The result renders fine at screen resolution and explodes the moment someone zooms in, or tries to extrude it, or sends it to a laser cutter.

This is why serious geometry kernels spend most of their complexity on robustness rather than on the boolean maths. CAD programs, font compilers and 3D modelling tools all do the same four things. They snap coordinates to a grid, they use exact arithmetic where it matters, they merge points within a tolerance, and they refuse to hand back a result that fails a validity check. It is also why the same two shapes can boolean cleanly in one program and produce garbage in another.

::interactive ops

The interactive above is the definition, drawn. Every pixel asks whether the point is in A and in B, and the operation decides what to do with the answer. Real vector software does not work pixel by pixel, because a shape has to stay sharp when you zoom to four thousand percent. What it does instead is the same test applied to the boundary, which is why the algorithm that follows is about segments and crossings rather than about pixels and colours.

The algorithm has a name and a date. The Greiner-Hormann clipping algorithm was published in 1998, and it does the three steps in the order a person would. Find the crossings, walk the boundaries, decide which side of the other shape each piece is on. It is fast and it is small, and it fails on the cases where a vertex lies exactly on the other shape's boundary, which is why most implementations of it in the wild come with a repair pass bolted on. Before it, the Sutherland-Hodgman algorithm from 1974 did the same job for a narrower case, which is clipping one polygon against a convex one. That is still what a GPU does when it clips a triangle against the edge of the screen.

Finding the crossings is the part that decides whether the operation is usable in an editor. The naive approach tests every segment of one shape against every segment of the other, which is fine for two rectangles and hopeless for two letterforms with four hundred segments each. A sweep line fixes it. Sort every segment endpoint by x, walk a vertical line across the plane, and only compare segments that are next to each other on that line at the moment it passes. The number of comparisons drops from the square of the segment count to roughly its logarithm, and that is the difference between a boolean that feels instant and one that stalls the UI for a second.

For most of the geometry you will ever touch, none of this matters. A glyph has a few hundred points, a logo has a few dozen, and the quadratic loop finishes before a frame is drawn. The cost only shows up in the places where booleans are applied thousands of times in a batch. A map renderer unioning administrative boundaries, a font compiler removing overlaps between accents, a CAD program recomputing a fillet after a dimension change. That is where the sweep line and the bounding box tree earn their place.

There is a second way to do the whole thing, and it is the one that ends up in the shipping product when robustness matters more than exactness. Convert both shapes to a fine grid of cells, mark each cell as inside A, inside B or neither, and combine the marks with the same four operations. The result is a bitmap, or a polygon traced back off the bitmap, and it cannot fail on a degenerate case because a pixel is either in or out and there is no in between. The trade is that the answer is quantised. A curve becomes a staircase at whatever resolution you chose, and a boolean at one resolution is not the same shape as a boolean at another. Font hinting, screen-space effects and the mask in a photo editor all work this way, and they are all fine with the trade because the output is going to be pixels anyway.

The third way is the one that gives you both. Represent the shape not as a boundary but as a signed distance field, a function that returns how far a point is from the surface and whether it is inside. Union of two fields is the minimum of the two numbers, intersection is the maximum, and subtraction of B from A is the maximum of A and the negation of B. No crossings, no seams, no degenerate cases, because there are no boundaries to break. The cost is that the field is an approximation sampled on a grid or evaluated per ray, so you get a smooth result at whatever resolution you evaluate it and never an exact contour. That is the whole reason distance fields took over real-time graphics and stayed out of print.

Which one a program uses tells you what it is for. A vector editor holds boundaries and computes crossings, because a designer will zoom in and expect the corner to stay sharp. A game engine holds distance fields or meshes, because the result is going to be shaded per pixel and never plotted. A font compiler holds boundaries but cares more about the validity of the result than about its exactness, because a glyph that fails to render is worse than a glyph that is a hundredth of a unit off. None of these is the right answer in general. Each is the right answer for the thing the program was built to produce.

The notation is worth knowing even if you never write a boolean by hand, because it shows up in the tools. In CSS, `clip-path` with two shapes is a union and `clip-path` on a child inside a clipped parent is an intersection, and the browser computes both without ever exposing the operation. In SVG, a mask with `fill-rule="evenodd"` gives you the subtraction for free, because the even-odd rule turns an inner contour into a hole without anyone asking for a boolean. In a database, a `WHERE` clause with `AND` and `OR` is the same algebra over rows. Once you have seen the shape of it, the four operations turn up everywhere a program has to combine two answers into one.

The algebra is small enough to memorise, and it pays to know it because it tells you which sequences of operations are wasted work. Union and intersection are commutative, so the order of the two shapes does not change the result. They are also associative, so three shapes can be combined in any grouping. Subtraction is neither, which is why a subtract between two shapes gives a different picture depending on which one you picked first. That is not a quirk of the software. It is the same asymmetry as `5 - 3` against `3 - 5`, and no amount of undo history will make it symmetric.

There is one more identity worth carrying, because it is the one that saves work in a real pipeline. The complement of a union is the intersection of the complements, and the complement of an intersection is the union of the complements. That pair is De Morgan's law, and in a vector tool it means that a subtract of two shapes can be rewritten as an intersection with a negated shape, which is sometimes the cheaper thing to compute. It also means that any expression built from these operations can be rewritten in a form where the negations are pushed all the way down to the leaves. A kernel that does that normalisation once will handle every expression the same way.

Two shapes give sixteen possible combinations, and only four of them are in the menu. That sounds like the menu is incomplete until you check the rest against it. A union minus an intersection is the exclusive or. An intersection minus a union is empty. A shape intersected with its own negation is empty, and unioned with it is the whole universe. Every one of the sixteen reduces to one of the four, or to nothing, or to everything, which is why the four are the entire vocabulary rather than a convenient subset of it.

The parking lot analogy runs out at exactly the point where geometry gets interesting, and it is worth saying where. Cars are discrete objects, so a car either belongs to the set of yellow cars or it does not, and there is no such thing as a car that is forty percent yellow. A shape in a vector editor has a boundary that passes through space, and the interesting question is not which objects are in the set but which points are inside the region. That shift from membership of a collection to membership of a region is the step from school algebra to the geometry a renderer computes. It is also the step that introduces every hard problem in this chapter.

Once you see the four operations as one idea, the tools start to look the same. A shape in Figma is a fill rule plus a stack of contours, and every combine button rewrites the contours and leaves the fill rule alone. A boolean in Blender produces a mesh and then has to decide what to do with the normals on the cut face, which is the same problem as winding in two dimensions with one more dimension to get wrong. A `WHERE` clause in SQL evaluates a predicate per row and keeps the rows that come out true, and a `NOT IN` is a subtraction. The notation differs, the diagrams differ, and the failure modes are the same family of edge cases wearing different clothes.

There is a version of this chapter that fits on a card, and it is worth writing down before the details blur. Two shapes, each with a boundary. Split every boundary where it crosses the other. Keep the pieces whose side of the other shape matches the operation. Stitch the pieces back into loops, wind the loops the right way, fill them. Everything else in a production implementation is about doing those five steps without the arithmetic falling apart at the joints. Every bug you will ever see in a boolean is one of the five done in the wrong order, or with the wrong side, or on a piece of boundary that the splitting step quietly dropped.

## Where they run

Fonts are the biggest user. A glyph like the letter O is not two curves, it is an outer contour and an inner contour, and the hole is produced by the winding rule rather than by subtraction. When a type designer overlaps two shapes and merges them, the font editor runs a boolean and rebuilds the contours, which is why a badly built glyph can look fine and still fail to render in a different rasteriser.

Then there is every vector editor, every CAD package, every map renderer that unions administrative boundaries, and every game that builds a mesh from overlapping boxes. And there is one place it shows up that surprises people: [signed distance fields](/chapters/rays-and-sdfs). Union, intersection and subtraction of distance fields are a `min`, a `max` and a `max(a, -b)` - the same three operations, with none of the seam problems, because the shapes are never converted to boundaries at all. That is the trade in one line: boundary booleans are exact and fragile, field booleans are approximate and bulletproof.
