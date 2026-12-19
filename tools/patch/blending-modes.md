@@ In essence, a blending mode is a way of mixing
::dg concept | A blend mode mixes two colors into a third |

@@ Ever since the concept of a digital image existed
::dg perchannel | It happens one channel at a time |

@@ These aren't the blending modes we know today
::dg normal | Normal mode and opacity |

@@ In this paper they described 12 composition operations
::dg pdregions | Porter and duff: four possible states for a pixel |

@@ 12 operations are the result
::dg pdops | The 12 porter-duff operators |

@@ These aren't the blending modes we know today
::dg alpha | Compositing with alpha |

@@ Photoshop 3.0 launched with 12 blending modes
::dg ps3 | The 12 modes of photoshop 3.0 (1994), computed |

@@ Over the years we have added modes
::dg inputs | The two input layers used for every tile |

@@ Over the years we have added modes
::dg groups | Darkroom groups |

@@ First, we split the blend and base layers
::dg dlcurve | Darken and lighten: min and max |

@@ They work by comparing the two layers channel by channel
::dg darkenchan | Darken keeps the smaller value of each channel |

@@ This makes them handy for compositing
::dg dltile | Darken and lighten on the sample layers |

@@ The star of the darkening modes is Multiply.
::dg mulcurve | Multiply: the result is never brighter |

@@ The mental model from the darkroom
::dg multrans | Multiply: light passing through two filters |

@@ Its angrier sibling is Color Burn
::dg multile | Multiply |

@@ Screen is exactly Multiply with the arithmetic flipped
::dg screenchain | Screen = invert, multiply, invert |

@@ Screen is the natural opposite of Multiply
::dg mirror | Multiply and screen are mirrors |

@@ Color Dodge is the burn's mirror
::dg screentile | Screen: black drops out |

@@ Color Dodge is the burn's mirror
::dg burndodge | Color burn and color dodge (blend = 0.5) |

@@ Color Dodge is the burn's mirror
::dg burntile | Burn and dodge on the sample layers |

@@ Overlay is the moody one
::dg overlaylogic | Overlay: dark base multiplies, light base screens |

@@ The effect is that the top layer darkens shadows
::dg overlaycurve | Overlay curves |

@@ Soft Light is Overlay with the volume turned down
::dg overlaytile | Overlay |

@@ Soft Light is Overlay with the volume turned down
::dg softhard | Soft light and hard light (blend = 0.75) |

@@ Soft Light is Overlay with the volume turned down
::dg contrastall | The contrast group side by side |

@@ Difference subtracts one layer from the other
::dg diffcurve | Difference: |base - blend| |

@@ This sounds useless until you realize
::dg diffdetect | Difference as a change detector |

@@ This sounds useless until you realize
::dg exclusion | Exclusion: difference, softened |

@@ This sounds useless until you realize
::dg dxtile | Difference and exclusion on the sample layers |

@@ The last group doesn't blend brightness at all
::dg hsl | Component modes: split each color into parts |

@@ Color mode takes the hue and saturation
::dg comptable | Which parts come from where |

@@ Color mode takes the hue and saturation
::dg comptiles | Hue, saturation, color, luminosity on the sample layers |

@@ Color mode takes the hue and saturation
::dg colorize | Colorizing a black and white photo with color mode |

@@ Photoshop 3.0 launched with 12 blending modes
::dg dissolve | Dissolve: random pixels instead of a mix |

@@ Probably the biggest day in blending mode history
::dg timeline | A short history of blending |

@@ The striking thing about this whole list
::dg formulas | Formulas for every separable mode (b = base, s = blend) |

@@ The striking thing about this whole list
::dg order | Order matters for some modes |

@@ The striking thing about this whole list
::dg when | When to reach for which |

@@ The striking thing about this whole list
::dg all | All 16 modes, one image pair |
