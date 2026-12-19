<!-- chunk 767.eb77e7ae4e4674eb.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/hero.png | How the letter A is rasterised. | 2400x1166

The great thing about vectors is that we can draw lovely curves that don't lose fidelity when you scale them up or down. But the bad thing about vectors is that computer screens are made of squarish pixels that are famously bad at rendering anything that doesn't fit neatly into a grid.

So how do we get around that? Well we use a couple of techniques called {{rasterization|rasterisation}} and {{anti-aliasing|anti-aliasing}} to fit our vectors into a grid of square pixels and trick our eyes into thinking they are smooth.

---

### Rasterisation

For the most part, pixels are a bit of of an inconvenience. In the early days of computing, text was rendered using {{bitmap|bitmap}} fonts where each {{glyph|glyph}} was just a collection pixels. Each letter a tiny image. This was fast for those processing constrained early computers and was relatively easy to make by the standards of the time.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bitmap-font.png | How the letter A is rasterised. | 2400x920

When you make the font larger, you get scaling artifacts as the pixels in the font don't perfectly line up with pixels in the screen. The solution was to make different image sets for each size but now all of these images are taking up a lot of memory, which was very scarce at the time.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bitmap-font-scaling.png | Scaling a bitmap font creates scaling artifacts. | 2400x744

If you've read the chapter on [Digital Images](chapters/digital-images) you'll recognize this scaling problem as a resampling problem. Most cheap resampling methods create {{aliasing|aliasing}} artifacts, especially with images that have high frequency changes, like text. So either you have a lot of bitmap images, or you sacrifice some quality by scaling the original set.

To solve this scaling problem, we use outline fonts which are comprised of vectors that describe how to draw the glyph with lines and curves rather than storing the image of the glyph itself. But this presents a new sampling problem - screens are still made up of discrete pixels and the outline font is a continuous form, so we need to figure out which pixels should be covered by the glyph. This process is called rasterisation, because we turn a vector into a raster image.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/hero.png | How the letter A is rasterised. | 2400x1166

On the face of it, this might seem like a trivial problem but lets imagine a slanted horizontal line drawn from point `x0, y0` to point `x1, y1`. To figure out which pixels this should cover, we need to work out the change in both x and y by subtracting `x1 - x0` and `y1 - y0`. This gives us the delta of each axis as `△x` and `△y`.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-1.png | The delta for the x and y axes are calculated and used to determine the next pixel to turn on. | 2400x766

Now we need to create decision parameter called `p` based on the slope of the line. To get the slope, we would usually divide the two deltas `m = △y / △x` but this would perform a an expensive floating point operation which is prone to rounding errors on early computers. So to avoid that, we evaluate if the two deltas against each other. If `△y < △x` then the slope is shallow, or less than 1 and we make our decision parameter `p = 2△y - △x`.

We then loop through the points starting at `x0, y0` and decide which pixels to turn on based on `p`. If `p >= 0` then we know the that we are moving to the right and the next pixel to turn on is `x + 1, y` and we move to that point and update `p` by incrementing it to be `p += 2△y - 2△x`.

::fig /diagrams/rasterisation-and-anti-aliasing/bresenham.png | Bresenham's line, pixel by pixel |

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-2.png | If P is greater than or equal to 0, we move down and update P, otherwise we move right and update P. | 2400x722

If `p < 0` then we know we are moving both right and down and the next pixel to turn on is `x + 1, y + 1` and we update `p` by incrementing it `p += 2△y `.

We loop through all of the points until we get to the end of the line, updating `p` as we go, which produces this approximation of the line in pixels.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-3.png | The Bresenham's Line Algorithm rasterises a line. | 2400x766

If you were paying attention, you would be able to tell that this only works if our line is slanted down and to the right. There are 8 possible variations here, known as octants, and this version only handles one. We can update this algorithm to handle the other directions by changing how we move based on `p`. This algorithm is called the Bresenham's Line Algorithm.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-octants.png | For each octant, we change the direction of the algorithm based on the value of p. | 2400x1008

But what if we needed to rasterise a circle? Well, imagine a circle with a center point `cx, cy` and a radius `r`. We begin by selecting a starting point at the top center of the circle, which would have the coordinates `0, -r` if our coordinates are relative to the center.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-1.png | A circle with a center point at Cx, Cy and a radius of r. | 2400x798

We take the pixel this point covers and add another pixel below it at `y + 1`. We then evaluate the midpoint of these two pixels to check if it falls within the radius of our circle, if it does we know we only need to turn on the original pixel and we move one pixel to the right, on the x-axis.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-2.png | We add a pixel below the starting point and evaluate the midpoint of the two pixels. | 2400x798

We perform the same operation until we encounter midpoint that falls outside of the radius, when this happens we turn on the bottom of the two pixels and move our evaluation pixel down on the y-axis.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-3.png | When the midpoint falls outside of the radius, we turn on the bottom of the two pixels and move our evaluation pixel down on the y-axis. | 2400x798

