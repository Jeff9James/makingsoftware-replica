<!-- chunk 4960.4e63b3149b16619b.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /fonts-and-vectors/how-to-make-a-font/hero.png | Font data for the letters Abc. | 2400x1194

Let's get this out of the way - I'm not a type designer. I've never made a typeface, it's way too much work. And this is coming from a guy writing a hundred thousand words about software.

On the face of it, a font is just a collection of vectors for each character and making a font is just the process of painstakingly drawing those vectors. But creating the actual glyphs is sort of the easy part, there's so much more to consider when you have to make those individual characters work with each other, at different sizes, cases and weights.

---

### What is a font?

Type designers are very sensitive about terminology so let's spend some time getting the lay of the land. In practice, people use the terms font and typeface interchangeably but a {{typeface|**typeface**}} is the family - Inter, in all its weights and styles - and a {{font|**font**}} is a specific instance: Inter Regular at 12pt, or Inter Bold Italic.

From a technical perspective, a font file is a structured database made up of tables. Only one of the tables in this database contains the outline data for each {{glyph|glyph}}, which is what we typically think of as the font.

::fig /fonts-and-vectors/how-to-make-a-font/font-01.png | The structure of an OpenType font file. | 2400x792

The other tables contain all the stuff that actually makes the font render correctly, like spacing metrics that define how much room each character takes up, {{kerning|kerning}} tables that adjust spacing for specific letter pairs, {{hinting|hinting}} instructions for rendering at small sizes, and metadata like the font's name, license, and supported languages.

The format of this container has evolved significantly over the decades. In the early days of digital type, Adobe created **PostScript Type 1** fonts in 1984. These used cubic [Bézier curves](/chapters/drawing-curves) to describe glyph outlines and became the professional print standard. But they were limited - each font file could only hold 256 glyphs (not nearly enough for many languages) and required two separate files to work.

::fig /fonts-and-vectors/how-to-make-a-font/font-02.png | Glyph data for 'R' using cubic Bézier curves. | 2400x962

Apple responded in the late 1980s with **TrueType**, which used quadratic {{bezier-curve|Bézier curves}} instead. Quadratic curves are simpler (three control points instead of four) but require more points to achieve the same shapes. TrueType's big advantage was its built-in hinting system, which gave type designers precise control over how glyphs snapped to the pixel grid at small sizes. Microsoft adopted TrueType for Windows, and it quickly became ubiquitous.

::fig /fonts-and-vectors/how-to-make-a-font/font-03.png | Glyph data for 'R' using quadratic Bézier curves. | 2400x962

In the late 1990s, Microsoft and Adobe joined forces to create **OpenType** - a unified format that could contain either TrueType or PostScript outlines. OpenType was a massive step forward: it supports up to 65,536 glyphs per font (enough for full {{unicode|Unicode}} coverage across dozens of languages), and it introduced layout tables that enable advanced typographic features like {{ligature|ligatures}}, small caps, stylistic alternates, and contextual substitutions, all embedded directly in the font file.

The most recent evolution is {{variable-font|**variable fonts**}}, which pack an entire design space into a single file. Instead of shipping separate files for Light, Regular, Medium, Bold, and Black, a variable font defines one or more axes - weight, width, slant, optical size - and {{interpolation|interpolates}} between master designs at runtime. You can request any point along those axes, not just the predefined stops. This is a huge win for the web, where loading five separate font files for different weights means five separate network requests.

::fig /fonts-and-vectors/how-to-make-a-font/font-04.png | Variable fonts can be interpolated between any of the weights. | 2400x786

If we dig into the contents of an OpenType font file we can get a sense for just how complex a font is. First we have the glyph tables which have a different format depending on the flavor of font, either TrueType (`.ttf`) or vanilla OpenType (`.otf`).

TrueType-flavored fonts use `glyf` and `loca` tables. The `glyf` data is a series of points that describe the shape of the glyph using quadratic Bézier curves. Each point has two parameters: an `x,y` position and a flag that indicates if the point is on a curve or if it's a control point.

::fig /fonts-and-vectors/how-to-make-a-font/font-05.png | TrueType uses a quadratic Bézier format that can fill in missing anchor points between control points. | 2400x660

