<!-- chunk 1243.9ee8f907a9a744e3.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/rays-and-sdfs/hero.png | Signed distance fields showing the distance from the surface of a shape | 2400x1052

We know from the chapters so far that {{gpu|GPUs}} think in triangles and so we build complicated geometries out of meshes of triangles. But it takes a lot of data to store all those {{vertex|vertices}} and pass them between {{shader|shader}} stages.

Well, turns out we can use a clever piece of maths called a {{signed-distance-function|Signed Distance Function}} combined with a technique called {{raymarching|raymarching}} to render shapes without the overhead of storing meshes.

---

## What's a signed distance field?

::fig /diagrams/rays-and-sdfs/circle.png | The distance field of a circle. Negative inside, positive outside, zero exactly on the boundary.
::fig /diagrams/rays-and-sdfs/samples.png | Sample the field at any point and it tells you how far away the nearest surface is, and which side you are on.

The idea is almost stupidly elegant. Instead of describing a shape by its surface - all those triangles and vertices - we describe it by a function. Give the function any point in space, and it returns the *distance to the closest point on the shape's surface*. Positive outside, negative inside, zero on the boundary. That's the "signed" part.

A sphere is the classic example because its function fits on one line: the distance from your point to the sphere's center, minus the radius. `length(p - c) - r`. No mesh, no vertices, no stored data at all - the sphere exists purely as maths. A box is a few more lines. A torus, a few more.

::fig /diagrams/rays-and-sdfs/formula.png | The whole sphere is one expression: distance from the centre, minus the radius.

Here's the part that should make you suspicious: if shapes are functions, then *combining shapes* is just combining functions. Want the union of two shapes? Take the `min` of their distances - the closest surface wins. Want the intersection? Take the `max`. Want to subtract one shape from another? Negate one and take the `max`. The entire [boolean operations](/chapters/boolean-operations) toolkit collapses into one-liners.

::fig /diagrams/rays-and-sdfs/ops.png | Union takes the smaller distance, intersection the larger, and subtraction flips one shape first.
::fig /diagrams/rays-and-sdfs/smooth.png | A smooth minimum replaces the sharp seam with a blend. A bigger k gives a softer join.

And it gets better. Want to smoothly blend two shapes together, like liquid metal merging? Blend their distance fields with a soft minimum and they melt into each other. Want to repeat a shape infinitely? Wrap the input coordinates with `mod` before evaluating. Want to hollow a shape out, or give it thickness? Subtract a constant from the distance. Each of these is a line or two of code, which is why SDF people sound slightly unhinged when they talk about it. They're not wrong.

::fig /diagrams/rays-and-sdfs/modifiers.png | Small changes to the distance give you rounded corners and hollow shells.
::fig /diagrams/rays-and-sdfs/repeat.png | Folding space with mod draws an infinite grid of shapes from a single sphere.
::fig /diagrams/rays-and-sdfs/optable.png | The handful of operations that build almost every SDF scene.
::fig /diagrams/rays-and-sdfs/mesh.png | A polygon mesh approximates a curve with flat pieces. The distance function is exact at every zoom level.

## Raymarching: rendering with no geometry

So we have shapes made of functions. How do we draw them? We can't rasterise triangles - there are none. Instead we use {{ray-casting|ray casting}}: for every pixel on the screen, we fire a ray from the camera into the scene and ask "what does this ray hit?"

::fig /diagrams/rays-and-sdfs/raycast.png | One ray per pixel, fired from the camera through the screen into the scene.

### Why not just step along the ray?

The obvious approach is to move along the ray a tiny amount at a time and check whether you are inside the shape yet. It works, but you need very small steps so you don't leap straight through a thin object, and that means hundreds of evaluations for every pixel on the screen.

::fig /diagrams/rays-and-sdfs/naive.png | Stepping in tiny fixed increments is safe but expensive.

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

::fig /diagrams/rays-and-sdfs/spheretrace.png | The dotted circle around each point is a region the distance field guarantees is empty, so the next step can safely be that long.
::fig /diagrams/rays-and-sdfs/fast.png | The same ray with distance-guided steps: far fewer evaluations.

This idea is usually called **sphere tracing**. Each step is as long as the distance field allows, and the steps shrink automatically as you approach a surface. The loop has three exits. If the distance falls below a tiny threshold, you hit something. If the total distance travelled passes a maximum, the ray escaped into the sky. If you run out of iterations, you give up and treat it as a miss, which is why some SDF scenes show faint halos on edges.

Rays that skim along the side of an object are the worst case. The distance stays small the whole way, so each step is tiny and the loop can burn through its entire budget without hitting anything.

::fig /diagrams/rays-and-sdfs/grazing.png | A ray that grazes a surface is always close to it, so the steps stay short.
::fig /diagrams/rays-and-sdfs/stepheat.png | A schematic of how many steps each pixel needs. Pixels near silhouettes cost the most.

## Lighting without normals

Okay, we've hit the surface. To shade the pixel we need to know which way the surface faces - the normal. With a mesh you'd store normals at the vertices. We have no vertices. We have a function.

So we ask the function. The direction in which the distance increases fastest *is* the surface normal - mathematically, the gradient of the field. And we can estimate it numerically: sample the distance a tiny step in +x and -x, a tiny step in +y and -y, and +z and -z, and look at the differences. Six extra function calls and we have our normal, no geometry required.

::fig /diagrams/rays-and-sdfs/normal.png | Sample the field a tiny step either side of the hit point on each axis. The differences point away from the surface.

