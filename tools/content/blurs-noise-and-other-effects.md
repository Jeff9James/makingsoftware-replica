<!-- chunk 2160.614b74036256a20e.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /3d-and-graphics/blurs-noise-and-other-effects/hero.png | A Gaussian blur kernel. | 2400x980

Have you ever wondered why we call it a {{gaussian-blur|Gaussian blur}}? Shadows in a browser are rendered with exactly this trick, which is why a box-shadow is cheap and a blurred image is not. Dithering is the name for that trade, and it is the same arithmetic running in the opposite direction. Generating the noise is the last piece of the puzzle. All of these effects are based on some pretty simple techniques - taking a set of pixels and manipulating them in some way. But the results can be pretty stunning.

---

## Kernel convolution

If you've been poking around some of the other chapters, especially the ones to do with images and {{interpolation|interpolation}}, you'll recognize the concept of {{convolution|kernel convolution}}. It crops up a bunch when talking about images and signal processing because it is quite a useful tool, and once you have seen it once you start noticing it everywhere in graphics code for transforming sequences of numbers.

Imagine we have a sequence of numbers, maybe they represent the pixel intensities in a row of an image, and we have another sequence of three numbers which is called a {{kernel|kernel}}. The idea is that we can slide this kernel across our sequence and every time we stop on a new pixel, we multiply the values that fall into the window by the kernel and sum the result.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-0.png | A sequence of numbers and a kernel. We multiply the values in the kernel by the values in the sequence inside the window and sum the result. | 2400x1072

This process, of moving the kernel, multiplying the values by the weights of the kernel and summing the result to produce a new sequence is called kernel convolution. The values and size of the kernel depend on how we want to transform the original data, and the same three lines of arithmetic will blur, sharpen or emboss depending on nothing but the nine numbers you write down.

::fig /diagrams/blurs-noise-and-other-effects/slide1d.png | Sliding a kernel along a row |

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-1.png | A sequence of numbers and a kernel, sliding the kernel across the data to produce a new sequence. | 2400x1206

If we create a kernel and make the weights add up to one, we can slide this kernel over the data to produce a rolling average, effectively smoothing any steep changes. That normalisation is what keeps the image's brightness intact, and a kernel whose weights sum to more than one will brighten everything it touches. A kernel whose weights sum to less than one darkens it, which is how a vignette can be built out of the same arithmetic.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-2.png | Producing a rolling average of a sequence of numbers using a kernel. | 2400x1222

We can also do this for two dimensional data like images, the only difference is our kernel is also 2D. Instead of sampling data from the left and right of the target pixel, we sample data from all directions. We call the size of this kernel its radius and changing the size changes the number of neighbors that are included in the calculation.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-3.png | Increasing the radius of the kernel increases the number of neighbors that are included in the calculation exponentially. | 2400x990

Obviously, this gets a bit strange when we are near the edges where we don't actually have values to contribute to the calculation. We basically have two options: we can just use 0 for those values or we can use the data we do have to fill in the blanks. We can extend the edge values out, or reflect the whole block - it's up to us to decide what works best for the convolution we are doing.

::fig /diagrams/blurs-noise-and-other-effects/edgepad.png | Edge handling |

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-4.png | The various ways we can handle the edges of the data when using a kernel convolution. | 2400x1598

If you've been paying close attention, you might have also started to wonder how we handle kernels with even lengths which don't have a center point. Well, typically we set an anchor point and use the value that falls under that point as the center of the kernel. As long as we do this consistently, it doesn't matter which side of the anchor point we use.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-5.png | The anchor point is set and the value that falls under that point is used as the center of the kernel. | 2400x978

Kernel convolution forms the basis of a few different image effects, most notably any sort of blur, but we also use it to process images for computer vision - pulling out edges and other features. Every one of those effects is the same loop with a different set of weights, which is why the technique outlived the hardware it was invented for.

## Blurs

The averaging kernel we spoke about earlier is actually a {{box-blur|box blur}} kernel which is a very simple kind of blur. All the weights in our kernel are equal and add up to 1 so the bigger the radius the smaller the impact of each neighbor on the calculation. A 5x5 box blur kernel has the value `1/25` in every cell - each output pixel is just the average of itself and its 24 neighbors.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-0.png | The effect of a 5x5 box blur kernel on an image. | 2400x1160

