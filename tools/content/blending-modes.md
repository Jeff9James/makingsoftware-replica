<!-- chunk 1107.1d3f26336ad9bd13.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /pixels-and-color/blending-modes/hero.png | Blending modes grouped by their function. | 2400x1776

If you're like me, the main way you've used blending modes in Photoshop or Figma is to just try them all until one looks right. Well that probably isn't going to change after reading this, but at least you'll have a better idea of what they are actually doing under the hood. Of course, like with anything color related, it contains a lot of math but I promise it's actually pretty simple.

---

In essence, a blending mode is a way of mixing a new color based on two input colors. More specifically, a blending mode determines how a blend color is blended with a base color. We tend to call the blend the `BLEND` or `SOURCE` layer and the base the `BASE` or `BACKDROP` layer. For the sake of this chapter, I'll stick with `BLEND` and `BASE`.

::fig /diagrams/blending-modes/concept.png | A blend mode mixes two colors into a third |

::fig /pixels-and-color/blending-modes/intro.png | The Multiply blending mode. | 2400x750

Ever since the concept of a digital image existed, we've been looking for ways to blend them together and edit them in interesting ways. In 1984, two guys from Lucasfilm, Thomas Porter and Tom Duff, wrote a paper called {{compositing|Compositing Digital Images}} in which they described ways to composite two images together.

::fig /diagrams/blending-modes/perchannel.png | It happens one channel at a time |

::fig /pixels-and-color/blending-modes/porter-duff.png | When two images overlap there are four possible areas any pixel could be in. | 2400x566

In this paper they described 12 composition operations. For any given pixel where two images overlap there are four possible states it could be in, and the 12 operations are the result of mixing between those states, which is a smaller set of choices than it sounds like. Everything in this chapter is downstream of that one observation about coverage.

::fig /diagrams/blending-modes/pdregions.png | Porter and duff: four possible states for a pixel |

::fig /diagrams/blending-modes/pdops.png | The 12 porter-duff operators |

::fig /pixels-and-color/blending-modes/porter-duff-operators.png | The 12 Porter-Duff compositing operations. | 2400x1082

These aren't the blending modes we know today, but they form the basis of all modern blending modes. Probably the biggest day in blending mode history, came a decade later in September 1994 when Adobe released Photoshop 3.0 which introduced the concept of layers. For the first time, users could stack images onto to different layers without permanently merging them allowing for non-destructive editing. Photoshop 3.0 launched with 12 blending modes — Normal, Dissolve, Multiply, Screen, Overlay, Difference, Darken, Lighten, Hue, Saturation, Color, and Luminosity, all of which were developed by Thomas Knoll. These blending modes inadvertently became the standard and every graphics editing app that has come since uses a reverse engineered version of these.

::fig /diagrams/blending-modes/normal.png | Normal mode and opacity |

::fig /diagrams/blending-modes/alpha.png | Compositing with alpha |

::fig /diagrams/blending-modes/ps3.png | The 12 modes of photoshop 3.0 (1994), computed |

::fig /diagrams/blending-modes/dissolve.png | Dissolve: random pixels instead of a mix |

::fig /diagrams/blending-modes/timeline.png | A short history of blending |

::fig /pixels-and-color/blending-modes/photoshop-3-blend-modes.png | The 12 blending modes in Photoshop 3.0. | 2400x1082

These early blend modes were heavily inspired by their physical analogue, the dark room, where the amount of light you introduced to a piece of film could lighten or darken the final result. The menu we have inherited still groups them by the dark room effect each one was designed to mimic. That is why Multiply sits next to Color Burn and Screen sits next to Color Dodge rather than the other way round:

::fig /pixels-and-color/blending-modes/blend-mode-groups.png | Blending modes grouped by the dark room effect they were designed to mimic. | 2400x1472

Over the years we have added modes to this list, but every one of them still fits into the same categories. The rest of this chapter digs into how each group actually works, what separates the members of a group from each other, and where the arithmetic stops being intuitive, starting with the two simplest modes in the menu and ending with the four that do not touch brightness at all.

