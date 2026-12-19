<!-- chunk 4280.5971d8dd6c47edeb.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /pixels-and-color/digital-images/hero.png | A CMOS image sensor | 2400x1044

I have this theory that digital images are mostly made up - well the colors are anyway. That's because at almost every step in the process of creating a digital image, we are making approximations about color.

Right from the way an image sensor captures color information, to how we store that information in a file, to how we display it on screen, we are making guesses about what the original color looked like.

---

### Capturing images

I always thought that an image was a literal snapshot of a moment in time - an imprint of the photons that were there at that exact moment. Disappointingly, with digital images at least, this isn't quite true.

::fig /diagrams/digital-images/pipeline.png | From light to a file: every step is an approximation |

It used to be true - the way film works exploits a property of silver halide crystals, silver combined with a halogen, that when exposed to light releases electrons. Those electrons combine with silver ions to form dark metallic silver atoms where the film has been exposed to light, creating a negative image. In the dark room, you fix these silver atoms in place and wash away the unused crystals to develop the image.

::fig /diagrams/digital-images/grains.png | Film: light turns silver halide into metallic silver |

::fig /pixels-and-color/digital-images/film-cross-section.png | Silver halide crystals form metallic grains when exposed to light. | 2400x814

As you'll see later on, throughout the history of photography color has always been much more difficult to figure out. The problem is that silver halides aren't very sensitive to some wavelengths of light, in fact they are mostly sensitive to blue light, which makes them pretty useless for color photography.

Luckily, we can essentially dye silver halide by mixing it with compounds that are sensitive to specific wavelengths and borrow their sensitivity.
We stack multiple layers of crystals, mixed with different color sensitive compounds, and sandwich color filter layers between them.

::fig /diagrams/digital-images/filmlayers.png | Color film is a stack of layers |

::fig /pixels-and-color/digital-images/color-film-cross-section.png | Color film uses multiple layers of silver halide crystals mixed with different color sensitive compounds. | 2400x682

The top layer is only sensitive to blue light and below it is a layer that blocks any extra blue light from passing
through because the silver halide in subsequent layers will always be sensitive to blue light. Below that is the green
sensitive layer - which is only exposed to red and green light - with the last red sensitive layer only receiving red
light.

::fig /diagrams/digital-images/sens.png | Sensitivity by wavelength |

::fig /pixels-and-color/digital-images/color-film-sensitivities.png | The sensitivities of the color film layers. | 2400x574

Digital camera sensors actually mimic the way film works by exploiting a property of silicon photo-diodes that make them sensitive to photons. In the simplest form, a silicon photo-diode has a positively charged electron well at the bottom and when a photon hits the negatively charged top layer, it causes these electrons to move from the bottom layer to the top layer.

::fig /diagrams/digital-images/wells.png | A photodiode counts photons as stored electrons |

::fig /pixels-and-color/digital-images/photo-diode.png | A silicon photo-diode generates an electric charge when photons hit it. | 2400x740

This movement of electrons causes an electric charge to occur, known as a photoelectric effect. The camera sensor has circuitry that can measure this charge and amplify it into a signal. The capacity of electrons in the diode dictate the sensitivity of the sensor and therefore its dynamic range.

::fig /pixels-and-color/digital-images/CMOS-pixel.png | A CMOS sensor pixel has its own circuitry for measuring the electric charge from a photo-diode. | 2400x1054

In a {{cmos|CMOS}} (Complementary Metal-Oxide-Semiconductor) sensor, each pixel has its own circuitry for measuring this charge,
and thus the whole image can be read and captured at once. This wasn't true for earlier {{ccd|CCD}} (Charge-Coupled Device)
sensors, which read the pixels in series.

::fig /diagrams/digital-images/ccdcmos.png | Ccd reads pixels in series. cmos reads each pixel locally. |

Here's the problem—these silicon diodes are inherently monochromatic because they are only detecting the presence and intensity of photons. They don't know anything about the specific wavelength, and therefore color, of those photons. To get around this, they use something called a {{bayer-filter|Bayer filter}}, which is a layer of colored filters that sit above the sensor.

::fig /pixels-and-color/digital-images/CMOS-sensor.png | Complete CMOS sensor array with Bayer filter overlay | 2400x782

