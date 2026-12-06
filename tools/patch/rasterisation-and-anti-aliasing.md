@@ so we just fill the pixels between each pair
::dg scanline | The scanline algorithm: crossings come in pairs, fill between them |

@@ you met the difference between these two rules
::dg evenodd | Even-odd vs winding fill on the same star |

::dg winddir | The winding number: count loops around a point, with direction |

@@ the grid simply cannot represent it
::dg jaggies | Aliasing: the grid cannot draw a diagonal without a staircase |

@@ those partially-covered pixels are what your eye blends into a smooth edge
::dg coverage | Area coverage: a partially covered pixel gets partial color |

::dg coveragerow | The same edge, binary vs area coverage |

@@ which gets you most of the smoothness at a fraction of the cost
::dg supersample | Supersampling: render at 4x4, average down |

::dg msaa | MSAA: many coverage samples, one color computation |

@@ we triple our horizontal resolution for free
::dg subpixels | A pixel is really three stripes: R, G, B |

@@ trading a barely-perceptible hue shift for dramatically sharper text
::dg subpixeltext | Subpixel rendering: triple the horizontal resolution |

::dg fringes | Color fringes and the filter that hides them |

@@ without you ever noticing a single staircase
::dg recap | Ancient algorithms, still on the hot path |

@@ We then loop through the points starting at
::dg bresenham | Bresenham's line, pixel by pixel |
@@ We only need to keep doing this for an eighth
::dg midcircle | Midpoint circle: one eighth, mirrored |
