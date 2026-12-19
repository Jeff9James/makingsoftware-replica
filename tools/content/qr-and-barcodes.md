<!-- chunk 7773.cdc0b2e696281fd5.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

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

So the humble barcode is binary, calibration patterns, error detection and redundancy, all compressed into a rectangle that a laser can read in a fraction of a second. It has been doing that since 1974, which is longer than most of the software running the checkout it feeds. Not bad for some stripes, and a reminder that the physical layer of a system is often the part that lasts longest. Not bad for some stripes.

The right hand side of the barcode holds the remaining six digits, encoded the same way but with the bits inverted, so black becomes white and vice versa. That inversion is not decoration. It means a scanner dragged across the code can tell from any single digit whether it is in the left half or the right half. That is how the whole thing still reads when it is scanned upside down at a checkout, and it is why a barcode does not need to be printed the right way up on a packet.

There is more structure than that, and it is the part that makes the barcode a piece of engineering rather than a row of stripes. Each digit is seven modules wide, and the seven are chosen from a set of twenty patterns that all start with a white module and end with a black one. Every digit therefore contributes exactly two bars, four edges and an odd number of dark modules, which keeps the average darkness of the code constant no matter which digits it carries. A code full of eights has the same black-to-white ratio as a code full of ones, so the scanner's threshold does not drift as it moves along the symbol.

The left half of the code carries six digits, and the parity of those six digits, which is to say the pattern of odd and even parities of the individual digits, encodes the twelfth digit. That digit is not printed anywhere as bars. It is implied by which of the twenty patterns the encoder chose for the first six digits, and a decoder recovers it by looking at the parity sequence rather than at the widths. That is a small piece of information smuggling, and it is the reason a UPC-A symbol carries twelve digits in the space of eleven.

The final digit of the twelve is a check digit, calculated from the other eleven with a weighted sum and a modulo ten. Multiply the odd positions by three, add the even ones, take the remainder of the total against ten, and subtract it from ten. The scanner does the same arithmetic on every read and compares the answer to the digit it recovered. If a bar got smudged in printing and a digit came out wrong, the check digit will not match and the whole scan is thrown away. The barcode does not just carry the number. It carries evidence that the number arrived intact, which is why a misread at a supermarket checkout almost never results in the wrong price being charged.

One last quiet piece of design is the blank margin on either side of the bars, called the quiet zone, which is part of the standard too rather than an accident of printing. Nine modules of nothing on each side, and the specification is specific about it because the decoder needs a run of white to know where the symbol begins and ends. Without it, the first black bar is indistinguishable from any other dark edge in the field of view. Without it the scanner cannot tell where the code begins, because the first black bar is indistinguishable from any other edge in the field of view. The standard specifies a quiet zone nine modules wide on each side, and the reason you sometimes see a product with a black border crowding the barcode is that someone did not read that clause. Even nothing has to be specified, and getting the nothing wrong is one of the most common ways to break a code that is otherwise perfect.

Printing is the other half of the specification, and it is where the numbers get interesting. A barcode has an X dimension, which is the width of the narrowest bar, and the standard sets a nominal value of 0.33 millimetres for retail. At 300 dots per inch that is four printed dots, and the tolerance on each edge is a fraction of a dot, which is why barcode printers cost more than they look like they should. The magnification range runs from 80 per cent to 200 per cent of nominal, and outside it a scanner is entitled to refuse the symbol. Below 80 per cent the bars are narrower than the ink spread of the printing process, and above 200 per cent the code stops fitting on the packaging.

That is also why there is a grading system. A printed barcode is measured for edge contrast, modulation, defects, decodability and the ratio of the bar widths, and it comes out with a letter grade from A to F. Most retail supply chains reject anything below a C, which sounds harsh until you consider what a checkout lane costs per minute when a scan fails. A barcode that reads on the first attempt in a lab and on the third attempt under a fluorescent tube is a barcode that costs a supermarket a great deal of money.

