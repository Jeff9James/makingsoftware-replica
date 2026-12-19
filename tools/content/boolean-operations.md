<!-- chunk 8954.39a5e05f9f213008.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /fonts-and-vectors/boolean-operations/hero.png | A table showing the results of different Boolean operations on two overlapping shapes. | 2400x922

Have you ever wondered what actually happens when you combine two shapes in Figma or Illustrator? Or what the difference is between a union and an exclusion? These are all examples of Boolean operations, which are a fundamental part of how vector graphics work.

They are called Boolean operations because they are based on the principles of {{boolean-algebra|Boolean algebra}}, which is a branch of mathematics that deals with logical operations. They are actually the very same operations that make your computer work at a fundamental level.

::fig /diagrams/boolean-operations/fourways.png | Two shapes, four ways to combine them |

---

### Boolean algebra

I'm no mathematician, so forgive me for what might end up being a bit of a ham fisted explanation but Boolean algebra is a branch of algebra that deals with *sets*.

::fig /diagrams/boolean-operations/venn.png | Sets as overlapping shapes |

You can think of sets as classes of things - the actual things don't matter as much as the fact that they all share some fundamental property that groups them together. In traditional algebra we care about numbers or quantities but in Boolean algebra we really only care about membership to a set.

Imagine for a second, a parking lot full of cars, we can divide the cars into different sets based on some quality they share. We can put all the electric cars into set `E`, all the petrol (gas, if you are American) cars into set `P` and all the hybrids into set `H`.

::fig /diagrams/boolean-operations/lotunion.png | Union: e + p  =  every electric or petrol car (e = electric, p = petrol) |

::fig /fonts-and-vectors/boolean-operations/parking-lot.png | A parking lot acting as a metaphor for a finite set. | 2400x750

We can also divide them on other qualities - all the front-wheel drive cars in set `F`, all the rear-wheel drive in set `R` and the all-wheel drive cars into set `A`. Of course, they can have different colors too but let's imagine they are all yellow `Y` or blue `B`.

In traditional algebra when we use the `+` operator we add quantities together but in Boolean algebra `+` creates {{union|*unions*}} of sets. So if we want to find all the cars with some form of electrification we can write `E + H`.

::fig /diagrams/boolean-operations/lotinter.png | Intersection: p x y  =  yellow petrol cars (y = yellow, b = blue) |

::fig /fonts-and-vectors/boolean-operations/parking-lot-union.png | A union of two sets. | 2400x750

The `x` operator finds {{intersection|*intersections*}} between sets, or put differently where two sets overlap. So to find all the
yellow petrol cars we can create an intersection with `P x Y` or `PY` for short.

::fig /diagrams/boolean-operations/lotsub.png | Subtraction from the universe: 1 - y  =  blue cars |

::fig /fonts-and-vectors/boolean-operations/parking-lot-intersection.png | An intersection of two sets. | 2400x750

Somewhat unintuitively, if we want to represent all of the cars in the parking lot, or the *universe* of cars, we use the number 1 in the equation, so `Y + B = 1`. To *subtract* a set we use the `-` operator, so if we want all the yellow cars we could write `1 - B`.

::fig /diagrams/boolean-operations/lotempty.png | Empty set: b x y = 0 (no car is both blue and yellow) |

::fig /fonts-and-vectors/boolean-operations/parking-lot-subtraction.png | A subtraction of one set from the universe. | 2400x750

Of course, we can have some mutually exclusive sets and to represent an empty set we use 0. Because all our cars are either blue or yellow the intersection of those two sets is empty, `B x Y = 0`. In some ways this behaves like normal algebra, the intersection of no cars and yellow cars is no cars, `0 x Y = 0` and the intersection of all cars and yellow cars is yellow cars `1 x Y = Y`.

But other times it behaves differently, for instance the union of all cars and yellow cars is all cars `1 + Y = 1`. This makes sense when you think about it, you can't exceed the number of cars in the parking lot. Similarly the intersection of yellow cars and yellow cars is, well, yellow cars `Y x Y = Y`. Again, it makes sense in Boolean algebra but looks a little weird.

::fig /diagrams/boolean-operations/identities.png | Algebra that behaves like arithmetic, and that does not |

If you're a programmer, you already recognize these concepts because they are deeply ingrained in the way programming works. The main difference is programming doesn't use these operators, they would obviously conflict with traditional algebra, and instead we use the terms like `AND`, `OR`, and `NOT`.

::fig /diagrams/boolean-operations/names.png | The same operations, four names |

If we treat our parking lot like a database where we want to fetch the registration plates of cars that meet our search criteria, we can use these terms to describe our query. `OR` is a union, so to fetch all the blue cars and all the rear-wheel drive cars we would return `B OR R`.

::fig /fonts-and-vectors/boolean-operations/parking-lot-OR.png | A union of two sets is often expressed with the term OR. | 2400x750

`AND` is an intersection, so `B AND R` would fetch only cars that are blue and rear-wheel drive.