We only need to keep doing this for an eighth of our circle, or until our x value is greater than our y value. This is because circles are perfectly symmetrical and we can just mirror this information in different directions for all the other octants. This algorithm is called, rather inventively, the Midpoint Circle Algorithm.

::fig /diagrams/rasterisation-and-anti-aliasing/midcircle.png | Midpoint circle: one eighth, mirrored |

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-octants.png | We can mirror the information from one octant to the other 7 octants to get the full circle. | 2400x798

## Filling shapes

Lines and circles are a good start, but most of what we render - letters, icons, interface elements - are filled shapes. To fill a shape, we need to know which pixels are inside it and which are outside.

The classic approach is the *scanline algorithm*. We sweep a horizontal line down the shape, one row of pixels at a time, and find every place the scanline crosses an edge. The crossings come in pairs - enter the shape, leave the shape - so we just fill the pixels between each pair.

::fig /diagrams/rasterisation-and-anti-aliasing/scanline.png | The scanline algorithm: crossings come in pairs, fill between them |

```
        scanline
           │
   ┌───────▼────────┐
   │  ╔═════════╗   │
   │  ║░░░░░░░░░║   │   ░ = filled
   │  ║░░░░░░░░░║   │
   │  ╚═════════╝   │
   └────────────────┘
     crossings: 2 → fill between them
```

The trouble is that "inside" is less obvious than it sounds once shapes get holes or overlap themselves. There are two common rules for deciding. The *even-odd rule* counts crossings: odd means inside, even means outside. The {{winding-number|winding number rule}} instead tracks the *direction* the path travels around a point, clockwise or anti-clockwise, which lets overlapping regions cancel out or reinforce depending on how they were drawn. If you've ever used the fill tool in a design app and watched it flood a region you considered clearly outside, you met the difference between these two rules.

::fig /diagrams/rasterisation-and-anti-aliasing/evenodd.png | Even-odd vs winding fill on the same star |

::fig /diagrams/rasterisation-and-anti-aliasing/winddir.png | The winding number: count loops around a point, with direction |

## The jaggies

So now we can turn any vector shape into pixels. But look closely at the result and it's awful - every diagonal edge is a staircase, every curve is blocky. This is {{anti-aliasing|aliasing}}: the continuous shape has detail finer than the pixel grid, and the grid simply cannot represent it.

::fig /diagrams/rasterisation-and-anti-aliasing/jaggies.png | Aliasing: the grid cannot draw a diagonal without a staircase |

The fundamental fix is to stop treating pixels as all-or-nothing. A pixel that is 40% covered by the shape doesn't have to be fully on or fully off - we can paint it 40% of the color. This is called {{analytical-area-coverage|area coverage}}, and those partially-covered pixels are what your eye blends into a smooth edge from a distance.

::fig /diagrams/rasterisation-and-anti-aliasing/coverage.png | Area coverage: a partially covered pixel gets partial color |

::fig /diagrams/rasterisation-and-anti-aliasing/coveragerow.png | The same edge, binary vs area coverage |

But computing the exact covered area of every pixel is expensive, so in practice we approximate it. The brute-force version is *supersampling*: render the shape at, say, 4 times the resolution, then average each block of 4x4 samples down to one pixel. Beautiful results, quadruple the work. {{multisample-anti-aliasing|Multisample anti-aliasing}} (MSAA) is the thriftier version used in 3D graphics: it takes multiple coverage samples per pixel but only runs the expensive color computation once, which gets you most of the smoothness at a fraction of the cost.

::fig /diagrams/rasterisation-and-anti-aliasing/supersample.png | Supersampling: render at 4x4, average down |

::fig /diagrams/rasterisation-and-anti-aliasing/msaa.png | MSAA: many coverage samples, one color computation |

## Cheating with subpixels

There's one more trick, and it's my favorite because it's such a hack. Remember from the chapter on [how screens work](/chapters/how-a-screen-works) that each pixel is actually three vertical stripes - red, green and blue. If we treat each *stripe* as its own tiny pixel, we triple our horizontal resolution for free.

::fig /diagrams/rasterisation-and-anti-aliasing/subpixels.png | A pixel is really three stripes: R, G, B |

This is subpixel rendering - Microsoft's ClearType is the famous version. The catch is that the stripes are colored, so lighting them up individually creates color fringes at the edges of letters. The fix is a filter that redistributes the color error to neighboring stripes, trading a barely-perceptible hue shift for dramatically sharper text. Your eyes do the rest.

::fig /diagrams/rasterisation-and-anti-aliasing/subpixeltext.png | Subpixel rendering: triple the horizontal resolution |

::fig /diagrams/rasterisation-and-anti-aliasing/fringes.png | Color fringes and the filter that hides them |

This is also why text can look subtly wrong in screenshots that have been resized, or on screens with an unusual pixel layout: the rendering was tuned to a specific physical arrangement of stripes, and moving it elsewhere breaks the illusion.

## Why it still matters

All of this - Bresenham, scanlines, coverage, MSAA - was invented when computers were desperately slow, and every one of these algorithms is a little masterpiece of avoiding expensive arithmetic. What's remarkable is that we still use them, unchanged in spirit, on hardware millions of times faster. Every letter on your screen right now was rasterised this way, some fifty thousand times a second, without you ever noticing a single staircase.

