<!-- chunk 767.eb77e7ae4e4674eb.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/hero.png | How the letter A is rasterised. | 2400x1166

The great thing about vectors is that we can draw lovely curves that don't lose fidelity when you scale them up or down. But the bad thing about vectors is that computer screens are made of squarish pixels that are famously bad at rendering anything that doesn't fit neatly into a grid. So how do we get around that? Well we use a couple of techniques called {{rasterization|rasterisation}} and {{anti-aliasing|anti-aliasing}} to fit our vectors into a grid of square pixels and trick our eyes into thinking they are smooth.

---

## Rasterisation

For the most part, pixels are a bit of an inconvenience. In the early days of computing, text was rendered using {{bitmap|bitmap}} fonts, where each {{glyph|glyph}} was just a collectionixels. Each letter a tiny image. This was fast on the processing-constrained machines of the time, and it was relatively easy to make by the standards of the day. A font was a folder of images rather than a description of a shape.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bitmap-font.png | How the letter A is rasterised. | 2400x920

When you make the font larger, you get scaling artifacts as the pixels in the font don't perfectly line up with pixels in the screen. The solution was to make a different image set for each size, which meant a font was several folders of images. They took up a lot of memory at a time when memory was the scarcest thing in the machine.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bitmap-font-scaling.png | Scaling a bitmap font creates scaling artifacts. | 2400x744

If you've read the chapter on [Digital Images](chapters/digital-images) you'll recognize this scaling problem as a resampling problem. Most cheap resampling methods create {{aliasing|aliasing}} artifacts, especially with images that have high frequency changes, like text. So either you carry a lot of bitmap images, or you sacrifice quality by scaling the original set. Outline fonts are the answer to that trade, and they are the reason a modern font file is a few kilobytes of curves rather than a megabyte of pictures.

To solve this scaling problem, we use outline fonts which are comprised of vectors that describe how to draw the glyph with lines and curves rather than storing the image of the glyph itself. But this presents a new sampling problem - screens are still made up of discrete pixels and the outline font is a continuous form, so we need to figure out which pixels should be covered by the glyph. This process is called rasterisation, because we turn a vector into a raster image.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/hero.png | How the letter A is rasterised. | 2400x1166

On the face of it, this might seem like a trivial problem but lets imagine a slanted horizontal line drawn from point `x0, y0` to point `x1, y1`. To figure out which pixels this should cover, we need to work out the change in both x and y by subtracting `x1 - x0` and `y1 - y0`. This gives us the delta of each axis as `△x` and `△y`.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-1.png | The delta for the x and y axes are calculated and used to determine the next pixel to turn on. | 2400x766

Now we need to create decision parameter called `p` based on the slope of the line. To get the slope, we would usually divide the two deltas `m = △y / △x` but this would perform a an expensive floating point operation which is prone to rounding errors on early computers. So to avoid that, we evaluate if the two deltas against each other. If `△y < △x` then the slope is shallow, or less than 1 and we make our decision parameter `p = 2△y - △x`.

We then loop through the points starting at `x0, y0` and decide which pixels to turn on based on `p`. If `p >= 0` then we know we are moving to the right, so the next pixel to turn on is `x + 1, y`. We move to that point and update `p` by incrementing it to be `p += 2△y - 2△x`.

::fig /diagrams/rasterisation-and-anti-aliasing/bresenham.png | Bresenham's line, pixel by pixel |

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-2.png | If P is greater than or equal to 0, we move down and update P, otherwise we move right and update P. | 2400x722

If `p < 0` then we know we are moving both right and down and the next pixel to turn on is `x + 1, y + 1` and we update `p` by incrementing it `p += 2△y `. We loop through all of the points until we get to the end of the line, updating `p` as we go, which produces this approximation of the line in pixels.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-3.png | The Bresenham's Line Algorithm rasterises a line. | 2400x766

If you were paying attention, you would be able to tell that this only works if our line is slanted down and to the right. There are 8 possible variations here, known as octants, and this version only handles one. We can update this algorithm to handle the other directions by changing how we move based on `p`. This algorithm is called the Bresenham's Line Algorithm.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/bresenham-octants.png | For each octant, we change the direction of the algorithm based on the value of p. | 2400x1008