The one-dimensional code survives for reasons that have nothing to do with elegance. A laser scanner reads a single line, so it needs a symbol it can sweep, and a printed barcode can be read at the speed a hand moves a product past a window. The database holds the price, the code holds only the identity, so a price change is a row update rather than a reprint. The redundancy is generous, because every horizontal slice of the code carries the same information, which is why a barcode can be torn in half lengthwise and still scan. And the whole system was standardised internationally early, which means a can of beans printed in one country scans in another without anyone agreeing on anything new.

The cost of that design is capacity, and it is a hard ceiling rather than a soft one. A UPC-A symbol holds twelve digits and nothing else. An EAN-13 holds thirteen, and the extra digit is mostly a country prefix that tells you where the manufacturer registered rather than where the product was made. If you want to hold a URL, a serial number and a batch code in the same symbol, the one-dimensional format has nowhere to put them. Adding digits means adding width, and a supermarket shelf only has so much room.

## Going 2D

::fig /diagrams/qr-and-barcodes/redund.png | A 1d code repeats itself vertically |

A barcode is a one-dimensional code, storing information along a single axis, which is why the bars can be tall and why the standard spends so much of its text on printing tolerances rather than on data. Every horizontal slice of the code contains the same information, and that redundancy is what makes a torn label still scan, but it also caps the format at a dozen or so digits.

A QR code goes two-dimensional, and the jump in capacity is enormous, at around seven thousand digits or four thousand characters in the largest version. That is enough for a URL, a Wi-Fi password with its encryption type, a boarding pass, or a contact card, and it is why the format ended up on everything from restaurant tables to bus stops.

::fig /diagrams/qr-and-barcodes/compare.png | 1d versus 2d |

The design problem is much harder, though. A two-dimensional code can be presented at any rotation, any distance and any angle, printed on a curved coffee cup, half covered by a logo, and it still has to scan instantly on a phone that is moving. Every distinctive feature of a QR code exists to solve one of those problems, and none of them are decorative.

::fig /diagrams/qr-and-barcodes/anatomy.png | The anatomy of a qr code (version 1, 21 x 21 modules) |

The three big squares in the corners are finder patterns. Their proportions are fixed at one black module, one white, three black, one white, one black. That 1:1:3:1:1 ratio almost never occurs by accident in the real world, so a decoder can find them by scanning a single line and looking for that rhythm of run lengths. Because the ratio is scale invariant, the same detector works on a sticker and on the side of a bus. Three finder patterns give the decoder three corners of a square in a known arrangement, which fixes position, orientation and scale at once, and the absence of a fourth tells it which corner is which.

::fig /diagrams/qr-and-barcodes/finder.png | The finder pattern: 1 : 1 : 3 : 1 : 1 |

::fig /diagrams/qr-and-barcodes/rotate.png | The ratio survives rotation |

The smaller square near the bottom right is the alignment pattern, and its job is to correct for the fact that a camera lens does not project a square onto a plane without bending it. A code photographed at an angle has perspective distortion, and the fourth corner of the grid is the one furthest from all three finder patterns, which is exactly where the error would be largest. Placing a known small pattern near that corner gives the decoder a control point it can use to fit a better transform.

The alternating dotted lines running between the finder patterns are timing patterns, a row and a column of modules that alternate black and white. They do two jobs. They tell the decoder the grid size, because counting the alternations between two finder patterns gives the module pitch directly, and they confirm after sampling that the grid really is aligned. If the sampled timing pattern does not alternate perfectly, the transform was wrong and the decoder adjusts it before reading a single bit of data.

Once the grid is calibrated, the scanner reads the actual data in a fixed zigzag pattern starting from the bottom right corner, working up and down in two-module-wide columns, skipping the function patterns. The zigzag exists because a burst of damage in one place then lands in a small number of codewords rather than wiping out a contiguous run of the message, which matters for the error correction discussed below.

::fig /diagrams/qr-and-barcodes/versions.png | Qr versions grow by 4 modules per side |

::fig /diagrams/qr-and-barcodes/numeric.png | Packing digits: numeric mode ("01234567") |

::fig /diagrams/qr-and-barcodes/modes.png | Qr encoding modes |

::fig /diagrams/qr-and-barcodes/zigzag.png | Data is read in a zigzag, two modules wide |