::fig /diagrams/rasterisation-and-anti-aliasing/recap.png | Ancient algorithms, still on the hot path |

---

## A pixel is a sample, not a square

The mental model that makes anti-aliasing obvious is this: a pixel is not a little square of colour, it is a single measurement of a continuous image, taken at a point.

When a renderer decides what colour a pixel should be, it is answering the question "what is the average colour of the image over the area this pixel covers". The simplest answer, and the one a rasteriser actually computes, is "the colour at the centre of the pixel". One sample. That is why a diagonal edge comes out as a staircase: each pixel either lands inside the triangle or outside it, and the edge snaps to the pixel grid.

Anti-aliasing is the process of taking more samples per pixel and averaging them, so that a pixel the edge passes halfway through comes out halfway between the two colours. Everything else - the specific techniques, the cost, the acronyms - is engineering around how to get those extra samples cheaply.

## Supersampling, and why nobody does it any more

The brute-force answer is to render the whole image at four times the resolution and shrink it down. Every pixel in the final image is then the average of a two-by-two block of high-resolution samples, which is exactly the average you wanted.

It works, it is simple, and it costs four times the fill rate and four times the memory. For a while that was the only option, and games shipped with it as a quality setting. The reason it died is that most of those samples are wasted: in the middle of a flat wall, four samples all return the same colour, and you paid for all four.

## MSAA: samples where the edges are

Multisample anti-aliasing is the clever version. Instead of shading every sample, the GPU shades once per pixel and only uses the extra samples to work out *coverage* - how much of this pixel is inside the triangle.

Each pixel gets a small pattern of sample points, typically four, eight or sixteen, and the rasteriser tests each one against the triangle's edges. A pixel fully inside is 100% covered and shaded once. A pixel fully outside is skipped. Only the pixels the edge passes through need the per-sample coverage, and the final colour is the shaded colour multiplied by the coverage fraction.

That is why MSAA is cheap for geometry-heavy scenes and why it does nothing at all for shading aliasing: a high-frequency texture, a sharp specular highlight or a fine pattern inside a triangle is still sampled once per pixel, so it still shimmers. MSAA fixes edges, not surfaces.

## The post-process family

The other approach is to accept the aliased image and try to detect and fix the edges afterwards, as a full-screen pass.

**FXAA** looks at the luminance of neighbouring pixels, finds the ones that look like an edge, and blurs along it. It is cheap, it runs on any hardware, and it is slightly wrong: it softens texture detail along with edges, and it can smear thin features.

**SMAA** does something similar with a smarter edge-detection and a small lookup table of patterns, and gets closer to the quality of MSAA at a fraction of the cost.

**TAA** takes a completely different route: it renders the frame at a slightly different sub-pixel offset every frame, and blends the results over time. If the camera and the objects are still, the image converges to a supersampled one for free. If they move, the previous frames no longer line up, so TAA has to reproject them using motion vectors, and when that fails you get ghosting - the smeared trails you see behind fast objects in modern games. TAA is the default in most engines now, and the ghosting is the price.

## Text is a special case

Text anti-aliasing has its own history, because glyphs are tiny and the eye is unforgiving.

At small sizes a glyph's stems are often narrower than a pixel, so a naive sample either catches the stem or misses it, and the text flickers between weights as it moves. Renderers handle this by hinting the outline onto the pixel grid, and by gamma-correcting the coverage so that a stem covering 30% of a pixel does not look 30% grey but a little darker, which is what the eye expects. Get that wrong and text looks either too thin or too bold at small sizes, which is one of the reasons the same font looks different on different systems.

Subpixel rendering - the old ClearType trick - went further and used the RGB stripe of each pixel as three separate samples horizontally, which triples the horizontal resolution of text. It worked beautifully on an LCD and produces coloured fringes on anything else, which is why it has largely been retired in favour of high-DPI screens where the problem goes away.

::interactive samples

The widget above is a circle edge at 1, 2, 4, 8 and 16 samples per pixel. The 1-sample case is what a rasteriser does by default; everything after it is the average the renderer was always trying to compute.

## The cost, honestly

Anti-aliasing is one of those features where the quality curve flattens quickly and the cost curve does not.

MSAA at 4x costs roughly a 25 to 40 percent frame-time increase in a geometry-bound scene, and much less in a shading-bound one. TAA costs a fixed few milliseconds and buys you a lot, at the price of ghosting and a slight softness. Post-process AA costs almost nothing and is the right answer when you have no budget at all.

And the fundamental limit does not move: no anti-aliasing technique can recover detail that was never sampled. If a feature is smaller than a pixel, the renderer will either miss it or alias it, and the only real fixes are more samples or a higher resolution display. Which is why the industry's actual answer to aliasing has been, for the last decade, to sell you more pixels.

If you want to see the alternative to sampling a shape at all, [rays and SDFs](/chapters/rays-and-sdfs) draws curves by asking a function for a distance instead of rasterising triangles, and the aliasing problem changes shape entirely.