Box blurs are fast and simple but they produce pretty harsh results because every pixel in the kernel contributes equally regardless of how far it is from the center. The result looks like a stack of translucent copies rather than a lens that is out of focus, and the difference is visible on any edge that crosses the frame. A box blur also leaves a faint square halo at the boundary of the region it was applied to.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-1.png | Compared to Gaussian blurs, box blurs produce a much more harsh result. | 2400x900

A Gaussian blur fixes this by weighting the kernel values according to a Gaussian (bell curve) distribution. Pixels closer to the center contribute more than pixels at the edges, so the transition between tones becomes a smooth curve rather than a ramp with corners. The values of the kernel still all add up to 1 but the result is a much smoother, more natural-looking blur.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-2.png | A 5x5 Gaussian blur kernel on an image. | 2400x1162

There are two variables that control the strength of the blur: the size of the kernel and the standard deviation of the Gaussian distribution (sigma). In practice they are tied together, because a kernel smaller than three sigma truncates the curve and leaves a visible edge. But larger kernels are more expensive because there are more multiplications per pixel. A 3x3 kernel requires 9 multiplications for every single pixel in the image but a 20x20 kernel means 400 multiplications.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-3.png | Kernels with different standard deviations and sizes. | 2400x534

There's a clever trick that makes Gaussian blurs much faster: because the Gaussian function is separable, we can split a 2D blur into two 1D passes. Instead of convolving with a 20x20 kernel, we first blur horizontally with a 1x20 kernel and then blur the result vertically with a 20x1 kernel. The result is identical but we only need 40 operations per pixel instead of 400.

::fig /diagrams/blurs-noise-and-other-effects/opcount.png | The separable trick, in multiplications per pixel |

::fig /diagrams/blurs-noise-and-other-effects/gauss1d.png | What separable means: the 2D Gaussian is an outer product of two 1D curves |

::fig /diagrams/blurs-noise-and-other-effects/separable.png | Separable blur |

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-4.png | Separating a 9x9 kernel into a 9x1 horizontal and 1x9 vertical kernel and applying them separately. | 2400x748

This is actually how most blur implementations work in practice, including CSS `filter: blur()` and the blur filters in Photoshop. As long as the kernel is symmetric it can usually be separated, and a separable kernel costs the sum of its two widths instead of their product. For a 9 by 9 kernel that is the difference between 18 multiplications and 81 per pixel.

## Sharpening, or: blur's evil twin

Once you understand blur as a kernel, sharpening falls out for free. A blur kernel averages a pixel with its neighbours, and sharpening does the opposite by amplifying the difference between a pixel and its neighbours. Both are the same loop, and the only thing that changes is whether the centre weight is positive and large or positive and small.

::fig /diagrams/blurs-noise-and-other-effects/sharpkernels.png | A blur kernel vs a sharpen kernel: both sum to 1 |

That's exactly what a sharpen kernel is: a big positive weight in the center, small negative weights around it. Where the image is flat, the neighbors cancel the center and nothing happens. Where there's an edge, the difference is large, and the kernel pushes the bright side brighter and the dark side darker. The edge doesn't move - it just gets more contrast, which your eye reads as sharpness.

::fig /diagrams/blurs-noise-and-other-effects/sharpflat.png | What a sharpen kernel does on flat regions vs edges, computed on a 1D signal |

The most famous sharpening technique is a wonderful piece of judo called the unsharp mask. Despite the name, it works by blurring: make a blurry copy of the image, subtract it from the original, and what's left is just the high-frequency detail - the edges. Add that detail back on top of the original, amplified, and the image looks sharper. Every "sharpen" slider you've ever used is doing some version of this. And this is why over-sharpened photos get those ugly light halos around dark objects: that's the amplified edge, overshooting.

::fig /diagrams/blurs-noise-and-other-effects/unsharpflow.png | The unsharp mask, step by step |

::fig /diagrams/blurs-noise-and-other-effects/unsharpmath.png | The unsharp mask in numbers: original, blurred, detail, sharpened |