::fig /fonts-and-vectors/boolean-operations/parking-lot-AND.png | An intersection of two sets is often expressed with the term AND | 2400x750

And `NOT` can be used as a subtraction, so to fetch all the blue cars we can return `NOT Y`.

::fig /fonts-and-vectors/boolean-operations/parking-lot-NOT.png | We tend to describe the subtraction of a set with a NOT operator. | 2400x750

We can, of course, combine these filters together using parenthesis to indicate the order that operations should take place. So to fetch all the front-wheel drive cars with some electrification that aren't yellow we can write `((E OR H) AND F) NOT Y`.

::fig /diagrams/boolean-operations/venn3.png | Three sets, seven regions |

::fig /fonts-and-vectors/boolean-operations/parking-lot-combined.png | We can combine operators using parenthesis to dictate the order they are applied in. | 2400x750

There's an easier way to visualize these operations, if we think of membership to a set as either being true or false we can describe the `OR` (union) operator in this table.

::fig /diagrams/boolean-operations/tor.png | tor |

::fig /fonts-and-vectors/boolean-operations/OR-table-1.png | A union of two sets represented by an OR truth table. | 2400x682

There are four possible states for the output, depending on the value of the input. The output is true when either of the inputs are true and false when neither of the inputs is true. This is, of course, a union.

We can substitute true and false with 1 and 0 respectively to slightly alter the table. The result is now 1 when both the inputs are 1 and 0 if either input is 0.

::fig /fonts-and-vectors/boolean-operations/OR-table-2.png | We can substitute true and false with 1 and 0. | 2400x484

The `AND` (intersect) operator table looks as follows, where the output is 1 only when both of the inputs are 1 and for all other cases it is 0.

::fig /diagrams/boolean-operations/tand.png | tand |

The last two operations follow the same pattern. `XOR` - exclusive or, sometimes called *exclude* - outputs 1 when the inputs are *different* and 0 when they match. And `NOT` is the odd one out: it takes a single input and just flips it, turning the shape into everything except itself.

::fig /diagrams/boolean-operations/txor.png | txor |

::fig /diagrams/boolean-operations/tnot.png | Not: the only operation with one input |

::fig /diagrams/boolean-operations/xorderiv.png | XOR as union minus intersection |

These four little tables - union, intersect, exclude, and the loner NOT - are the entire vocabulary of boolean operations. Every "combine these shapes" button in every design tool you've ever used is one of them, and the algorithms we're about to look at are just ways of computing them for arbitrary vector geometry.

::fig /diagrams/boolean-operations/tnotb.png | tnotb |

::fig /diagrams/boolean-operations/demorgan.png | De Morgan's law |

## From logic to geometry

::fig /diagrams/boolean-operations/bitmap.png | The same logic on pixels |

So how do we actually intersect two vector shapes? The tables tell us what the answer should *mean* - a point is in the result if it's in both shapes, say - but vectors aren't made of points, they're made of paths. We need a procedure.

The classic approach, going back to the Greiner-Hormann algorithm, works in three stages:

::fig /diagrams/boolean-operations/stage1.png | Stage 1: find every crossing |

::fig /diagrams/boolean-operations/crossparity.png | Inside or outside: count crossings |

1. **Find the crossings.** Walk the edges of both shapes and compute every intersection point between an edge of shape A and an edge of shape B. Split the paths at those points, so every segment is now entirely inside or outside the other shape.

2. **Classify the segments.** For each segment, ask: is this piece of the boundary inside the other shape or outside it? A quick point-in-shape test on the segment's midpoint answers that - the same inside/outside question the [scanline fill](/chapters/rasterisation-and-anti-aliasing) has to answer.

::fig /diagrams/boolean-operations/stage2.png | Stage 2: is each piece inside or outside the other shape? |

::fig /diagrams/boolean-operations/pip.png | Point-in-shape test: count crossings on a ray |

3. **Keep the right segments.** Now the boolean tables do their work. For a union, keep the segments that are *outside* the other shape - they form the outer boundary. For an intersection, keep the ones *inside*. For a difference, keep A's outside segments plus B's inside segments, traversed backwards. Stitch the kept segments together and you have your new path.

::fig /diagrams/boolean-operations/stage3.png | Stage 3: keep the right pieces |

That's really it. The intersection of two shapes is made of the pieces of their outlines that happened to wander inside each other. Once you see it, you can't unsee it in every rounded boolean icon.

::fig /diagrams/boolean-operations/results.png | The resulting outlines |

::fig /diagrams/boolean-operations/compound.png | Results can have holes and several pieces |

## Why it's harder than it sounds

::fig /diagrams/boolean-operations/degen.png | Degenerate cases: where the tidy algorithm breaks |

If that sounded suspiciously tidy, welcome to computational geometry, where everything is 10% algorithm and 90% edge cases. The real world throws degeneracy at you relentlessly: edges that overlap exactly, intersections that land precisely on a vertex, shapes that touch at a single point, curves that graze each other tangentially, and - the silent killer - floating point rounding that makes an intersection point land a hair inside one shape and a hair outside the other, depending on which way you compute it.