The format information sits next to the finder patterns, written twice so that damage to one copy still leaves the other, and it holds the error correction level and the mask number. For versions seven and above there is also version information, eighteen bits encoded with a BCH code, written twice as well. The metadata that explains how to read the metadata gets its own error correction, because if it fails then everything fails.

Capacity is not one number but a table. Version 1 is twenty-one modules on a side and version 40 is one hundred and seventy-seven, in steps of four modules per side, which is how the format grew without breaking the finder patterns. Bigger versions hold more data and need smaller modules for the same physical size, which is the wrong trade for a camera. A well designed code picks the smallest version that fits the payload rather than the largest that fits the poster.

Encoding the payload is a series of decisions that trade capacity for robustness. Numeric mode packs three digits into ten bits, because a thousand is just under two to the tenth. Alphanumeric mode packs two characters into eleven bits from a set of forty-five, which is why a URL full of uppercase letters and digits is more compact than the same URL in lowercase. Byte mode writes eight bits per byte and covers everything else, and kanji mode packs Japanese characters thirteen bits to the pair. Choosing the right mode is why a code holding a phone number can be smaller than one holding the same number of letters, and why an all-caps URL produces a visibly sparser symbol.

## Error correction, or: how to put a logo in a QR code

::fig /diagrams/qr-and-barcodes/codewords.png | Data codewords plus error correction codewords |

Here is the party trick everyone has seen, which is a QR code with a picture in the middle that still scans perfectly on the first attempt. The picture is not a special case in the format and it is not a feature anyone added. It is damage, in the same sense that a scratch is damage, and it works because the format was designed to survive a certain amount of being wrong. It works because of Reed-Solomon error correction, the same mathematics that lets a scratched compact disc keep playing and lets a deep space probe send pictures across the solar system.

::fig /diagrams/qr-and-barcodes/logo.png | Why a logo in the middle still scans |

The idea is not a checksum and it is not a backup copy. Reed-Solomon works in a finite field of two hundred and fifty-six elements, which is to say bytes with a particular kind of addition and multiplication where addition is XOR and multiplication wraps around a polynomial. The data is treated as the coefficients of a polynomial, and the encoder appends the remainder of a division by a fixed generator polynomial. The result is a codeword whose valid values are spread far apart in the space of possible bytes, so a received word with a few wrong bytes is still closer to the original than to anything else. The decoder finds the nearest valid codeword, and that is the original message.

When a QR code is generated, the data is split into blocks and each block gets its own Reed-Solomon codewords appended. Depending on the error correction level chosen, which is L, M, Q or H, the code can survive roughly seven, fifteen, twenty-five or thirty per cent of its codewords being wrong. A designer adding a logo is deliberately damaging the code inside its advertised tolerance, and the tolerance is measured in codewords rather than in area, which is why a small dense logo and a large sparse one are not equivalent.

::fig /diagrams/qr-and-barcodes/ecc.png | Four error correction levels |

::fig /diagrams/qr-and-barcodes/poly.png | The idea behind reed-solomon: points determine a curve |

Interleaving is the detail that makes the tolerance spatial. After the blocks are computed, the codewords are interleaved so that consecutive bytes in the symbol belong to different blocks. A scratch that destroys a run of modules then damages one codeword in each of many blocks rather than many codewords in one block. Each block can only repair a limited number, so spreading the damage is what keeps it repairable. A code with damage concentrated in one block fails even when the total number of damaged codewords is inside the symbol's budget.

::interactive capacity

There is one more subtle problem, which is that the data itself might produce awkward patterns. A payload can contain a long run of identical modules, or a shape that looks like a finder pattern, and either would confuse a decoder. So before writing the modules, the data is XORed with a mask pattern. Eight standard masks exist, each flipping a different subset of modules according to a simple rule on the row and column numbers, and the encoder tries all eight, scores each result against four penalty rules, and keeps the best.

::fig /diagrams/qr-and-barcodes/masks.png | The eight mask patterns (0 to 7) |

::fig /diagrams/qr-and-barcodes/maskeffect.png | Masking breaks up awkward patterns |

The penalty rules are worth knowing because they explain what a well designed code looks like. Long runs of the same colour are penalised, blocks of the same colour are penalised, patterns that resemble the finder pattern are penalised heavily, and an unbalanced ratio of dark to light across the whole symbol is penalised. The chosen mask number is written into the format information so the decoder knows which one to undo, and the format information is itself protected, because a mask number read wrong turns the payload into noise.