::fig /diagrams/blending-modes/inputs.png | The two input layers used for every tile |

::fig /diagrams/blending-modes/groups.png | Darkroom groups |

::fig /pixels-and-color/blending-modes/darken-lighten-intro.png | Darken and Lighten blending modes curves. | 2400x698

Darken and Lighten are the simplest blending modes and, as their names suggest, they just produce a slightly darker or lighter new color.
First, we split the blend and base layers up into their {{rgb|RGB}} components and compare them against each other. In the case of Darken, we select whichever one of the two is components is darker and create a new color with those values.

::fig /diagrams/blending-modes/dlcurve.png | Darken and lighten: min and max |

::fig /pixels-and-color/blending-modes/darken.png | The Darken blending mode. | 2400x588

They work by comparing the two layers channel by channel and keeping the smaller value (Darken) or the larger one (Lighten), so there is no maths to speak of, just a per-channel minimum or maximum. If the bottom pixel is darker, Darken keeps it, and if the top is darker you get that instead, which is why the result is always one of the two original pixels rather than a new colour.

::fig /diagrams/blending-modes/darkenchan.png | Darken keeps the smaller value of each channel |

This makes them handy for compositing: Darken can drop a texture onto a brighter background so it only shows up where the texture is darker, and Lighten does the reverse. But because the choice is made per channel, a pixel can end up taking its red from one layer and its blue from the other, which occasionally produces colors that were in neither image. Foreshadowing: blend modes do not care about your intentions. The star of the darkening modes is Multiply. The formula is dead simple: multiply the two channels together (with both values treated as 0 to 1). Anything multiplied by white stays the same; anything multiplied by black becomes black; everything in between gets proportionally darker.

::fig /diagrams/blending-modes/dltile.png | Darken and lighten on the sample layers |

::fig /diagrams/blending-modes/mulcurve.png | Multiply: the result is never brighter |

The mental model from the darkroom is stacking two transparencies: light has to pass through both, so the result can only ever be darker than either. This is why Multiply is the default way to put a scan of a pen drawing over a colored background - the white paper multiplies away to nothing and only the ink survives. It's also why every drop shadow you have ever seen is Multiply. Its angrier sibling is Color Burn, which increases contrast as it darkens - useful, but it scorches highlights into weird territories fast. Use it when Multiply feels too polite. Screen is exactly Multiply with the arithmetic flipped: invert both channels, multiply them, invert back. The effect is that it can only lighten, never darken - the darkroom model is exposing the same film twice through two different negatives. Screen is the natural opposite of Multiply in practice too: black drops out completely, so it's how you composite things shot on black - smoke, light leaks, lens flares, starfields. Where Multiply keeps the ink, Screen keeps the light. Color Dodge is the burn's mirror: it brightens while pushing contrast, and it will happily blow out to pure white. Great for making things feel like they're glowing; terrible for subtlety. Overlay is the moody one, and the one I reach for most. It combines the two previous groups: where the bottom layer is dark, it multiplies; where the bottom layer is light, it screens. Mid-gray (50%) does nothing at all.

::fig /diagrams/blending-modes/multrans.png | Multiply: light passing through two filters |

::fig /diagrams/blending-modes/multile.png | Multiply |

::fig /diagrams/blending-modes/screenchain.png | Screen = invert, multiply, invert |

::fig /diagrams/blending-modes/mirror.png | Multiply and screen are mirrors |

::fig /diagrams/blending-modes/screentile.png | Screen: black drops out |

::fig /diagrams/blending-modes/burndodge.png | Color burn and color dodge (blend = 0.5) |

::fig /diagrams/blending-modes/burntile.png | Burn and dodge on the sample layers |

::fig /diagrams/blending-modes/overlaylogic.png | Overlay: dark base multiplies, light base screens |

The effect is that the top layer darkens shadows and lightens highlights while leaving midtones alone. That is a roundabout way of saying it adds contrast and saturation in a way that usually looks natural, which is why texture overlays in photo editing are set to Overlay almost by reflex. The texture embosses itself into the image instead of sitting on top of it. Soft Light is Overlay with the volume turned down; Hard Light is Overlay with the layers' roles reversed and the volume turned up. They are, as far as I'm concerned, seasoning. Difference subtracts one layer from the other, channel by channel, and takes the absolute value. Identical pixels come out black; anything else shows the distance between the two images.

