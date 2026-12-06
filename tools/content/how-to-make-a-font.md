<!-- chunk 4960.4e63b3149b16619b.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /fonts-and-vectors/how-to-make-a-font/hero.png | Font data for the letters Abc. | 2400x1194

Let's get this out of the way - I'm not a type designer. I've never made a typeface, it's way too much work. And this is coming from a guy writing a hundred thousand words about software.

On the face of it, a font is just a collection of vectors for each character and making a font is just the process of painstakingly drawing those vectors. But creating the actual glyphs is sort of the easy part, there's so much more to consider when you have to make those individual characters work with each other, at different sizes, cases and weights.

---

### What is a font?

Type designers are very sensitive about terminology so let's spend some time getting the lay of the land. In practice, people use the terms font and typeface interchangeably but a {{typeface|**typeface**}} is the family - Inter, in all its weights and styles - and a {{font|**font**}} is a specific instance: Inter Regular at 12pt, or Inter Bold Italic.

From a technical perspective, a font file is a structured database made up of tables. Only one of the tables in this database contains the outline data for each {{glyph|glyph}}, which is what we typically think of as the font.

::fig /diagrams/how-to-make-a-font/tables.png | A font file is a database of tables |

::fig /fonts-and-vectors/how-to-make-a-font/font-01.png | The structure of an OpenType font file. | 2400x792

The other tables contain all the stuff that actually makes the font render correctly, like spacing metrics that define how much room each character takes up, {{kerning|kerning}} tables that adjust spacing for specific letter pairs, {{hinting|hinting}} instructions for rendering at small sizes, and metadata like the font's name, license, and supported languages.

The format of this container has evolved significantly over the decades. In the early days of digital type, Adobe created **PostScript Type 1** fonts in 1984. These used cubic [Bézier curves](/chapters/drawing-curves) to describe glyph outlines and became the professional print standard. But they were limited - each font file could only hold 256 glyphs (not nearly enough for many languages) and required two separate files to work.

::fig /fonts-and-vectors/how-to-make-a-font/font-02.png | Glyph data for 'R' using cubic Bézier curves. | 2400x962

Apple responded in the late 1980s with **TrueType**, which used quadratic {{bezier-curve|Bézier curves}} instead. Quadratic curves are simpler (three control points instead of four) but require more points to achieve the same shapes. TrueType's big advantage was its built-in hinting system, which gave type designers precise control over how glyphs snapped to the pixel grid at small sizes. Microsoft adopted TrueType for Windows, and it quickly became ubiquitous.

::fig /diagrams/how-to-make-a-font/formats.png | Decades of formats, one container |

::fig /fonts-and-vectors/how-to-make-a-font/font-03.png | Glyph data for 'R' using quadratic Bézier curves. | 2400x962

In the late 1990s, Microsoft and Adobe joined forces to create **OpenType** - a unified format that could contain either TrueType or PostScript outlines. OpenType was a massive step forward: it supports up to 65,536 glyphs per font (enough for full {{unicode|Unicode}} coverage across dozens of languages), and it introduced layout tables that enable advanced typographic features like {{ligature|ligatures}}, small caps, stylistic alternates, and contextual substitutions, all embedded directly in the font file.

The most recent evolution is {{variable-font|**variable fonts**}}, which pack an entire design space into a single file. Instead of shipping separate files for Light, Regular, Medium, Bold, and Black, a variable font defines one or more axes - weight, width, slant, optical size - and {{interpolation|interpolates}} between master designs at runtime. You can request any point along those axes, not just the predefined stops. This is a huge win for the web, where loading five separate font files for different weights means five separate network requests.

::fig /fonts-and-vectors/how-to-make-a-font/font-04.png | Variable fonts can be interpolated between any of the weights. | 2400x786

If we dig into the contents of an OpenType font file we can get a sense for just how complex a font is. First we have the glyph tables which have a different format depending on the flavor of font, either TrueType (`.ttf`) or vanilla OpenType (`.otf`).

TrueType-flavored fonts use `glyf` and `loca` tables. The `glyf` data is a series of points that describe the shape of the glyph using quadratic Bézier curves. Each point has two parameters: an `x,y` position and a flag that indicates if the point is on a curve or if it's a control point.

::fig /fonts-and-vectors/how-to-make-a-font/font-05.png | TrueType uses a quadratic Bézier format that can fill in missing anchor points between control points. | 2400x660

This format is kind of clever. If there are two consecutive on-curve points, that's a straight line. If we have an on-curve → off-curve → on-curve sequence, it forms a quadratic Bézier segment, where the off-curve point is the control point. If there are two consecutive off-curve points, the {{rasterization|rasterizer}} inserts a virtual on-curve point halfway between them, which allows us to construct the Bézier segment without explicitly storing every anchor point.

