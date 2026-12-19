<!-- chunk 1107.1d3f26336ad9bd13.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /pixels-and-color/blending-modes/hero.png | Blending modes grouped by their function. | 2400x1776

If you're like me, the main way you've used blending modes in Photoshop or Figma is to just try them all until one looks right. Well that probably isn't going to change after reading this, but at least you'll have a better idea of what they are actually doing under the hood.

Of course, like with anything color related, it contains a lot of math but I promise it's actually pretty simple.

---

### What is a blending mode?

In essence, a blending mode is a way of mixing a new color based on two input colors. More specifically, a blending mode determines how a blend color is blended with a base color. We tend to call the blend the `BLEND` or `SOURCE` layer and the base the `BASE` or `BACKDROP` layer. For the sake of this chapter, I'll stick with `BLEND` and `BASE`.

::fig /diagrams/blending-modes/concept.png | A blend mode mixes two colors into a third |

::fig /pixels-and-color/blending-modes/intro.png | The Multiply blending mode. | 2400x750

Ever since the concept of a digital image existed, we've been looking for ways to blend them together and edit them in interesting ways. In 1984, two guys from Lucasfilm, Thomas Porter and Tom Duff, wrote a paper called *{{compositing|Compositing Digital Images}}* in which they described ways to composite two images together.

::fig /diagrams/blending-modes/perchannel.png | It happens one channel at a time |

::fig /pixels-and-color/blending-modes/porter-duff.png | When two images overlap there are four possible areas any pixel could be in. | 2400x566

In this paper they described 12 composition operations - for any given pixel where two images overlap we can choose one
of four possible states for that pixel and the 12 operations are the result of mixing between these different states.

::fig /diagrams/blending-modes/pdregions.png | Porter and duff: four possible states for a pixel |

::fig /diagrams/blending-modes/pdops.png | The 12 porter-duff operators |

::fig /pixels-and-color/blending-modes/porter-duff-operators.png | The 12 Porter-Duff compositing operations. | 2400x1082

These aren't the blending modes we know today, but they form the basis of all modern blending modes.

::fig /diagrams/blending-modes/normal.png | Normal mode and opacity |

::fig /diagrams/blending-modes/alpha.png | Compositing with alpha |

Probably the biggest day in blending mode history, came a decade later in September 1994 when Adobe released Photoshop 3.0 which introduced the concept of layers. For the first time, users could stack images onto to different layers without permanently merging them allowing for non-destructive editing.

::fig /diagrams/blending-modes/timeline.png | A short history of blending |

Photoshop 3.0 launched with 12 blending modes — Normal, Dissolve, Multiply, Screen, Overlay, Difference, Darken, Lighten, Hue, Saturation, Color, and Luminosity, all of which were developed by Thomas Knoll. These blending modes inadvertently became the standard and every graphics editing app that has come since uses a reverse engineered version of these.

::fig /diagrams/blending-modes/ps3.png | The 12 modes of photoshop 3.0 (1994), computed |

::fig /diagrams/blending-modes/dissolve.png | Dissolve: random pixels instead of a mix |

::fig /pixels-and-color/blending-modes/photoshop-3-blend-modes.png | The 12 blending modes in Photoshop 3.0. | 2400x1082

These early blend modes were heavily inspired by their physical analogue, the dark room, where the amount of light you introduced to a piece of film could lighten or darken the final result. We typically group them by the dark room effect they were designed to mimic:

::fig /pixels-and-color/blending-modes/blend-mode-groups.png | Blending modes grouped by the dark room effect they were designed to mimic. | 2400x1472

Over the years we've added some blending modes to this list but they still all fit into the same categories. Let's dig
into how each of them actually work and what makes them different from each other.

::fig /diagrams/blending-modes/inputs.png | The two input layers used for every tile |

::fig /diagrams/blending-modes/groups.png | Darkroom groups |

### Darken and Lighten

::fig /pixels-and-color/blending-modes/darken-lighten-intro.png | Darken and Lighten blending modes curves. | 2400x698