::fig /diagrams/blurs-noise-and-other-effects/halos.png | Too much sharpening: the overshoot becomes visible halos |

::fig /diagrams/blurs-noise-and-other-effects/unsharpname.png | Why it is called unsharp: a film-era darkroom trick |

Sharpening amplifies edges, and finding them on their own is the next step. Yes, and it's the same machinery. An edge detection kernel - Sobel is the classic - is just a difference operator: one side positive, one side negative, zeros down the middle. Run it horizontally and it lights up wherever the image changes left-to-right; run it vertically and it catches up-down changes. Combine the two and you get a map of edge strength at every pixel.

::fig /diagrams/blurs-noise-and-other-effects/sobel.png | The Sobel kernels: difference operators |

::fig /diagrams/blurs-noise-and-other-effects/edgemaps.png | Edge detection on a test image: Gx, Gy, magnitude |

::fig /diagrams/blurs-noise-and-other-effects/edgedir.png | Edges have a direction too: the gradient |

::fig /diagrams/blurs-noise-and-other-effects/edgezero.png | The Laplacian: a zero crossing on every edge |

This sounds like a party trick until you realize it's the front door of computer vision. Finding edges is the first step in finding shapes, and finding shapes is the first step in finding objects. A self-driving car's perception stack starts, more or less, by asking "where does the image change quickly?" - a question we're answering with a 3x3 grid of numbers invented in 1968.

::fig /diagrams/blurs-noise-and-other-effects/cvladder.png | Edges are the front door of computer vision |

It also closes the loop with machine learning: the convolutional layers of a neural network are, at heart, banks of little kernels exactly like these - except instead of being hand-designed to blur or detect edges, they're learned. The first layers of a vision network reliably end up looking like edge detectors, because that's what works. We spent decades hand-crafting kernels; it turns out a network rediscovers them on its own. So far every effect has been about removing imperfections. Noise is the opposite: the art of adding randomness, on purpose, because perfection looks fake.

::fig /diagrams/blurs-noise-and-other-effects/cnn.png | First-layer kernels of a trained vision network look like edge detectors |

::fig /diagrams/blurs-noise-and-other-effects/noisetypes.png | Two kinds of random: white noise vs smooth noise |

The most practical reason is dithering and banding. When a smooth gradient is quantized to 8 bits per channel, the steps between adjacent values become visible as ugly bands. Mixing in a tiny amount of noise breaks the bands up, scattering the rounding errors randomly where your eye can't organize them into stripes. It's why a sky in a game looks smooth instead of striped.

::fig /diagrams/blurs-noise-and-other-effects/banding.png | Banding: when smooth becomes striped |

::fig /diagrams/blurs-noise-and-other-effects/dither.png | Dithering: hiding the quantization steps with noise |

::fig /diagrams/blurs-noise-and-other-effects/dithermath.png | Why dithering works, in one row of pixels |

The second reason is texture. Mathematically-generated noise - Perlin noise being the famous one - is randomness with structure: smooth, cloudy, continuous randomness instead of static. Layered and warped, it's the starting point for an absurd range of procedural textures: clouds, marble, wood grain, terrain, fire. Almost every "natural" surface in a film or game that wasn't photographed started life as a noise function. Ken Perlin got an Academy Award for it, which must be one of the best returns on a single algorithm in history. And the third reason is aesthetic in the simplest sense: film grain. Digital images are so clean that we add synthetic grain to make them feel photographic again - the visual signature of an analog process we no longer use, kept alive purely because we like what it says. A convolution is easier to trust once you have multiplied one out by hand. Take a one-pixel-wide line of values, black, mid, mid, mid, white, written as 0, 0.5, 0.5, 0.5, 1, and run a three-tap box kernel over it, where the kernel is a third, a third, a third.

::fig /diagrams/blurs-noise-and-other-effects/whitevperlin.png | Making randomness smooth: white noise vs value noise |

::fig /diagrams/blurs-noise-and-other-effects/octaves.png | Fractal noise: octaves stacked |

::fig /diagrams/blurs-noise-and-other-effects/clouds.png | Fractal noise in 2D: clouds |

