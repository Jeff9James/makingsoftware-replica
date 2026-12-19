<!-- chunk 1243.9ee8f907a9a744e3.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/rays-and-sdfs/hero.png | Signed distance fields showing the distance from the surface of a shape | 2400x1052

We know from the chapters so far that {{gpu|GPUs}} think in triangles and so we build complicated geometries out of meshes of triangles. But it takes a lot of data to store all those {{vertex|vertices}} and pass them between {{shader|shader}} stages.

Well, turns out we can use a clever piece of maths called a {{signed-distance-function|Signed Distance Function}} combined with a technique called {{raymarching|raymarching}} to render shapes without the overhead of storing meshes.

## A shape as a function

A signed distance field describes a shape without describing its surface. You give the function a point in space and it returns the distance to the nearest point on the surface, which is positive outside the shape, negative inside it and exactly zero on the boundary. The sign is what makes it a field rather than a distance, and it is the part that lets a renderer tell inside from outside without any extra test.

A sphere is one line, the length of the vector from the centre minus the radius. A box takes about ten, because each axis has to be clamped separately and the answer is the distance to the nearest face plus a correction for the corners. A torus is a length from a circle and a length from a tube, and a plane is a dot product. That is why almost every primitive shape in this chapter fits on a line or two of code.

::fig /diagrams/rays-and-sdfs/circle.png | The distance field of a circle. Negative inside, positive outside, zero exactly on the boundary.

A voxel grid is the other way to store a shape without triangles, and the difference is worth being clear about. A grid of ones and zeros says whether each cell is inside or outside, so the surface is a staircase whose step size is the cell size. A grid of distances says how far each cell is from the surface. That is the same storage, and it is enough information to rebuild a smooth surface at any resolution.

::fig /diagrams/rays-and-sdfs/samples.png | Sample the field at any point and it tells you how far away the nearest surface is, and which side you are on.

The size of the number is worth pausing on, because it is not a normalised quantity. At a point one metre from a sphere the field returns one metre, at ten metres it returns ten, and inside the shape it returns a negative number whose magnitude is the distance to the nearest way out. That single number carries more information than a triangle does, which knows only where its three corners are.

Transforms are applied to the input rather than to the shape. To move a sphere you subtract the position you want from the point you were given, and the field then reports distances as if the sphere had moved. Rotating means multiplying by the inverse of a rotation matrix, and scaling means dividing the input, which is also why non-uniform scale breaks the distance property.

::fig /diagrams/rays-and-sdfs/formula.png | The whole sphere is one expression: distance from the centre, minus the radius.

What makes the representation useful is that the shape is a function, so combining shapes is combining functions. The union of two shapes is the minimum of their distances, because the closest surface is the one that wins. The intersection is the maximum, because a point inside both is at distance zero from both, and subtracting one shape from another is a negation followed by a maximum.

::fig /diagrams/rays-and-sdfs/ops.png | Union takes the smaller distance, intersection the larger, and subtraction flips one shape first.

That is the whole of constructive solid geometry in three operators, and it is the reason a scene made of fields can be assembled at runtime rather than baked into a file. A machinist would recognise the operations, because union, intersection and difference are exactly the three booleans a lathe or a milling machine performs on a block of metal.

The operations go further than the three boolean ones. A smooth minimum blends two fields over a radius, so two spheres merge like a drop of mercury joining another, and the size of that radius decides how soft the join looks. Wrapping the input coordinates with a modulo gives an infinite grid of copies from a single shape, and subtracting a constant from the distance inflates the surface by that amount.

::fig /diagrams/rays-and-sdfs/smooth.png | A smooth minimum replaces the sharp seam with a blend. A bigger k gives a softer join.

::fig /diagrams/rays-and-sdfs/modifiers.png | Small changes to the distance give you rounded corners and hollow shells.

::fig /diagrams/rays-and-sdfs/repeat.png | Folding space with mod draws an infinite grid of shapes from a single sphere.

Folding space is the trick that makes procedural scenes practical. If the field for a single pillar is correct, then the field for an infinite colonnade is that same function evaluated at the fractional part of the x coordinate. every copy of the pillar lives in its own cell of the grid. One shape, one line of arithmetic, and an unbounded scene that costs the same to describe as the shape it repeats.

A primitive can also hand back its own normal analytically, which is exact and costs nothing. The gradient of a sphere is the direction from its centre, the gradient of a plane is the plane's normal, and the gradient of a box is a sign vector per axis. Shaders use the analytic normal where they can, and fall back to sampling the field where they cannot.