But what if we needed to rasterise a circle? Well, imagine a circle with a center point `cx, cy` and a radius `r`. We begin by selecting a starting point at the top centre of the circle, which would have the coordinates `0, -r` if our coordinates are relative to the centre. From there the algorithm walks one octant and mirrors the rest.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-1.png | A circle with a center point at Cx, Cy and a radius of r. | 2400x798

We take the pixel this point covers and add another pixel below it at `y + 1`. We then evaluate the midpoint of these two pixels to check whether it falls within the radius of our circle. If it does, we only need to turn on the original pixel, and we move one pixel to the right on the x-axis.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-2.png | We add a pixel below the starting point and evaluate the midpoint of the two pixels. | 2400x798

We perform the same operation until we encounter a midpoint that falls outside the radius. When that happens we turn on the bottom of the two pixels and move our evaluation pixel down the y-axis. The decision is a single comparison, which is why the routine runs in integer arithmetic.

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-3.png | When the midpoint falls outside of the radius, we turn on the bottom of the two pixels and move our evaluation pixel down on the y-axis. | 2400x798

We only need to keep doing this for an eighth of our circle, or until our x value is greater than our y value. This is because circles are perfectly symmetrical, so the same information can be mirrored in different directions for all the other octants. This algorithm is called, rather inventively, the Midpoint Circle Algorithm, and it is still what a vector renderer does when it flattens a circular arc.

::fig /diagrams/rasterisation-and-anti-aliasing/midcircle.png | Midpoint circle: one eighth, mirrored |

::fig /fonts-and-vectors/rasterisation-and-anti-aliasing/midpoint-circle-octants.png | We can mirror the information from one octant to the other 7 octants to get the full circle. | 2400x798

## Filling shapes

Lines and circles are a good start, but most of what we render - letters, icons, interface elements - are filled shapes. To fill a shape, we need to know which pixels are inside it and which are outside. The classic approach is the scanline algorithm. We sweep a horizontal line down the shape, one row of pixels at a time, and find every place the scanline crosses an edge. The crossings come in pairs - enter the shape, leave the shape - so we just fill the pixels between each pair.

::fig /diagrams/rasterisation-and-anti-aliasing/scanline.png | The scanline algorithm: crossings come in pairs, fill between them |

```
        scanline
           |
   +-------▼--------+
   |  +═════════+   |
   |  |░░░░░░░░░|   |   ░ = filled
   |  |░░░░░░░░░|   |
   |  +═════════+   |
   +----------------+
     crossings: 2 → fill between them
```

The trouble is that "inside" is less obvious than it sounds once shapes get holes or overlap themselves. There are two common rules for deciding. The even-odd rule counts crossings: odd means inside, even means outside. The {{winding-number|winding number rule}} instead tracks the direction the path travels around a point, clockwise or anti-clockwise, which lets overlapping regions cancel out or reinforce depending on how they were drawn. If you've ever used the fill tool in a design app and watched it flood a region you considered clearly outside, you met the difference between these two rules.

::fig /diagrams/rasterisation-and-anti-aliasing/evenodd.png | Even-odd vs winding fill on the same star |

::fig /diagrams/rasterisation-and-anti-aliasing/winddir.png | The winding number: count loops around a point, with direction |

## The jaggies

So now we can turn any vector shape into pixels. But look closely at the result and it's awful - every diagonal edge is a staircase, every curve is blocky. This is {{anti-aliasing|aliasing}}: the continuous shape has detail finer than the pixel grid, and the grid simply cannot represent it. The fundamental fix is to stop treating pixels as all-or-nothing. A pixel that is 40% covered by the shape doesn't have to be fully on or fully off - we can paint it 40% of the color. This is called {{analytical-area-coverage|area coverage}}, and those partially-covered pixels are what your eye blends into a smooth edge from a distance.

::fig /diagrams/rasterisation-and-anti-aliasing/jaggies.png | Aliasing: the grid cannot draw a diagonal without a staircase |

::fig /diagrams/rasterisation-and-anti-aliasing/coverage.png | Area coverage: a partially covered pixel gets partial color |

::fig /diagrams/rasterisation-and-anti-aliasing/coveragerow.png | The same edge, binary vs area coverage |

