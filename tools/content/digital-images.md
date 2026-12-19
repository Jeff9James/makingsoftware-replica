<!-- chunk 4280.5971d8dd6c47edeb.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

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

You might have noticed a new problem. Each pixel on the sensor has measured exactly one colour, because the filter above it only passed one, so the raw data is a mosaic of single-colour readings rather than a full-colour image. Two thirds of the information a colour image needs has not been captured at all, and it has to be invented before the picture can be shown.

::fig /diagrams/digital-images/scene.png | The scene the lens projects (24 x 16 pixels) |

::fig /diagrams/digital-images/mosaic.png | What the sensor records: one color per pixel |

::fig /diagrams/digital-images/channels.png | Each channel has holes |

The invention is called demosaicing, and it is the first place where a digital photograph stops being a measurement and becomes an interpretation. Every pixel needs two colours it did not measure, so the algorithm looks at the neighbours and makes an educated guess. The guess is usually right, because natural images are smooth over a few pixels, and the exceptions are exactly where you can see the seams in a photograph.

The simplest demosaicing copies the nearest neighbour of the missing colour. At a red pixel, the green value comes from the green pixel next door, which is at most one pixel away and often the right answer. It is fast, it is trivial to implement, and it produces images with visible blockiness and colour fringes at every edge.

::fig /diagrams/digital-images/nearest.png | Demosaic 1: copy the neighbour |

Bilinear interpolation averages the relevant neighbours instead of picking one, which smooths the result at the cost of some sharpness. A green value at a red pixel becomes the average of the four surrounding greens, and a blue value becomes the average of four blues further out. The result is softer and more plausible, and it still fails at the same places, because averaging across an edge is the wrong thing to do when the edge is what you are trying to preserve.

::fig /diagrams/digital-images/bilinear.png | Demosaic 2: average the neighbours (bilinear) |

::fig /diagrams/digital-images/compare.png | Original, nearest, bilinear (zoom on the pole) |

::fig /diagrams/digital-images/worked.png | Filling in green at a red pixel |

::fig /diagrams/digital-images/redblue.png | Filling in red at a blue pixel and at a green pixel |

The algorithms inside a real camera go much further. They detect edges and interpolate along them rather than across them, they use the denser green channel as a map of where the detail is, and some try several hypotheses and keep whichever is most consistent with the surrounding colour. That is a lot of clever signal processing behind a setting nobody reads, and it is why two cameras with the same sensor produce visibly different photographs.

Fine repeating patterns are the failure case everyone has seen. A fabric weave or a roof tile grid can line up with the filter mosaic so that the reconstructed colour depends on the phase of the pattern, which produces a crawling rainbow that moves when the camera does. The effect is called moire, and cameras fight it with an optical low-pass filter in front of the sensor, which blurs the image slightly on purpose to stop the pattern being sharp enough to alias.

::fig /diagrams/digital-images/moire.png | Fine repeating patterns fool the guess |

That filter is a good illustration of the whole chapter. A camera is a chain of approximations, and each one trades something you can measure for something you cannot. An anti-aliasing filter costs real sharpness to prevent false colour. A demosaicing algorithm costs accuracy at edges to gain plausibility everywhere else. None of these are bugs, and all of them mean the file you open is not a record of what was in front of the lens.

## Making it look like a photo

The sensor counts photons and produces a number proportional to how many arrived, which sounds like the honest thing to do and looks terrible. Human vision is not linear. We are far more sensitive to differences in shadow than to differences in highlight, so a linear record spends most of its range on the bright end where we can barely tell two values apart.

The fix is a tone curve, and it is the same gamma encoding that appears in the colour chapter. Values are redistributed so the shadows get more of the available steps and the highlights get fewer, which matches how the eye works and makes the picture look like the scene rather than like a measurement. A RAW file straight off the sensor looks flat and grey for exactly this reason, since it is the honest linear data and the honesty looks wrong.

::fig /diagrams/digital-images/tone.png | The sensor is linear. our eyes are not. |

Bit depth is where the tone curve meets a hard limit. Eight bits give two hundred and fifty-six steps per channel, and if those steps were spread linearly across the sensor's range, the darkest parts of the image would have only a handful of them. Banding in a clear sky is the classic symptom, and it is why a photograph of a gradient is the hardest test for a display pipeline.