::fig /diagrams/rays-and-sdfs/optable.png | The handful of operations that build almost every SDF scene.

The field is also resolution independent in a way a mesh is not. A triangle mesh approximates a curve with flat pieces. a sphere is a polyhedron with more or less visible facets depending on how many triangles you spent on it, and the facets appear the moment you zoom in. A distance field is the exact mathematical surface at every zoom level, because there is nothing to tessellate.

::fig /diagrams/rays-and-sdfs/mesh.png | A polygon mesh approximates a curve with flat pieces. The distance function is exact at every zoom level.

A sphere as a mesh at a quality that survives a close-up is a few thousand triangles, which is a few thousand vertices of position and normal and texture coordinates, which is tens of kilobytes. The same sphere as a field is four numbers, three for the centre and one for the radius, and the shader that evaluates it is a dozen instructions. The saving is not the point, though it is real, and the point is that the shape never stops being exact.

A scene function is usually a tree rather than a list. The root is a union of a few large groups, each group is a union of objects, and each object is a primitive with a transform applied to its input. That shape matters for performance, because a union of distances is a minimum and a minimum can stop early once any branch returns a small number.

::fig /diagrams/rays-and-sdfs/scene.png | A scene is one function, assembled from smaller shape functions with the operations we saw earlier.

There is a catch hidden in all of this, and it is the catch that shapes everything in the next section. The function has to return a true distance, not something that merely grows and shrinks in the right places. Scaling a sphere on one axis gives an ellipse, and the expression that described the sphere still returns a number, but that number is now an approximation that can be larger than the real distance from some directions. A field that overstates the distance will let a renderer step through the surface, so the property that matters is a bound rather than an equality.

Anti-aliasing falls out of the same number almost for free. The field at a pixel tells you how far that pixel is from the nearest edge, so a value near zero means the pixel sits on a boundary and should be blended. That is a better edge than a supersampled mesh gets, and it costs one extra evaluation rather than four samples.

The formal name for the property is a Lipschitz constant of one, which says that the field can never change faster than the distance you move. A true distance field has that constant by definition, an approximation has it up to some factor, and the practical version of the question is how much to divide the step by before you trust it. Everything else in this chapter is a consequence of that one bound, including the reason raymarching is fast and the reason it sometimes misses a thin object entirely.

Two dimensions are a special case worth knowing about, because the same maths runs in a UI. A rounded rectangle, a pill, a chevron and a star are all a line or two of arithmetic in 2D, and a shader can draw any of them at any resolution with no texture at all. Extruding a 2D field along the third axis turns the shape into a solid with rounded edges.

## Marching to the surface

Rendering a field starts with a ray per pixel, fired from the camera through the pixel into the scene, which for a 1080p frame is 2,073,600 rays before anything has been drawn. There are no triangles to rasterise and no depth buffer to fill, so each of those rays has to find its own answer by asking the field questions along its length.

The camera work is the same as any renderer. Each pixel maps to a direction through a virtual screen, the field of view decides how wide that screen is, and the ray starts at the camera and travels along the direction. Rays diverge as they leave the camera, which is why a wide field of view costs more than a narrow one.

::fig /diagrams/rays-and-sdfs/raycast.png | One ray per pixel, fired from the camera through the screen into the scene.

The loop itself is short enough to write out, and seeing it makes the rest of the section easier to follow. The shader tracks a position and a total distance travelled, and each pass asks the field for the distance at the current point. If that number is small enough the loop stops with a hit, and otherwise the position moves forward by that distance.

```
float t = 0.0;
for (int i = 0; i < 128; i++) {
    float d = scene(ro + rd * t);
    if (d < 0.001) return hit(ro + rd * t);
    t += d;
    if (t > 100.0) break;
}
return sky(rd);
```

The naive way to find the surface along a ray is to step forward in tiny fixed increments and test the field at every one. It is correct as long as the increments are smaller than the thinnest object in the scene, and it is hopelessly slow. most of those samples are nowhere near a surface and every one of them costs a full scene evaluation.

::fig /diagrams/rays-and-sdfs/naive.png | Stepping in tiny fixed increments is safe but expensive.

Sphere tracing, which John Hart published in 1996, uses the field to take the largest safe step instead. If the field says the nearest surface is 0.4 away, then nothing exists within 0.4 of the current point, so the ray can advance 0.4 without any chance of passing through something. The process repeats from the new point, and the step sizes shrink automatically as the ray approaches a surface.