Darken and Lighten are the simplest blending modes and, as their names suggest, they just produce a slightly darker or lighter new color.
First, we split the blend and base layers up into their {{rgb|RGB}} components and compare them against each other. In the case of Darken, we select whichever one of the two is components is darker and create a new color with those values.

::fig /diagrams/blending-modes/dlcurve.png | Darken and lighten: min and max |

::fig /pixels-and-color/blending-modes/darken.png | The Darken blending mode. | 2400x588

They work by comparing the two layers channel by channel and keeping the smaller value (Darken) or the larger one (Lighten). There's no maths to speak of - just a per-channel minimum or maximum. If the bottom pixel is darker, Darken keeps it; if the top is darker, you get that instead.

::fig /diagrams/blending-modes/darkenchan.png | Darken keeps the smaller value of each channel |

This makes them handy for compositing: Darken can drop a texture onto a brighter background so it only shows up where the texture is darker, and Lighten does the reverse. But because the choice is made per channel, a pixel can end up taking its red from one layer and its blue from the other, which occasionally produces colors that were in neither image. Foreshadowing: blend modes do not care about your intentions.

::fig /diagrams/blending-modes/dltile.png | Darken and lighten on the sample layers |

## The darkening group: Multiply and friends

The star of the darkening modes is Multiply. The formula is dead simple: multiply the two channels together (with both values treated as 0 to 1). Anything multiplied by white stays the same; anything multiplied by black becomes black; everything in between gets proportionally darker.

::fig /diagrams/blending-modes/mulcurve.png | Multiply: the result is never brighter |

The mental model from the darkroom is stacking two transparencies: light has to pass through both, so the result can only ever be darker than either. This is why Multiply is the default way to put a scan of a pen drawing over a colored background - the white paper multiplies away to nothing and only the ink survives. It's also why every drop shadow you have ever seen is Multiply.

::fig /diagrams/blending-modes/multrans.png | Multiply: light passing through two filters |

Its angrier sibling is Color Burn, which increases contrast as it darkens - useful, but it scorches highlights into weird territories fast. Use it when Multiply feels too polite.

::fig /diagrams/blending-modes/multile.png | Multiply |

## The lightening group: Screen and friends

Screen is exactly Multiply with the arithmetic flipped: invert both channels, multiply them, invert back. The effect is that it can only lighten, never darken - the darkroom model is exposing the same film twice through two different negatives.

::fig /diagrams/blending-modes/screenchain.png | Screen = invert, multiply, invert |

Screen is the natural opposite of Multiply in practice too: black drops out completely, so it's how you composite things shot on black - smoke, light leaks, lens flares, starfields. Where Multiply keeps the ink, Screen keeps the light.

::fig /diagrams/blending-modes/mirror.png | Multiply and screen are mirrors |

Color Dodge is the burn's mirror: it brightens while pushing contrast, and it will happily blow out to pure white. Great for making things feel like they're glowing; terrible for subtlety.

::fig /diagrams/blending-modes/screentile.png | Screen: black drops out |

::fig /diagrams/blending-modes/burndodge.png | Color burn and color dodge (blend = 0.5) |

::fig /diagrams/blending-modes/burntile.png | Burn and dodge on the sample layers |

## The contrast group: Overlay

Overlay is the moody one, and the one I reach for most. It combines the two previous groups: where the bottom layer is dark, it multiplies; where the bottom layer is light, it screens. Mid-gray (50%) does nothing at all.

::fig /diagrams/blending-modes/overlaylogic.png | Overlay: dark base multiplies, light base screens |

The effect is that the top layer darkens shadows and lightens highlights while leaving midtones alone, which is a roundabout way of saying it adds contrast and saturation in a way that usually looks natural. This is why texture overlays in photo editing are set to Overlay almost by reflex - the texture embosses itself into the image instead of sitting on top of it.

::fig /diagrams/blending-modes/overlaycurve.png | Overlay curves |

Soft Light is Overlay with the volume turned down; Hard Light is Overlay with the layers' roles reversed and the volume turned up. They are, as far as I'm concerned, seasoning.

::fig /diagrams/blending-modes/overlaytile.png | Overlay |