This format is kind of clever. If there are two consecutive on-curve points, that's a straight line. If we have an on-curve → off-curve → on-curve sequence, it forms a quadratic Bézier segment, where the off-curve point is the control point. If there are two consecutive off-curve points, the {{rasterization|rasterizer}} inserts a virtual on-curve point halfway between them, which allows us to construct the Bézier segment without explicitly storing every anchor point.

The `loca` table simply stores the byte offsets for each glyph so the system knows exactly where one glyph ends and another begins.

::fig /fonts-and-vectors/how-to-make-a-font/font-06.png | The LOCA table stores byte offsets for each character. | 2400x560

OpenType-flavored fonts use either a `CFF` or `CFF2` table to store the glyph data. Instead of storing points, a glyph is described by a sequence of drawing operators such as `rmoveto`, `rlineto` or `rrcurveto`. These operators use numbers from a stack to move the draw point the correct amount, very similar to the SVG path data format. Because the numbers are relative, they are smaller and more easily compressed.

::fig /fonts-and-vectors/how-to-make-a-font/font-07.png | OpenType flavor glyphs use drawing instructions very similar to SVG paths. | 2400x1032

The `CFF2` format is a modern version of this designed for variable fonts, which adds offsets for the base characters depending on the weight, width or optical size. When the system draws a variable glyph it processes the base points and then adds offsets from these tables based on the current settings.

::fig /fonts-and-vectors/how-to-make-a-font/font-08.png | Variable fonts store offsets from the base which can be used to interpolate at any point between them. | 2400x1036

The glyph data is translated to actual characters using a `cmap` table which maps them to Unicode character codes. When you type an A your computer recognizes that as `U+0041` and looks up the glyph for that character code in the font file.

::fig /fonts-and-vectors/how-to-make-a-font/font-09.png | The CMAP table stores a mapping between Unicode code points and the font's internal glyph IDs. | 2400x836

The `head` table is a header that contains metadata like the version, global bounding box and the grid scale in Units Per em (UPM). The UPM defines how many font units correspond to one {{em-square|em square}} in the font's design space and allows the renderer to scale the glyphs correctly for different sizes. Typically, this value is 1000 for CFF fonts or 1024 for TrueType fonts.

::fig /fonts-and-vectors/how-to-make-a-font/font-10.png | The HEAD table defines the unit system for the Em square. | 2400x992

Next we have the `hhea` table which is a header that stores the global metrics for the horizontal languages (ltr and rtl). This stores stuff like the maximum {{ascender|ascender}} and {{descender|descender}} heights and recommended {{leading|leading}} distances as well as the Max Advance Width, which is the widest glyph in the file. There's an optional vertical version of this table, `vhea`.

::fig /fonts-and-vectors/how-to-make-a-font/font-11.png | The HHEA table defines the necessary global heights and widths. | 2400x992

We also have a `hmtx` table (`vmtx` for vertical languages) that stores all the specific per-letter spacing data. They define three critical spatial zones mapped to every single glyph in the font: Advance Width / Height, Left Side Bearing (LSB) and Right Side Bearing (RSB).

::fig /fonts-and-vectors/how-to-make-a-font/font-12.png | Every glyph has its own width and sidebearings. | 2400x1092

The {{advance-width|Advance Width}} is basically like the bounding box for each letter and is pretty crucial for the system to allocate space accurately when constructing a {{text-run|text run}}.
The LSB is the amount of left padding in the bounding box and RSB is the right padding, which is usually calculated using the width and the LSB.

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

::fig /fonts-and-vectors/how-to-make-a-font/hinting-02.png | Hinting manipulates the glyph information to to produce crisper text at low resolutions. | 2400x1046

The two flavors of font handle this very differently. TrueType hints are literally tiny programs, stored as bytecode in the `fpgm`, `prep` and `glyf` tables and executed by a little virtual machine inside the rasterizer. This gives the type designer control over every pixel at every size, and in the era of low-resolution CRTs that control really mattered - fonts like Verdana and Georgia were hand-hinted pixel by pixel, which is a big part of why they were so readable on the screens of the time.

