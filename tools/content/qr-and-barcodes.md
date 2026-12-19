<!-- chunk 7773.cdc0b2e696281fd5.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /misc/qr-and-barcodes/hero.png | The components of a QR code. | 2400x922

Have you ever stopped to think about how QR codes and barcodes work? No, me neither. But it turns out they are fascinating.

Sure, they are just little patterns that encode some information, but there's tons of clever design choices that make them work so well in the real world.

---

### How does a barcode work?

The humble barcode as we recognize it today, has been around since the 1970s. It's another one of those aspects of modern life that's easy to take for granted but it's genuinely quite clever and has completely changed the world.

So how does a barcode work? Well the idea starts with the desire to assign every product with a unique 12 digit code to identify it called a Universal Product Code (UPC). That idea is simple enough, but the real innovation came with the ability to digitally scan this code on product packaging.

You might be thinking that because this was the 1970s that {{ocr|Optical Character Recognition (OCR)}} hadn't been invented yet but you'd actually be wrong about that. The technology existed but the processing power required to recognize characters wasn't practical to put into hundreds of thousands of checkout counters across the world.

So the people developing the UPC standard needed a clever way of representing this 12 digit code that could be read by a relatively simple scanner system. They, of course, came up with the barcode, which is essentially a series of 30 vertical black bars, interspersed with white gaps that encodes the UPC code as {{binary|bits}}.

::fig /diagrams/qr-and-barcodes/strip.png | The anatomy of a upc-a barcode: 036000291452 |

::fig /misc/qr-and-barcodes/barcode.png | The barcode for a can of Coca Cola. | 2400x886

Both the black bars and white gaps have variable widths - in fact they can each be one of four different widths with the thickest being four times the size of the thinnest.

::fig /diagrams/qr-and-barcodes/digits.png | Every digit has a 7-module pattern |

::fig /diagrams/qr-and-barcodes/widths.png | Four possible widths, because each digit has 2 bars and 2 gaps |

::fig /misc/qr-and-barcodes/barcode-width.png | The maximum width of a bar is 4 because we can only ever encounter 4 consecutive 1s or 0s | 2400x524

Let's briefly take a second to talk about how the barcode scanner works. Inside the scanner is a laser that points inward towards an oscillating mirror which deflects the laser out of the scanner. The reason it oscillates is to give the scanner a better chance of hitting the barcode at the right angle. That's also the reason the barcode is so tall, so the scanner has a better chance of hitting it.

::fig /misc/qr-and-barcodes/barcode-scanner.png | The internals of a barcode scanner | 2400x922

Next to the mirror is an optical sensor directed towards the scanner opening. The idea is that the laser hits the barcode which reflects light back towards the sensor. Only the white parts of the barcode reflect enough light to make it back to the sensor which produces an electrical signal that can be decoded into a digital one.

::fig /diagrams/qr-and-barcodes/signal.png | What the scanner senses: light bouncing back |

::fig /misc/qr-and-barcodes/barcode-reflection.png | The laser is only reflected in the white parts of the barcode. | 2400x718

You might think, "yeah that's simple enough" but there's a couple of interesting things needed in the design of the barcode to make this process reliable. The first are these guard patterns that help the scanner determine the widths of the bars. The left and right hand guard patterns always have 3 bits of 101. Because the product can be different distances away from the scanner, this helps calibrate it to know what the width of a single bit is and read the rest of the barcode accordingly.

::fig /diagrams/qr-and-barcodes/guardcal.png | The guard tells the scanner how big one module is |

::fig /misc/qr-and-barcodes/barcode-guards.png | The guards patterns help calibrate the scanner to the size of the barcode. | 2400x756

After the left hand guard pattern there's six groups of 7-bit groups that encodes the first 6 digits of UPC code, after which is a center guard pattern of 5 bits that is always 01010. This is quite clever and is used for error checking - the system knows that after the six 7-bit groups it should find this group of 5 bits and if that center guard pattern isn't in the right place, it won't read the barcode. This prevents reading badly printed or purposefully tampered with barcodes.

