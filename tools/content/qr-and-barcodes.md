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