::fig /diagrams/digital-images/banding.png | Why: 8 bits have only 256 steps to spend |

White balance is the other correction that has to happen before an image looks right. A camera does not know what colour the light was, so it measures the scene and assumes the brightest thing in it should be white, or it reads a preset that says the light is daylight or tungsten. Get it wrong and the whole photograph shifts, which is why an indoor shot can come out orange and a shot in shade can come out blue.

::fig /diagrams/digital-images/wb.png | White balance: undo the color of the light |

White balance is a guess about the illuminant made from the scene, and the guess is often wrong in a way nobody notices. A photograph of a sunset is supposed to be orange, and an automatic white balance that corrects it to neutral has produced a technically accurate picture of a scene that did not look that way. Every manufacturer tunes that guess differently, which is why the same scene photographed on two phones looks like two different evenings.

The sensor's own colour response is the last approximation in the chain. A silicon photodiode is sensitive across a wide band of wavelengths, and the filters above it are not perfect, so the red channel responds a little to green light and the green channel responds a little to red. The camera corrects for this with a colour matrix that maps the sensor's response onto a standard colour space, and the matrix is a compromise that cannot be exactly right for every light source.

Once all of that is done the image is written to a file, and the file is where most of the remaining guesses become permanent. A JPEG has already applied the tone curve, the white balance, the colour matrix, the sharpening and the compression, so what you have is a finished interpretation rather than a record. A RAW file keeps the sensor's numbers and the recipe separately, which is why it is larger and why it can be redeveloped years later with a better understanding of what the scene looked like.
## Computational photography

Everything above is what a single exposure can do. Modern phones do something else, which is to take a dozen exposures and combine them, and that changes the rules. A single frame is limited by physics, because the sensor collects a fixed number of photons in a fixed time and the noise in that count is set by how many arrived. Stack a dozen frames and the noise averages down while the signal adds up.

::fig /diagrams/digital-images/stack.png | Stacking frames averages away noise |

That is why a phone can produce a clean photograph in light that would have defeated a compact camera a decade ago. The sensor is small, the lens is small, and each individual frame is noisy. The combination is not, because the noise in one frame is uncorrelated with the noise in the next, and averaging uncorrelated things reduces their contribution by the square root of the sample count.

ISO is the setting that confuses people most, and the confusion is worth clearing up. Raising ISO does not make the sensor more sensitive. It amplifies the signal that is already there, and it amplifies the noise with it. A high ISO setting is still useful because the alternative is a longer exposure that blurs or a wider aperture that does not exist, so amplification is the least bad option.

::fig /diagrams/digital-images/iso.png | Iso amplifies the noise along with the signal |

High dynamic range is the same trick applied to brightness rather than noise. A scene with deep shadow and a bright sky cannot be captured in one exposure, because the sensor's range is narrower than the scene's. Take one short exposure for the highlights and one long exposure for the shadows, merge them, and the result holds detail that no single frame could.

::fig /diagrams/digital-images/hdr.png | Hdr: merge short and long exposures |

Portrait mode is the most visible lie in the chain, and it is worth being precise about what it does. A phone has no room for a large lens, so it cannot produce the shallow depth of field that separates a portrait from its background. Instead it estimates a depth map, from a second camera, a time-of-flight sensor or a machine learning model, and blurs everything the map says is far away.

::fig /diagrams/digital-images/portrait.png | Portrait mode: fake the blur from a depth map |

The results are convincing until they are not. Hair, glasses and the edges of a subject are where the depth estimate is weakest, so a portrait mode shot often has a halo or a strand of hair that is sharp on one side and blurred on the other. The blur is also uniform in a way a real lens is not, because a lens produces bokeh with a shape set by its aperture blades, and blurring a photograph does not reproduce that.

Burst capture is the quiet one. The shutter button has always been late, because the camera has to focus, expose and read the sensor after you press it. Modern phones buffer frames continuously, so pressing the shutter saves the frames from before the press. The photograph you get is often the one from a fraction of a second earlier, chosen by an algorithm that looked at sharpness and expression across the burst.

::fig /diagrams/digital-images/burst.png | The shutter button is late: frames were already being captured |

## Why they are mostly lying to you