::fig /diagrams/blending-modes/softhard.png | Soft light and hard light (blend = 0.75) |

::fig /diagrams/blending-modes/contrastall.png | The contrast group side by side |

## The weird ones: Difference and Exclusion

Difference subtracts one layer from the other, channel by channel, and takes the absolute value. Identical pixels come out black; anything else shows the *distance* between the two images.

::fig /diagrams/blending-modes/diffcurve.png | Difference: |base - blend| |

This sounds useless until you realize it's a change detector. Align two versions of the same image, set the top to Difference, and every pixel that changed lights up. It's how you spot the edits between two exports, and it's the basis of a whole family of motion-detection tricks. Exclusion is the same idea with lower contrast, which is to say it's Difference for cowards.

::fig /diagrams/blending-modes/diffdetect.png | Difference as a change detector |

::fig /diagrams/blending-modes/exclusion.png | Exclusion: difference, softened |

::fig /diagrams/blending-modes/dxtile.png | Difference and exclusion on the sample layers |

## The component modes: Hue, Saturation, Color, Luminosity

The last group doesn't blend brightness at all - it blends the *components* of color. Remember from [the color chapter](/chapters/color-spaces-models-and-gamuts) that we can describe a color as hue, saturation and luminosity instead of red, green and blue. These modes take some components from the top layer and the rest from the bottom.

::fig /diagrams/blending-modes/hsl.png | Component modes: split each color into parts |

Color mode takes the hue and saturation of the top layer and the luminosity of the bottom. That's the entire trick behind colorizing a black-and-white photo: paint sloppily on a layer set to Color and the image's shading survives intact underneath. Luminosity is its opposite - top layer's brightness, bottom layer's color - which is handy for sharpening, because it lets you sharpen the luminosity without sharpening the color noise.

::fig /diagrams/blending-modes/comptable.png | Which parts come from where |

::fig /diagrams/blending-modes/comptiles.png | Hue, saturation, color, luminosity on the sample layers |

::fig /diagrams/blending-modes/colorize.png | Colorizing a black and white photo with color mode |

## Why they're all still here

::fig /diagrams/blending-modes/formulas.png | Formulas for every separable mode (b = base, s = blend) |

::fig /diagrams/blending-modes/order.png | Order matters for some modes |

::fig /diagrams/blending-modes/when.png | When to reach for which |

::fig /diagrams/blending-modes/all.png | All 16 modes, one image pair |

The striking thing about this whole list is how arbitrary it is. These modes were reverse-engineered from one programmer's choices in 1994, chosen to imitate darkroom chemicals, and they have survived every redesign of every graphics tool since - including the web, where `mix-blend-mode` gives you the same set in CSS.

They're a reminder that a lot of what feels like physics in software is actually just history. Multiply isn't fundamental. It's just what Thomas Knoll thought film did. And now it's load-bearing in every design tool on Earth.

---

## The equation underneath every mode

Every blending mode in every program is the same equation with a different function in the middle:

```
result = (1 - alpha) * backdrop + alpha * blend(backdrop, source)
```

`backdrop` is what is already on the canvas, `source` is what you are painting, and `blend` is the mode. Normal blending is `blend(b, s) = s`, which is why painting at full opacity just replaces. Multiply is `blend(b, s) = b * s`, which is why it can only darken: both values are between 0 and 1, so their product is always smaller than either.

That is the whole family. The groups Dan describes - darken, lighten, contrast, component - are just ways of sorting the functions. Multiply, colour burn and darken are all "pick a function whose output is below the backdrop". Screen, colour dodge and lighten are all above it. Overlay is a piecewise function that does one on each side of the midpoint, which is why it is the first mode that feels like it is doing something clever rather than something obvious.

Once you see it as one equation, two practical facts fall out. The first is that modes compose: applying multiply and then screen is not the same as either, because the result of the first becomes the backdrop of the second, and the functions are not commutative. The second is that a mode is only as good as its inputs, which is why the same multiply looks different on two different images: the function is fixed, the pixels are not.

## Alpha, and the part everyone gets wrong

The `alpha` in that equation is where most of the bugs in real graphics code live.

