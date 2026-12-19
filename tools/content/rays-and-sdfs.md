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

---

## What the field actually guarantees

The reason raymarching works at all is a property that is easy to state and easy to forget: for an exact distance field, the number it returns is a **lower bound** on the distance to the nearest surface. Not an estimate. A guarantee.

If the field says 0.4, then there is nothing within 0.4 of you. Not a thin edge, not a corner, nothing. So you can move 0.4 and be certain you have not passed through anything. That is the whole algorithm, and it is why it needs no acceleration structure, no bounding volumes, no spatial index: the shape itself answers the question "how far can I safely go" for every point in space.

::fig /diagrams/rays-and-sdfs/lipschitz.png | The step is safe because the field cannot overstate the distance. Step by more than it says and you can jump straight through a thin surface.

Mathematicians call this a Lipschitz condition, with a constant of one. In practice it means the field changes by at most one unit per unit of distance, so a sphere of radius d centred on your sample is guaranteed empty. Everything else in the algorithm is bookkeeping around that one fact.

It also explains the cost profile. A ray heading straight at a surface takes huge steps, because the field is large and honest. A ray that grazes a surface is always nearly touching it, so the field stays small and the steps stay short, which is why silhouettes are the expensive part of every raymarched image. If you have ever seen a step-count heatmap of a raymarched frame, it looks exactly like an edge detector.

## When the field lies

Not every function that returns a plausible number is a distance field, and this is where most hand-written shaders go wrong.

Scale a sphere on one axis and you no longer have a sphere, and the expression that described it no longer returns a distance. It returns something proportional to the distance, which is either an overestimate or an underestimate depending on which direction you are looking from. An overestimate is the dangerous one: the marcher takes a confident step and lands inside the shape.

::fig /diagrams/rays-and-sdfs/approx.png | A sphere scaled on one axis. The field says 200, the surface is 100 away, and one step goes straight through it.

The standard fix is not to fix the maths, it is to be a coward: multiply every step by a safety factor, usually 0.8 or so. You take more steps, you never overshoot, and the image looks identical. It is the same trick as a conservative bounding volume, and it is why almost every production raymarcher you will read starts with a line like `t += d * 0.8`.

The other common lie is displacement. Add noise to a surface and the field is no longer the distance to the noisy surface, it is the distance to the smooth one with a wobble on top. The error is bounded by the size of the wobble, so the safety factor becomes smaller, and the step count goes up. Everything about raymarching is a negotiation between how exact your field is and how fast you want to go.

## Stopping, and why surfaces go missing

The march ends when the field returns something smaller than an epsilon, or when it runs out of iterations.

Epsilon is a resolution decision, not a correctness one. Set it too large and the ray stops short of the surface, which makes the shape look inflated and rounds off thin features. Set it too small and rays that graze a surface spend hundreds of iterations creeping towards it before giving up.

::fig /diagrams/rays-and-sdfs/eps.png | The same sphere at three epsilons. Too large and the surface moves; too small and the cost goes up for nothing.

There is a second failure that bites harder: a ray that passes close to a thin surface can step over it. The field is honest, so the step never crosses a surface, but the ray can pass between two surfaces that are closer together than the epsilon, and the surface in between simply never registers. Thin walls, sharp edges and anything smaller than the epsilon are invisible to the march. This is why a raymarched model of a leaf has to be thicker than a leaf.

## Writing one

The loop is short enough to write from memory, which is part of the appeal:

```
float march(vec3 ro, vec3 rd) {
  float t = 0.0;
  for (int i = 0; i < 128; i++) {
    vec3 p = ro + rd * t;
    float d = map(p);          // the scene's distance function
    if (d < 0.001) return t;   // close enough to call it a hit
    t += d * 0.8;              // the safety factor
    if (t > 100.0) break;      // out of range
  }
  return -1.0;                 // nothing hit
}
```

`map` is the scene. Everything else is a fixed loop, which means the shader has no idea what it is drawing: the same code renders a sphere, a fractal, or a whole city, and the only thing that changes is one function. That is why [shaders](/chapters/shaders) and distance fields are usually taught together. A shader is a function of position; a distance field is a shape expressed as a function of position; put them together and geometry becomes code.

The cost is that the loop runs for every pixel. A 1080p frame is two million rays, and every step in every ray is a full evaluation of `map`. This is why raymarching is the technique of choice for demos and effects and not for the last AAA game you played: it is beautiful, it is compact, and it is doing an enormous amount of work per pixel. Where a GPU can rasterise a million triangles in the time it takes to raymarch a modest scene, the triangle wins on volume, and the distance field wins on detail per byte.

## Where it ships now

Two places you have certainly met it without knowing.

Text. Many modern font renderers store each glyph as a small distance field texture, which is thresholded at render time to draw an outline. A 32-pixel texture can produce sharp text at any size, because the field carries the shape between the pixels rather than the pixels themselves. It is the same trick that makes a [font](/chapters/how-to-make-a-font) render crisply at eleven pixels, and it is a direct application of the field being continuous while the screen is not.

Effects. Soft shadows, ambient occlusion, glows and outline passes are all distance queries in disguise, and they are cheap enough to run in real time because the field answers "how close is the nearest surface" without any geometry being present. [Blurs and other effects](/chapters/blurs-noise-and-other-effects) live in the same corner of the GPU: a full-screen pass, a function per pixel, no geometry at all.

And the honest summary of the trade: triangles won the last thirty years because they are general and the hardware is built for them. Distance fields are winning a growing set of niches because a shape as a function is compact, resolution independent, and trivially animatable. If you want to see the other side of that trade, [rasterisation and anti-aliasing](/chapters/rasterisation-and-anti-aliasing) is the chapter where the triangles live, and the two techniques solve the same problem from opposite ends.

::interactive probe

The probe above is the whole idea in one gesture. Every point in space knows how far it is from the surface, and the marcher is just a walker that keeps asking.