But computing the exact covered area of every pixel is expensive, so in practice we approximate it. The brute-force version is supersampling: render the shape at, say, 4 times the resolution, then average each block of 4x4 samples down to one pixel. Beautiful results, quadruple the work. {{multisample-anti-aliasing|Multisample anti-aliasing}} (MSAA) is the thriftier version used in 3D graphics: it takes multiple coverage samples per pixel but only runs the expensive color computation once, which gets you most of the smoothness at a fraction of the cost. There's one more trick, and it's my favorite because it's such a hack. Remember from the chapter on [how screens work](/chapters/how-a-screen-works) that each pixel is actually three vertical stripes - red, green and blue. If we treat each stripe as its own tiny pixel, we triple our horizontal resolution for free. This is subpixel rendering - Microsoft's ClearType is the famous version. The catch is that the stripes are colored, so lighting them up individually creates color fringes at the edges of letters. The fix is a filter that redistributes the color error to neighboring stripes, trading a barely-perceptible hue shift for dramatically sharper text. Your eyes do the rest. This is also why text can look subtly wrong in screenshots that have been resized, or on screens with an unusual pixel layout. The rendering was tuned to a specific physical arrangement of stripes, and moving it elsewhere breaks the illusion.

::fig /diagrams/rasterisation-and-anti-aliasing/supersample.png | Supersampling: render at 4x4, average down |

::fig /diagrams/rasterisation-and-anti-aliasing/msaa.png | MSAA: many coverage samples, one color computation |

::fig /diagrams/rasterisation-and-anti-aliasing/subpixels.png | A pixel is really three stripes: R, G, B |

::fig /diagrams/rasterisation-and-anti-aliasing/subpixeltext.png | Subpixel rendering: triple the horizontal resolution |

::fig /diagrams/rasterisation-and-anti-aliasing/fringes.png | Color fringes and the filter that hides them |

A line is the simplest case of all of this and the one with the oldest algorithm. Bresenham's line routine, published in 1962, decides which pixel to turn on at each step using only integer addition and a running error term. It is exact for the pixels it chooses and it is the reason a line drawn by a computer in 1970 looks the same as one drawn today.

The circle algorithm in this chapter is the same idea with a symmetry trick attached. A circle is eight identical arcs mirrored around its centre, so the routine only computes one octant and reflects the result. That is why the code looks like it is drawing a quarter of a shape and calling it done, and why the result is a whole circle.

The larger point is that rasterisation is a family of exact integer algorithms for shapes that can be described by a simple inequality, and a family of approximations for everything else. A curve is not describable by an integer inequality, so it is flattened into lines first and the lines are rasterised exactly. That two-step process is why a vector drawing tool can render a logo at any size and why the same logo is a list of numbers rather than a picture.

Coverage-based antialiasing changes the last step from a decision to an area. Instead of asking whether the pixel centre is inside the shape, the renderer asks how much of the pixel is inside it, and writes that fraction as an alpha value. For a straight edge the area is a simple trapezium and can be computed exactly. For a curve it is approximated, which is why a curve rendered with coverage antialiasing still has a small error at the edges and why the error is invisible in practice.

The one place the error becomes visible is where two shapes meet. Two adjacent triangles that share an edge are rasterised separately, and the coverage of the shared edge must sum to one at every pixel or a seam appears as a bright or dark line. That is the fill rule's other job, and it is why a renderer with a top-left rule is careful about which shape owns the pixels exactly on the boundary.

Modern vector renderers on the GPU do all of this in a compute shader. They flatten the path into lines, bin the lines into tiles, compute the coverage of each tile from the line segments that cross it, and then resolve the coverage into colour. The reason to do it on the GPU is that a page of text is millions of line segments, and the work is embarrassingly parallel. That is the same argument that put everything else on the GPU in the first place.

The result is that the rasterisation in a browser is a pipeline of its own, and the antialiasing quality a user sees is a product of the flattening tolerance, the coverage computation and the blend at the end. A page that looks slightly soft or slightly jagged is telling you which of those three was tuned for speed rather than for the eye.

The history of antialiasing in games is a history of moving the cost to a different part of the frame. Supersampling was the first answer, and it was correct and unaffordable, so hardware moved to multisampling, which spends its budget on edges because edges are where the staircase is. Then shaders got complicated and shading became the expensive part, so multisampling stopped being enough, and the industry moved to post-process filters that guess where the edges are from the colour buffer.