::fig /diagrams/blurs-noise-and-other-effects/textures.png | One noise function, many materials: clouds, marble, wood, terrain |

::fig /diagrams/blurs-noise-and-other-effects/grain.png | Film grain: noise as nostalgia |

The output at the second pixel is a third of 0 plus a third of 0.5 plus a third of 0.5, which is 0.33. The third pixel is a third of 0.5 three times, which is 0.5, unchanged because its neighbours were equal. The fourth pixel is a third of 0.5, 0.5 and 1, which is 0.67. The hard step from 0 to 0.5 has been replaced by a ramp of 0.17, 0.33 and 0.67, and the ramp is the blur.

Everything else in this chapter is a variation on that arithmetic. A Gaussian kernel weights the centre more than the edges, so the ramp comes out as a curve rather than a straight line. A kernel with negative numbers in it sharpens instead of softening, because the centre is weighted above one and its neighbours below zero. An edge detector is a kernel that cancels out flat areas and leaves the differences, which is why its weights sum to zero and a uniform region comes out black.

The cost of doing it directly is the number of pixels times the number of kernel taps. A 4K image has 8.3 million pixels, and a 9 by 9 kernel has 81 taps, so one pass is 672 million multiply-adds. That is a number a GPU can chew through in a few milliseconds and a number a CPU will notice. It is the first reason every real implementation does something cleverer than the definition. A two-dimensional Gaussian is the product of two one-dimensional Gaussians, one across and one down, and that factorisation is worth more than any amount of hand optimisation.

Instead of 81 taps for a 9 by 9 kernel, a separable pass does 9 taps across and then 9 taps down, which is 18 operations per pixel instead of 81. The result is mathematically identical, not an approximation, because the kernel is a product of two functions that do not interact. The same trick does not work for a disc or a hexagon, which is why bokeh is expensive and a Gaussian is not.

The reason it matters at 4K is that the cost falls from 672 million multiply-adds to 150 million, and it falls again when the second pass runs on rows that are already in cache. Almost every blur in every engine is a separable pass for exactly this reason, and the ones that are not tend to be the ones that imitate a camera rather than a filter.

There is a second trick that is even cheaper and slightly wrong. Three successive box blurs approximate a Gaussian closely enough that nobody can tell the difference. A box blur can also be done in constant time per pixel using a running sum: add the pixel entering the window, subtract the one leaving it, and divide by the width. Three passes of that gives a smooth blur whose cost does not grow with the radius at all, which is why a slider that goes to 200 pixels still feels instant. The Gaussian has one parameter, sigma, which is the standard deviation and therefore the width of the curve. A radius in a UI is almost always a multiple of sigma, and the usual convention is three sigma, because at three sigma the curve has fallen to about one percent of its peak and the rest is invisible.

That convention is why a blur with a radius of 30 pixels needs a kernel 181 taps wide if you do it honestly, and why nobody does it honestly. The kernel gets truncated at three sigma, approximated with boxes, or done in a downsampled buffer. A blur of 30 pixels on a full-resolution image and a blur of 3.75 pixels on an eighth-resolution image look nearly identical, and the second one costs a sixty-fourth of the pixels.

That downsampling trick is what a mipmap chain is for. Each level halves the resolution, and a blur that reads from level three is automatically eight times wider for the same number of taps. The artifact to watch for is that a downsample is itself a box average, so the result is a blur of a blur, which is fine for a soft shadow and not fine for a physically modelled lens. A Gaussian blur is a filter, and a camera lens is not. The out-of-focus image of a point of light through a circular aperture is a disc, and the shape of that disc is what people mean by bokeh.

Blurring an image with a disc kernel produces bright discs around highlights, which is the look of a fast lens wide open. Blurring it with a Gaussian produces a soft smear with no structure, which is the look of a video editor's blur effect. The difference is most obvious on specular highlights and least obvious on flat texture, which is why a blurred photograph of a face can look plausible and a blurred photograph of a city at night never does.