The right hand side of the barcode holds the remaining six digits, encoded the same way but with the bits inverted - black becomes white and vice versa - so the scanner can always tell which half it's reading, even upside down. And the final digit of the twelve is special: it's a *check digit*, calculated from the other eleven with a little modular arithmetic. When the scanner reads a code, it redoes the calculation and compares. If a bar got smudged in printing and a digit came out wrong, the check digit won't match and the scan is rejected. The barcode doesn't just carry the number, it carries proof that the number is intact.

::fig /diagrams/qr-and-barcodes/check.png | The check digit |

::fig /diagrams/qr-and-barcodes/invert.png | Left and right halves use opposite polarity |

One last quiet piece of design: the blank margin on either side of the bars, called the *quiet zone*, is part of the standard too. Without it, the scanner can't tell where the code starts. Even nothing has to be specified.

::fig /diagrams/qr-and-barcodes/quiet.png | The quiet zone |

So the humble barcode is binary, calibration patterns, error detection and redundancy, all compressed into a rectangle that a laser can read in a fraction of a second, from 1974 onwards. Not bad for some stripes.

## Going 2D

::fig /diagrams/qr-and-barcodes/redund.png | A 1d code repeats itself vertically |

A barcode is a one-dimensional code - it only stores information along one axis, which is why the bars can be tall: every horizontal slice of the code contains the same information. That redundancy is great for reliability, but it caps you at a dozen or so digits.

A QR code goes two-dimensional, and the jump in capacity is enormous: up to about 7,000 digits or 4,000 characters, enough for a URL, a Wi-Fi password, or a boarding pass.

::fig /diagrams/qr-and-barcodes/compare.png | 1d versus 2d |

The design problem is much harder, though. A 2D code can be presented at any rotation, any distance, any angle, printed on a curved coffee cup, partially covered by a logo - and it still has to scan instantly. Every distinctive feature of a QR code exists to solve one of these problems.

::fig /diagrams/qr-and-barcodes/anatomy.png | The anatomy of a qr code (version 1, 21 x 21 modules) |

The three big squares in the corners are *finder patterns*. Their specific proportions (a black square, a white ring, a black square, in a 1:1:3:1:1 ratio) almost never occur by accident in the real world, so the scanner can find them fast. Three of them means the scanner knows the code's position, size, and rotation - the fourth corner deliberately has none, which is how it tells the orientation. The smaller square near the opposite corner is the *alignment pattern*, used to correct for perspective distortion when you're scanning at an angle, and the alternating dotted lines running between the finder patterns are *timing patterns*, which let the scanner work out the grid size and calibrate the module pitch, just like the barcode's guard patterns.

::fig /diagrams/qr-and-barcodes/finder.png | The finder pattern: 1 : 1 : 3 : 1 : 1 |

::fig /diagrams/qr-and-barcodes/rotate.png | The ratio survives rotation |

Once the grid is calibrated, the scanner reads the actual data in a fixed zigzag pattern starting from the bottom-right corner, working its way up and down in two-module-wide columns, skipping the function patterns.

::fig /diagrams/qr-and-barcodes/versions.png | Qr versions grow by 4 modules per side |

::fig /diagrams/qr-and-barcodes/numeric.png | Packing digits: numeric mode ("01234567") |

::fig /diagrams/qr-and-barcodes/modes.png | Qr encoding modes |

::fig /diagrams/qr-and-barcodes/zigzag.png | Data is read in a zigzag, two modules wide |

## Error correction, or: how to put a logo in a QR code

::fig /diagrams/qr-and-barcodes/codewords.png | Data codewords plus error correction codewords |

Here's the party trick everyone has seen: QR codes with a picture slapped in the middle that still scan perfectly. This works because of {{reed-solomon|Reed-Solomon}} {{error-correction|error correction}} - the same maths that lets a scratched CD keep playing.

::fig /diagrams/qr-and-barcodes/logo.png | Why a logo in the middle still scans |