::fig /diagrams/how-to-make-a-font/ttpoints.png | TrueType on- and off-curve points |

The `loca` table simply stores the byte offsets for each glyph so the system knows exactly where one glyph ends and another begins.

::fig /diagrams/how-to-make-a-font/loca.png | loca and glyf |

::fig /fonts-and-vectors/how-to-make-a-font/font-06.png | The LOCA table stores byte offsets for each character. | 2400x560

OpenType-flavored fonts use either a `CFF` or `CFF2` table to store the glyph data. Instead of storing points, a glyph is described by a sequence of drawing operators such as `rmoveto`, `rlineto` or `rrcurveto`. These operators use numbers from a stack to move the draw point the correct amount, very similar to the SVG path data format. Because the numbers are relative, they are smaller and more easily compressed.

::fig /fonts-and-vectors/how-to-make-a-font/font-07.png | OpenType flavor glyphs use drawing instructions very similar to SVG paths. | 2400x1032

The `CFF2` format is a modern version of this designed for variable fonts, which adds offsets for the base characters depending on the weight, width or optical size. When the system draws a variable glyph it processes the base points and then adds offsets from these tables based on the current settings.

::fig /fonts-and-vectors/how-to-make-a-font/font-08.png | Variable fonts store offsets from the base which can be used to interpolate at any point between them. | 2400x1036

The glyph data is translated to actual characters using a `cmap` table which maps them to Unicode character codes. When you type an A your computer recognizes that as `U+0041` and looks up the glyph for that character code in the font file.

::fig /diagrams/how-to-make-a-font/cmapflow.png | cmap: code point to glyph ID |

::fig /fonts-and-vectors/how-to-make-a-font/font-09.png | The CMAP table stores a mapping between Unicode code points and the font's internal glyph IDs. | 2400x836

The `head` table is a header that contains metadata like the version, global bounding box and the grid scale in Units Per em (UPM). The UPM defines how many font units correspond to one {{em-square|em square}} in the font's design space and allows the renderer to scale the glyphs correctly for different sizes. Typically, this value is 1000 for CFF fonts or 1024 for TrueType fonts.

::fig /fonts-and-vectors/how-to-make-a-font/font-10.png | The HEAD table defines the unit system for the Em square. | 2400x992

Next we have the `hhea` table which is a header that stores the global metrics for the horizontal languages (ltr and rtl). This stores stuff like the maximum {{ascender|ascender}} and {{descender|descender}} heights and recommended {{leading|leading}} distances as well as the Max Advance Width, which is the widest glyph in the file. There's an optional vertical version of this table, `vhea`.

::fig /fonts-and-vectors/how-to-make-a-font/font-11.png | The HHEA table defines the necessary global heights and widths. | 2400x992

We also have a `hmtx` table (`vmtx` for vertical languages) that stores all the specific per-letter spacing data. They define three critical spatial zones mapped to every single glyph in the font: Advance Width / Height, Left Side Bearing (LSB) and Right Side Bearing (RSB).

::fig /fonts-and-vectors/how-to-make-a-font/font-12.png | Every glyph has its own width and sidebearings. | 2400x1092

The {{advance-width|Advance Width}} is basically like the bounding box for each letter and is pretty crucial for the system to allocate space accurately when constructing a {{text-run|text run}}.
The LSB is the amount of left padding in the bounding box and RSB is the right padding, which is usually calculated using the width and the LSB.

::fig /diagrams/how-to-make-a-font/sidebearings.png | Advance width and side bearings |

There are a few other tables that store the memory requirement for the font (`maxp`) and the textual information related to the font (`name`), but the last really important table is the `OS/2` table. Its name originally comes from the OS/2 operating system from the late 1980s but today it's used for storing all the information a given operating system or application needs to render the font.

This is where the font weight and width ranges are stored as well as the family style (e.g., Serif, Sans-Serif, Script, Monospace). It also contains the optical alignment information the renderers need to align the text, the {{x-height|x-height}} and {{cap-height|cap height}}.

More importantly, this table contains a bunch of cross-platform metrics for the font. Because different platforms have different ways of rendering a font they can draw different clipping boundaries. This table has some platform-specific metrics to make that work on Windows, macOS and the web consistently. It also contains the `cmap` table we spoke about earlier.

### Text shaping

When your computer lays out some text it goes through a bunch of steps that we generally call {{text-shaping|text shaping}}.