::fig /fonts-and-vectors/how-to-make-a-font/hinting-03.png | Lowercase 'a' in Verdana at different sizes / resolutions. | 2400x1104

CFF-flavored fonts take a declarative approach instead. Rather than programming the exact result, the font just marks where the important features are - the positions and widths of the stems, plus a set of horizontal alignment zones called blue zones for the baseline, x-height and cap height - and leaves the actual grid-fitting decisions to the rasterizer.

Hinting matters a lot less than it used to. High-resolution displays mean stems are several pixels wide and anti-aliasing smooths over the rest, so macOS ignores most hinting entirely and just renders the faithful outline. Most fonts today are hinted automatically by the font editor or tools like ttfautohint, and hand-hinting has become something of a lost art.

## The language of type

Because type design is actually an incredibly old craft, it has its own language of terminology used to describe the various parts and properties of a typeface.
In fact, most of these names and concepts come from the physical medium we used long before computers needed to render letters.

The word font itself comes from the French *fondre*, "to melt/cast", and a font was originally a complete casting of a typeface in one particular size. Each letter was called a sort and they were stored in cases, with the capitals stored in the upper case and the other letters stored in the lower case because they were used more and it was closer.

::fig /fonts-and-vectors/how-to-make-a-font/language-01.png | A lot of type terminology comes from the physical origins of type setting. | 2400x1112

Typesetters would use thin strips of lead to space rows of letters apart, which is where we get the term leading to describe line spacing. Kerns were pieces of a letter that overhung the metal body to compensate for spacing and now we use kerning to describe the digital process of letter spacing.

Anyway, there are a lot more terms that have very specific meanings in type design.

### Sizing and proportions

Each glyph is designed against a reference square area called an *Em* and when we discussed the contents of the font file earlier, you'll remember that we set the unit scale (Units Per eM) for this area, typically at 1000. Everything we'll come to define is based on this coordinate system but we aren't limited to this area - glyphs can extend outside of the square.

## The em square

Everything in a font is measured against a reference square called the em, and the font file sets how many units that square contains. A thousand units per em is the common choice, which means the coordinate system of the design lives on a grid of a thousand by a thousand with the baseline near the bottom. Glyphs may extend outside the square, and many do, because a lowercase f with a tall ascender or a swash capital will overhang the box without breaking anything.

::fig /diagrams/how-to-make-a-font/emsquare.png | The em square: a 1000 x 1000 unit canvas |

The em matters because it is the unit that scales. When you set type at sixteen pixels, the renderer scales the thousand-unit square to sixteen pixels and every coordinate with it. That is why a font can be used at any size without redrawing, and why the design has to work when it is scaled down to a tenth of a millimetre per unit and up to a metre.

The horizontal lines every Latin typeface is built on are the vertical metrics, and they are the scaffolding the letters hang from. The baseline is where the letters sit. The x-height is the top of the lowercase, and it varies enormously between typefaces. The cap height is the top of the capitals, the ascender line is where the tall lowercase letters reach, and the descender line is where the tails of g and p stop.

::fig /diagrams/how-to-make-a-font/vmetrics.png | The horizontal lines every Latin typeface is built on |

Those lines are what make two fonts feel related. A typeface with a large x-height reads larger at the same point size, which is why a modern sans at twelve pixels looks bigger than a Garamond at twelve pixels. The ratio of x-height to cap height is one of the strongest signals of a typeface's character, and it is the first thing a designer decides after the basic proportions.

Round letters need a correction that looks wrong until you understand it. A circle that touches a line does so at a single point, and the eye reads that tangent as smaller than a flat edge meeting the same line along its whole width. So an O, a C and a lowercase o are drawn slightly taller and wider than an H, which is called overshoot, and the overshoot is usually about one and a half per cent of the cap height.

::fig /diagrams/how-to-make-a-font/overshoot.png | Overshoot: round letters must poke out to look equal |

::fig /diagrams/how-to-make-a-font/overshoot2.png | The fix: a curve touches the line only at one point, so it goes past |

Pointed letters need the same treatment in a different direction. The apex of an A, the point of a V and the tip of a w all need to extend slightly past the cap line, because a point is even less visible than a curve at the same height. Get the overshoot right and a line of text sits on the baseline evenly. Get it wrong and the round letters look like they are floating.