::fig /diagrams/blending-modes/overlaycurve.png | Overlay curves |

::fig /diagrams/blending-modes/overlaytile.png | Overlay |

::fig /diagrams/blending-modes/softhard.png | Soft light and hard light (blend = 0.75) |

::fig /diagrams/blending-modes/contrastall.png | The contrast group side by side |

::fig /diagrams/blending-modes/diffcurve.png | Difference: |base - blend| |

This sounds useless until you realize it's a change detector. Align two versions of the same image, set the top to Difference, and every pixel that changed lights up. It's how you spot the edits between two exports, and it's the basis of a whole family of motion-detection tricks. Exclusion is the same idea with lower contrast, which is to say it's Difference for cowards. The last group doesn't blend brightness at all - it blends the components of color. Remember from [the color chapter](/chapters/color-spaces-models-and-gamuts) that we can describe a color as hue, saturation and luminosity instead of red, green and blue. These modes take some components from the top layer and the rest from the bottom.

::fig /diagrams/blending-modes/diffdetect.png | Difference as a change detector |

::fig /diagrams/blending-modes/exclusion.png | Exclusion: difference, softened |

::fig /diagrams/blending-modes/dxtile.png | Difference and exclusion on the sample layers |

::fig /diagrams/blending-modes/hsl.png | Component modes: split each color into parts |

Color mode takes the hue and saturation of the top layer and the luminosity of the bottom. That's the entire trick behind colorizing a black-and-white photo: paint sloppily on a layer set to Color and the image's shading survives intact underneath. Luminosity is its opposite - top layer's brightness, bottom layer's color - which is handy for sharpening, because it lets you sharpen the luminosity without sharpening the color noise. The striking thing about this whole list is how arbitrary it is. These modes were reverse-engineered from one programmer's choices in 1994, chosen to imitate darkroom chemicals, and they have survived every redesign of every graphics tool since - including the web, where `mix-blend-mode` gives you the same set in CSS. They're a reminder that a lot of what feels like physics in software is actually just history. Multiply isn't fundamental. It's just what Thomas Knoll thought film did. And now it's load-bearing in every design tool on Earth.

::fig /diagrams/blending-modes/comptable.png | Which parts come from where |

::fig /diagrams/blending-modes/comptiles.png | Hue, saturation, color, luminosity on the sample layers |

::fig /diagrams/blending-modes/colorize.png | Colorizing a black and white photo with color mode |

::fig /diagrams/blending-modes/formulas.png | Formulas for every separable mode (b = base, s = blend) |

::fig /diagrams/blending-modes/order.png | Order matters for some modes |

::fig /diagrams/blending-modes/when.png | When to reach for which |

::fig /diagrams/blending-modes/all.png | All 16 modes, one image pair |

---

## The equation underneath every mode

Every blending mode in every program is the same equation with a different function in the middle. Once you have seen the equation you can derive every mode in the menu yourself, which is the point of the next few paragraphs. The only thing that changes from one mode to the next is the function and what it does to a single pair of numbers:

```
result = (1 - alpha)  backdrop + alpha  blend(backdrop, source)
```

`backdrop` is what is already on the canvas, `source` is what you are painting, and `blend` is the mode. Normal blending is `blend(b, s) = s`, which is why painting at full opacity just replaces. Multiply is `blend(b, s) = b * s`, which is why it can only darken: both values are between 0 and 1, so their product is always smaller than either.

That is the whole family. The groups Dan describes - darken, lighten, contrast, component - are just ways of sorting the functions. Multiply, colour burn and darken all pick a function whose output sits below the backdrop, and screen, colour dodge and lighten all pick one above it. Overlay is a piecewise function that does one on each side of the midpoint, which is why it is the first mode that feels clever rather than obvious.

