@@ What's a signed distance field?
::dg circle | The distance field of a circle. Negative inside, positive outside, zero exactly on the boundary.
::dg samples | Sample the field at any point and it tells you how far away the nearest surface is, and which side you are on.

@@ A sphere is the classic example
::dg formula | The whole sphere is one expression: distance from the centre, minus the radius.

@@ Here's the part that should make you suspicious
::dg ops | Union takes the smaller distance, intersection the larger, and subtraction flips one shape first.
::dg smooth | A smooth minimum replaces the sharp seam with a blend. A bigger k gives a softer join.

@@ Want to hollow a shape out
::dg modifiers | Small changes to the distance give you rounded corners and hollow shells.
::dg repeat | Folding space with mod draws an infinite grid of shapes from a single sphere.
::dg optable | The handful of operations that build almost every SDF scene.
::dg mesh | A polygon mesh approximates a curve with flat pieces. The distance function is exact at every zoom level.

@@ So we have shapes made of functions
::dg raycast | One ray per pixel, fired from the camera through the screen into the scene.

### Why not just step along the ray?

The obvious approach is to move along the ray a tiny amount at a time and check whether you are inside the shape yet. It works, but you need very small steps so you don't leap straight through a thin object, and that means hundreds of evaluations for every pixel on the screen.

::dg naive | Stepping in tiny fixed increments is safe but expensive.

@@ A few dozen iterations usually lands you on the surface
::dg spheretrace | The dotted circle around each point is a region the distance field guarantees is empty, so the next step can safely be that long.
::dg fast | The same ray with distance-guided steps: far fewer evaluations.

This idea is usually called **sphere tracing**. Each step is as long as the distance field allows, and the steps shrink automatically as you approach a surface. The loop has three exits. If the distance falls below a tiny threshold, you hit something. If the total distance travelled passes a maximum, the ray escaped into the sky. If you run out of iterations, you give up and treat it as a miss, which is why some SDF scenes show faint halos on edges.

Rays that skim along the side of an object are the worst case. The distance stays small the whole way, so each step is tiny and the loop can burn through its entire budget without hitting anything.

::dg grazing | A ray that grazes a surface is always close to it, so the steps stay short.
::dg stepheat | A schematic of how many steps each pixel needs. Pixels near silhouettes cost the most.

@@ So we ask the function
::dg normal | Sample the field a tiny step either side of the hit point on each axis. The differences point away from the surface.

Once you have the normal, lighting is the same as it is anywhere else. The most common model, diffuse lighting, multiplies the surface colour by the dot product of the normal and the direction to the light. Surfaces facing the light are bright, and surfaces turned away go dark.

::dg lighting | Diffuse brightness depends on the angle between the normal and the direction to the light.

@@ The same trick cascades
::dg ao | Ambient occlusion compares how far the nearest surface should be with how far it actually is.
::dg softshadow | Marching towards the light and tracking the closest miss gives a soft-edged shadow.

@@ Resolution independence, for one
::dg fontsdf | A small distance texture can be thresholded to draw sharp text at any size.

### Putting it together

Everything above fits inside a single fragment shader. For each pixel, the shader builds a ray, marches it, estimates a normal if it hit something, applies lighting and shadows, and writes out a colour. No vertices, no buffers, no textures. It only needs the pixel coordinate and the time.

::dg pipeline | One instance of the shader runs this sequence for every pixel on screen.
::dg scene | A scene is one function, assembled from smaller shape functions with the operations we saw earlier.

There are trade-offs, and it's worth being straight about them. Raymarching is expensive per pixel, and the cost grows with scene complexity because every shape in the scene is evaluated at every step. Exact distances are only available for simple shapes. Complicated or deformed shapes give you *bounds* on the distance rather than the real value, so you have to take smaller, safer steps. And everything you can do with triangles, such as skinning characters or streaming a city, has no direct equivalent here. That's why SDFs show up as a complement to mesh rendering in games, for effects such as soft shadows, fog, and text, rather than a replacement for it.

@@ Compactness, for another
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