There are two conventions for storing a colour with transparency. **Straight alpha** stores the colour and the transparency separately: a half-transparent red is (255, 0, 0, 0.5). **Premultiplied alpha** stores the colour already multiplied by the transparency: the same pixel is (127, 0, 0, 0.5). Both describe the same thing, and mixing them up produces the classic dark or bright halo around anti-aliased edges, where the colour has been multiplied twice.

Premultiplied is what GPUs prefer, because it makes the blend equation a single multiply-and-add that fixed-function hardware can do in one pass. Straight alpha is what designers prefer, because "red at 50%" is a sentence a human can hold in their head. Every conversion between the two is a place where a renderer can be wrong, and every compositing bug you have ever seen on a rounded corner is probably one of them.

There is also the question of what "50% transparent red over white" should look like. The answer depends on the colour space you blend in, which brings us to the next problem.

## Blending in the wrong colour space

Your screen's pixels store values in sRGB, which is a non-linear encoding: a stored value of 128 is not half the light of 255, it is about a fifth of it. That encoding exists because human vision is more sensitive to dark tones, and it saves bits, and it is the right choice for storage.

It is the wrong choice for arithmetic. Multiply two sRGB values and you are multiplying two encoded numbers, not two amounts of light. The result is darker than a physically correct multiply would be, and the error is largest in the midtones, which is exactly where most images live. Screen has the mirror-image problem: it brightens too much.

This is why a blend that looks right in Photoshop can look wrong in a browser, and why a physically based renderer will do all its compositing in linear light and only encode to sRGB at the very end. If you are blending for effect, sRGB is fine and it is what everyone expects. If you are blending to simulate something real - a gel over a light, a filter over a lens - you want [linear light](/chapters/color-spaces-models-and-gamuts), and you will need to convert in and out.

## What the GPU actually does

There are two completely different implementations of "blending" in a browser, and they do not have the same capabilities.

**Fixed-function blending** is part of the GPU's output stage. When a fragment shader produces a colour, the hardware can combine it with what is already in the framebuffer using a small set of operations: add, subtract, min, max, and a few weighted combinations controlled by two factors. That set covers normal alpha blending, additive blending and multiply, and it is essentially free.

**Programmable blending** is what `mix-blend-mode` in CSS and the blend modes in Canvas actually do. The browser reads the backdrop into a texture, runs a shader that implements the mode per pixel, and writes the result. That costs a render target and a full-screen pass, and it is why a page with a lot of blended layers gets slower: every blend group is another texture and another pass, and they cannot always be batched.

::interactive blender

The interactive above runs the same arithmetic the browser does, in sRGB, on two colours. Change the mode and watch the numbers, not just the swatch: the formula in the caption is the entire difference between them.

## Choosing a mode without guessing

A short field guide, in the order most people actually need them.

**Multiply** is for shadows, ink on paper, and anything that should behave like a filter. It is the mode that makes a texture read as material rather than as a sticker, because it lets the backdrop's detail survive.

**Screen** is the inverse, and it is for light: glows, flares, highlights, smoke. Two screens never produce black, which is why it is the safe way to add light without clipping to white.

**Overlay and soft light** are for contrast, and they are the ones designers reach for when an image needs to feel like it has more depth. Overlay is aggressive and clips; soft light is gentle and is the one to try first.

**Difference** is for alignment and for glitch. If two images are identical, difference gives black; the brighter the result, the more different the pixels are. It is how you check whether two renders actually match.

**Hue, saturation, colour and luminosity** are for recolouring without destroying detail: paint with luminosity to keep the texture and change the colour, or the reverse. They are the only modes in the list that operate on a decomposed colour rather than per channel, which is why they behave so differently from the rest.

And the one that is not a blend mode at all: **opacity**. Half the time someone reaches for overlay, what they actually want is the same layer at 40% opacity, which is cheaper, reversible, and does not depend on what is underneath.

If you want to see where these run, [shaders](/chapters/shaders) covers the programmable stage that implements the expensive ones, and [how a GPU works](/chapters/how-does-a-gpu-work) covers the fixed-function one that makes the cheap ones free.