Once you see it as one equation, two practical facts fall out. The first is that modes compose: applying multiply and then screen is not the same as either, because the result of the first becomes the backdrop of the second, and the functions are not commutative. The second is that a mode is only as good as its inputs, which is why the same multiply looks different on two different images: the function is fixed, the pixels are not. The `alpha` in that equation is where most of the bugs in real graphics code live.

There are two conventions for storing a colour with transparency. Straight alpha stores the colour and the transparency separately: a half-transparent red is (255, 0, 0, 0.5). Premultiplied alpha stores the colour already multiplied by the transparency: the same pixel is (127, 0, 0, 0.5). Both describe the same thing, and mixing them up produces the classic dark or bright halo around anti-aliased edges, where the colour has been multiplied twice.

Premultiplied is what GPUs prefer, because it makes the blend equation a single multiply-and-add that fixed-function hardware can do in one pass. Straight alpha is what designers prefer, because "red at 50%" is a sentence a human can hold in their head. Every conversion between the two is a place where a renderer can be wrong, and every compositing bug you have ever seen on a rounded corner is probably one of them. There is also the question of what "50% transparent red over white" should look like, and the answer depends on the colour space you blend in. Your screen's pixels store values in sRGB, which is a non-linear encoding: a stored value of 128 is not half the light of 255, it is about a fifth of it. That encoding exists because human vision is more sensitive to dark tones, and it saves bits, and it is the right choice for storage. It is the wrong choice for arithmetic. Multiply two sRGB values and you are multiplying two encoded numbers, not two amounts of light. The result is darker than a physically correct multiply would be, and the error is largest in the midtones, which is exactly where most images live. Screen has the mirror-image problem: it brightens too much.

This is why a blend that looks right in Photoshop can look wrong in a browser, and why a physically based renderer will do all its compositing in linear light and only encode to sRGB at the very end. If you are blending for effect, sRGB is fine and it is what everyone expects. If you are blending to simulate something real - a gel over a light, a filter over a lens - you want [linear light](/chapters/color-spaces-models-and-gamuts), and you will need to convert in and out. There are two completely different implementations of "blending" in a browser, and they do not have the same capabilities.

Fixed-function blending is part of the GPU's output stage. When a fragment shader produces a colour, the hardware can combine it with what is already in the framebuffer using a small set of operations: add, subtract, min, max, and a few weighted combinations controlled by two factors. That set covers normal alpha blending, additive blending and multiply, and it is essentially free.

Programmable blending is what `mix-blend-mode` in CSS and the blend modes in Canvas actually do. The browser reads the backdrop into a texture, runs a shader that implements the mode per pixel, and writes the result. That costs a render target and a full-screen pass, and it is why a page with a lot of blended layers gets slower: every blend group is another texture and another pass, and they cannot always be batched.

::interactive blender

The interactive above runs the same arithmetic the browser does, in sRGB, on two colours. Change the mode and watch the numbers rather than just the swatch, because the formula in the caption is the entire difference between one mode and the next. Porter and Duff's paper is about coverage rather than colour, and that distinction is the reason their operators still run every compositor on earth. For any pixel where two images overlap, four things can be true: only the source covers it, only the backdrop covers it, both cover it, or neither does. Alpha is the fraction of the pixel that is covered, so a pixel at alpha 0.5 is half covered and half empty, and the operator decides what happens in the half that is covered. Writing source as `s` with alpha `a_s` and backdrop as `b`, the most useful of their twelve operators is source-over, which is the one every drawing program uses by default:

```
result = s  a_s + b  (1 - a_s)
```

Read it as a weighted average. The source contributes in proportion to how much of the pixel it covers, and the backdrop shows through in the remaining fraction. Painting an opaque stroke sets `a_s` to 1 and the backdrop term vanishes, which is why a hard brush replaces what was under it. Painting a soft brush sets `a_s` to something like 0.3 at the edge, and the result is a mix.

