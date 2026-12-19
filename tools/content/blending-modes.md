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