::fig /diagrams/how-to-make-a-font/shapingflow.png | Text shaping: from characters to positioned glyphs |

::fig /fonts-and-vectors/how-to-make-a-font/shaping-01.png | The process of text shaping. | 2400x764

Before any actual glyphs are rendered, your computer needs to know how to lay out the text by dividing it up into chunks called *runs*. A single run is a segment of text that shares the same font, size, color and language. If anything changes, like an italicized word in a sentence, the run ends and a new run is started.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-02.png | Text is segmented into runs which group together chunks with the exact same properties. | 2400x796

Characters are generally classifiable into *strong* and *weak*. A strong character is one that strongly belongs to a specific alphabet, like Latin "A" or Greek "Δ", and they tell the renderer what language it belongs to. Weak characters are things like spaces, numbers, and punctuation (like "?" or " "). They don't belong to any specific language and so they don't cause a run to be stopped.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-03.png | A character strongly associated with a language can cause a new run to be created but weak characters don't. | 2400x796

These runs are important because the computer treats them as completely isolated from each other. If a Greek letter is in Run #1 and a Latin letter is in Run #2, the computer cannot create smooth spacing (kerning) between them, because it refuses to look across the border of a run.

::fig /diagrams/how-to-make-a-font/bidi.png | Text runs |

After the text has been divided into these runs, each run goes through a 4-step process.
The first step is the dictionary lookup, where it takes the Unicode value for A `U+0041` and uses the `cmap` table to get a Glyph ID for that character.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-04.png | The CMAP table holds the mapping from Unicode code points to the font's internal ID structure. | 2400x670

It then takes that ID and checks the `GSUB` table to see if it needs to make any substitutions to that character based on context. For example, if you type the letters "f" and "i" next to each other, this step automatically swaps those two individual boxes for a single, beautifully merged "fi" ligature box.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-05.png | The GSUB table stores instances where we can replace a series of glyphs with a single glyph, known as ligatures. | 2400x878

After that, it needs to apply any specific spacing rules for pairs of letters using the `GPOS` table. If it sees a capital T next to a lowercase "o", the `GPOS` table tells it to slide the "o" leftward so it sits snugly underneath the crossbar of the "T". This is context-aware kerning for letter pairs.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-06.png | The GPOS table stores kerning pairs, among other things. | 2400x790

Up until this point, the computer has actually just been moving invisible, empty geometric boxes around but the final step is to actually render the glyphs in those boxes by fetching the data associated with each ID and drawing it at the selected scale. Remember that each glyph has a specific set of {{sidebearing|sidebearings}} that place it in this box.

::fig /fonts-and-vectors/how-to-make-a-font/shaping-07.png | Each glyph ID points to a set of glyph data used to render the character. | 2400x762

When you use a variable font all that happens is the weight is determined at the beginning of this process, before the text is sliced into runs, basically selecting that weight as the font.

This whole process is quite similar to the way HTML and CSS are laid out by your browser. The Unicode text is the raw HTML content, the font selection and colors are the CSS styling, and the 4-step process is the browser building the layout blocks and painting them onto your screen.

### Font hinting

Earlier I mentioned that TrueType's big advantage was its built-in hinting system and now we know enough to explain what that actually means. Our glyphs are drawn on a grid of ~1000 units but when text is rendered at small sizes, that entire coordinate system gets squeezed into a handful of pixels.

::fig /fonts-and-vectors/how-to-make-a-font/hinting-01.png | At lower resolutions our glyph starts to lose its shape. | 2400x966

At 11px, a stem that is 100 units wide works out to just over one pixel and it almost never lands cleanly on the pixel grid. One stem of an H might rasterize as a single crisp column of pixels while the other smears across two gray ones, making the letter look blurry and lopsided.

Hinting is a set of instructions stored in the font that distort the outlines at specific sizes so they snap to the pixel grid before being rasterized. The goal isn't to preserve the true shape of the letter, it's to betray it slightly in exchange for crispness - rounding stems to whole pixel widths, forcing both stems of an H to be identical, and keeping the x-height consistent across every letter on the line.

::fig /diagrams/how-to-make-a-font/hinting.png | Hinting: snapping outlines to the pixel grid |

::fig /fonts-and-vectors/how-to-make-a-font/hinting-02.png | Hinting manipulates the glyph information to to produce crisper text at low resolutions. | 2400x1046

The two flavors of font handle this very differently. TrueType hints are literally tiny programs, stored as bytecode in the `fpgm`, `prep` and `glyf` tables and executed by a little virtual machine inside the rasterizer. This gives the type designer control over every pixel at every size, and in the era of low-resolution CRTs that control really mattered - fonts like Verdana and Georgia were hand-hinted pixel by pixel, which is a big part of why they were so readable on the screens of the time.