The idea behind the Bayer filter is to separate out different wavelengths of light before they hit the pixel. It's a mosaic of red, green, and blue filters arranged in a very specific pattern. 50% of the filters are green, 25% blue and 25% red and the first row is ordered Green-Red-Green-Red, with the second row being Blue-Green-Blue-Green.

::fig /diagrams/digital-images/bayer.png | The bayer filter mosaic |

::fig /pixels-and-color/digital-images/bayer-filter.png | The red, green, and blue channels of a Bayer filter. | 2400x794

We are more sensitive to the green spectrum and green also has a higher peak luminance. So the idea behind sampling
green at twice the frequency is to capture more luminance information.

::fig /diagrams/digital-images/shares.png | 50% green, 25% red, 25% blue |

You might have noticed a new problem. Any given pixel now only knows how much green, red, or blue light has hit it depending on which filter is above it. This means that each channel has an incomplete picture of the image - the red and blue channels only have 25% of the total pixel data they need and the green channel only has 50%, resulting in this patchwork of color data.

::fig /diagrams/digital-images/scene.png | The scene the lens projects (24 x 16 pixels) |

::fig /pixels-and-color/digital-images/bayer-channels.png | Separated RGB channels showing incomplete color data from Bayer sampling | 2400x916

So we need to perform a process called {{demosaicing|**demosaicing**}}, or as I like to call it *guessing*, to fill in the missing color values for each channel. Yes, half of the color data in a digital image is completely made up or, to use the technical term, *approximated*. I was genuinely shocked when I first learned this, but this process just leverages the fact that we aren't actually very good at distinguishing between small differences in color.

::fig /diagrams/digital-images/mosaic.png | What the sensor records: one color per pixel |

::fig /pixels-and-color/digital-images/demosaicing.png | Demosaicing is the process of filling in the missing color values for each channel. | 2400x1720

Where this demosaicing happens is variable, sometimes the camera itself does it, and sometimes your RAW photo editor will do it. There are a bunch of different algorithms for demosaicing and they range in complexity and efficiency. The simplest approach is called Nearest Neighbor Interpolation, where we look at the closest neighboring pixel that has the color we need and copy it. So for a green pixel that needs a blue and red value, we look at the closest red and blue pixels and steal their values.

::fig /diagrams/digital-images/channels.png | Each channel has holes |

It works, but copying your neighbor's homework is exactly as accurate as it sounds. Edges get blocky, fine detail picks up weird color fringes, and patterns with fine repetition - fabric, roof tiles, hair - turn into a crawling mess of false color called moiré.

::fig /diagrams/digital-images/nearest.png | Demosaic 1: copy the neighbour |

::fig /diagrams/digital-images/moire.png | Fine repeating patterns fool the guess |

The next step up is bilinear interpolation, which averages the relevant neighbors instead of picking one, giving smoother results at the cost of some sharpness. The algorithms your camera actually uses go much further: they detect edges and interpolate *along* them rather than across them, they use the denser green channel as a map of where the detail is, and some effectively try several hypotheses and keep the most consistent one. This is one of those areas where an enormous amount of clever signal processing hides behind a checkbox nobody reads.

::fig /diagrams/digital-images/bilinear.png | Demosaic 2: average the neighbours (bilinear) |

::fig /diagrams/digital-images/worked.png | Filling in green at a red pixel |

::fig /diagrams/digital-images/redblue.png | Filling in red at a blue pixel and at a green pixel |

And remember, all of this effort goes into reconstructing data the sensor never captured. When people say RAW files contain "the real image", this is the asterisk: the real image is a mosaic of single-color readings, and everything else is an educated guess.

::fig /diagrams/digital-images/compare.png | Original, nearest, bilinear (zoom on the pole) |

## From photons to pixels

So the sensor has counted photons and the demosaicing has filled in the gaps. We're still not done, because the numbers the sensor produces don't look like an image yet - at least not a good one.

The first problem is that the sensor is linear but we are not. If twice as many photons hit a pixel, the sensor records exactly twice the value. But human vision doesn't work like that - we're far more sensitive to differences in shadow than differences in highlight. Doubling the light in a bright area is barely noticeable; doubling it in a dark area is dramatic.

::fig /diagrams/digital-images/tone.png | The sensor is linear. our eyes are not. |