Each step traded correctness for cost, and each step left a signature. Supersampling leaves nothing behind. Multisampling leaves shimmering textures. A post-process filter leaves a slightly smeared image and occasionally a halo where it found an edge that was not there. Temporal accumulation leaves ghosting on anything that moves quickly. Once you know the signatures you can look at a game and name its antialiasing without reading the settings menu.

The exception is text, because text is the one case where the shape is known exactly and the cost of being right is small. A glyph is a small path, its coverage is cheap to compute, and the result is a mask that can be cached and reused for every occurrence of that character. That is why text looks sharp on the same screen where a diagonal line in a game looks jagged, and why the two problems have been solved by different people with different tools.

What all of it comes back to is the pixel grid. A display is a fixed array of samples, and every image is an approximation of something continuous that has been forced through it. Antialiasing is the art of choosing which approximation to make, and the choice is always a trade between accuracy, cost and the specific artefacts you are willing to see. There is no setting that removes the trade, only settings that move it.

The cost of the different families is worth putting in one place, because the numbers explain the choices. Rendering a frame four times at four times the linear resolution is sixteen times the pixels and sixteen times the shading, which is why supersampling survived only on hardware that had nothing else to do. Four-sample multisampling costs four times the colour memory and a little more bandwidth, and shading still runs once per pixel, which is why it was affordable for a decade. A post-process pass costs one full-screen read and one write, which is a fraction of a millisecond at 1080p and a few milliseconds at 4K.

Temporal accumulation costs one sample per pixel and a resolve, and it borrows its quality from frames that have already been rendered, which is why its cost does not scale with the quality it delivers. That is the trade that made it dominant, and it is also why it fails on a scene where every pixel changes every frame, since there is nothing to borrow.

The thing that has changed most in the last decade is the display. A phone at four hundred pixels per inch has pixels so small that a staircase is invisible at arm's length, which is why mobile rendering puts its budget into resolution rather than into antialiasing. A desktop monitor at a hundred and sixty pixels per inch still needs the help, and a television at forty pixels per inch needs it badly, which is why the same content is tuned three different ways.

The last piece is the ordering problem that every renderer has to solve before any of this matters. A translucent object has to be drawn after everything behind it, which means the geometry has to be sorted, which means the pipeline cannot simply draw triangles in the order they arrive. Coverage antialiasing makes that worse, because a pixel can be partially covered by several layers that each need compositing in order. It is the reason a renderer has a whole stage for sorting, and why a transparent surface is so much more expensive than an opaque one.

One more consequence is worth naming, because it catches people who assume a screenshot is the truth. A screenshot of a page is a capture of samples, not of the page, and a capture at a different pixel density resamples those samples again. Text captured at one scale and viewed at another looks softer than the text on the screen it came from, and a diagonal edge captured at one resolution and scaled to another shows a staircase that was never there. When two people disagree about whether a rendering looks right, the first question is how each of them captured it.

## Why it still matters

All of this - Bresenham, scanlines, coverage, MSAA - was invented when computers were desperately slow, and every one of these algorithms is a little masterpiece of avoiding expensive arithmetic. What's remarkable is that we still use them, unchanged in spirit, on hardware millions of times faster. Every letter on your screen right now was rasterised this way, some fifty thousand times a second, without you ever noticing a single staircase.

::fig /diagrams/rasterisation-and-anti-aliasing/recap.png | Ancient algorithms, still on the hot path |

---

The test that decides whether a pixel is inside a triangle is called the edge function, and it is the whole of rasterisation in three lines of arithmetic. For each edge of the triangle, take the vector along the edge and the vector from the edge to the pixel centre, and compute the cross product. The sign of that product says which side of the edge the pixel is on, and a pixel inside the triangle has the same sign for all three edges. No division, no trigonometry, one multiply and a subtract per edge.

That test runs once per pixel that might be covered, which is why a rasteriser starts by computing the bounding box of the triangle and only tests the pixels inside it. A long thin triangle has a bounding box that is mostly empty, so the work is wasted, which is why a good rasteriser walks the triangle in tiles and tests whole tiles at once before testing individual pixels.

Coverage is where the arithmetic turns into an image. A pixel whose centre is inside the triangle gets a coverage of one and is filled completely. A pixel whose centre is outside gets zero and is left alone. Nothing in that rule knows about the shape of the edge inside the pixel, and that ignorance is exactly what a staircase is: a smooth edge quantised to a grid of centres, one pixel at a time.

