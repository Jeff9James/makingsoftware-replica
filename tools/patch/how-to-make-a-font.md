@@ a structured database made up of tables
::dg tables | A font file is a database of tables |

@@ Apple responded in the late 1980s with **TrueType**
::dg formats | Decades of formats, one container |

@@ When your computer lays out some text it goes through a bunch of steps
::dg shapingflow | Text shaping: from characters to positioned glyphs |

@@ Hinting is a set of instructions stored in the font
::dg hinting | Hinting: snapping outlines to the pixel grid |

@@ The two flavors of font handle this very differently
::dg hintkinds | Two hinting philosophies |

@@ Each glyph is designed against a reference square area called an *Em*
::dg emsquare | The em square: a 1000 x 1000 unit canvas |

@@ Almost every Latin typeface is built around a handful of horizon
::dg vmetrics | The horizontal lines every Latin typeface is built on |

@@ Here's where it gets interesting, because the numbers can't be followed religiously
::dg overshoot | Overshoot: round letters must poke out to look equal |

@@ To fix this, designers let round letters **overshoot**
::dg overshoot2 | The fix: a curve touches the line only at one point, so it goes past |

@@ **Put points at the extremes.**
::dg extremes | Drawing an O: on-curve points at the extremes, handles straight |

@@ **Use as few points as you can.**
::dg fewpoints | As few points as you can |

@@ **Smooth where it should be smooth.**
::dg smoothjoin | Smooth where it should be smooth: collinear handles |

@@ Then there's the matter of curve type
::dg cubicquad | Cubic vs quadratic curves |

@@ Look at the vertical strokes, called **stems**
::dg stems | Stems: the same thickness across n, m, h, i, l |

@@ Then there are the little details. **Serifs**
::dg serifterm | The small details: serifs and terminals |

@@ A trick I really like is that you can test your rhythm
::dg hamburg | Test the rhythm with a handful of letters |

@@ Remember the `hmtx` table, which stores an advance width
::dg bearings | Spacing: advance width = LSB + glyph + RSB |

@@ The goal is an even **rhythm of white**
::dg whitespace | Even rhythm of white |

@@ So the usual approach is to set the spacing for the simplest letters first
::dg spaceorder | Space the simple letters first, then derive the rest |

@@ Even with perfect side bearings, certain pairs of letters
::dg kernav | Kerning: pairs that look wrong even with perfect sidebearings |

@@ The obvious catch is that the number of possible pairs is enormous
::dg kernpairs | Kerning pairs explode quadratically |

@@ Kerning is deeply tedious
::dg kernclass | Class kerning: one rule for a whole family of shapes |

@@ The simplest are **ligatures**
::dg ligatures | Ligatures: GSUB swaps a colliding pair for one drawn glyph |

@@ Other features have the same shape:
::dg features | OpenType features: lookups in GSUB and GPOS |

@@ Each of these is a **lookup**
::dg lookup | Every feature is a lookup |

@@ You start by drawing **masters**
::dg masters | Variable fonts: draw the masters, interpolate the rest |

@@ With compatible masters, the software can calculate any in-between weight
::dg interp | Linear interpolation: one point, two masters |

@@ That's the reason all those rules about minimal points
::dg incompat | Incompatible masters: the interpolation falls apart |

@@ The data stored in the file is mostly the *differences*
::dg gvar | What the file stores: a default master + deltas |

@@ You can also add **intermediate masters**
::dg intermediate | Intermediate masters |

@@ The typical pipeline looks like this:
::dg pipeline | From drawing to font file |

@@ ## Testing
::dg testing | Testing: specimen text, stress words, every size |

@@ ## So what is a font?
::dg recap | So what is a font? |

@@ Look at the vertical strokes, called **stems**
::dg contrast | Contrast: thick and thin strokes (optionally with serifs) |

@@ Anyway, there are a lot more terms
::dg anatomy | Anatomy of a letter |
@@ The word font itself comes from
::dg casting | A case of cast sorts |
@@ Typesetters would use thin strips
::dg leading | Leading |
@@ The glyph data is translated to actual characters
::dg cmapflow | cmap: code point to glyph ID |
@@ These runs are important because
::dg bidi | Text runs |
@@ This format is kind of clever
::dg ttpoints | TrueType on- and off-curve points |
@@ The `loca` table simply stores
::dg loca | loca and glyf |
@@ The LSB is the amount of left padding
::dg sidebearings | Advance width and side bearings |
@@ If you've used a vector tool like Figma
::dg winding | Contour direction |
@@ Overlapping contours deserve
::dg overlap | Removing overlaps |
@@ Package.
::dg woff2 | Web font packaging |
@@ There's also the question of *coverage*
::dg coverage | Coverage across scripts |
@@ You can also add **intermediate masters**
::dg designspace | Two-axis design space |
@@ Other features have the same shape
::dg featuresample | OpenType features, before and after |
@@ On a 1000 unit em, a typical sans-serif
::dg xheightcmp | X-height varies between fonts |