Real bokeh also depends on depth. A point at the focus distance is sharp, and the blur radius grows with the distance from that plane, so a depth-of-field effect needs a depth buffer and a radius that varies per pixel. That is why games do it in two passes. The first is a cheap gather that estimates the circle of confusion from depth, and the second is a scatter or a separable approximation whose radius is clamped so that sharp foreground edges do not bleed into the background. The aperture shape matters too. Six blades give a hexagonal bokeh, and the highlight discs in the background of a photograph are a fingerprint of the lens that took it. A renderer that wants to look photographic has to model the blade count, which is a strange thing to spend shader instructions on until you see the difference. A blur that comes from movement is not a blur of an image, it is an average of many images along a path.

A camera shutter is open for a fraction of a second, and everything that moves during that fraction is integrated across the sensor. A point moving ten pixels during the exposure becomes a line ten pixels long, and its brightness is spread along the line rather than concentrated at a point. That is why a moving object in a photograph looks dimmer at its edges and why a long exposure turns car headlights into trails.

Rendering it correctly means sampling the scene at several moments in the shutter interval and averaging the results, which is expensive because it multiplies the cost of the frame by the number of samples. Rendering it cheaply means blurring the image along a per-pixel velocity vector, which is a one-pass approximation that gets the direction right and the occlusion wrong. Every game with motion blur is making that trade, and the artifacts show up where a fast object crosses a slow one. An unsharp mask is the original image plus a scaled difference between the original and a blurred copy of it, and that single line explains everything about it.

Write the blurred copy as a low-pass version of the image. Subtracting it leaves the high frequencies, which is the detail. Adding a multiple of that detail back to the original boosts the high frequencies, which is sharpening. The amount parameter is the multiplier, and the radius parameter is how wide the blur was, which decides which frequencies get boosted.

Two consequences follow. The first is that sharpening cannot create detail that was not there; it can only exaggerate what survived the blur. The second is that the boosted values overshoot, so a dark edge next to a bright one gets a bright halo on the light side and a dark halo on the dark side. A little overshoot reads as crispness, and a lot of it reads as a photograph that has been through a phone. That is why the halo is called a halo rather than a bug, and why every sharpening control has an amount slider that people set too high. An edge is a place where the brightness changes quickly, and the derivative of an image is large exactly there. That is the whole idea behind edge detection, and everything else is a way of estimating a derivative on a grid of samples.

The Sobel operator is the standard estimate. It convolves with one kernel that subtracts the left column from the right column, which estimates the horizontal derivative, and another that subtracts the top row from the bottom row for the vertical one. Combine the two and you have a gradient with a direction, and the magnitude of that gradient is the edge strength. A Laplacian is the second derivative instead, which finds edges as zero crossings and is noisier for the same reason a second derivative always is.

Real pipelines then do three more things. They smooth first, because a derivative amplifies noise. They thin the result to a single-pixel line by keeping only the local maxima along the gradient direction, which is called non-maximum suppression. And they link weak edges to strong ones with two thresholds, which is the hysteresis step in Canny's algorithm, and the reason a good edge detector follows a faint line all the way to its end instead of stopping halfway. Every filter so far has been a weighted sum, and a weighted sum has one property that is sometimes exactly wrong: an outlier spreads into its neighbours instead of being rejected.

A median filter fixes that by sorting the neighbourhood and taking the middle value. A single white speck in a dark region is not the median of any neighbourhood it sits in, so it disappears, and the edges around it stay sharp because the median is always one of the original values. That is why median filtering is the standard fix for salt-and-pepper noise and why a Gaussian makes that noise into a grey smudge instead.

The bilateral filter is the other important non-linear one. It weights neighbours by distance as usual, and it also weights them by how similar their colour is, so a neighbour across an edge contributes almost nothing. The result is a blur that smooths flat regions and leaves edges intact, which is what every beauty filter and every cartoon effect is built on. It is also expensive, because the weights depend on the pixel and cannot be precomputed, so a bilateral pass costs a full neighbourhood evaluation per pixel with no separability to rescue it. The last family in this chapter is the one that adds information rather than removing it, and the reason is that a display has fewer levels than an eye can resolve.