When a QR code is generated, the data is encoded together with extra redundant codewords. Depending on the error correction level chosen - L, M, Q or H - the code can survive 7%, 15%, 25% or even 30% of its area being damaged, dirty, or covered. A designer "adding a logo" is really just deliberately damaging the code within its advertised tolerance.

::fig /diagrams/qr-and-barcodes/ecc.png | Four error correction levels |

::fig /diagrams/qr-and-barcodes/poly.png | The idea behind reed-solomon: points determine a curve |

There is one more subtle problem. The data itself might produce awkward patterns - big regions of identical modules, or shapes that look like finder patterns - which would confuse scanners. So before writing the modules, the data is XORed with a *mask pattern*. Eight standard masks exist; the encoder tries them all, scores each result on how visually balanced it is, and picks the best. The code then records which mask it used in a small *format information* region, written twice for redundancy, right next to the finder patterns.

::fig /diagrams/qr-and-barcodes/masks.png | The eight mask patterns (0 to 7) |

::fig /diagrams/qr-and-barcodes/maskeffect.png | Masking breaks up awkward patterns |

Think about what's being defended against there: the format info is the metadata that explains how to read the metadata. It has its own error correction, because if it fails, everything fails.

::fig /diagrams/qr-and-barcodes/format.png | Format information: how to read the rest |

## Why the QR code won

::fig /diagrams/qr-and-barcodes/encodeflow.png | From text to qr code |

The QR code was invented in 1994 by Denso Wave, a Toyota subsidiary, to track car parts through manufacturing - barcodes simply couldn't hold enough information and were too slow to scan on a production line. It beat every rival 2D format for a few simple reasons: it scans extremely fast (that's literally the name - Quick Response), it works from any angle, it tolerates damage, and, perhaps most importantly, Denso Wave chose not to enforce their patent. Anyone could use it, for free, forever.

::fig /diagrams/qr-and-barcodes/history.png | Two generations of printed data |

Even then, it spent years as a slightly nerdy industrial curiosity, because scanning one needed a dedicated app and nobody installs an app to scan a weird square. What finally made it ubiquitous was phone cameras reading them natively - and then a pandemic that made the whole world suddenly very motivated to touch fewer printed menus.

Which is a funny arc for a piece of technology: invented for car parts, perfected with error correction borrowed from compact discs, and crowned, thirty years later, as the world's way of finding out what's for lunch.

---

## Reading a code with a camera

Everything above is about making a code. The other half is getting one back out of a photograph, and it is the half that makes the difference between a standard that works and a standard that only works on a flatbed scanner.

A camera does not give you a grid of modules. It gives you a few million pixels of whatever the phone happened to be pointing at, at an angle, in whatever light was available. So the decoder's first job is not to read the code, it is to find it.

It does that by looking for the three finder patterns, and it does not look for squares. It scans a horizontal line across the image and looks for a run of dark, light, dark, light, dark whose widths are in the ratio 1:1:3:1:1. That ratio is scale-invariant: it holds whether the code is ten pixels wide or a thousand, which is why the same decoder works on a sticker and on the side of a bus. The 3 is the solid centre of the finder pattern, and the 1s are the ring and the quiet zone around it.

Three of those hits give you everything you need to build a coordinate system: three corners of a square, in a known arrangement, which fixes position, orientation and scale. The fourth corner is implied. From there the decoder computes a perspective transform, the same maths a 3D renderer uses to project a square onto a plane, and uses it to map the image back onto a square grid of modules.

Then it samples. For every module it reads the pixels near the module's centre, takes the majority, and builds a bit grid. The timing patterns, the alternating line of modules between the finder patterns, confirm that the grid really is aligned, because they should alternate perfectly. If they do not, the transform was wrong and the decoder adjusts it.

Only now does it decode. Format information is read, which gives the error correction level and the mask, and then the data is read out in the zigzag order, de-masked, de-interleaved into blocks, and run through Reed-Solomon. Any block that comes back with errors inside its correction capacity is repaired, and the data is reassembled.