::fig /diagrams/rays-and-sdfs/spheretrace.png | The dotted circle around each point is a region the distance field guarantees is empty, so the next step can safely be that long.

Real shaders jitter the starting point of each ray by a fraction of a pixel and accumulate several frames. One frame then looks noisy and the average looks smooth, which is the same trade a path tracer makes. It works because the error from a short march is random rather than biased, so averaging removes it.

::fig /diagrams/rays-and-sdfs/fast.png | The same ray with distance-guided steps: far fewer evaluations.

A ray heading straight at a surface takes huge steps and arrives in a handful of iterations. the whole image usually resolves in a few dozen evaluations per pixel rather than the thousands a fixed step would need. That is the entire trick, and it is worth stating plainly, because everything else about raymarching is engineering around it. The field tells you how far you can go, so you go that far.

The loop has three exits, and each of them is a decision rather than a detail. If the distance falls below a small threshold the ray has hit something. If the total distance travelled passes a maximum the ray escaped into the sky. If the iteration budget runs out the pixel is treated as a miss, which is why some raymarched scenes show faint halos where a surface should be.

The guarantee only holds for an exact distance field, and most fields in practice are not exact. An overestimate is dangerous, because the ray takes a confident step and lands inside the shape, so production shaders multiply every step by a safety factor of about 0.8 and accept the extra iterations that follow. That single number is the difference between a renderer that works on arbitrary scenes and one that works only on spheres.

::fig /diagrams/rays-and-sdfs/lipschitz.png | The step is safe because the field cannot overstate the distance. Step by more than it says and you can jump straight through a thin surface.

::fig /diagrams/rays-and-sdfs/approx.png | A sphere scaled on one axis. The field says 200, the surface is 100 away, and one step goes straight through it.

Inigo Quilez published the standard correction in 2015, and it divides the field by the length of the gradient rather than by a fixed constant. That turns any field into a bound that is valid everywhere, at the cost of a few extra evaluations to estimate the gradient. it is why a scene full of stretched and squashed primitives still renders without holes.

The cost is unevenly distributed across the frame. Rays that graze a surface stay close to it for their whole length, so the field stays small and the steps stay short. That is why silhouettes and the edges of objects are the expensive part of a raymarched image. A step-count heatmap of a rendered frame looks like an edge detector, with the interiors cheap and the outlines burning.

::fig /diagrams/rays-and-sdfs/grazing.png | A ray that grazes a surface is always close to it, so the steps stay short.

Shadows can be marched with a cheaper rule than a full ray. Walk towards the light and keep the smallest ratio of distance travelled to field value, and that single number becomes the shadow term. It is one loop with one division per step, it produces a soft edge for free, and it is why raymarched scenes usually have softer shadows than their geometry implies.

::fig /diagrams/rays-and-sdfs/stepheat.png | A schematic of how many steps each pixel needs. Pixels near silhouettes cost the most.

The march stops when the field returns a value below an epsilon, which is a resolution decision rather than a correctness one. An epsilon that is too large stops the ray short of the surface and inflates the shape, and an epsilon that is too small makes grazing rays creep towards a surface they will never quite reach. Thin surfaces are the failure case that bites hardest, because a ray can pass between two surfaces closer together than the epsilon and the object simply never appears. Epsilon is therefore a scale dependent number rather than a constant. A scene measured in metres needs a different epsilon from one measured in millimetres, and a scene that spans both needs a rule that adapts. Most shaders set it relative to the distance travelled, so a far away surface is allowed a looser hit than a near one.

::fig /diagrams/rays-and-sdfs/eps.png | The same sphere at three epsilons. Too large and the surface moves; too small and the cost goes up for nothing.

The loop above is also why a raymarched scene is hard to profile. The work per pixel depends on where the pixel is, so the cost of a frame is not the pixel count multiplied by a constant. A frame with a large object in front of the camera is cheaper than the same frame with the object moved to the edge.

The arithmetic of the whole frame is worth doing once, because it explains why raymarched scenes are usually small and simple. Sixty frames a second at 1080p is 124 million pixel evaluations per second, and at forty steps per pixel that is five billion field evaluations per second, each one of which runs the entire scene function. A modern card manages it on a scene of a few dozen primitives, and a mesh renderer would not notice the same scene at all.

