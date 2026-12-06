@@ They are called Boolean operations because
::dg fourways | Two shapes, four ways to combine them |

@@ I'm no mathematician
::dg venn | Sets as overlapping shapes |

@@ Imagine for a second, a parking lot full of cars
::dg lotunion | Union: e + p  =  every electric or petrol car (e = electric, p = petrol) |

@@ In traditional algebra when we use the `+` operator
::dg lotinter | Intersection: p x y  =  yellow petrol cars (y = yellow, b = blue) |

@@ The `x` operator finds
::dg lotsub | Subtraction from the universe: 1 - y  =  blue cars |

@@ Somewhat unintuitively, if we want to represent all of the cars
::dg lotempty | Empty set: b x y = 0 (no car is both blue and yellow) |

@@ But other times it behaves differently
::dg identities | Algebra that behaves like arithmetic, and that does not |

@@ If you're a programmer, you already recognize these concepts
::dg names | The same operations, four names |

@@ There's an easier way to visualize these operations
::dg tor | tor |

@@ The `AND` (intersect) operator table looks as follows
::dg tand | tand |

@@ The last two operations follow the same pattern.
::dg txor | txor |

@@ These four little tables
::dg tnotb | tnotb |

@@ The last two operations follow the same pattern.
::dg tnot | Not: the only operation with one input |

@@ ## From logic to geometry
::dg bitmap | The same logic on pixels |

@@ The classic approach, going back to the Greiner-Hormann algorithm
::dg stage1 | Stage 1: find every crossing |

@@ 2. **Classify the segments.**
::dg stage2 | Stage 2: is each piece inside or outside the other shape? |

@@ 3. **Keep the right segments.**
::dg stage3 | Stage 3: keep the right pieces |

@@ That's really it.
::dg results | The resulting outlines |

@@ 2. **Classify the segments.**
::dg pip | Point-in-shape test: count crossings on a ray |

@@ ## Why it's harder than it sounds
::dg degen | Degenerate cases: where the tidy algorithm breaks |

@@ A robust boolean library spends most of its code on this
::dg nearmiss | Near-misses: are these edges the same? |

@@ The curved versions are worse.
::dg curves | Curves can cross many times |

@@ ## Why subtract is the one that matters
::dg winding | Holes: same direction fills, opposite direction cuts |

@@ A letter like "O" is a donut
::dg donut | Subtract makes holes |

@@ Which is the real lesson of boolean operations.
::dg order | Order matters for subtract |

@@ Which is the real lesson of boolean operations.
::dg build | Building a shape by operations |

@@ Which is the real lesson of boolean operations.
::dg live | Live operations versus flattened results |

@@ Which is the real lesson of boolean operations.
::dg recap | The whole idea in four lines |
