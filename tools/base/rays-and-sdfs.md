<!-- chunk 1243.9ee8f907a9a744e3.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/rays-and-sdfs/hero.png | Signed distance fields showing the distance from the surface of a shape | 2400x1052

We know from the chapters so far that {{gpu|GPUs}} think in triangles and so we build complicated geometries out of meshes of triangles. But it takes a lot of data to store all those {{vertex|vertices}} and pass them between {{shader|shader}} stages.

Well, turns out we can use a clever piece of maths called a {{signed-distance-function|Signed Distance Function}} combined with a technique called {{raymarching|raymarching}} to render shapes without the overhead of storing meshes.

## A shape as a function

A signed distance field describes a shape without describing its surface. You give the function a point in space and it returns the distance to the nearest point on the surface of the shape, which is positive outside the shape, negative inside it and exactly zero on the boundary. A sphere fits on one line, which is the distance from your point to the centre minus the radius, and a box takes about ten lines because each axis has to be clamped separately.

::fig /diagrams/rays-and-sdfs/circle.png | The distance field of a circle. Negative inside, positive outside, zero exactly on the boundary.

::fig /diagrams/rays-and-sdfs/samples.png | Sample the field at any point and it tells you how far away the nearest surface is, and which side you are on.

What makes the representation useful is that the shape is a function, so combining shapes is combining functions. The union of two shapes is the minimum of their distances, because the closest surface is the one that wins, and the intersection is the maximum, because a point inside both is at distance zero from both. Subtracting one shape from another is a negation followed by a maximum, which is the whole of constructive solid geometry written in three operators.

::fig /diagrams/rays-and-sdfs/formula.png | The whole sphere is one expression: distance from the centre, minus the radius.

::fig /diagrams/rays-and-sdfs/ops.png | Union takes the smaller distance, intersection the larger, and subtraction flips one shape first.

The operations go further than the three boolean ones. A smooth minimum blends two fields over a radius, so two spheres merge like a drop of mercury joining another, and the size of that radius decides how soft the join looks. Wrapping the input coordinates with a modulo gives an infinite grid of copies from a single shape, and subtracting a constant from the distance inflates the surface by that amount, which is how a sphere becomes a rounded cube.

::fig /diagrams/rays-and-sdfs/smooth.png | A smooth minimum replaces the sharp seam with a blend. A bigger k gives a softer join.

::fig /diagrams/rays-and-sdfs/modifiers.png | Small changes to the distance give you rounded corners and hollow shells.

::fig /diagrams/rays-and-sdfs/repeat.png | Folding space with mod draws an infinite grid of shapes from a single sphere.

::fig /diagrams/rays-and-sdfs/optable.png | The handful of operations that build almost every SDF scene.

The field is also resolution independent in a way a mesh is not. A triangle mesh approximates a curve with flat pieces, so a sphere is a polyhedron with more or less visible facets depending on how many triangles you spent on it, and the facets appear the moment you zoom in. A distance field is the exact mathematical surface at every zoom level, because there is nothing to tessellate.

::fig /diagrams/rays-and-sdfs/mesh.png | A polygon mesh approximates a curve with flat pieces. The distance function is exact at every zoom level.

::fig /diagrams/rays-and-sdfs/scene.png | A scene is one function, assembled from smaller shape functions with the operations we saw earlier.

## Marching to the surface

Rendering a field starts with a ray per pixel, fired from the camera through the pixel into the scene, which for a 1080p frame is 2,073,600 rays before anything has been drawn. The naive way to find the surface along a ray is to step forward in tiny fixed increments and test the field at every one, which is correct and hopelessly slow because most of those samples are nowhere near a surface.

::fig /diagrams/rays-and-sdfs/raycast.png | One ray per pixel, fired from the camera through the screen into the scene.

::fig /diagrams/rays-and-sdfs/naive.png | Stepping in tiny fixed increments is safe but expensive.

Sphere tracing, the technique John Hart published in 1996, uses the field to take the largest safe step instead. If the field says the nearest surface is 0.4 away, then nothing exists within 0.4, so the ray can advance 0.4 without any chance of passing through something, and the process repeats from the new point. A ray heading straight at a surface takes huge steps and arrives in a handful of iterations, and the whole image usually resolves in a few dozen evaluations per pixel.

::fig /diagrams/rays-and-sdfs/spheretrace.png | The dotted circle around each point is a region the distance field guarantees is empty, so the next step can safely be that long.

::fig /diagrams/rays-and-sdfs/fast.png | The same ray with distance-guided steps: far fewer evaluations.

The guarantee only holds for an exact distance field, and most fields in practice are not exact. Scaling a sphere on one axis gives an ellipse, and the expression that described the sphere no longer returns a distance, it returns something proportional to it, which can be an overestimate from some directions. An overestimate is dangerous, because the ray takes a confident step and lands inside the shape, so production shaders multiply every step by a safety factor of about 0.8 and accept the extra iterations.