::fig /diagrams/how-to-make-a-font/hintkinds.png | Two hinting philosophies |

::fig /fonts-and-vectors/how-to-make-a-font/hinting-03.png | Lowercase 'a' in Verdana at different sizes / resolutions. | 2400x1104

CFF-flavored fonts take a declarative approach instead. Rather than programming the exact result, the font just marks where the important features are - the positions and widths of the stems, plus a set of horizontal alignment zones called blue zones for the baseline, x-height and cap height - and leaves the actual grid-fitting decisions to the rasterizer.

Hinting matters a lot less than it used to. High-resolution displays mean stems are several pixels wide and anti-aliasing smooths over the rest, so macOS ignores most hinting entirely and just renders the faithful outline. Most fonts today are hinted automatically by the font editor or tools like ttfautohint, and hand-hinting has become something of a lost art.

## The language of type

Because type design is actually an incredibly old craft, it has its own language of terminology used to describe the various parts and properties of a typeface.
In fact, most of these names and concepts come from the physical medium we used long before computers needed to render letters.

The word font itself comes from the French *fondre*, "to melt/cast", and a font was originally a complete casting of a typeface in one particular size. Each letter was called a sort and they were stored in cases, with the capitals stored in the upper case and the other letters stored in the lower case because they were used more and it was closer.

::fig /diagrams/how-to-make-a-font/casting.png | A case of cast sorts |

::fig /fonts-and-vectors/how-to-make-a-font/language-01.png | A lot of type terminology comes from the physical origins of type setting. | 2400x1112

Typesetters would use thin strips of lead to space rows of letters apart, which is where we get the term leading to describe line spacing. Kerns were pieces of a letter that overhung the metal body to compensate for spacing and now we use kerning to describe the digital process of letter spacing.

::fig /diagrams/how-to-make-a-font/leading.png | Leading |

Anyway, there are a lot more terms that have very specific meanings in type design.

::fig /diagrams/how-to-make-a-font/anatomy.png | Anatomy of a letter |

### Sizing and proportions

Each glyph is designed against a reference square area called an *Em* and when we discussed the contents of the font file earlier, you'll remember that we set the unit scale (Units Per eM) for this area, typically at 1000. Everything we'll come to define is based on this coordinate system but we aren't limited to this area - glyphs can extend outside of the square.

::fig /diagrams/how-to-make-a-font/emsquare.png | The em square: a 1000 x 1000 unit canvas |

::fig /fonts-and-vectors/how-to-make-a-font/sizing-01.png | The em square sets the unit scale for drawing our letterforms. | 2400x962

## Vertical metrics

Now that we have a square to draw in, let's put some lines on it. Almost every Latin typeface is built around a handful of horizontal guides, and learning to see them changes how you look at text forever.

::fig /diagrams/how-to-make-a-font/vmetrics.png | The horizontal lines every Latin typeface is built on |

The most important is the **baseline**, the invisible line the letters sit on. In our coordinate system it's y = 0, and nearly everything is positioned relative to it. Above it comes the **x-height**, which is the height of a lowercase letter without any parts sticking up, like `x`, `v` or `z`. It's the single biggest factor in how large a typeface *feels*. Two fonts set at exactly the same point size can look dramatically different in size, simply because one has a taller x-height than the other. Fonts built for screens, like Inter or Verdana, tend to have large x-heights, because it makes small text easier to read.

Above that is the **cap height**, which is the height of the capital letters, and above that sits the **ascender** line, the top of letters like `b`, `d`, `h` and `l`. In many typefaces the ascenders are a little taller than the capitals, and it's a surprisingly good way to spot the font. Below the baseline we have the **descender**, which is how far letters like `g`, `p` and `y` hang down.

```
 ascender  ─────  b d h l
 cap height ───── B D H
 x-height  ─────  x v z  (lowercase body)
 baseline  ─────  ← everything sits here (y = 0)
 descender ─────  g p q y
```

On a 1000 unit em, a typical sans-serif might have a baseline at 0, an x-height of around 520, a cap height around 700, an ascender near 750 and a descender around -200. None of these numbers is law, but they have to be consistent across the entire font, and a lot of the early work is simply deciding them.

::fig /diagrams/how-to-make-a-font/xheightcmp.png | X-height varies between fonts |

## Overshoot

Here's where it gets interesting, because the numbers can't be followed religiously. If you draw an `H` and an `O` to exactly the same cap height, the `O` will look *smaller*. That's an optical illusion: a flat edge sits firmly on the guideline, whereas a round shape only touches it at a single point, and our eyes read that as falling short.