## Drawing a glyph

A glyph is a set of contours, and each contour is a closed path of straight lines and curves. The curves are usually cubic Béziers with two control points, or quadratic Béziers with one, and the choice depends on the format. TrueType uses quadratics, PostScript and OpenType CFF use cubics, and the difference matters because a cubic can describe some shapes with fewer points.

::fig /diagrams/how-to-make-a-font/cubicquad.png | Cubic vs quadratic curves |

The first rule of drawing a glyph is to put points at the extremes. On a curve, the leftmost, rightmost, topmost and bottommost points should be on-curve points with horizontal or vertical handles, because that is where the renderer measures the glyph and where the hinting engine expects to find something to snap. A curve whose extreme falls between two points is harder to control and harder to hint.

::fig /diagrams/how-to-make-a-font/extremes.png | Drawing an O: on-curve points at the extremes, handles straight |

The second rule is to use as few points as possible. Every extra point is another number to store, another thing to hint, and another place where an interpolation can go wrong. A well drawn O might have eight points, four on-curve and four off, and a badly drawn one might have forty that describe the same shape less accurately.

::fig /diagrams/how-to-make-a-font/fewpoints.png | As few points as you can |

Smoothness is the third rule, and it is geometry rather than taste. Where two curve segments meet and the join should be smooth, the handle coming out of the join and the handle going in must be collinear, which is to say they lie on a straight line through the point. Where the join should be a corner they do not, and the angle between them is the corner.

::fig /diagrams/how-to-make-a-font/smoothjoin.png | Smooth where it should be smooth: collinear handles |

Stems are where a typeface shows its consistency. The vertical stroke of an n, an m, an h, an i and an l should all be the same thickness, because the eye reads them as the same element and any variation looks like a mistake. A designer draws one stem and copies it, and the copying is not laziness but the whole point.

::fig /diagrams/how-to-make-a-font/stems.png | Stems: the same thickness across n, m, h, i, l |

Contrast is the name for the difference between thick and thin strokes, and it is one of the properties that separates a serif from a sans. A high contrast face has thin horizontals and thick verticals, which mimics how a broad-nib pen behaves when held at an angle. A low contrast face has strokes of nearly equal weight, which is what a monoline tool produces.

::fig /diagrams/how-to-make-a-font/contrast.png | Contrast: thick and thin strokes (optionally with serifs) |

The small details are what make a typeface recognisable, and they are the hardest part to get right. A serif is the flare at the end of a stroke, and its shape, angle and length are a signature. A terminal is the end of a stroke that has no serif, and whether it is cut horizontally, vertically or at an angle changes the feel of the letter.

::fig /diagrams/how-to-make-a-font/serifterm.png | The small details: serifs and terminals |

::fig /diagrams/how-to-make-a-font/anatomy.png | Anatomy of a letter |

The test of a typeface is not one letter but a handful. Draw the letters in hamburgefonstiv, because between them they cover the stems, the bowls, the shoulders, the diagonals, the curves and the joins. If those letters work together at text size the rest of the alphabet usually follows, and if they do not, no amount of work on the exotic characters will save the font.

::fig /diagrams/how-to-make-a-font/hamburg.png | Test the rhythm with a handful of letters |

## Spacing, kerning and the features between letters

Drawing the letters is half the work and spacing them is the other half, which is the part nobody expects. A glyph sits in a box whose width is called the advance width, and inside that box the drawn shape is surrounded by space on the left and the right. Those spaces are the left side bearing and the right side bearing, and their sum plus the ink width equals the advance.

::fig /diagrams/how-to-make-a-font/bearings.png | Spacing: advance width = LSB + glyph + RSB |

The goal is not to make the gaps equal, because equal gaps do not look equal. A round letter like o needs less space beside it than a straight letter like n, because the curve pulls away from the neighbouring stem gradually and the eye reads the closest point rather than the average. That is why spacing a font is a matter of looking at a wall of text and adjusting until the rhythm of white is even, rather than measuring anything.

::fig /diagrams/how-to-make-a-font/whitespace.png | Even rhythm of white |