Put all of that together and the honest description of a phone photograph is a computed image rather than a captured one. The colours were partly invented by demosaicing, and the brightness was reshaped by a tone curve. The white balance was guessed from the scene, the noise was averaged away by stacking, the background was blurred from a depth estimate, and the moment was chosen from a buffer.

::fig /diagrams/digital-images/guessed.png | How much of the color data was measured? |

None of that makes the photograph worse. A modern phone camera produces better pictures than a film camera of the same size ever could, because the computation does real work with real information. The point is only that the picture is an interpretation, and that the interpretation is tuned by people with opinions about what a good photograph looks like.

The file format decides how much of the interpretation is baked in. A JPEG is the finished product: the tone curve has been applied, the colour matrix has been applied, the sharpening has been applied, and the compression has thrown away detail the encoder judged you would not miss. A RAW file keeps the sensor readings and a recipe, which is why it is bigger and why it can be redeveloped.

::fig /diagrams/digital-images/rawjpeg.png | Raw versus jpeg |

The colour filter array is the last place a manufacturer can make a different choice. The Bayer pattern is nearly universal, but it is not the only option. Fuji uses a pattern rotated forty-five degrees to reduce moire, and some sensors drop the filter entirely and measure all three colours at every pixel, at the cost of three times the silicon for the same resolution.

::fig /diagrams/digital-images/cfa.png | Other color filter arrays |

The deeper point is that a photograph was never a record. Film had a response curve, a grain structure and a colour balance of its own, and a darkroom printer made the same kinds of choices a phone makes now. What changed is the number of decisions and who makes them. A film photograph had maybe a dozen, and the photographer made most of them. A phone photograph has thousands, and most are made by software before you see the preview.

::fig /diagrams/digital-images/recap.png | A digital photo is an interpretation |

That is worth holding onto the next time a photograph looks wrong. The colour is not what was there. It is what a chain of algorithms decided was probably there, based on one third of the measurements, corrected for a guess about the light, and rendered through a curve designed for the human eye. The astonishing thing is not that it is sometimes wrong. It is that it is almost always right.
The single number that decides more about a camera than any other is the size of the sensor, and the reason is geometric. A larger sensor collects more photons for the same exposure, and more photons means less noise relative to the signal. That is why a full-frame camera beats a phone in dim light even when both have the same pixel count, and why the difference is invisible in bright daylight.

Sensor size also decides depth of field, which is the property phone cameras spend the most computation trying to fake. A small sensor with a short lens has enormous depth of field, so everything from a metre to infinity is sharp. A large sensor with a long lens has shallow depth of field, so a portrait separates from its background. Neither is better in general, and portrait mode exists because phones have the first and people want the second.

The pixels themselves have a hard limit called the full well capacity, which is how many electrons one pixel can hold before it saturates. When a pixel fills up, highlights clip to pure white and detail is gone, and no amount of processing recovers it. That is the real definition of dynamic range: the ratio between the brightest value a pixel can hold and the noise floor it can still distinguish.

Quantum efficiency is the other half of the story. Not every photon that hits a pixel produces an electron, and the fraction that does is the sensor's efficiency. Modern back-illuminated sensors reach eighty per cent or more by moving the wiring behind the photodiode so it does not block the light. That is a large part of why a phone camera from 2024 beats one from 2014 with the same sensor size.

::fig /diagrams/digital-images/sens.png | Sensitivity by wavelength |

Rolling shutter is a mechanical artefact that survives into the electronic age. A CMOS sensor reads its rows one at a time, so a fast-moving object is captured at slightly different moments in different rows. A propeller becomes a curve, a golf club becomes a bent stick, and a phone held sideways in a car produces a leaning building. Global shutter sensors read every pixel at once and fix it, at the cost of more silicon per pixel.

A JPEG is not a bitmap in the naive sense. It converts the image into a luminance channel and two colour difference channels, because human vision is far more sensitive to brightness than to colour. It then subsamples the colour channels, keeping half the colour resolution in each direction, which throws away three quarters of the colour data and is invisible in almost every photograph.

The compression itself works on eight by eight blocks and uses a discrete cosine transform to turn each block into a set of frequencies. High frequencies are quantised coarsely, because detail the eye barely notices can be thrown away cheaply, and low frequencies are kept precisely. That is why a JPEG at a low quality setting shows blockiness rather than blur: the blocks are the units the transform works on, and the boundary between them is where the approximation shows.

