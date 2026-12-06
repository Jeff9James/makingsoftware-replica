@@ Anyway, in the late 90s there was clearly a demand
::dg timeline | An incomplete history of web vector graphics |

@@ This was an important decision - XML is a human readable text file
::dg xmlnode | Why XML: a text file that becomes a tree of elements |

@@ Initially, SVGs had to be embedded in web page
::dg embedding | How SVG got onto the page |

@@ One of the most powerful, and simultaneously confusing
::dg vpvb | Viewport vs viewbox |

@@ 1. The x coordinate of the top-left of the viewbox
::dg vbnums | viewBox = min-x min-y width height |

@@ The width and height of the viewbox establish the scale
::dg vbscale | Changing the viewBox scales everything inside |

@@ This doesn't happen because by default viewbox tries to preserve
::dg aspect | preserveAspectRatio: meet and slice |

@@ Like I mentioned, the first parameter of the `preserveAspectRatio`
::dg anchors | The nine anchor positions |

@@ There are 7 main primitives for drawing shapes and paths
::dg primitives | The seven SVG primitives |

@@ The interesting element is here `<path>`
::dg pathequiv | path can recreate any primitive |

@@ The best analogy for the way these commands works
::dg pen | A path is a set of instructions for a pen |

@@ - `M x y` - *move*
::dg mline | M lifts the pen; L, H, V draw straight lines |

@@ - `C x1 y1 x2 y2 x y` - *cubic Bézier*
::dg cubic | C: a cubic Bezier |

@@ - `Q x1 y1 x y` - *quadratic Bézier*
::dg quad | Q: quadratic, and S: smooth continuation |

@@ Capital letters use absolute coordinates
::dg relabs | Absolute vs relative commands |

@@ The arc command, `A`, deserves a special mention
::dg arcs | A: one pair of points, four possible arcs |

@@ - `Z` - *close*
::dg closez | Z: close the subpath |

@@ Drawing shapes is only half of SVG
::dg groups | <g>: one group, many shapes, one transform |

@@ The elegant part is that transforms nest
::dg nest | Transforms nest |

@@ Every shape has two paintable parts
::dg fillstroke | Every shape has a fill and a stroke |

@@ One subtlety: the stroke is painted *centered*
::dg strokecenter | The stroke is centered on the path edge |

@@ Fill has its own famous gotcha
::dg fillrule | fill-rule: nonzero vs evenodd |

@@ Here's the thing that makes SVG *scalable*
::dg zoom | One icon, three sizes |

@@ This is the deep difference from a PNG
::dg qa | A raster stores the answer. An SVG stores the question |

@@ For all its elegance, SVG is not a universal image format
::dg bytes | Where SVG wins and loses on size |

@@ Used where it belongs
::dg recap | SVG in one table |

@@ So a path is really a tiny program for a pen
::dg pathanno | Reading a real path, command by command |

@@ The elegant part is that transforms nest
::dg tforder | Transform order matters |

@@ Every shape has two paintable parts
::dg linecaps | Stroke tricks: caps, joins and dashes |

@@ One subtlety: the stroke is painted *centered*
::dg joins | Stroke joins: miter, round, bevel |
::dg miterlimit | Miter limit |
::dg dash | Dash arrays |
::dg dashoffset | Drawing a line on with dashoffset |

@@ Fill has its own famous gotcha
::dg gradients | Linear and radial gradients |
::dg clip | Clip paths and masks |
::dg currentcolor | currentColor and CSS theming |

@@ Put a rotated group inside a scaled group
::dg transforms | The four basic transforms |
::dg matrix | Transforms are matrices underneath |

@@ The core shape elements are pretty straight forward
::dg rounded | Rounded rectangles and circles |
::dg polyline | Polyline and polygon |

@@ The curve commands should look familiar
::dg smooth | Smooth curves with S |
::dg use | Symbols and use |

@@ The renderer's job is then to map that rectangle
::dg crisp | One icon at any size |

@@ For all its elegance, SVG is not a universal image format
::dg nodecost | Cost grows with element count |

@@ There's also no compression-friendly noise
::dg convert | Which format for which content |

@@ Drawing shapes is only half of SVG
::dg paintorder | Painting order |