A gradient in eight bits has 256 steps, and a slow gradient across a thousand pixels has to repeat values, which produces bands. Adding a small random value before quantising breaks the bands into a texture the eye integrates back into a smooth ramp, and that is dithering. The pattern of the randomness matters: white noise looks like grain, and blue noise, which has its energy at high frequencies, looks like a fine texture that disappears at a distance. Blue noise is why a good dither looks like film grain and a bad one looks like dirt.

The same trick shows up in rendering as temporal accumulation. A renderer that jitters its camera by a fraction of a pixel each frame and averages the results gets anti-aliasing for free, because the edges land in slightly different places each time. It also gets noise, which is why a path tracer needs hundreds of samples before the image settles and why a denoiser is now part of every renderer's pipeline. The blur, the noise and the sampling are all the same arithmetic seen from three directions. All of this runs in a shader, and the shape of a GPU is what makes the difference between a blur that feels free and one that drops frames.

A fragment shader runs once per pixel, and a convolution reads its neighbourhood from a texture. The samples land in the texture cache if the neighbourhood is small and the access pattern is local, which is why a 9 by 9 kernel is cheap in practice and a 200-pixel radius is not. A wide blur does not read 200 neighbours, it reads a downsampled version of the image. That is why every engine has a chain of half-resolution buffers, and why a blur of 100 pixels costs about the same as a blur of 10. The separable trick changes the access pattern as well as the count. A horizontal pass reads rows sequentially, which is the friendliest pattern a cache can see, and the vertical pass then reads columns that are already resident. A non-separable kernel reads a square per pixel, which thrashes the cache at every radius above about eight.

Mobile GPUs add one more constraint, because they are tile-based. A pass that has to write an intermediate buffer and read it back in a second pass costs a trip to main memory, and a pass that can stay on the tile is nearly free. That is why a two-pass separable blur is sometimes slower than a single-pass approximation on a phone, and why the same code benchmarks differently on a desktop. The question a designer actually asks is not what sigma is, it is how big a radius to type, and the answer comes from the physical size of the output rather than from the maths.

A blur radius should be specified in units of the final image, not of the source, because a 4-pixel blur on a 4000-pixel photograph is invisible on a phone and a 4-pixel blur on a 400-pixel thumbnail is a smear. A design that specifies blur in pixels has a bug waiting for the first retina screen. The usual fix is to multiply the radius by the ratio of the displayed size to the design size, which is the same ratio a designer already applies to spacing.

The same logic explains why a shadow looks wrong at two resolutions. A drop shadow with a 20-pixel blur rendered at half resolution and scaled back up is a blur with an effective radius of 20 but only half the samples, so its edges show steps that the full-resolution version does not. Rendering the shadow at full resolution and letting the compositor scale it is usually cheaper than rendering it twice, and it is what every browser does for a box-shadow that has not been animated.

Zoom out of an image and you are averaging pixels, which is a blur with a box kernel whose width is the zoom factor. Zoom in and you are interpolating, which is a convolution with a small kernel that has two or four non-zero taps. Both are the same arithmetic as the filters above, and both fail in the same way when they are done carelessly.

Nearest-neighbour zooming is a box kernel of width one, which is why a pixel-art sprite stays crisp and why a photograph turns into blocks. Bilinear interpolation is a two-tap kernel in each direction, which is why a photograph looks smooth and why a checkerboard turns into grey mush at a distance. Mipmapping is the fix for the second problem: it precomputes the averages so the shader can pick the level whose resolution matches the pixel footprint, and it is the reason a textured floor does not shimmer as it recedes. The failure mode that catches people is aliasing, and the cure is always the same. If a signal has detail finer than the samples, either remove the detail before sampling or take more samples. A blur is the first option, and it is the one a real-time renderer can afford. The three kernels worth memorising are the box, the Gaussian and the sharpen, because almost everything else in an image editor is a variation on one of them.

The box kernel is nine cells of one ninth. It averages a three by three neighbourhood with equal weight, and it is the cheapest blur that exists. Its weakness is that it treats the pixel next door and the pixel two steps away as equally important, which is not how light behaves and not how an eye expects a soft edge to look.