Sharpening comes after compression in most pipelines, and it is another lie told deliberately. A digital image is softened by the lens, the anti-aliasing filter and the demosaicing, so the camera applies an unsharp mask to put the edge contrast back. Applied heavily it produces halos, which is the white line you can see around a subject against a bright sky in an over-sharpened photograph.

Colour space is the last conversion, and it is where most of the confusion about photographs looking different on different screens comes from. The sensor's values get mapped into a standard space like sRGB or Display P3, and the file records which one. A browser that ignores the record and assumes sRGB shows a P3 image with the wrong saturation, which is why the same photograph can look vivid on one device and dull on another.

The display then applies its own curve. A screen does not emit light linearly with the value in the file, so the file's values are decoded through a gamma curve that approximately inverts the one the camera applied. If the two curves do not match, the midtones shift, and the photograph looks washed out or contrasty without any pixel being wrong.

Noise is worth a paragraph because it decides what a camera can do in the dark, and because the word covers three different things. Photon shot noise is the randomness of light itself, and it grows with the square root of the number of photons, so a bright scene has proportionally less of it. Read noise is added by the electronics when the charge is converted to a number, and it dominates in deep shadow. Fixed pattern noise is the variation between pixels, which is calibrated out at the factory and can drift with temperature.

The lens is the other half of the optical chain, and it is where sharpness really comes from. A lens has aberrations that no sensor can correct. Chromatic aberration bends different colours to different focal points, coma smears points near the edge of the frame, and field curvature means the corners focus at a different distance from the centre. A phone corrects most of this in software, which is why a phone photograph can look sharper in the centre than at the edges in a way a lens diagram would not predict.

Diffraction sets a limit that no amount of lens design escapes. Light passing through a small aperture spreads out, so stopping a lens down past a certain point makes the image softer rather than sharper. On a small sensor that limit arrives early, which is why a phone camera has essentially one usable aperture and why the aperture control on a compact camera is mostly decorative.

Printing adds one more conversion. A printer has a colour gamut smaller than a screen's in some directions and larger in others, so a photograph printed without a soft proof will shift, usually in the saturated greens and blues. The soft proof is a preview that simulates the printer's gamut, and photographers use it because the alternative is discovering the shift on paper.

There is a broader point here that connects the chapter to the rest of the site. A digital image is a pipeline of representations, and each representation has a range, a resolution and a colour space. The numbers that come out of a sensor are not the numbers that go to a screen, and the conversion between them is where most of the visible character of a photograph is decided. Understanding the chain does not make you a better photographer, but it does tell you which parts of a disappointing image were never there in the first place.

There is one more piece of the chain that almost nobody thinks about, which is how the sensor's analogue signal becomes a number. The charge from each pixel is amplified, converted by an analogue to digital converter, and written into a frame buffer, and the precision of that conversion sets the ceiling on everything afterwards. A twelve-bit converter gives four thousand and ninety-six levels, and a fourteen-bit gives sixteen thousand three hundred and eighty-four. The reason medium format cameras cost what they do is partly that they convert with more bits and read out with less noise.

The frame buffer is where the pipeline starts to look like software rather than physics. The camera has the whole frame in memory before it decides anything, which is what makes multi-frame processing possible and what makes the shutter feel instant on a phone. It also means the camera can measure the scene and adjust before it commits, which is how automatic exposure and automatic white balance work: take a frame, look at the histogram, change the settings, take another.

Video adds one more constraint, which is that all of this has to happen thirty or sixty times a second. That is why a phone's still photograph can be better than a frame from its own video: the still pipeline has a hundred milliseconds and several frames to work with, and the video pipeline has sixteen. It is also why a screenshot from a video looks soft compared with a photograph taken at the same moment.

None of this makes the camera dishonest in any way that matters. It makes it an instrument with a known set of transformations, and knowing them is what lets you look at a photograph and say which parts came from the scene and which came from the pipeline. That is a more useful skill than knowing the sensor's part number, and it is the one this chapter is trying to teach.

There is a practical test that follows from all of this, and it explains most of the arguments people have about cameras. Take the same scene with two cameras, expose them the same way, and compare the RAW files rather than the JPEGs. The differences you see in the JPEGs are mostly the manufacturers' opinions about colour and contrast. The differences you see in the RAW files, after both have been developed with the same settings, are the hardware. Almost every argument online compares opinions and calls it hardware.