The rule is also why a thin triangle can disappear. If no pixel centre falls inside a sliver that is one pixel wide, the sliver is never drawn, which is why a distant fence or a thin wire flickers as the camera moves. Supersampling fixes it by testing more centres, and a coverage-based renderer fixes it by computing the area of the pixel the triangle actually covers.

The sampling theorem is the reason all of this is quantisation rather than a bug. An image is a set of samples of a continuous function, and a signal sampled at a rate below twice its highest frequency comes back as a different signal. An edge is a step, a step contains every frequency, and a pixel grid can only carry the ones below half the pixel rate. Everything above that aliases into the image as a staircase, and no amount of cleverness in the renderer removes it once the samples have been taken.

That is why antialiasing is described as filtering before sampling rather than after. The correct fix is to compute the average of the continuous image over the area of each pixel, which is what a coverage-based rasteriser approximates and what a supersampler approximates by taking more samples inside the pixel and averaging them. The wrong fix, which is to blur the result afterwards, removes the staircase and also removes the detail that was real.

Multisampling is the compromise that graphics hardware settled on, and it works because edges are cheap to find and shading is expensive. A multisampled render target stores several colour samples and several depth samples per pixel, and the rasteriser writes a triangle into the samples its edges actually cover. Shading runs once per pixel, not once per sample, unless the shader is explicitly run per sample, which is why 4x multisampling costs far less than rendering the frame four times at four times the resolution.

The sample positions are not the pixel centre repeated four times. Hardware uses a rotated grid, where the four samples sit at slightly different offsets, because a regular grid of samples aliases in the same direction as the geometry and produces a pattern the eye locks onto. A rotated grid trades that for noise, which the eye is much better at ignoring.

The memory cost is the part that decides whether a game can afford it. A 4K frame with four colour samples and eight depth samples is a lot of bandwidth, and on a mobile GPU that bandwidth is the budget. That is why phones lean on cheap post-process antialiasing and consoles lean on temporal accumulation, and why a renderer's antialiasing choice is a statement about what hardware it expects.

Temporal antialiasing is the cleverest of the family and the one with the most caveats. Instead of taking more samples inside one frame, it jitters the camera by a fraction of a pixel every frame and averages the results over time, which is a supersample spread across sixty frames. The cost per frame is one sample per pixel plus a resolve pass. The price is that anything that moves leaves a trail of stale samples behind it, which is why every implementation has a rejection heuristic and why every implementation has ghosting somewhere.

Upscaling is the newest member and the one that changes the question. A renderer that draws at two thirds of the resolution and reconstructs the rest with a learned filter is not antialiasing in the classical sense, and it produces a sharpness that a blur-based approach cannot. What it cannot do is invent detail that was never sampled, which is why a fast-moving object at low resolution still looks soft no matter how good the filter is.

Text is the place where the classical approach still wins, because glyphs are known in advance and their coverage can be computed exactly. A font rasteriser walks the outline of a glyph, computes the area each pixel covers, and stores the result as an alpha mask. That mask is sharper than any sampled edge at small sizes, which is why text rendered by a modern browser looks better than text rendered by a game engine at the same resolution.

Subpixel rendering went further and used the red, green and blue stripes of the display as three separate samples per pixel, which tripled the horizontal resolution of the mask and made small text noticeably crisper on an LCD. It broke on OLED panels, where the stripes are in a different order or share a pixel. It broke again when displays started rotating and scaling, which is why it has largely disappeared in favour of grayscale masks and higher pixel densities.

The honest summary is that antialiasing is a family of trades rather than a setting. Coverage sampling is exact and slow, multisampling is approximate and cheap, and post-process filtering is cheapest and wrong in a specific way. Temporal accumulation is clever and fragile, and analytic text rendering is exact because the shape is known before the first pixel is drawn. Choosing one is choosing which of those failures you can live with, and the answer changes with the frame budget and the content. The mental model that makes anti-aliasing obvious is this: a pixel is not a little square of colour, it is a single measurement of a continuous image, taken at a point.