Hardware changed the balance without changing the algorithm. Early sphere tracing ran on a single core and a full frame took seconds, and the same code on a modern card runs every pixel in parallel and finishes in milliseconds. The card does not accelerate the field itself, because there is no hardware for a distance function. It accelerates the fact that every pixel is doing the same independent work.

Bounding volumes are the standard defence against that cost. A cheap box or sphere around each group of shapes is tested first, so a ray that misses the group never evaluates the shapes inside it, and the field only runs where something could be. The same idea applied at a coarser level is what lets a raymarched scene hold more than a handful of objects.

Overrelaxation is the other trick, and it is the one that feels like cheating. Sphere tracing takes the largest step the field allows, which is conservative because the nearest surface is rarely straight ahead. a shader can take a step half again as long and back off if the field says it went too far. It converges faster in the common case and it never misses a surface, because the back-off restores the guarantee.

A field can also be sampled into a texture once and marched afterwards, which is how the technique reaches scenes that are too expensive to evaluate analytically. The texture holds the distance at every point in a grid, the shader reads it with trilinear interpolation, and the result is a field that costs a texture fetch instead of a function call. The cost moves from runtime to a bake, and the price is resolution, because a grid cannot hold detail smaller than its cells.

## Shading without normals

A surface hit is not enough to shade a pixel, because lighting needs to know which way the surface faces, and a mesh would have stored that normal per vertex. A field has no vertices and no faces, so the normal has to be estimated from the field itself. That is done by sampling the distance a small step either side of the hit point on each axis and taking the differences.

::fig /diagrams/rays-and-sdfs/normal.png | Sample the field a tiny step either side of the hit point on each axis. The differences point away from the surface.

That is a numerical gradient, and it costs six extra evaluations for the three axes. A cheaper variant samples four points at the corners of a tetrahedron around the hit point and combines them with fixed weights. That brings the cost down to four evaluations and produces a normal that is slightly noisier and usually indistinguishable in a finished frame.

Materials are where a field renderer has to improvise. A mesh pipeline carries texture coordinates per vertex, and a field has no surface to unwrap, so patterns are generated from the position of the hit point instead. Marble veins, rust, wood grain and noise all become functions of a three dimensional point, which is why procedural texturing and raymarching grew up together.

::fig /diagrams/rays-and-sdfs/lighting.png | Diffuse brightness depends on the angle between the normal and the direction to the light.

With a normal in hand, the lighting is the same arithmetic a mesh renderer does. The dot product of the normal and the direction to the light gives a number between minus one and one, which becomes diffuse brightness, and a second term raised to a power gives the highlight. The difference is only that a mesh renderer interpolates a normal it stored, and a field renderer differentiates a function it can evaluate anywhere.

The same trick produces the effects that make raymarched scenes look expensive. Ambient occlusion compares how far the nearest surface should be with how far it actually is, and darkens the places where other geometry crowds the space above the surface. Soft shadows come from marching a second ray towards the light and tracking the closest it passes to any occluder, and reflections are just another march from the hit point. Roughness is faked by blurring what a reflection ray returns. A sharp reflection samples one direction, and a rough one samples several and averages them, which costs more rays per pixel. Cheaper shaders mix the reflection with the surface colour by a roughness term, and accept that the result is a look rather than a simulation.

::fig /diagrams/rays-and-sdfs/ao.png | Ambient occlusion compares how far the nearest surface should be with how far it actually is.

Ambient occlusion in a field is a loop rather than a texture. March a short distance along the normal, sample the field at each step. accumulate a term that grows when the field returns less than the distance you have walked, because that means something is closer than it should be. The sum is the occlusion, and it costs eight or sixteen extra evaluations rather than the baked texture a mesh pipeline would need.

Shadow rays need a bias for the same reason mesh shadow maps do. A ray that starts exactly on the surface reports a hit on the surface it started from, so the shader offsets the origin along the normal by a small amount. Too small and the surface shadows itself in stripes, too large and the shadow detaches from the object.

::fig /diagrams/rays-and-sdfs/softshadow.png | Marching towards the light and tracking the closest miss gives a soft-edged shadow.

Soft shadows come from the same idea applied along the light direction. Instead of asking whether a ray to the light is blocked, the shader asks how close it came to being blocked. a ray that passes near an occluder produces a partial shadow while one that passes far away produces none. The width of the penumbra is a parameter rather than a physical consequence, which is why raymarched shadows often look slightly softer than the geometry would suggest.