Think about what is being defended against there. The format information is the metadata that explains how to read the metadata. It has its own error correction and it is written twice in different places, because the failure mode of getting it wrong is not a degraded read but a confident wrong answer. That is the pattern to notice in every part of this design, which is that the redundancy is concentrated where a failure would be unrecoverable.

::fig /diagrams/qr-and-barcodes/format.png | Format information: how to read the rest |

The same is true of the logo trick. The covered modules are wrong bits, but they are wrong in a way that is local and bounded. As long as the number of wrong codewords stays inside the level's capacity, the nearest valid codeword is still the right one. It is also why the trick fails when you push it. Cover more than the level allows and the received word becomes closer to some other valid codeword, at which point the decoder returns garbage with no partial credit and no warning. There is no such thing as a QR code that is slightly too damaged to work. It either corrects or it confidently lies.

The other half of the story is getting a code back out of a photograph, and that is the half that decides whether a standard works in the world rather than on a flatbed scanner. A camera does not give you a grid of modules. It gives you a few million pixels of whatever the phone happened to be pointing at, at an angle, in whatever light was available, and the decoder's first job is not to read the code but to find it.

It finds it by scanning horizontal lines across the image and looking for that 1:1:3:1:1 run of dark and light. Three hits give three corners of a square, which fixes position, orientation and scale, and the fourth corner is implied. From those four points the decoder computes a perspective transform, the same mathematics a three-dimensional renderer uses to project a square onto a plane, and uses it to map the image back onto a square grid of modules. Then it samples each module at its centre, takes the majority of the pixels it finds there, and builds a bit grid. The timing patterns confirm the grid is aligned, the format information gives the level and the mask, and only then does the data come out in zigzag order, get de-masked, de-interleaved and repaired.

The pipeline is a good illustration of a general principle. The hard part of reading a code is geometry, and the error correction is there to clean up the last few per cent after the geometry has done its job. A decoder that cannot find the grid will not be saved by thirty per cent redundancy.

Where they break follows from the same logic. Low contrast is the most common cause in practice, because a code printed in light grey on white gives the sampler a threshold problem, and the same module reads dark in one place and light in another. Resolution is the second, since a module has to cover more than a couple of camera pixels before the sampler is guessing rather than reading. That is why a code on a billboard reads from a hundred metres and a code on a business card does not read from across a room. The third is damage the correction was never sized for, and the fourth is a cropped quiet zone, which is the most common way to break a code that is otherwise perfect.

The scanner half of a barcode is worth understanding because it explains the symbology. A laser diode fires a beam at a small mirror mounted on a moving coil, and the mirror sweeps the beam back and forth across the code. The sweep is what gives the scanner a chance of hitting the code at a usable angle when a cashier waves a packet past the window at whatever angle is convenient. The tall bars exist for the same reason, since a taller code is a bigger target for a beam that is sweeping a line rather than a point.

The reflected light comes back to a photodiode next to the mirror. White paper reflects, black ink absorbs, so the photodiode sees a train of pulses as the beam crosses the code. Those pulses are thresholded into a digital signal and the decoder measures the time between edges. Time is proportional to distance along the code only if the beam moves at a constant speed, which it roughly does, and the guard patterns are what turn the raw timings into widths in modules.

That is the whole trick of the guard patterns. The left guard is three modules of 101 and the right guard is three modules of 101. That gives the decoder a way to measure the width of a single module at both ends of the sweep, and to interpolate between them. If the code is far away the modules are narrow and the whole symbol is compressed in time. If the code is close they are wide. The guards tell the decoder which it is looking at, so the same symbol reads correctly from a few centimetres and from half a metre.

The centre guard is five modules of 01010 and it does something different. It sits in the middle of the symbol, between the left six digits and the right six, and it gives the decoder a known landmark to check against. If the decoder has read the left half and the next thing it sees is not that five-module pattern, it knows the read has gone wrong. A badly printed label, a bent packet, or a piece of tape across the middle all produce the same failure, which is a symbol that does not decode rather than a symbol that decodes to the wrong number.