A robust boolean library spends most of its code on this: snapping near-misses together, deciding consistently which shape owns a shared edge, and guaranteeing that "inside" and "outside" are computed the same way everywhere. Get it wrong and the output path has a crack in it - which the [fill algorithm](/chapters/rasterisation-and-anti-aliasing) will find for you, at render time, in production.

::fig /diagrams/boolean-operations/nearmiss.png | Near-misses: are these edges the same? |

::fig /diagrams/boolean-operations/tangent.png | Tangent shapes |

The curved versions are worse. Our edges so far have been [Bézier curves](/chapters/drawing-curves), and intersecting two cubics means solving for where two parametric curves cross - a ninth-degree polynomial with no closed-form solution. In practice we subdivide the curves into tiny pieces until the intersections can be found numerically. Beautiful maths, endless patience.

::fig /diagrams/boolean-operations/curves.png | Curves can cross many times |

::fig /diagrams/boolean-operations/bezierints.png | Curve and curve intersections |

## Why subtract is the one that matters

::fig /diagrams/boolean-operations/winding.png | Holes: same direction fills, opposite direction cuts |

All four operations earn their place, but *subtract* is quietly the most useful of them, for a reason that has nothing to do with geometry: *holes*.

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

## What "inside" means, exactly

Before a program can union two shapes it has to answer a simpler question: is this point inside this shape? For a circle, that is a distance comparison. For the shapes people actually draw, it is not.

A path in a vector file is a set of curves that may cross themselves, may run in either direction, and may consist of several separate loops. Whether a given point counts as inside depends on a rule, and there are two rules in common use.

The **non-zero winding rule** counts how many times the path wraps around the point. Draw a line from the point out to infinity and count each time the path crosses it: add one for a crossing in one direction, subtract one for a crossing in the other. If the total is not zero, the point is inside. This is the rule most vector editors use by default, and it is why a shape drawn as two nested circles in the same direction is solid all the way through, while the same two circles drawn in opposite directions has a hole.

The **even-odd rule** just counts crossings and ignores direction: odd is inside, even is outside. It gives you the hole automatically, without caring which way the loops were drawn.

The same path can mean two different shapes depending on the rule, and the rule is a property of the fill, not of the geometry. If you have ever opened an SVG and found a hole where you expected solid colour, or the reverse, this is almost always why.

## The three operations, and the fourth one nobody names

Union, intersection and difference are the ones in the menu. The fourth is **exclusive or**, and it is the one that makes the set complete: everything in either shape but not both. In logic it is XOR; in geometry it is the shape you get when you subtract each shape from the other and union the results.

All four are defined the same way: take the boundary of each shape, split every curve at every point where the two boundaries cross, keep the pieces that satisfy the rule, and stitch them back into closed loops. That is the entire algorithm, and it is called boundary evaluation.

Everything hard about booleans lives in the second step. Splitting curves at intersections is a root-finding problem, and root-finding on cubic Béziers has no closed form. Programs solve it numerically, which means they solve it approximately, which means two curves that should cross at exactly one point can produce two intersections a nanometre apart, or none at all.

## Why the seams are where it breaks

The failure mode of a boolean operation is almost never a wrong shape. It is a correct shape with a bad seam.

When two edges are nearly parallel and nearly touching, the intersection routine has to decide whether they cross, and the answer can flip with the last bit of a float. Get it wrong and you produce a sliver: a degenerate loop with zero area, or a pair of edges that run alongside each other and then diverge. The result renders fine at screen resolution and explodes the moment someone zooms in, or tries to extrude it, or sends it to a laser cutter.

This is why serious geometry kernels - CAD programs, font compilers, 3D modelling tools - spend most of their complexity not on the boolean maths but on robustness: snapping coordinates to a grid, using exact arithmetic where it matters, merging points within a tolerance, and refusing to produce a result that fails a validity check. It is also why the same two shapes can boolean cleanly in one program and produce garbage in another.

::interactive ops

The interactive above is the definition, drawn: every pixel asks "is this point in A, and is this point in B", and the operation decides what to do with the answer. Real vector software does not work pixel by pixel, but it is doing the same test on the boundary.

## Where they run

Fonts are the biggest user. A glyph like the letter O is not two curves, it is an outer contour and an inner contour, and the hole is produced by the winding rule rather than by subtraction. When a type designer overlaps two shapes and merges them, the font editor runs a boolean and rebuilds the contours, which is why a badly built glyph can look fine and still fail to render in a different rasteriser.

Then there is every vector editor, every CAD package, every map renderer that unions administrative boundaries, and every game that builds a mesh from overlapping boxes. And there is one place it shows up that surprises people: [signed distance fields](/chapters/rays-and-sdfs). Union, intersection and subtraction of distance fields are a `min`, a `max` and a `max(a, -b)` - the same three operations, with none of the seam problems, because the shapes are never converted to boundaries at all. That is the trade in one line: boundary booleans are exact and fragile, field booleans are approximate and bulletproof.