Reflections are the cheapest of the three, because a reflection is just another ray. The hit point, the reflected direction, the same march, and the colour that comes back is what the surface shows. Recursion costs a full second march per bounce, which is why raymarched scenes usually stop after one bounce and fake the rest with an environment colour.

The shader is also where the technique stops being a renderer and becomes a way of drawing. Because the whole frame is one fragment shader, a scene can be a function of time with no animation system at all. Every object moves because its position is a sine of the clock, and the shader has no idea that anything is animating.

::fig /diagrams/rays-and-sdfs/pipeline.png | One instance of the shader runs this sequence for every pixel on screen.

The whole sequence is one shader invocation per pixel, and that is the design. There is no geometry stage, no vertex buffer and no rasteriser, so the cost of a frame is the number of pixels multiplied by the work per pixel. the work per pixel is a loop whose length nobody knows in advance. A frame full of silhouettes costs several times a frame full of flat surfaces, which is the opposite of how a triangle renderer behaves.

Fog, refraction and depth of field all come from the same primitive. A ray that misses everything can sample a field as it travels and accumulate density, which gives volumetric fog. a ray that enters a surface can be bent by the normal and marched again inside the shape, which gives glass. None of those need a separate system, because the renderer already knows how to ask the field a question anywhere in space.

The cost of all this is why raymarched shaders are written with an iteration budget rather than an accuracy target. A shader that runs two hundred steps per pixel will look better and run at a tenth of the speed, and the artist's job is to find the smallest number that hides the difference. That is a different way of thinking about quality than a triangle budget, and it is the reason the same scene can be tuned from a demo to a shipping game without changing a line of the geometry.

Ambient light in a field is often faked with a gradient rather than measured. A term that mixes a sky colour with a ground colour using the normal's vertical component costs three instructions, and it looks convincing for outdoor scenes. Real environment lighting needs a prefiltered map and a lookup, which is the same cost a mesh renderer pays. The sign in signed distance field is doing more work than it looks. An unsigned field tells you how far away the nearest surface is and nothing about which side you are on, which is enough to draw a surface and not enough to know whether a point is inside it. The sign is what makes the field a description of a solid rather than a shell.

## Where it beats triangles, and where it does not

The niche where distance fields have quietly won is text. Valve published a technique in 2007 that stores each glyph as a small distance field texture and thresholds it at render time. a 32 pixel texture produces sharp text at any size, because the field carries the shape between the pixels rather than the pixels themselves. Chris Green's paper is the reason a game can render a hundred different font sizes without a hundred texture atlases.

::fig /diagrams/rays-and-sdfs/fontsdf.png | A small distance texture can be thresholded to draw sharp text at any size.

The same technique extends past text. A distance field texture of a logo, an icon or a whole sprite sheet can be scaled, outlined, glow-shadowed and blurred at runtime from one small asset. those effects are arithmetic on the field rather than filtering of the pixels. A multi-channel variant published by Viktor Chlumský in 2014 keeps sharp corners by storing the distance to each edge separately, which is what modern font renderers use.

Collision is where the field quietly beats the mesh outside rendering. Pushing a point out of a shape is the field's own value applied along its gradient, so a sphere colliding with a wall resolves in one evaluation. A character controller built on fields never tunnels through a wall, because the field knows how far away the wall is from anywhere.

The second niche is procedural detail, where a function is smaller than the geometry it describes. The demoscene builds whole cities into executables of a few kilobytes, and Inigo Quilez, who popularised the technique through Shadertoy from 2013, produces oceans and nebulae from a few hundred lines with no assets at all. Claybook in 2018 shipped a commercial game built on distance fields rather than triangles, which was unthinkable a decade earlier. Neural fields are the newest version of the same idea. A neural radiance field, published by Ben Mildenhall and colleagues in 2020, marches rays through a scene and asks a small network for the colour and density at each sample. The march is the same loop as this chapter, and only the thing being sampled has changed.


A field is fast to evaluate when it is a shallow tree of cheap operations. Each primitive costs a handful of instructions, each union costs a minimum, and a scene of fifty primitives is a few hundred instructions per sample. A scene with loops, branches and texture fetches can cost ten times that, which is why the fastest raymarched scenes look designed for the shader rather than modelled.