The other eleven operators come from the same arithmetic with the terms rearranged. Source-in keeps only the part of the source that lands on the backdrop, which is how a clipping mask works. Destination-out subtracts the source's coverage from the backdrop, which is how an eraser works. XOR keeps the parts that are covered by exactly one of the two, which is how a selection marquee draws its marching ants. None of them are blend modes in the Photoshop sense, and all of them are the machinery a blend mode is built on, because a blend mode needs the coverage part solved before it can get to the colour part. Abstractions are easier to trust with numbers attached. Take a base colour of 0.6 red, 0.4 green and 0.2 blue, and a blend colour of 0.3, 0.8 and 0.5. Every mode below is applied to those two pixels, per channel, with values between 0 and 1.

Multiply gives 0.18, 0.32 and 0.10, which is darker than either input on every channel. Screen gives 0.72, 0.88 and 0.60, which is lighter than either input on every channel. Darken takes the smaller of each pair and lands on 0.3, 0.4 and 0.2, which is exactly the blend colour here because it happened to be darker on all three channels. Lighten takes the larger and lands on 0.6, 0.8 and 0.5, the reverse.

Overlay is the interesting one because it branches per channel. Red is above the midpoint, so it takes the screen side of the function and comes out at 0.44. Green and blue are below the midpoint, so they take the multiply side and come out at 0.64 and 0.20. The result is a colour that is darker than the base in red and lighter in green, which is what makes Overlay feel like it is preserving the image's shading while pushing its contrast.

Difference gives 0.3, 0.4 and 0.3, the absolute gaps between the channels. Exclusion gives 0.54, 0.56 and 0.50, which is the same idea with the contrast compressed. Colour burn gives 0 for red because the arithmetic goes negative and clamps, 0.25 for green, and 0 for blue. That is a good illustration of why burn scorches: two of the three channels have already run out of room at these values.

A blend mode needs a backdrop, and the backdrop is not always what you think it is. In CSS, `mix-blend-mode` blends an element with everything painted below it inside the same stacking context. If that element sits directly on the page, the backdrop is the page. If it sits inside a card that creates a stacking context, the backdrop stops at the card's edge and the page underneath is invisible to the blend.

Stacking contexts are created by more things than most people expect: a transform, a filter, an opacity below 1, a position with a z-index, and `isolation: isolate`. That last one exists for no other purpose than to say "start a new group here". That last one is the tool to reach for when a blended layer is picking up colours from an ancestor you did not intend. Wrapping the layer in a container with `isolation: isolate` gives the blend a clean backdrop and changes nothing else about the layout.

There is a second family of blends in the same spec. `background-blend-mode` blends the background layers of a single element with each other, which is how you multiply a gradient into a texture without adding any markup. The backdrop in that case is the element's own next background layer down, and the blend never sees the page behind it, which makes it a cheap way to get a blended look without a stacking context of your own. The fifteen names in the Photoshop menu are not the fifteen names you will type, and the mapping is worth knowing because a design that gets handed to an engineer tends to lose its meaning in translation.

CSS uses `mix-blend-mode` and spells the modes the way the specification does: `multiply`, `screen`, `overlay`, `darken`, `lighten`, `color-dodge`, `color-burn`, `hard-light`, `soft-light`, `difference`, `exclusion`, `hue`, `saturation`, `color` and `luminosity`. The Canvas 2D context puts the same modes on `globalCompositeOperation` alongside the Porter-Duff operators, so `source-over` and `multiply` live in one list and can be set one after another on the same context. SVG has `feBlend` with a mode attribute for the common ones and `feComposite` with an arithmetic operator for everything else, which is how filters chain a blend into a larger effect.

The names differ slightly and the behaviour differs in the corners. Photoshop's Color Dodge and CSS's `color-dodge` are the same formula, but Photoshop clips differently at the extremes, and a canvas will clamp to the displayable range where a float buffer would not. If a blend has to match across two tools, the safe move is to check the formula in each one rather than to assume the shared name means shared arithmetic. A blend is cheap per pixel and expensive per layer, and the reason is that a blend group cannot be drawn until its backdrop exists as a texture.