The Gaussian kernel for a three by three neighbourhood has weights of about 1, 2, 1 across and 1, 2, 1 down, so the centre cell gets sixteen thirty-sixths of the result and the corners get one thirty-sixth each. That falloff is the bell curve sampled on a grid, and it is why a Gaussian blur looks like defocus while a box blur looks like a mistake.

The sharpen kernel is the odd one, because its weights sum to one and one of them is negative. A typical version is a centre of five surrounded by minus one. Applied to a flat area, the negative and positive weights cancel and nothing changes. Applied to an edge, the centre wins and the pixels on either side are pushed away from it, which is the overshoot that reads as crispness.

The box-shadow property is a blur in the CSS specification, and the specification is unusually specific about which one. A shadow's blur radius is defined as being applied with a triple box blur, three passes of the box kernel described above. That approximates a Gaussian well enough for a shadow, and it is far cheaper to compute than the real thing.

That is why a very large shadow blur in CSS looks slightly different from the same radius in Photoshop. The browser is running three box passes, and the approximation gets worse as the radius grows, so the falloff at 100 pixels is visibly flatter than a true Gaussian. It is also why a shadow with a huge radius on a large element can be surprisingly expensive, since three box passes over a big rectangle is a lot of pixels even when each pass is cheap.

Filter blur is a different code path. `filter: blur(8px)` is a Gaussian with a standard deviation of 8 pixels, and it applies to the element's rendered output including its children. That is why it creates a new stacking context, and why it is the more expensive of the two. The same blur is available in SVG as feGaussianBlur, which lets you set the standard deviation separately for each axis and therefore stretch a blur in one direction, something CSS cannot do without a transform. The counterintuitive end of this chapter is that noise is often added rather than removed, and the reason is that a perfectly smooth gradient looks synthetic.

A photograph has grain because film has crystals and a sensor has read noise, and an eye has learned to read that texture as evidence that an image came from a lens. A digital gradient with no texture at all looks like a render, which is sometimes what you want and sometimes exactly what you do not. Adding a few percent of monochrome noise over an illustration makes it read as printed, and adding it over a gradient hides the banding at the same time.

The practical details matter more than the principle. The noise should be monochrome rather than per channel, because colour noise reads as a broken sensor. It should be finer than the features it sits on, or it looks like dirt. And it should be applied after any scaling, because a noise texture that gets resampled turns into clumps. A designer who does those three things gets grain that disappears at a glance and does its job at a squint. The last thing worth carrying away is a short diagnostic order, because a filter that looks wrong is usually wrong for one of four reasons.

Check the radius in the units of the final image first, since a blur that was tuned on a desktop mockup is too small on a phone and too large on a billboard. Check the precision second, because an eight-bit buffer bands where a sixteen-bit one does not. Check the colour space third, because blurring in sRGB darkens edges that should stay neutral. And check the pass count last, because a blur that runs twice is a wider blur than the one you asked for. A shadow that runs three box passes is not the Gaussian its name suggests either. None of those four is exotic, and together they explain nearly every complaint about a filter looking cheap. The maths is not the hard part; knowing which of the four you are looking at is.

## The common thread

It's worth stepping back to see how strange this toolbox is. Blur, sharpen, edge detect, emboss, noise - completely different effects, all produced by the same single operation: slide a small grid of numbers over the image, multiply, add, repeat. Nobody designed a blur feature and a sharpen feature as separate things; they fell out of one idea, which is the strongest argument for learning the idea rather than the menu.

::fig /diagrams/blurs-noise-and-other-effects/kernelgallery.png | Six effects, six kernels, one operation |

::fig /diagrams/blurs-noise-and-other-effects/emboss.png | Emboss: fake relief from a diagonal difference |

That's the deep idea of kernel convolution, and it generalizes far beyond these examples. The kernel is a tiny program, and convolution is the interpreter that runs it at every pixel. Once you see it that way, a lot of image processing stops looking like a bag of tricks and starts looking like what it is: one idea, applied patiently, millions of times per image, billions of times per day.

::fig /diagrams/blurs-noise-and-other-effects/tinyprogram.png | The kernel is a program, convolution is its interpreter |

::fig /diagrams/blurs-noise-and-other-effects/effectsame.png | The whole toolbox in one table |