The whole pipeline is a nice illustration of a general principle: the hard part of reading a code is geometry, and the error correction is there to clean up the last few percent after the geometry has done its job. A decoder that cannot find the grid will not be saved by 30% redundancy.

## Encoding, step by step

Generating a code runs the same pipeline backwards, and every step is a decision that trades capacity for robustness.

First, the data is encoded in a **mode**. Numeric data packs three digits into ten bits, alphanumeric packs two characters into eleven, byte mode just writes the bytes, and kanji mode packs Japanese characters more tightly. Choosing the right mode is why a QR code holding a phone number can be smaller than one holding the same number of letters.

Then the generator picks a **version**, which is the module count: 21 by 21 for version 1, up to 177 by 177 for version 40, in steps of four modules per side. More modules means more capacity and smaller modules at the same physical size, which is exactly the wrong trade for a camera.

Then an **error correction level**, and this is the interesting one. The data is split into blocks, and each block gets its own Reed-Solomon codewords appended. The levels are L, M, Q and H, roughly 7%, 15%, 25% and 30% of the codewords being redundancy. The redundancy is not spread evenly over the symbol; it lives inside each block, which is why damage that wipes out one small area can be recovered while damage spread across many blocks cannot.

Finally the bits are placed into the grid in the zigzag pattern, skipping the function patterns, and then **masked**. There are eight mask patterns, each one flipping a different subset of modules, and the encoder tries all eight and scores the result against four penalty rules: long runs of the same colour, blocks of the same colour, patterns that look like finder patterns, and an unbalanced ratio of dark to light. It keeps the lowest score. This is not cosmetic. A code with a huge dark region can confuse a decoder looking for finder patterns, and a code with the wrong balance reads badly under uneven light.

The chosen mask number is written into the format information, so the decoder knows which one to undo.

## What error correction actually buys you

::interactive capacity

Reed-Solomon is not a checksum and it is not a backup copy. It is a way of encoding the data so that the set of valid codewords is spread far apart in bit-space: any two valid codewords differ in many positions, so a received word with a few wrong bits is still closer to the original than to anything else. The decoder finds the nearest valid codeword, which is the original.

That is why a logo in the middle of a QR code works. The covered modules are wrong bits, but they are wrong in a way that is local and bounded, and as long as the number of wrong codewords stays inside the level's capacity, the nearest valid codeword is still the right one. It is also why the trick fails when you push it: cover more than the level allows and the received word becomes closer to some other valid codeword, and the decoder confidently returns garbage. There is no partial credit and no warning.

This is the same mathematics that keeps a scratched CD playing and lets a deep space probe send pictures across the solar system. If you want the information-theory version of why it works, [entropy and compression](/chapters/entropy-and-compression) is the chapter next door, and [cryptography](/chapters/cryptography) covers the different problem of stopping someone else reading the data at all.

## Where they break

A code fails when the decoder cannot build the grid, or when the bits it samples are wrong often enough to leave the correction radius.

Low contrast is the most common cause in practice. A QR code printed in a light grey on white, or displayed on a dim screen, gives the sampler a threshold problem: the same module reads dark in one place and light in another. Cameras help by normalising, and decoders adapt their threshold across the image, but a code needs a real difference between ink and paper, which is a [color and contrast](/chapters/color-spaces-models-and-gamuts) problem more than a barcode one.

Resolution is the second. A module has to cover more than a couple of camera pixels, or the sampler is guessing. This is why a code on a billboard can be read from a hundred metres and a code on a business card cannot be read from across a room: it is the module size in the image that matters, not the code size on the object.

The third is damage that the error correction was never sized for: a crease through the middle of a printed label, water on a screen, a sticker half peeled off. And the fourth is the quiet zone. The blank margin around a code is not decoration, it is what lets the scanner find the edge of the symbol, and cropping it off is one of the most common ways to break a code that is otherwise perfect.
