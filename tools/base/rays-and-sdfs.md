<!-- chunk 1243.9ee8f907a9a744e3.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/rays-and-sdfs/hero.png | Signed distance fields showing the distance from the surface of a shape | 2400x1052

We know from the chapters so far that {{gpu|GPUs}} think in triangles and so we build complicated geometries out of meshes of triangles. But it takes a lot of data to store all those {{vertex|vertices}} and pass them between {{shader|shader}} stages.

Well, turns out we can use a clever piece of maths called a {{signed-distance-function|Signed Distance Function}} combined with a technique called {{raymarching|raymarching}} to render shapes without the overhead of storing meshes.

---

## What's a signed distance field?

The idea is almost stupidly elegant. Instead of describing a shape by its surface - all those triangles and vertices - we describe it by a function. Give the function any point in space, and it returns the *distance to the closest point on the shape's surface*. Positive outside, negative inside, zero on the boundary. That's the "signed" part.

A sphere is the classic example because its function fits on one line: the distance from your point to the sphere's center, minus the radius. `length(p - c) - r`. No mesh, no vertices, no stored data at all - the sphere exists purely as maths. A box is a few more lines. A torus, a few more.

Here's the part that should make you suspicious: if shapes are functions, then *combining shapes* is just combining functions. Want the union of two shapes? Take the `min` of their distances - the closest surface wins. Want the intersection? Take the `max`. Want to subtract one shape from another? Negate one and take the `max`. The entire [boolean operations](/chapters/boolean-operations) toolkit collapses into one-liners.

And it gets better. Want to smoothly blend two shapes together, like liquid metal merging? Blend their distance fields with a soft minimum and they melt into each other. Want to repeat a shape infinitely? Wrap the input coordinates with `mod` before evaluating. Want to hollow a shape out, or give it thickness? Subtract a constant from the distance. Each of these is a line or two of code, which is why SDF people sound slightly unhinged when they talk about it. They're not wrong.

## Raymarching: rendering with no geometry

So we have shapes made of functions. How do we draw them? We can't rasterise triangles - there are none. Instead we use {{ray-casting|ray casting}}: for every pixel on the screen, we fire a ray from the camera into the scene and ask "what does this ray hit?"

The naive way to answer that is to step along the ray in tiny increments and check the distance function at each point, waiting for a value near zero. That works but it's horribly slow - thousands of evaluations per pixel.

Raymarching is the clever version, and it exploits a beautiful property of the distance field: *the value tells you how far you can safely jump*. If the distance at your current point is 2 units, then no surface can possibly be within 2 units of you - so you can leap 2 units along the ray without any chance of stepping past the surface. Far from everything? Giant steps. Close to something? Tiny, careful steps.

```
   camera ●
           \
            \      d=3.2
             ● - - - - -○  big step
              \
               \  d=1.1
                ● - - ○  smaller step
                 \
                  ● ○  d=0.01 → hit!
              __________
             (  sphere  )
```

A few dozen iterations usually lands you on the surface with plenty of precision. It's one of those algorithms that feels like cheating the first time you see it: the function doesn't just describe the shape, it actively guides the search for it.

## Lighting without normals

Okay, we've hit the surface. To shade the pixel we need to know which way the surface faces - the normal. With a mesh you'd store normals at the vertices. We have no vertices. We have a function.

So we ask the function. The direction in which the distance increases fastest *is* the surface normal - mathematically, the gradient of the field. And we can estimate it numerically: sample the distance a tiny step in +x and -x, a tiny step in +y and -y, and +z and -z, and look at the differences. Six extra function calls and we have our normal, no geometry required.

The same trick cascades. {{ambient-occlusion|Ambient occlusion}} - the soft darkening in crevices - can be estimated by sampling the field along the normal: if other geometry crowds the space just above the surface, that spot gets less ambient light. Soft shadows come from marching a ray towards the light and tracking how *close* it passes to occluders, using those same safe distances. Even reflections are just "march another ray from the hit point". The distance field keeps answering every question we ask it.

## Why anyone cares

If GPUs think in triangles and rasterisation is so fast, why bother with all this? A few reasons.

Resolution independence, for one: an SDF shape is a mathematical object, so it's perfectly smooth at every zoom level - no polygon edges, ever. Text rendering uses exactly this: many modern font renderers store glyphs as 2D signed distance fields and evaluate them at render time, which is how you get crisp text at any size from a tiny texture.

Compactness, for another: a function is a few bytes. The demoscene builds entire worlds - cities, landscapes, machinery - in executables smaller than this paragraph, because everything is procedural maths evaluated at render time.

And then there's [Shadertoy](https://shadertoy.com), where people write raymarched SDF scenes in a single {{fragment-shader|fragment shader}} and share them online. Some of what they produce - oceans, nebulae, fractal cathedrals - comes from a few hundred lines of code with no assets whatsoever. It's hard to look at that and not feel like the whole triangle-mesh edifice is missing something.

Triangles won because they're general and hardware-friendly. But signed distance fields are a reminder that there's more than one way to describe a world - and that sometimes the shortest description is a question you can ask of any point in space: *how close am I?*
