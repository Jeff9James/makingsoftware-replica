<!-- chunk 2160.614b74036256a20e.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/blurs-noise-and-other-effects/hero.png | A Gaussian blur kernel. | 2400x980

Have you ever wondered why we call it a {{gaussian-blur|Gaussian blur}}? How are shadows actually rendered by the browser? What is {{dithering|dithering}}? How do we generate noise?

All of these effects are based on some pretty simple techniques - taking a set of pixels and manipulating them in some way. But the results can be pretty stunning.

---

## Kernel convolution

If you've been poking around some of the other chapters, especially the ones to do with images and {{interpolation|interpolation}}, you'll recognize the concept of {{convolution|kernel convolution}}. It crops up a bunch when talking about images and signal processing because it's quite a useful tool for transforming sequences of numbers.

Imagine we have a sequence of numbers, maybe they represent the pixel intensities in a row of an image, and we have another sequence of three numbers which is called a {{kernel|kernel}}. The idea is that we can slide this kernel across our sequence and every time we stop on a new pixel, we multiply the values that fall into the window by the kernel and sum the result.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-0.png | A sequence of numbers and a kernel. We multiply the values in the kernel by the values in the sequence inside the window and sum the result. | 2400x1072

This process, of moving the kernel, multiplying the values by the weights of the kernel and summing the result to produce a new sequence is called kernel convolution. The values and size of the kernel depend on how we want to transform the original data.

::fig /diagrams/blurs-noise-and-other-effects/slide1d.png | Sliding a kernel along a row |

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-1.png | A sequence of numbers and a kernel, sliding the kernel across the data to produce a new sequence. | 2400x1206

If we create a kernel and make the weights add up to one, we can slide this kernel over the data to produce a rolling average, effectively smoothing any steep changes.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-2.png | Producing a rolling average of a sequence of numbers using a kernel. | 2400x1222

We can also do this for two dimensional data like images, the only difference is our kernel is also 2D. Instead of sampling data from the left and right of the target pixel, we sample data from all directions. We call the size of this kernel its radius and changing the size changes the number of neighbors that are included in the calculation.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-3.png | Increasing the radius of the kernel increases the number of neighbors that are included in the calculation exponentially. | 2400x990

Obviously, this gets a bit strange when we are near the edges where we don't actually have values to contribute to the calculation. We basically have two options: we can just use 0 for those values or we can use the data we do have to fill in the blanks. We can extend the edge values out, or reflect the whole block - it's up to us to decide what works best for the convolution we are doing.

::fig /diagrams/blurs-noise-and-other-effects/edgepad.png | Edge handling |

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-4.png | The various ways we can handle the edges of the data when using a kernel convolution. | 2400x1598

If you've been paying close attention, you might have also started to wonder how we handle kernels with even lengths which don't have a center point. Well, typically we set an anchor point and use the value that falls under that point as the center of the kernel. As long as we do this consistently, it doesn't matter which side of the anchor point we use.

::fig /3d-and-graphics/blurs-noise-and-other-effects/kernel-convolution-5.png | The anchor point is set and the value that falls under that point is used as the center of the kernel. | 2400x978

Kernel convolution forms the basis of a few different image effects, most notably any sort of blur, but we also use it to process images for computer vision - pulling out edges and other features.

### Blurs

The averaging kernel we spoke about earlier is actually a {{box-blur|box blur}} kernel which is a very simple kind of blur. All the weights in our kernel are equal and add up to 1 so the bigger the radius the smaller the impact of each neighbor on the calculation. A 5x5 box blur kernel has the value `1/25` in every cell - each output pixel is just the average of itself and its 24 neighbors.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-0.png | The effect of a 5x5 box blur kernel on an image. | 2400x1160

Box blurs are fast and simple but they produce pretty harsh results because every pixel in the kernel contributes equally regardless of how far it is from the center.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-1.png | Compared to Gaussian blurs, box blurs produce a much more harsh result. | 2400x900

A **Gaussian blur** fixes this by weighting the kernel values according to a Gaussian (bell curve) distribution - pixels closer to the center contribute more than pixels at the edges. The values of the kernel still all add up to 1 but the result is a much smoother, more natural-looking blur.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-2.png | A 5x5 Gaussian blur kernel on an image. | 2400x1162