The practical method is to space the easy letters first. An n and an o give you the two basic cases, one straight and one round, and once those are right you can derive the rest by analogy. The letters that combine both, like d and b and p and q, follow from the two, and the letters with diagonals follow from those. Doing it in that order means you make a few decisions and apply them, rather than making a hundred independent ones.

::fig /diagrams/how-to-make-a-font/spaceorder.png | Space the simple letters first, then derive the rest |

Even perfect sidebearings leave pairs that look wrong, and the reason is that sidebearings are a per-letter property while spacing is a per-pair problem. A capital T followed by a lowercase o has a gap that no amount of adjusting the T or the o alone can fix, because the problem is the shape of the pair. The fix is kerning, which is an adjustment applied when two specific glyphs sit next to each other.

::fig /diagrams/how-to-make-a-font/kernav.png | Kerning: pairs that look wrong even with perfect sidebearings |

The number of possible pairs grows with the square of the alphabet, which is the reason kerning is a data problem rather than a drawing one. Two hundred glyphs give forty thousand pairs, and a font with accented characters and punctuation has thousands of glyphs. Hand kerning all of them is impossible, so every serious font uses classes: put the round letters in one class, the straight letters in another, and kern the classes rather than the individual glyphs.

::fig /diagrams/how-to-make-a-font/kernpairs.png | Kerning pairs explode quadratically |

::fig /diagrams/how-to-make-a-font/kernclass.png | Class kerning: one rule for a whole family of shapes |

Ligatures solve a different problem, which is that some pairs collide when they are set next to each other. The f and the i in fi overlap at the top of the f and the dot of the i, so the type designer draws a single glyph that replaces both. This is a substitution rather than an adjustment, and it is one of the reasons a font is a program rather than a picture.

::fig /diagrams/how-to-make-a-font/ligatures.png | Ligatures: GSUB swaps a colliding pair for one drawn glyph |

OpenType features are the mechanism that makes those substitutions and adjustments available, and the mechanism is a lookup table. Each feature is a named set of lookups, and each lookup is a rule that says when this sequence appears, replace it with that one, or adjust this position by that amount. The font carries the rules, and the layout engine decides which features to apply based on the language and the user's settings.

::fig /diagrams/how-to-make-a-font/features.png | OpenType features: lookups in GSUB and GPOS |

::fig /diagrams/how-to-make-a-font/lookup.png | Every feature is a lookup |

::fig /diagrams/how-to-make-a-font/featuresample.png | OpenType features, before and after |

That design is why a single font file can contain old-style figures, small capitals, fractions and a dozen stylistic alternates without the text having to say which ones it wants. The text says what it means and the font knows how to render it, which is a small piece of the reason typography works across languages and scripts without a different format for each one.

Numerals are where the feature system earns its keep in ordinary documents. A typeface can carry two sets of figures: proportional ones, which have different widths and sit nicely in running text, and tabular ones, which all have the same width so that columns of numbers line up. The same font can also carry old-style figures, which have ascenders and descenders and sit better in a paragraph, and lining figures, which are all cap height and sit better in a table. All four sets are the same ten digits, and the text says which it wants through a feature tag.

Accents are handled by a different mechanism, and it is one of the reasons font files are larger than they look. A font does not have to draw every accented letter separately. It can define an anchor point on the base letter and an anchor point on the mark, and a positioning rule that says when this mark follows this base, place the mark's anchor on the base's. That is mark-to-base positioning, and it means an e with an acute is the e plus a combining accent plus a rule, rather than a third glyph.

Stacked accents need one more layer, which is mark-to-mark positioning. Vietnamese can put a tone mark above a vowel that already carries a diacritic, and the second mark has to be placed relative to the first rather than to the letter underneath. Without the mark-to-mark table the two collide, which is why so many older fonts render Vietnamese badly even when they contain all the characters.

Stylistic sets are the escape hatch for everything that does not fit a standard feature. A font can define up to twenty sets, tagged ss01 to ss20, each swapping a group of glyphs for alternates, and a designer or a user can turn them on by name. That is how a typeface offers a single-storey a, a different ampersand, or a set of alternate numerals without shipping a second font file.

## Variable fonts, the file and the pixel