::fig /diagrams/how-to-make-a-font/overshoot.png | Overshoot: round letters must poke out to look equal |

To fix this, designers let round letters **overshoot**, poking a little above the cap height and below the baseline, typically by 10 to 15 units on a 1000 em. It's invisible to most readers, but it's the reason a well-made font looks even and a lazy one looks wobbly. The same goes for pointy letters like `A` and `V`, whose apexes overshoot as well, since a sharp point looks even smaller than a curve.

::fig /diagrams/how-to-make-a-font/overshoot2.png | The fix: a curve touches the line only at one point, so it goes past |

You'll find this all over type design. Optical corrections are everywhere because the goal isn't to be geometrically right, but to *look* right. A perfectly mathematical circle in a font looks wrong, and a good designer will push and pull it until it feels correct to the eye.

## Drawing a glyph

Let's get to the actual drawing. A glyph outline is a closed path, made of straight lines and Bézier curves, just like we saw in the chapters on [drawing curves](/chapters/drawing-curves) and [SVG](/chapters/scalable-vector-graphics). A letter like `O` needs two paths: an outer contour and an inner one. And here's where the winding order matters, which you may remember from fill rules. In a PostScript-flavoured font the outer contour runs counter-clockwise and the inner (the counter) runs clockwise, so the fill rule can tell inside from outside. TrueType flips that convention. Get it wrong and your letter fills in its own hole.

If you've used a vector tool like Figma or Illustrator you'll feel at home, but there are a handful of rules that type designers follow which you wouldn't normally care about:

::fig /diagrams/how-to-make-a-font/winding.png | Contour direction |

**Put points at the extremes.** Every curve should have an on-curve point at its horizontal and vertical extremes: the very top, bottom, left and right of any bend. This isn't aesthetic, it's practical. Rasterisers, hinting engines and tools all find the bounding box and the key features of a shape by looking at those points, and it makes curves much easier to edit and to interpolate between weights.

::fig /diagrams/how-to-make-a-font/extremes.png | Drawing an O: on-curve points at the extremes, handles straight |

**Use as few points as you can.** An outline that looks smooth can still hide a dozen unnecessary points, and each one is a place for a lump to sneak in. Fewer points means smoother curves, smaller files, and cleaner interpolation between masters.

::fig /diagrams/how-to-make-a-font/fewpoints.png | As few points as you can |

**Keep handles horizontal or vertical at extremes.** The control handles of a point at an extreme should point exactly along the axis. Otherwise the curve is no longer at an extreme there, and the bounding box and rendering get subtly wrong.

**Smooth where it should be smooth.** Where two curves join and you want a smooth transition, the handles on either side of the point must be in a straight line, so the tangent doesn't change direction. If they don't line up, you get a tiny kink, and on a large display it'll look like a flaw in the glass.

::fig /diagrams/how-to-make-a-font/smoothjoin.png | Smooth where it should be smooth: collinear handles |

Then there's the matter of curve type. As we saw earlier, a PostScript font uses cubic Béziers while a TrueType font uses quadratics. Most designers draw in cubic curves, since you can describe a circular arc with just two segments per quadrant, and the tools are built around them. When you export a TrueType font, the software converts each cubic into a handful of quadratics, which is why TTF files typically have more points than OTF files. A cubic can't be represented exactly by a quadratic, so the converter approximates it with a few small ones, within a tolerance of about a unit.

::fig /diagrams/how-to-make-a-font/cubicquad.png | Cubic vs quadratic curves |

## Stems, contrast and rhythm

Draw every letter alone and you'll end up with a set of unrelated shapes. A typeface has to look like a *family*, and what ties the letters together is rhythm: repeated details that your eye picks up on without ever being told to.

Look at the vertical strokes, called **stems**, in `n`, `m`, `h`, `i` and `l`. In a good font they have the same thickness, and so do the horizontal strokes, though not the same as the verticals. In most typefaces the horizontals are a little thinner than the verticals, because crossing strokes would otherwise look too heavy. This difference is called **contrast**, and it comes from the pen: a broad-nibbed pen held at an angle makes thick strokes in one direction and thin ones in the other. Even when a font's shapes are fully digital, the contrast pattern tends to follow the logic of a pen.

::fig /diagrams/how-to-make-a-font/stems.png | Stems: the same thickness across n, m, h, i, l |

::fig /diagrams/how-to-make-a-font/contrast.png | Contrast: thick and thin strokes (optionally with serifs) |