So the camera applies a tone curve - related to the gamma encoding we met in the color chapter - that redistributes the values, giving more of the limited number range to the shadows where our eyes are picky. If you skipped this and stored the linear values directly, the dark parts of every photo would degrade into visible banding. This is one of the reasons RAW files look flat and gray before processing: they're showing you the honest, linear numbers, and the honesty looks bad.

::fig /diagrams/digital-images/banding.png | Why: 8 bits have only 256 steps to spend |

Then there's white balance. The sensor has no idea what kind of light it was looking at - tungsten bulbs are orange, shade is blue, office fluorescents are a sickly green - but your brain silently corrects for all of this in real life, so the camera has to imitate it. "Auto white balance" is the camera guessing which part of the scene should have been neutral and stretching the channels until it is. When it guesses wrong, you get photos that feel vaguely seasick.

::fig /diagrams/digital-images/wb.png | White balance: undo the color of the light |

Next, noise. In low light there are so few photons to count that random variation - in the light itself, and in the sensor's own electronics - becomes visible as grain. The *ISO* setting on a camera is just amplification of the signal, and amplifying a noisy signal gives you a louder noisy signal. This is why night photos from a phone fall apart: the sensor is tiny, the photons are few, and no amount of amplification manufactures light that never arrived.

::fig /diagrams/digital-images/stack.png | Stacking frames averages away noise |

::fig /diagrams/digital-images/iso.png | Iso amplifies the noise along with the signal |

Unless, of course, you cheat - which is where this is all going.

## Computational photography, or: the lying gets professional

For most of photography's history, the bargain was simple: the sensor captured the scene and everything after that was cleanup. Phone cameras tore that deal up. A modern phone doesn't take a photo when you press the shutter - it has been continuously capturing frames the whole time you were composing, and it merges a burst of them into one image.

::fig /diagrams/digital-images/burst.png | The shutter button is late: frames were already being captured |

This buys a ridiculous amount. Stacking ten noisy frames averages out the noise, because noise is random but the scene isn't. Exposing some frames short and some long captures highlights and shadows at once, which is what "HDR" actually is now - not a gimmicky filter, but several different exposures fused into a single tone-mapped image. Night mode is the same idea taken to an extreme: the phone shoots for seconds while you hold still, aligns the frames despite your shaky hands, and stacks them into a bright photo of a scene you could barely see.

::fig /diagrams/digital-images/hdr.png | Hdr: merge short and long exposures |

The "portrait mode" blur is even more brazen. A real blurred background comes from optics - a big lens renders distant things soft. A phone's lens is the size of a lentil, so instead it estimates a depth map of the scene, works out what's foreground, and applies a synthetic blur to the rest, complete with fake circular bokeh discs. When it works, it's indistinguishable from the optical version. When it fails, it cheerfully blurs your glasses, your hair, or the gap under someone's arm.

::fig /diagrams/digital-images/portrait.png | Portrait mode: fake the blur from a depth map |

At this point the honest question is: in what sense is the result "a photo"? The sensor saw something, certainly. But between the demosaicing that invented half the color data, the stacking that merged thirty moments into one, and the depth model that decided what deserved to be sharp, the final image is as much computed as captured.

## Why they're mostly lying to you

::fig /diagrams/digital-images/guessed.png | How much of the color data was measured? |

Which brings us back to the title of this chapter. Every digital image you've ever taken has been through this pipeline: photons counted through colored filters, missing data guessed, tones remapped to flatter your eyes, noise averaged away, and - increasingly - whole aspects of the scene invented by a model.

None of this is a scandal. It's the only way any of it works. A sensor is a dumb grid of photon counters; turning that into a photograph has always required a pile of assumptions about what the world probably looked like.

::fig /diagrams/digital-images/rawjpeg.png | Raw versus jpeg |

::fig /diagrams/digital-images/cfa.png | Other color filter arrays |

But it does mean that a digital image is better understood as an *interpretation* of the light that fell on the sensor than a record of it. And once you know that, you start to see the assumptions everywhere - in the skies that are bluer than the day was, the skin that's smoother than the person is, and the moon your phone definitely, absolutely captured all by itself.

::fig /diagrams/digital-images/recap.png | A digital photo is an interpretation |