The reason triangles still win the rest of the market is throughput. A modern GPU rasterises triangles with hardware built for nothing else, and it can push billions of them per second. a raymarched frame asks every pixel to run a loop of dozens of steps with a full scene evaluation inside each one. Distance fields trade raw throughput for compactness and resolution independence, and for a scene with a lot of repeated detail that trade is worth making.

The comparison that matters in practice is cost per pixel rather than cost per shape. A rasterised triangle costs a fraction of a nanosecond once it is on screen, because the hardware is built for exactly that. A raymarched sample costs a few nanoseconds and a pixel needs dozens of samples, so a field scene is far more expensive per pixel than a mesh of the same complexity.

The memory trade has a second half that rarely gets mentioned. A mesh can be streamed, so a large world only holds the parts near the camera, while a field is a function that has to be evaluated wherever a ray goes. That makes fields cheap for small detailed things and expensive for large sparse ones, which is the opposite of how mesh budgets usually work.


The trade shows up most clearly in memory. A mesh of a detailed character is megabytes of vertices and an index buffer, streamed from disk and uploaded to the card, and it is the same megabytes whether the character is on screen or not. A field for the same character can be a small tree of operations, and its cost appears at render time instead. That is a good trade when memory is short and a bad one when the card is already busy.

Unreal Engine 5 uses both, and that is the most useful evidence about where the boundary sits. Its software ray tracing marches against mesh distance fields, a hierarchy of distance fields baked from the triangle meshes, because a field can be queried from anywhere without knowing which triangle is involved. The triangles are still there for the primary visibility, and the fields do the diffuse lighting, which is a job that needs many rays from the same point and does not need them to be exact.

That cost ratio is why fields appear where the alternative is worse. An infinite grid of pillars cannot be a mesh at all, because there is no finite mesh of an infinite object. A shape that changes every frame is cheap as a function and expensive as a rebuilt mesh. The technique wins where the shape is a formula rather than an asset.

There is one more consequence worth knowing, which is that the field can be sampled anywhere, including inside the shape. That is what makes it useful for collision, for volume rendering, for soft shadows and for anything that needs to ask how far away the nearest surface is rather than which triangle was hit. A physics engine that stores a field can push a sphere out of a wall with one evaluation, and it never needs to know where the wall's triangles are.

Toolpaths are the same question asked by a machine instead of a shader. A computer-controlled mill needs to know how far the cutting head is from the surface at every point along its path, which is exactly the number a field returns. Toolpath generators built on fields handle organic shapes that would need a much harder mesh offset. Baking a field from a mesh is the usual way to get both. The mesh is sampled into a grid of distances once at load time, and the shader then reads that grid instead of evaluating a function. The error is bounded by the cell size, the memory grows with the cube of the resolution, and a detailed model needs a hierarchy of grids rather than one.

The failures of the technique are worth naming too. A field that is approximated badly produces shapes that look inflated or eaten away, and the error shows up as a wobble along a silhouette rather than as a hole in the middle. Thin geometry is the worst case for marching, sharp creases are the worst case for the gradient estimate. anything that needs a true triangle-accurate intersection, such as a bullet hitting a specific spot, is better done with a mesh.

::interactive probe

Move the probe in the widget above and the dashed circle is the number the field returns at that point. Everything else in this chapter follows from that one number being honest about how far away the nearest surface is. A field that lies by a factor of two still draws a picture, and the picture has holes in it exactly where the lie was largest.

None of this makes fields a replacement for triangles, and the industry settled on using both years ago. A renderer that can draw a mesh and march a field is strictly more capable than one that can do either. The interesting work since 2018 has been in deciding which parts of a scene belong on which side of that line.

The summary is that a distance field is a different bet about where the work should happen. A mesh pays once, at build time, to convert a shape into triangles, and then pays again every frame to move them through the pipeline. A field pays nothing to store and pays on every ray, and the balance tips towards fields when the shape is repetitive, procedural or needs to be queried rather than drawn.

A field also composes with a mesh without either side giving up. A character can be a mesh and the room around it a field, and the two can be tested against each other because a mesh can be baked into a field once at load time. Most shipping engines do exactly that, which is why the technique spread without replacing the thing it competes with.

What makes the idea worth understanding is that it generalises past rendering. The same function that a shader marches through is the one a physics engine queries for contact, the one a toolpath generator follows for a milling machine. the one a font renderer samples to draw a letter at any size. A shape as a function turns out to be a more useful thing to have than a shape as a list of triangles, in every context where you need to ask a question about the shape rather than draw it.