Then there are the little details. **Serifs** are the small strokes at the ends of the letters in fonts like Times, and **terminals** are the way a stroke ends: cut straight, slanted, rounded or flared. Whether the curves of `n` and `h` leave their stem at the top, the shape of the bowl in `a`, and the tail of the `y` all repeat across the alphabet, and a designer's main job is to make them agree.

::fig /diagrams/how-to-make-a-font/serifterm.png | The small details: serifs and terminals |

A trick I really like is that you can test your rhythm using just a handful of letters. Designers start with the word *hamburgefonstiv* (or the variant *adhesion*) because it contains the main shapes: round, straight and diagonal, ascenders and descenders. If those few letters work together, the rest of the alphabet follows from them. It's like seeding a model with the minimum viable DNA.

::fig /diagrams/how-to-make-a-font/hamburg.png | Test the rhythm with a handful of letters |

## Spacing

You can draw perfect letters and still end up with a terrible font, because most of the quality of type comes from the *space* between letters and not the letters themselves. Typographers say that you're really designing the white, and the black comes along for the ride.

Remember the `hmtx` table, which stores an advance width and a left side bearing for every glyph. Those numbers are the whole story. The **side bearings** are the gaps to the left and right of the outline within its advance width. When the text is set, each glyph is placed one after another, the pen moving by the advance width each time, so the bearings *are* the spacing.

::fig /diagrams/how-to-make-a-font/bearings.png | Spacing: advance width = LSB + glyph + RSB |

The goal is an even **rhythm of white** across a line of text. This is harder than it sounds, because the area between two letters depends on their shapes. Two straight stems side by side (`ll`) have a big, boxy gap between them, while a round letter next to a straight one (`ol`) needs to be tucked in closer, since there's so much open space around the curve. A `T` next to an `o` looks very loose, because the empty space under the crossbar adds to the gap.

::fig /diagrams/how-to-make-a-font/whitespace.png | Even rhythm of white |

So the usual approach is to set the spacing for the simplest letters first. Designers start with `n` and `o`, getting the stem-to-stem gap right, which sets the rhythm of the whole font. Then every other letter is spaced relative to those. Straight-sided letters like `h`, `m` and `u` take their side bearing from the `n`, while round ones take theirs from the `o`. In the process you get a tidy system where changing one letter's bearing is a decision about the entire family, not a one-off.

::fig /diagrams/how-to-make-a-font/spaceorder.png | Space the simple letters first, then derive the rest |

Of course there are exceptions. Letters with diagonal or open shapes, like `v`, `w`, `y`, `A` and `T`, always cause trouble, since their open space can't be counted the same way. Those get tuned by eye, which brings us to the part of the job that type designers either love or hate.

## Kerning

Even with perfect side bearings, certain pairs of letters are going to look wrong when placed next to each other. Consider `AV`. The slanted strokes of the two letters leave a big triangular gap above and below, which makes it look like there's a hole in the word. The solution is to pull the two letters closer together than their advance widths dictate, so the corner of the `V` tucks into the space of the `A`. That's **kerning**.

::fig /diagrams/how-to-make-a-font/kernav.png | Kerning: pairs that look wrong even with perfect sidebearings |

The kerning data lives in the `GPOS` table as a list of **pairs**, with an adjustment value for each: `A V -80`, `T o -60`, `L T -90`. A negative number pulls the pair together, and a positive number pushes it apart. The text shaper, which we met earlier, applies these during the positioning step.

The obvious catch is that the number of possible pairs is enormous. A font with 200 letters has 40,000 possible combinations, and nobody is going to hand-tune each one. Instead, designers use **kerning classes**, grouping letters with a similar shape on the relevant side. All the round letters on the left side of a pair, `o c e d q`, are one class, and so are the ones with a diagonal, `v w y`. You then kern the *classes* against each other, so that a single rule handles dozens of pairs. A good Latin font may have a few thousand class pairs, covering hundreds of thousands of combinations.

::fig /diagrams/how-to-make-a-font/kernpairs.png | Kerning pairs explode quadratically |

Kerning is deeply tedious, and there's a lovely story that goes with it. Kerning a professional font by hand can take weeks, and even then you're never done. Foundries now use software that looks at the shapes and proposes spacing, which a human then tidies up. There's even a game called *Kern Type* where you drag letters around to see how well your eye does.

::fig /diagrams/how-to-make-a-font/kernclass.png | Class kerning: one rule for a whole family of shapes |

It's worth knowing that the same result can come from different places. Older software only supported the basic `kern` feature, while modern text shapers apply kerning from `GPOS`. If you're making a font for the web, you want the `GPOS` version.