::fig /diagrams/rays-and-sdfs/lipschitz.png | The step is safe because the field cannot overstate the distance. Step by more than it says and you can jump straight through a thin surface.

::fig /diagrams/rays-and-sdfs/approx.png | A sphere scaled on one axis. The field says 200, the surface is 100 away, and one step goes straight through it.

The cost is unevenly distributed across the frame. Rays that graze a surface stay close to it for their whole length, so the field stays small and the steps stay short, which is why silhouettes and the edges of objects are the expensive part of a raymarched image. A step-count heatmap of a rendered frame looks like an edge detector, with the interiors cheap and the outlines burning.

::fig /diagrams/rays-and-sdfs/grazing.png | A ray that grazes a surface is always close to it, so the steps stay short.

::fig /diagrams/rays-and-sdfs/stepheat.png | A schematic of how many steps each pixel needs. Pixels near silhouettes cost the most.

The march stops when the field returns a value below an epsilon, which is a resolution decision rather than a correctness one. An epsilon that is too large stops the ray short of the surface and inflates the shape, and an epsilon that is too small makes grazing rays creep towards a surface they will never quite reach. Thin surfaces are the failure case that bites hardest, because a ray can pass between two surfaces that are closer together than the epsilon and the object simply never appears.

::fig /diagrams/rays-and-sdfs/eps.png | The same sphere at three epsilons. Too large and the surface moves; too small and the cost goes up for nothing.

## Shading without normals

A surface hit is not enough to shade a pixel, because lighting needs to know which way the surface faces, and a mesh would have stored that normal per vertex. A field has no vertices, so the normal is estimated from the field itself, by sampling the distance a small step either side of the hit point on each axis and taking the differences, which is a numerical gradient and costs six extra evaluations.

::fig /diagrams/rays-and-sdfs/normal.png | Sample the field a tiny step either side of the hit point on each axis. The differences point away from the surface.

::fig /diagrams/rays-and-sdfs/lighting.png | Diffuse brightness depends on the angle between the normal and the direction to the light.

The same trick produces the effects that make raymarched scenes look expensive. Ambient occlusion compares how far the nearest surface should be with how far it actually is, and darkens the places where other geometry crowds the space above the surface. Soft shadows come from marching a second ray towards the light and tracking the closest it passes to any occluder, which gives a shadow with a penumbra rather than a hard edge, and reflections are just another march from the hit point.

::fig /diagrams/rays-and-sdfs/ao.png | Ambient occlusion compares how far the nearest surface should be with how far it actually is.

::fig /diagrams/rays-and-sdfs/softshadow.png | Marching towards the light and tracking the closest miss gives a soft-edged shadow.

::fig /diagrams/rays-and-sdfs/pipeline.png | One instance of the shader runs this sequence for every pixel on screen.

## Where it beats triangles, and where it does not

The niche where distance fields have quietly won is text. Valve published a technique in 2007 that stores each glyph as a small distance field texture and thresholds it at render time, so a 32 pixel texture produces sharp text at any size, because the field carries the shape between the pixels rather than the pixels themselves. Modern font renderers use a multi-channel variant that keeps sharp corners, and it is the reason a game can render a hundred different font sizes without a hundred texture atlases.

::fig /diagrams/rays-and-sdfs/fontsdf.png | A small distance texture can be thresholded to draw sharp text at any size.

The second niche is procedural detail, where a function is smaller than the geometry it describes. The demoscene builds whole cities into executables of a few kilobytes, and Inigo Quilez, who popularised the technique through Shadertoy from 2013, produces oceans and nebulae from a few hundred lines with no assets at all. Claybook in 2018 and Dreams in 2020 both shipped commercial games built on distance fields rather than triangles, which was unthinkable a decade earlier.

::fig /diagrams/rays-and-sdfs/compact.png | A function is a few bytes. A city in a mesh is megabytes.

The reason triangles still win the rest of the market is throughput. A modern GPU rasterises triangles with hardware built for nothing else, and it can push billions of them per second, while a raymarched frame asks every pixel to run a loop of dozens of steps with a full scene evaluation inside each one. Distance fields trade raw throughput for compactness and resolution independence, and for a scene with a lot of repeated detail that trade is worth making.

::fig /diagrams/rays-and-sdfs/scene2.png | The same scene as a function and as a mesh.

There is one more consequence worth knowing, which is that the field can be sampled anywhere, including inside the shape. That is what makes it useful for collision, for volume rendering, for soft shadows and for anything that needs to ask how far away the nearest surface is rather than which triangle was hit, and it is why the same data structure shows up in physics engines and in shaders that never draw a triangle at all.

::interactive probe

Move the probe in the widget above and the dashed circle is the number the field returns at that point. Everything else in this chapter follows from that one number being honest about how far away the nearest surface is.