A static font family is a set of files, one per weight and style, and that is wasteful in a way that only became obvious when fonts moved to the web. A family with eight weights in four widths is thirty-two files, each containing the same outlines at slightly different coordinates. A variable font replaces the set with one file that contains the extremes and a set of deltas describing how to move between them.

::fig /diagrams/how-to-make-a-font/masters.png | Variable fonts: draw the masters, interpolate the rest |

The idea is linear interpolation, and it is simpler than it sounds. Draw the same glyph in two masters, make sure they have the same number of points in the same order, and every intermediate weight is a weighted average of the two. A point at the top of a stem in the light master and the same point in the bold master defines a line, and any weight along that line is a valid interpolation.

::fig /diagrams/how-to-make-a-font/interp.png | Linear interpolation: one point, two masters |

The constraint is that the masters have to be compatible. Every contour must exist in both, every contour must have the same number of points, and the points must be in the same order. Add a point in one master and the interpolation breaks, which is why variable font projects use tools that check compatibility and why the drawing order matters more than it does in a static font.

::fig /diagrams/how-to-make-a-font/incompat.png | Incompatible masters: the interpolation falls apart |

The file stores one master as the default and the others as deltas, which is why a variable font is much smaller than the sum of its instances. The deltas are compressed with the same kind of thinking as the compression chapter, and the result is a file that might be twice the size of one static font and a tenth the size of thirty-two.

::fig /diagrams/how-to-make-a-font/gvar.png | What the file stores: a default master + deltas |

::fig /diagrams/how-to-make-a-font/intermediate.png | Intermediate masters |

Two axes are the common case, weight and width, and a design space with two axes is a rectangle in which every point is a valid font. The cost of each axis is that the masters multiply, because a design needs a drawn version at every corner of the space, and four corners become eight as soon as a third axis appears. That is why a family with several axes is a serious project rather than a weekend one. More axes make the space a cube or worse. The interesting ones are optical size, which lets a typeface change its proportions for small text, and grade, which changes weight without changing width so text can be made darker on a bad screen without reflowing.

::fig /diagrams/how-to-make-a-font/designspace.png | Two-axis design space |

A font file is a database of tables, and each table holds one kind of information. There is a table of glyph outlines, a table that maps character codes to glyph numbers, a table of horizontal metrics, a table of names, a table of kerning rules and a table of OpenType features. The format is a container rather than a document, and the specification defines what each table must contain rather than how the file should look.

::fig /diagrams/how-to-make-a-font/tables.png | A font file is a database of tables |

The mapping from characters to glyphs is where most of the confusion about fonts and text lives. A string in a program is a sequence of code points, and a font does not contain characters at all. It contains glyphs, and a table called cmap says which glyph to use for which code point. One code point can map to several glyphs through OpenType features, and several code points can map to the same glyph. That is why the count of characters in a string and the count of glyphs on the page are different numbers.

::fig /diagrams/how-to-make-a-font/cmapflow.png | cmap: code point to glyph ID |

Text also runs in both directions, and a font has to support that. Arabic and Hebrew are written right to left, and a bidirectional algorithm decides how a mixed run of Latin and Arabic is ordered on the page. The font supplies the glyphs and the shaping rules, the engine decides the order, and the boundary between the two is a source of bugs in every application that handles more than one script.

::fig /diagrams/how-to-make-a-font/bidi.png | Text runs |

The older formats are still worth knowing because the web is full of them. TrueType stores outlines as quadratic curves with a table of points and a table of instructions for hinting. PostScript Type 1 stores cubic curves and was the professional standard for a decade. OpenType wraps either kind of outline in a common container, which is why an OpenType file can be a TrueType font or a CFF font underneath.

::fig /diagrams/how-to-make-a-font/formats.png | Decades of formats, one container |

::fig /diagrams/how-to-make-a-font/ttpoints.png | TrueType on- and off-curve points |

::fig /diagrams/how-to-make-a-font/loca.png | loca and glyf |

::fig /diagrams/how-to-make-a-font/sidebearings.png | Advance width and side bearings |

::fig /diagrams/how-to-make-a-font/winding.png | Contour direction |

::fig /diagrams/how-to-make-a-font/overlap.png | Removing overlaps |