## OpenType features

Remember how the shaping step looks up the `GSUB` table to substitute glyphs? This is where a font stops being a lookup table and starts being a small program. **OpenType features** are named bundles of substitution and positioning rules that the software can switch on or off, and they're the secret of how a single font can do so much.

The simplest are **ligatures**. In many fonts the letter pair `fi` would collide, with the dot of the `i` bumping into the hook of the `f`. The designer draws a single combined glyph, and a `liga` rule tells the shaper to swap the pair for it. The Unicode text still contains two characters, `f` and `i`, but the screen shows one shape. Programmers' fonts such as Fira Code and JetBrains Mono take this much further, turning `=>` and `!=` into neat arrows and symbols without changing the underlying characters, a feature that people either adore or find infuriating.

::fig /diagrams/how-to-make-a-font/ligatures.png | Ligatures: GSUB swaps a colliding pair for one drawn glyph |

Other features have the same shape:

::fig /diagrams/how-to-make-a-font/features.png | OpenType features: lookups in GSUB and GPOS |

::fig /diagrams/how-to-make-a-font/featuresample.png | OpenType features, before and after |

- `smcp` swaps lowercase letters for **small capitals**.

- `onum` and `lnum` choose between old-style and lining figures, and `tnum` and `pnum` between tabular (fixed-width) and proportional numbers. Tabular numbers are essential in a spreadsheet, so the columns of digits line up.

- `frac` turns `1/2` into a proper fraction.

- `ss01` through `ss20` are stylistic sets, which let a designer offer alternates like a single-storey `a` or a slashed zero.

- `calt` is for **contextual alternates**, where a glyph changes depending on the letters around it. Script fonts use this heavily so that joined handwriting connects naturally.

Each of these is a **lookup**: a rule that says "if you see this sequence of glyphs, replace it with that glyph," optionally limited to certain contexts. Designers write these rules in a text-based language called *feature code*, which looks a bit like a tiny programming language:

::fig /diagrams/how-to-make-a-font/lookup.png | Every feature is a lookup |

```
feature liga {
    sub f i by f_i;
    sub f l by f_l;
} liga;

feature kern {
    pos A V -80;
    pos T o -60;
} kern;
```

The font compiler turns that into the binary `GSUB` and `GPOS` tables. In scripts like Arabic and Devanagari, this machinery isn't optional. Letters in Arabic change shape depending on whether they're at the start, middle or end of a word, and Indic scripts stack and reorder consonants. For those scripts, the features *are* the font, and getting them right takes enormous expertise.

## Building a variable font

Variable fonts are where all of this goes from craft to cleverness. As we said earlier, a variable font stores a whole design space in one file. Here's how a designer builds one.

You start by drawing **masters**: complete, fully drawn versions of the font at the extremes of each axis. For a font that varies in weight, that's a Thin master and a Black master. The crucial rule is **compatibility**: every glyph in every master must have exactly the same number of points, in the same order, with the same types. The `O` in Thin and the `O` in Black are the same shape with the same structure, just with the points in different positions.

::fig /diagrams/how-to-make-a-font/masters.png | Variable fonts: draw the masters, interpolate the rest |

That's the reason all those rules about minimal points and clean extremes matter so much. If the structure doesn't match, the interpolation breaks, and the letter turns into a tangle halfway between.

::fig /diagrams/how-to-make-a-font/incompat.png | Incompatible masters: the interpolation falls apart |

With compatible masters, the software can calculate any in-between weight by simple linear interpolation. If a point is at x = 100 in Thin and x = 180 in Black, then at a weight 25% of the way along, it's at x = 120. Multiply that across every point of every glyph, and you get a continuous range from one file. It's a very pleasing use of the maths we learned: the font is just a big pile of coordinates, and "weight" is a blend factor.

::fig /diagrams/how-to-make-a-font/interp.png | Linear interpolation: one point, two masters |

The data stored in the file is mostly the *differences* from a default master, in the `gvar` table for TrueType outlines or in the CFF2 blend operators for PostScript ones, which is why a variable font with a dozen weights is often smaller than two static fonts. Add a second axis, like width, and the masters form a square of four corners. Add a third, and you've got a cube. The number of masters doubles with each axis, which is why the design space for a complicated family can get large very fast.

::fig /diagrams/how-to-make-a-font/gvar.png | What the file stores: a default master + deltas |

You can also add **intermediate masters** along the way for the places where straight interpolation looks wrong. A letter might need extra care at its mid-weight, because stroke thickness doesn't change linearly with the perceived weight. And designers can use **rules** that switch in alternate glyphs part of the way along an axis, such as the way some fonts change the form of a letter only above a certain weight.