The other practical consequence is about what to do when a photograph looks wrong. If the shadows are noisy, that was decided by the sensor and the exposure. If the colours are odd, that was decided by the white balance and the colour matrix. If the sky is banded, that was decided by the bit depth and the tone curve. If the edges have halos, that was decided by the sharpening. Working backwards along the chain tells you which step to change, and guessing at the whole pipeline tells you nothing.

Exposure is a triangle, and every camera is a set of compromises around it. The shutter decides how long light falls on the sensor, the aperture decides how much light arrives, and the ISO decides how much the resulting charge is amplified. A correct exposure can be reached at many points on that triangle, and the choice between them decides what the photograph looks like. A long exposure blurs motion, a wide aperture narrows the depth of field, and a high ISO adds noise.

The file format is the last decision the camera makes, and it is the hardest to undo. JPEG has been the default for thirty years because it is small and universal, and it bakes in every choice the camera made. HEIF does the same job with a better codec and support for more than eight bits, which is why a modern phone's files are smaller and hold more highlight detail. DNG and other RAW formats keep the sensor data, which is why they are three to five times larger and why they can be reprocessed.

None of these choices are permanent in the sense that the photons are gone, but they are permanent in the sense that the information is. A JPEG has thrown away the highlight detail a RAW file kept, and no amount of editing brings it back. That is why the format decision is the one photographers argue about most, and why it is worth understanding before the next photograph rather than after it.

The summary that ties the chapter together is short. A digital image is a measurement of light made through coloured filters, corrected by a chain of guesses about colour, brightness and noise, and then compressed into a file that keeps what a committee decided you would notice. The chain is designed by people, tuned for a particular idea of what a photograph should look like, and applied to every picture whether it suits that picture or not.

Two artefacts are worth being able to name, because they are the ones that make a photograph look computed rather than captured. The first is the halo, which appears where a sharpening pass has overcorrected an edge against a bright background. The second is the depth map edge, where portrait mode has decided that a strand of hair belongs to the background and blurred it while the face beside it stays sharp. Both are visible at a glance once you know what you are looking for, and both are the signature of a pipeline making a decision the scene did not make for it.

Lens coatings are the last physical detail worth a mention. Every air-to-glass surface reflects a few per cent of the light that hits it, and with a dozen elements in a zoom lens that adds up to a loss of contrast and a set of ghost reflections. Coatings reduce the reflection by cancelling it with a thin film, and the purple or green sheen you see on a lens is the residue of that cancellation at the wavelengths it does not fully cover. It is the same thin-film interference that produces the colours on a soap bubble, and it is doing real optical work rather than decoration.

If any of this leaves you wanting the physics rather than the pipeline, the colour chapter is the natural next step. It covers why the eye has three cone types, why a colour space is a shape rather than a list, and why two colours that look identical under one light can look different under another. Every guess in this chapter is a guess about colour, so the next chapter is where the guesses get their rules.

## What a photograph is

Put the whole chain together and a digital photograph is a sequence of measurements and guesses, each made with a purpose. The sensor measures photons. The filter mosaic forces a guess about colour. The tone curve reshapes the numbers to match the eye. The white balance guesses the light. The file format throws away what it thinks you will not miss. The display applies another curve, and your eye does the last piece of interpretation.

::fig /diagrams/digital-images/pipeline.png | From light to a file: every step is an approximation |

The reason this matters is not that it makes photography fake. It matters because every one of those steps is a decision that could have gone differently, and the decisions are made by people. A camera tuned for skin tones renders a landscape slightly wrong. A camera tuned for vivid colours renders a document slightly wrong. There is no neutral setting, because neutrality is itself a choice about which compromises to make.

The one thing the chain cannot do is create information that was never captured. A photograph taken in near darkness cannot be brightened into a daylight shot without amplifying noise into visible grain. A moving subject cannot be sharpened into a still one. Every algorithm in this chapter is working with what the sensor recorded, and the sensor recorded less than you think.

That is the honest way to hold a camera. It is a measuring instrument with a narrow range, a colour response that is not yours, and a chain of software between the photons and the file. The pictures are beautiful, and they are interpretations. Knowing which is which is the difference between using the tool and being fooled by it.