When a renderer decides what colour a pixel should be, it is answering the question "what is the average colour of the image over the area this pixel covers". The simplest answer, and the one a rasteriser actually computes, is "the colour at the centre of the pixel". One sample. That is why a diagonal edge comes out as a staircase: each pixel either lands inside the triangle or outside it, and the edge snaps to the pixel grid. Anti-aliasing is the process of taking more samples per pixel and averaging them, so that a pixel the edge passes halfway through comes out halfway between the two colours. Everything else - the specific techniques, the cost, the acronyms - is engineering around how to get those extra samples cheaply. The brute-force answer is to render the whole image at four times the resolution and shrink it down. Every pixel in the final image is then the average of a two-by-two block of high-resolution samples, which is exactly the average you wanted.

It works, it is simple, and it costs four times the fill rate and four times the memory. For a while that was the only option, and games shipped with it as a quality setting. The reason it died is that most of those samples are wasted: in the middle of a flat wall, four samples all return the same colour, and you paid for all four. Multisample anti-aliasing is the clever version. Instead of shading every sample, the GPU shades once per pixel and only uses the extra samples to work out coverage - how much of this pixel is inside the triangle.

Each pixel gets a small pattern of sample points, typically four, eight or sixteen, and the rasteriser tests each one against the triangle's edges. A pixel fully inside is 100% covered and shaded once. A pixel fully outside is skipped. Only the pixels the edge passes through need the per-sample coverage, and the final colour is the shaded colour multiplied by the coverage fraction. That is why MSAA is cheap for geometry-heavy scenes and why it does nothing at all for shading aliasing. A high-frequency texture, a sharp specular highlight or a fine pattern inside a triangle is still sampled once per pixel, so it still shimmers. MSAA fixes edges, not surfaces. The other approach is to accept the aliased image and try to detect and fix the edges afterwards, as a full-screen pass. FXAA looks at the luminance of neighbouring pixels, finds the ones that look like an edge, and blurs along it. It is cheap, it runs on any hardware, and it is slightly wrong: it softens texture detail along with edges, and it can smear thin features. SMAA does something similar with a smarter edge-detection and a small lookup table of patterns, and gets closer to the quality of MSAA at a fraction of the cost.

TAA takes a completely different route: it renders the frame at a slightly different sub-pixel offset every frame, and blends the results over time. If the camera and the objects are still, the image converges to a supersampled one for free. If they move, the previous frames no longer line up, so TAA has to reproject them using motion vectors, and when that fails you get ghosting - the smeared trails you see behind fast objects in modern games. TAA is the default in most engines now, and the ghosting is the price. Text anti-aliasing has its own history, because glyphs are tiny and the eye is unforgiving.

At small sizes a glyph's stems are often narrower than a pixel, so a naive sample either catches the stem or misses it, and the text flickers between weights as it moves. Renderers handle this by hinting the outline onto the pixel grid, and by gamma-correcting the coverage so that a stem covering 30% of a pixel does not look 30% grey but a little darker, which is what the eye expects. Get that wrong and text looks either too thin or too bold at small sizes, which is one of the reasons the same font looks different on different systems.

Subpixel rendering - the old ClearType trick - went further and used the RGB stripe of each pixel as three separate samples horizontally, which triples the horizontal resolution of text. It worked beautifully on an LCD and produces coloured fringes on anything else, which is why it has largely been retired in favour of high-DPI screens where the problem goes away.

::interactive samples

The widget above is a circle edge at 1, 2, 4, 8 and 16 samples per pixel. The 1-sample case is what a rasteriser does by default, and everything after it is the average the renderer was always trying to compute.rying to compute. Anti-aliasing is one of those features where the quality curve flattens quickly and the cost curve does not.

MSAA at 4x costs roughly a 25 to 40 percent frame-time increase in a geometry-bound scene, and much less in a shading-bound one. TAA costs a fixed few milliseconds and buys you a lot, at the price of ghosting and a slight softness. Post-process AA costs almost nothing and is the right answer when you have no budget at all.

And the fundamental limit does not move: no anti-aliasing technique can recover detail that was never sampled. If a feature is smaller than a pixel, the renderer will either miss it or alias it, and the only real fixes are more samples or a higher resolution display. Which is why the industry's actual answer to aliasing has been, for the last decade, to sell you more pixels. If you want to see the alternative to sampling a shape at all, [rays and SDFs](/chapters/rays-and-sdfs) draws curves by asking a function for a distance instead of rasterising triangles, and the aliasing problem changes shape entirely.