Take a 4K canvas, 3840 by 2160, which is 8.3 million pixels. One render target at that size in 8-bit RGBA is 33 megabytes. A group of blended layers needs one such target for the backdrop and one for the result, and each additional group adds another pass over every pixel. On a desktop GPU a single full-screen pass at that size is a fraction of a millisecond, so a handful of blends is invisible. Twenty blended groups is twenty passes, and on a phone with a shared memory bus the bandwidth alone starts to show up in the frame budget.

The fixed-function path avoids all of that for the modes it supports, which is why additive and multiply blends on a canvas are effectively free while `mix-blend-mode` on a stack of divs is not. A browser also has to be careful about when it can composite a layer on the GPU and when it has to fall back to the CPU. A blend mode on an element with no other reason to be promoted is a common cause of a page that scrolls badly. If a blend is static, bake it into the image. If it has to be live, keep the group small. Four failure modes account for most of the strange results people blame on the software.

The first is banding. Every one of these functions compresses or expands the range of values, and an 8-bit channel has 256 steps to work with. Multiply on two dark colours produces results that all round to the same small integer, so a smooth gradient turns into visible stripes. Blending in a higher precision buffer and dithering on the way out is the fix, and it is the reason image editors work in 16-bit when they can.

The second is clipping. Colour dodge, colour burn and hard light all push values past 1 or below 0 at ordinary inputs, and everything past the edge becomes pure white or pure black with the detail gone. A mode that clips is not wrong, it is just unforgiving, and the usual remedy is to lower the layer's opacity until the highlights survive.

The third is the hue wrap. Hue is an angle, so 350 degrees and 10 degrees are twenty degrees apart, not three hundred and forty. A naive interpolation between them goes the long way around and sweeps through every colour on the wheel, which is why a poorly implemented hue blend produces rainbow artefacts on an object that was nearly one colour. The specification's answer is to take the shorter arc, and every implementation that skips that step has the bug.

The fourth is doing the arithmetic on premultiplied data. The non-separable modes, hue, saturation, colour and luminosity, need to decompose a colour into its components, and a premultiplied colour has already lost the information that decomposition needs when its alpha is low. Multiplying twice, or decomposing without dividing the alpha back out, produces the faint coloured fringe that shows up around soft edges and makes a renderer look amateur. The most common mistake in this whole area is reaching for a mode when the answer is the opacity slider, and the two are genuinely different operations.

Opacity scales the source's alpha, so a layer at 40% contributes 40% of its colour and lets 60% of the backdrop through. The result is always a point on the line between the two colours. A blend mode leaves the alpha alone and changes the colour the source contributes before it is mixed, so Multiply at 40% gives 40% of a darkened colour, which is a different point entirely. Multiply at 100% can produce a colour that is nowhere near either input, and no amount of opacity on a Normal layer can reach it.

That distinction is also the practical test for whether a mode is the right tool. If the goal is to make something subtler, the slider is correct and it is reversible. If the goal is to change what the layer does to the light, the mode is correct and the slider is how you dial it back. Most designs that look overdone are a mode that should have been applied at 30% rather than a mode that should not have been applied at all. Stacking modes is where intuition starts to break, because the second mode does not see the original backdrop at all. It sees the output of the first.

Take a base of mid-grey at 0.5 and a blend colour of 0.25. Multiply gives 0.125, which is dark. Now put a second layer set to Screen with a value of 0.8 on top of that result. Screen is 1 minus the product of the inverses, so the arithmetic is 1 minus 0.875 times 0.2, which is 0.825. The stack has taken a mid-grey, darkened it hard, and then lightened it almost to white, and the final value is nowhere near any of the three inputs.

That is why blend stacks are hard to reason about from the layer names alone, and easy to reason about from the numbers. A designer who stacks Multiply under Screen is building a contrast operation out of two operations that are not contrast operations. It works because the second one is applied to a range the first one already compressed. The same two layers in the opposite order produce a different colour, because neither function is commutative with respect to the other.

The practical consequence is that the order of layers in a blend group is part of the design, not an implementation detail. When a design file and a browser disagree about a stacked blend, the first thing to check is the group structure rather than the mode names. A layer that got promoted out of the group is now blending with a different backdrop, and it will produce a different colour with the same settings. A gradient is the hardest test for any blend, because it sweeps a channel through every value in its range and any rounding error shows up as a visible step.