There are two variables that control the strength of the blur: the size of the kernel and the standard deviation of the Gaussian distribution (sigma). But larger kernels are more expensive because there are more multiplications per pixel. A 3x3 kernel requires 9 multiplications for every single pixel in the image but a 20x20 kernel means 400 multiplications.

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-3.png | Kernels with different standard deviations and sizes. | 2400x534

There's a clever trick that makes Gaussian blurs much faster: because the Gaussian function is **separable**, we can split a 2D blur into two 1D passes. Instead of convolving with a 20x20 kernel, we first blur horizontally with a 1x20 kernel and then blur the result vertically with a 20x1 kernel. The result is identical but we only need 40 operations per pixel instead of 400.

::fig /diagrams/blurs-noise-and-other-effects/opcount.png | The separable trick, in multiplications per pixel |

::fig /diagrams/blurs-noise-and-other-effects/gauss1d.png | What separable means: the 2D Gaussian is an outer product of two 1D curves |

::fig /diagrams/blurs-noise-and-other-effects/separable.png | Separable blur |

::fig /3d-and-graphics/blurs-noise-and-other-effects/blur-4.png | Separating a 9x9 kernel into a 9x1 horizontal and 1x9 vertical kernel and applying them separately. | 2400x748

This is actually how most blur implementations work in practice, including CSS `filter: blur()` and the blur filters in Photoshop. As long as the kernel is symmetric it can usually be separated.

## Sharpening, or: blur's evil twin

Once you understand blur as a kernel, sharpening falls out for free. A blur kernel averages a pixel with its neighbors - so what if we did the opposite, and amplified the *difference* between a pixel and its neighbors?

::fig /diagrams/blurs-noise-and-other-effects/sharpkernels.png | A blur kernel vs a sharpen kernel: both sum to 1 |

That's exactly what a sharpen kernel is: a big positive weight in the center, small negative weights around it. Where the image is flat, the neighbors cancel the center and nothing happens. Where there's an edge, the difference is large, and the kernel pushes the bright side brighter and the dark side darker. The edge doesn't move - it just gets more contrast, which your eye reads as sharpness.

::fig /diagrams/blurs-noise-and-other-effects/sharpflat.png | What a sharpen kernel does on flat regions vs edges, computed on a 1D signal |

The most famous sharpening technique is a wonderful piece of judo called the *unsharp mask*. Despite the name, it works by blurring: make a blurry copy of the image, subtract it from the original, and what's left is just the high-frequency detail - the edges. Add that detail back on top of the original, amplified, and the image looks sharper. Every "sharpen" slider you've ever used is doing some version of this. And this is why over-sharpened photos get those ugly light halos around dark objects: that's the amplified edge, overshooting.

::fig /diagrams/blurs-noise-and-other-effects/unsharpflow.png | The unsharp mask, step by step |

::fig /diagrams/blurs-noise-and-other-effects/unsharpmath.png | The unsharp mask in numbers: original, blurred, detail, sharpened |

::fig /diagrams/blurs-noise-and-other-effects/halos.png | Too much sharpening: the overshoot becomes visible halos |

::fig /diagrams/blurs-noise-and-other-effects/unsharpname.png | Why it is called unsharp: a film-era darkroom trick |

## Finding the edges themselves

If sharpening amplifies edges, the natural next question is: can we find the edges on their own? Yes, and it's the same machinery. An edge detection kernel - Sobel is the classic - is just a difference operator: one side positive, one side negative, zeros down the middle. Run it horizontally and it lights up wherever the image changes left-to-right; run it vertically and it catches up-down changes. Combine the two and you get a map of edge strength at every pixel.

::fig /diagrams/blurs-noise-and-other-effects/sobel.png | The Sobel kernels: difference operators |

::fig /diagrams/blurs-noise-and-other-effects/edgemaps.png | Edge detection on a test image: Gx, Gy, magnitude |

::fig /diagrams/blurs-noise-and-other-effects/edgedir.png | Edges have a direction too: the gradient |