Web fonts add one more layer, which is compression. WOFF2 wraps the font tables in Brotli and applies a transform that removes redundant point data, which typically halves the file. That is the difference between a font that blocks rendering for a second and one that does not, and it is why the same typeface can be a hundred kilobytes on disk and thirty over the wire.

::fig /diagrams/how-to-make-a-font/woff2.png | Web font packaging |

A font outlines a shape and a screen has pixels, and the gap between them is where hinting lives. At sixteen pixels, the em square is sixteen pixels wide, which means a stem that is a hundred units thick in a thousand-unit em is 1.6 pixels wide. The renderer has to decide whether to draw it two pixels wide or one, and either choice distorts the letterform.

::fig /diagrams/how-to-make-a-font/hinting.png | Hinting: snapping outlines to the pixel grid |

Hinting is a set of instructions attached to the glyph that tell the renderer where to snap. The instructions say that this horizontal edge should land on a pixel boundary, that this stem should be at least one pixel wide, and that these two edges should stay the same distance apart. The result is text that stays legible at sizes where the honest outline would blur into grey mush.

::fig /diagrams/how-to-make-a-font/hintkinds.png | Two hinting philosophies |

There are two philosophies, and they correspond to the two formats. TrueType hinting is a small programming language, with instructions and a stack, executed by an interpreter inside the renderer. It is powerful and it is why TrueType text looked sharp on old Windows screens. PostScript hinting is a set of declarative zones that the rasteriser respects, which is simpler and less precise.

Modern rendering has moved away from both. High-density screens make the pixel grid fine enough that hinting matters less, and the current approach is to render the outline at high resolution and filter it down, which produces smooth text with correct spacing. Subpixel rendering, which used the red, green and blue stripes of an LCD to triple the horizontal resolution, has also largely gone, because phones have screens dense enough not to need it.

::fig /diagrams/how-to-make-a-font/pipeline.png | From drawing to font file |

Testing a font is the part that separates a hobby project from a release. You set a specimen at several sizes, because a typeface that works at display size can fall apart at nine pixels. You set stress words that repeat the letters most likely to collide, and you set a paragraph of real text, because the rhythm only shows up over a paragraph. You check the accents, the punctuation and the numerals, because those are the characters that get forgotten and the ones users notice first when they are wrong.

::fig /diagrams/how-to-make-a-font/testing.png | Testing: specimen text, stress words, every size |

::fig /diagrams/how-to-make-a-font/xheightcmp.png | X-height varies between fonts |

The history is worth keeping because the vocabulary still carries it. A font was originally a complete casting of a typeface in one size, which is why the word is now used for the file rather than for the design. Each letter was a sort, and sorts were kept in cases, with capitals in the upper case and the rest in the lower. Leading was strips of lead between lines, and kerning was the part of a letter that overhung its metal body.

::fig /diagrams/how-to-make-a-font/casting.png | A case of cast sorts |

::fig /diagrams/how-to-make-a-font/leading.png | Leading |

The digital equivalents kept the names and lost the metal. A leading value is now a number of pixels, a sort is a glyph index, and a case is a data structure. That is true of most of computing, and it is worth noticing because it tells you that the problem the names describe has not changed nearly as much as the technology around it.

::fig /diagrams/how-to-make-a-font/coverage.png | Coverage across scripts |

A font is a program for turning text into shapes, and everything in it exists to answer a question that a picture cannot. Which glyph represents this character. How wide is it. Where does the next one start. What happens when two of them collide. How does it change when the size changes or the weight changes or the language changes.

::fig /diagrams/how-to-make-a-font/recap.png | So what is a font? |

The reason it takes a year to make a good one is that the answers have to be consistent across thousands of glyphs and dozens of contexts. A single letter is a drawing. An alphabet is a system, and a typeface with several weights across several scripts is a system of systems, which is why the people who make them are as much engineers as artists.

The last thing worth saying is that the font is the most-used piece of software on your computer and the least examined. Every word you have read tonight was shaped by one, positioned by one, and rendered by one, and none of that would work if a designer had not spent months on the spacing of a single pair of letters. That is a good note to end on, because it is the same note the rest of this site keeps playing: the things that work invisibly are the things somebody thought about hardest.