This is a pattern worth naming, because it shows up in every well designed format in this chapter. The decoder is given landmarks it can trust, and the cost of a landmark is a few modules of capacity. A format that skips the landmarks to gain capacity ends up with a faster reader that produces wrong answers, which is a much worse product than a slower reader that produces no answer at all.

The mask is also why two QR codes holding the same data can look completely different. The payload is identical, the error correction is identical, and the mask number chosen by the encoder's scoring pass can be different because the penalty rules depend on the whole symbol. That is why a QR code regenerated by a different library is not pixel-identical to the original even though both scan to the same string.

Error correction levels are chosen rather than fixed, and the choice is a real trade. At level L roughly seven per cent of codewords are redundant, which gives the smallest symbol for a given payload. At level H roughly thirty per cent are redundant, which gives the largest symbol. A code printed on a menu that will be handled and spilled on wants H. A code displayed on a screen that will never be damaged wants L, because a smaller code is easier to scan from further away.

The capacity numbers that get quoted are therefore ranges rather than facts. A version 40 code at level L holds seven thousand and eighty-nine numeric digits, and the same code at level H holds three thousand and thirty-two. A URL of sixty characters fits comfortably in a version 3 code at level M, which is why the code on a poster is usually a small grid rather than a large one. Getting this wrong is the most common reason a generated code looks enormous, which is that the generator defaulted to a high error correction level and a low version rather than picking the smallest symbol that fits.

A worked example makes the check digit concrete. Take the first eleven digits of a UPC-A code, multiply the digits in the odd positions by three, add the digits in the even positions, and take the total modulo ten. If the remainder is zero the check digit is zero, and otherwise it is ten minus the remainder. The scanner does the same arithmetic on every read, and a mismatch throws the whole scan away rather than reporting a probably-correct number. That choice is deliberate, because a checkout that occasionally refuses a good item is a mild annoyance while a checkout that occasionally charges the wrong price is a support queue.

Micro QR and structured append are the two corners of the format worth knowing about. Micro QR shrinks the symbol to a single finder pattern for very small payloads, at the cost of capacity and error correction, and it exists for labels where a full code will not fit. Structured append lets a payload be split across up to sixteen symbols, each carrying a header that says which piece it is, which is how a long document ends up spread over several codes on a page.

## Why the QR code won

::fig /diagrams/qr-and-barcodes/encodeflow.png | From text to qr code |

The QR code was invented in 1994 by Denso Wave, a Toyota subsidiary, to track car parts through a manufacturing line where a component might pass a reader once and never again. Barcodes could not hold enough information for a component with a serial number, a batch and a destination, and they were too slow to scan on a production line where a part passes a reader once.

::fig /diagrams/qr-and-barcodes/history.png | Two generations of printed data |

It beat every rival two-dimensional format for reasons that are mostly about physics and partly about law. It scans extremely fast, which is literally the name, quick response. It works from any angle because of the finder patterns. It tolerates damage because of Reed-Solomon. And Denso Wave chose not to enforce their patent, which meant anyone could implement a reader or a generator without asking, and that decision is the single biggest reason the format is everywhere rather than in a catalogue of also-rans.

Even so it spent years as a nerdy industrial curiosity, because scanning one needed a dedicated app and nobody installs an app to scan a weird square. What made it ubiquitous was phone cameras reading them natively, first through third-party apps that got good, then through the camera itself, and then a pandemic that made the whole world suddenly motivated to touch fewer printed menus.

The format has also picked up a security problem that nobody designed for. A code is a link you cannot read, so an attacker can print a sticker and put it over a legitimate code, and the person scanning it has no way to tell. The defence is the one every phone now implements, which is to show the URL before opening it. That defence matters because the entire value of the format is that the payload is opaque to a human being.

That is a funny arc for a piece of technology. Invented for car parts, perfected with error correction borrowed from compact discs, standardised for free by a car company, and crowned thirty years later as the world's way of finding out what is for lunch. The barcode got there first with stripes, a check digit and a quiet zone, and the QR code got there second with a square, a mask and a finite field. Both of them are the same idea, which is that a machine can read what a person cannot, as long as someone was careful about what happens when the ink smudges.