Consider a linear gradient from black to white multiplied onto a mid-grey backdrop. At the dark end the products are tiny and the 256 available steps are all squeezed into the bottom of the range, so the gradient's own steps become wider in perceptual terms. Near the top the opposite happens: the products crowd together and the steps become invisible. The result is a gradient that looks fine at one end and visibly stepped at the other, and it is a property of the arithmetic rather than of the gradient.

Screen has the mirror problem, with the banding at the bright end. Overlay bands on both sides of the midpoint, because it is two functions stitched together and the seam is at 0.5. This is why a designer who multiplies a subtle texture onto a smooth background often finds a soft gradient in the texture turning into stripes. The fix is usually to raise the texture's resolution or drop the layer's opacity, rather than to change the mode. Dithering helps, and so does working in 16 bits per channel, but neither is available to a browser compositing eight-bit layers. That constraint is worth knowing before promising a client that a blended gradient will be smooth on every display. If a blended look has to be reproduced in a browser, there are three routes and they differ in cost and in fidelity.

The first is CSS, with `mix-blend-mode` on an element and an `isolation: isolate` container to control the backdrop. It is the cheapest to write, it stays crisp at any resolution, and it re-blends on every frame, which makes it right for anything that has to animate or respond to a hover. The catch is that it blends in the browser's colour space, and a design made in a 16-bit editor will not match it exactly. The second is to bake the blend into the image. A designer applies the mode in the editor, exports a PNG, and the page shows a plain image. This matches the design exactly, costs one image decode, and gives up all flexibility, which is the right trade for a texture or a background that never changes. The third is a canvas or WebGL pass, with the mode implemented in a shader. That is what an editor does and what a browser does internally. It is worth the effort only when the blend has to respond to data, such as a live colour picker or a filter that runs on user images. The rule of thumb that keeps a design system honest is to pick one of the three per effect and write down which one it is. A blend that exists in three implementations at three fidelities is a bug waiting for the first person who compares screenshots.

The other thing worth knowing about stacked groups is that a group can be blended as a unit. When a set of layers is composited into a container and the container itself is blended with what is below it, the container behaves like one image with one mode. That is how a designer gets a whole stack of effects to behave predictably against a background. Without that container each layer blends on its own, and the intermediate results depend on the order in which the browser happens to paint them.

None of this is exotic, and all of it is invisible until something looks wrong. The reason to learn the numbers is not to do arithmetic in a design review. It is to know which of the four common causes is worth checking first when a blend misbehaves: the backdrop, the order, the colour space or the precision. Those four account for nearly every bug, and each one has a different fix.

## Choosing a mode without guessing

A short field guide, in the order most people actually need them. Multiply is for shadows, ink on paper, and anything that should behave like a filter. It is the mode that makes a texture read as material rather than as a sticker, because it lets the backdrop's detail survive. Screen is the inverse, and it is for light: glows, flares, highlights, smoke. Two screens never produce black, which is why it is the safe way to add light without clipping to white. Overlay and soft light are for contrast, and they are the ones designers reach for when an image needs to feel like it has more depth. Overlay is aggressive and clips; soft light is gentle and is the one to try first. Difference is for alignment and for glitch. If two images are identical, difference gives black; the brighter the result, the more different the pixels are. It is how you check whether two renders actually match. Hue, saturation, colour and luminosity are for recolouring without destroying detail: paint with luminosity to keep the texture and change the colour, or the reverse. They are the only modes in the list that operate on a decomposed colour rather than per channel, which is why they behave so differently from the rest. And the one that is not a blend mode at all: opacity. Half the time someone reaches for overlay, what they actually want is the same layer at 40% opacity, which is cheaper, reversible, and does not depend on what is underneath. If you want to see where these run, [shaders](/chapters/shaders) covers the programmable stage that implements the expensive ones, and [how a GPU works](/chapters/how-does-a-gpu-work) covers the fixed-function one that makes the cheap ones free.