::fig /diagrams/blurs-noise-and-other-effects/edgezero.png | The Laplacian: a zero crossing on every edge |

This sounds like a party trick until you realize it's the front door of computer vision. Finding edges is the first step in finding shapes, and finding shapes is the first step in finding objects. A self-driving car's perception stack starts, more or less, by asking "where does the image change quickly?" - a question we're answering with a 3x3 grid of numbers invented in 1968.

::fig /diagrams/blurs-noise-and-other-effects/cvladder.png | Edges are the front door of computer vision |

It also closes the loop with machine learning: the convolutional layers of a neural network are, at heart, banks of little kernels exactly like these - except instead of being hand-designed to blur or detect edges, they're *learned*. The first layers of a vision network reliably end up looking like edge detectors, because that's what works. We spent decades hand-crafting kernels; it turns out a network rediscovers them on its own.

::fig /diagrams/blurs-noise-and-other-effects/cnn.png | First-layer kernels of a trained vision network look like edge detectors |

## Noise: the effect you add on purpose

So far every effect has been about removing imperfections. Noise is the opposite: the art of *adding* randomness, on purpose, because perfection looks fake.

::fig /diagrams/blurs-noise-and-other-effects/noisetypes.png | Two kinds of random: white noise vs smooth noise |

The most practical reason is dithering and banding. When a smooth gradient is quantized to 8 bits per channel, the steps between adjacent values become visible as ugly bands. Mixing in a tiny amount of noise breaks the bands up, scattering the rounding errors randomly where your eye can't organize them into stripes. It's why a sky in a game looks smooth instead of striped.

::fig /diagrams/blurs-noise-and-other-effects/banding.png | Banding: when smooth becomes striped |

::fig /diagrams/blurs-noise-and-other-effects/dither.png | Dithering: hiding the quantization steps with noise |

::fig /diagrams/blurs-noise-and-other-effects/dithermath.png | Why dithering works, in one row of pixels |

The second reason is texture. Mathematically-generated noise - Perlin noise being the famous one - is randomness with structure: smooth, cloudy, continuous randomness instead of static. Layered and warped, it's the starting point for an absurd range of procedural textures: clouds, marble, wood grain, terrain, fire. Almost every "natural" surface in a film or game that wasn't photographed started life as a noise function. Ken Perlin got an Academy Award for it, which must be one of the best returns on a single algorithm in history.

::fig /diagrams/blurs-noise-and-other-effects/whitevperlin.png | Making randomness smooth: white noise vs value noise |

::fig /diagrams/blurs-noise-and-other-effects/octaves.png | Fractal noise: octaves stacked |

::fig /diagrams/blurs-noise-and-other-effects/clouds.png | Fractal noise in 2D: clouds |

::fig /diagrams/blurs-noise-and-other-effects/textures.png | One noise function, many materials: clouds, marble, wood, terrain |

And the third reason is aesthetic in the simplest sense: film grain. Digital images are so clean that we add synthetic grain to make them feel photographic again - the visual signature of an analog process we no longer use, kept alive purely because we like what it says.

::fig /diagrams/blurs-noise-and-other-effects/grain.png | Film grain: noise as nostalgia |

## The common thread

It's worth stepping back to see how strange this toolbox is. Blur, sharpen, edge detect, emboss, noise - completely different effects, all produced by the same single operation: slide a small grid of numbers over the image, multiply, add, repeat.

::fig /diagrams/blurs-noise-and-other-effects/kernelgallery.png | Six effects, six kernels, one operation |

::fig /diagrams/blurs-noise-and-other-effects/emboss.png | Emboss: fake relief from a diagonal difference |

That's the deep idea of kernel convolution, and it generalizes far beyond these examples. The kernel is a tiny program, and convolution is the interpreter that runs it at every pixel. Once you see it that way, a lot of image processing stops looking like a bag of tricks and starts looking like what it is: one idea, applied patiently, millions of times per image, billions of times per day.

::fig /diagrams/blurs-noise-and-other-effects/tinyprogram.png | The kernel is a program, convolution is its interpreter |

::fig /diagrams/blurs-noise-and-other-effects/effectsame.png | The whole toolbox in one table |