::fig /diagrams/how-to-make-a-font/intermediate.png | Intermediate masters |

::fig /diagrams/how-to-make-a-font/designspace.png | Two-axis design space |

## From drawing to font file

When you've drawn your glyphs, you need to turn them into something a computer can use. Most designers work in dedicated applications like Glyphs, FontLab or RoboFont, and increasingly in open-source setups where the font is described as plain text and built by a script.

The typical pipeline looks like this:

::fig /diagrams/how-to-make-a-font/pipeline.png | From drawing to font file |

1. **Source files.** The designer saves their masters, in a format like `.glyphs`, `.ufo` (the Unified Font Object, an open folder of XML files), or `.designspace`, which describes the axes and masters of a variable font.

2. **Compile.** A tool such as `fontmake` converts the sources into a binary font, building the tables we looked at earlier: the outlines, `cmap`, `hmtx`, `GSUB`, `GPOS` and the rest. It converts cubic curves to quadratics for TrueType output, and merges the masters into the variable tables.

3. **Check.** Linters like *Font Bakery* run hundreds of checks, looking for things like missing glyphs, overlapping contours, bad metrics, wrong names, and licence information.

4. **Hint.** For the screens that still need it, the font is auto-hinted. As we discussed, for most modern fonts this can be fully automatic, by tools like `ttfautohint`.

5. **Package.** The final file may be compressed into `woff2` for the web, which applies a specialised transformation and Brotli compression to squeeze a font down to around a third of its size.

::fig /diagrams/how-to-make-a-font/woff2.png | Web font packaging |

Overlapping contours deserve a special mention. Designers often build a letter from several overlapping shapes, a stem and a bowl say, because it's quicker and easier to edit. But for output, those overlaps need to be merged into a single clean outline, using the same boolean operations we looked at earlier in the book. Some rasterisers fill overlaps incorrectly when the winding rule isn't what they expect, and leave holes where shapes cross. So the final build removes the overlaps, unless it's a variable font, where they're deliberately kept and flagged for the renderer, since merging them would break interpolation.

::fig /diagrams/how-to-make-a-font/overlap.png | Removing overlaps |

## Testing

::fig /diagrams/how-to-make-a-font/testing.png | Testing: specimen text, stress words, every size |

Once the file is made, the hard part begins: seeing how it *actually* looks. A font that's lovely at 200 point on your designer's screen might be a disaster at 12 pixels in a Windows browser.

Type designers test relentlessly, and in as many places as possible: on different operating systems, different browsers, a range of sizes, and on a mixture of screen densities. They set long passages of real text, since individual letters can look fine and still fail at rhythm. They look for the things that are almost never obvious from isolated glyphs: spacing that jumps, colour that goes patchy (a typesetter's word for how evenly dark a block of text looks), and combinations that collide.

There's also the question of *coverage*. A font with just the 26 letters of English isn't much use to someone writing in Polish, Vietnamese or Turkish. Each language needs its own set of accented letters, and each accent has to be placed carefully: a stacked tone mark in Vietnamese needs to sit above a capital letter without colliding with the line above. Designers handle that with **anchors**, marking attachment points on each base glyph and on each accent, and the shaper uses the `mark` and `mkmk` features to position the accents wherever they're needed. It means you only need to draw an accent once, and it'll attach itself to every letter it should.

::fig /diagrams/how-to-make-a-font/coverage.png | Coverage across scripts |

Which is why the real work of a font is vastly bigger than the alphabet. A modern, widely useful typeface can contain thousands of glyphs: several sets of numerals, hundreds of accented forms, punctuation for dozens of languages, arrows, currency symbols and alternates, all spaced, kerned and tested against each other. A serious family can take a team of designers years.

## So what is a font?

::fig /diagrams/how-to-make-a-font/recap.png | So what is a font? |

At the start I said a font is just a collection of vectors for each character, and that's technically right. But by now we can see why that's like saying a film is just a collection of photographs. The vectors are the raw material. What makes a font work is everything around them: the careful decisions about proportion and overshoot; the white space between the letters and the thousands of pairs adjusted to fix it; the substitution rules that rewrite your text on the fly; the masters that interpolate smoothly into a hundred weights; and a tangle of tables that let a dozen different pieces of software, written by different people over forty years, agree on how your words should look.

It's some of the most underappreciated engineering you'll ever use. Every time you read a sentence on a screen, thousands of tiny decisions made by someone you'll never meet are quietly doing their job, and the best result of all that work is that you don't notice any of it.