Once you have the normal, lighting is the same as it is anywhere else. The most common model, diffuse lighting, multiplies the surface colour by the dot product of the normal and the direction to the light. Surfaces facing the light are bright, and surfaces turned away go dark.

::fig /diagrams/rays-and-sdfs/lighting.png | Diffuse brightness depends on the angle between the normal and the direction to the light.

The same trick cascades. {{ambient-occlusion|Ambient occlusion}} - the soft darkening in crevices - can be estimated by sampling the field along the normal: if other geometry crowds the space just above the surface, that spot gets less ambient light. Soft shadows come from marching a ray towards the light and tracking how *close* it passes to occluders, using those same safe distances. Even reflections are just "march another ray from the hit point". The distance field keeps answering every question we ask it.

::fig /diagrams/rays-and-sdfs/ao.png | Ambient occlusion compares how far the nearest surface should be with how far it actually is.
::fig /diagrams/rays-and-sdfs/softshadow.png | Marching towards the light and tracking the closest miss gives a soft-edged shadow.

## Why anyone cares

If GPUs think in triangles and rasterisation is so fast, why bother with all this? A few reasons.

Resolution independence, for one: an SDF shape is a mathematical object, so it's perfectly smooth at every zoom level - no polygon edges, ever. Text rendering uses exactly this: many modern font renderers store glyphs as 2D signed distance fields and evaluate them at render time, which is how you get crisp text at any size from a tiny texture.

::fig /diagrams/rays-and-sdfs/fontsdf.png | A small distance texture can be thresholded to draw sharp text at any size.

### Putting it together

Everything above fits inside a single fragment shader. For each pixel, the shader builds a ray, marches it, estimates a normal if it hit something, applies lighting and shadows, and writes out a colour. No vertices, no buffers, no textures. It only needs the pixel coordinate and the time.

::fig /diagrams/rays-and-sdfs/pipeline.png | One instance of the shader runs this sequence for every pixel on screen.
::fig /diagrams/rays-and-sdfs/scene.png | A scene is one function, assembled from smaller shape functions with the operations we saw earlier.

There are trade-offs, and it's worth being straight about them. Raymarching is expensive per pixel, and the cost grows with scene complexity because every shape in the scene is evaluated at every step. Exact distances are only available for simple shapes. Complicated or deformed shapes give you *bounds* on the distance rather than the real value, so you have to take smaller, safer steps. And everything you can do with triangles, such as skinning characters or streaming a city, has no direct equivalent here. That's why SDFs show up as a complement to mesh rendering in games, for effects such as soft shadows, fog, and text, rather than a replacement for it.

Compactness, for another: a function is a few bytes. The demoscene builds entire worlds - cities, landscapes, machinery - in executables smaller than this paragraph, because everything is procedural maths evaluated at render time.

## A scene in code

Here is the whole idea in a few lines of GLSL, the shading language that most browsers and games use. First the scene, a single function that takes a point and returns the distance to the nearest thing in the world.

```
float sceneSDF(vec3 p) {
    float ball  = length(p - vec3(0.0, 1.0, 0.0)) - 1.0;
    float floor = p.y;
    return min(ball, floor);
}
```

The ball is a sphere of radius 1 sitting one unit above the origin. The floor is the plane `y = 0`, whose distance is just the height of the point. The union is one `min`. That is the entire scene description.

Then the marching loop. Start at the camera, ask the scene how far it is to the nearest surface, move that far along the ray, and repeat.

```
float march(vec3 ro, vec3 rd) {
    float t = 0.0;
    for (int i = 0; i < 100; i++) {
        float d = sceneSDF(ro + rd * t);
        if (d < 0.001) return t;   // hit
        t += d;
        if (t > 50.0) break;       // escaped
    }
    return -1.0;
}
```

`ro` is the ray origin and `rd` the ray direction, a unit vector pointing out of the camera through the pixel. The returned `t` is how far along the ray the surface sits, so the hit point is `ro + rd * t`. Everything else, normals and shadows and fog, is more calls to `sceneSDF`.

## Primitives worth knowing

You can get a long way with a short list of shapes. A sphere is `length(p) - r`. A plane is the height `p.y`. A box measures how far outside the box you are on each axis, then combines the overshoots. A cylinder is a circle in two axes combined with a slab in the third. A torus measures the distance to a ring and subtracts the tube radius. Each is a handful of lines, and each is exact, which means the raymarcher can take the biggest safe step.

Everything else comes from the operations. Move a shape by subtracting an offset from `p` before you evaluate it. Rotate it by rotating `p` the opposite way. Scale it by dividing `p` and then multiplying the result, so the distance stays honest. Twist and bend it by warping `p` as a function of position, bearing in mind that warped fields stop being exact and need a safety factor on the step size.

This is the key mental flip. With meshes you transform the geometry. With distance fields you transform the *space* you ask questions about, and the shape follows.

And then there's [Shadertoy](https://shadertoy.com), where people write raymarched SDF scenes in a single {{fragment-shader|fragment shader}} and share them online. Some of what they produce - oceans, nebulae, fractal cathedrals - comes from a few hundred lines of code with no assets whatsoever. It's hard to look at that and not feel like the whole triangle-mesh edifice is missing something.

Triangles won because they're general and hardware-friendly. But signed distance fields are a reminder that there's more than one way to describe a world - and that sometimes the shortest description is a question you can ask of any point in space: *how close am I?*
