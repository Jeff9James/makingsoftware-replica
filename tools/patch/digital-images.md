@@ I always thought that an image was a literal snapshot
::dg pipeline | From light to a file: every step is an approximation |

@@ It used to be true - the way film works
::dg grains | Film: light turns silver halide into metallic silver |

@@ Luckily, we can essentially dye silver halide
::dg filmlayers | Color film is a stack of layers |

@@ The top layer is only sensitive to blue light
::dg sens | Sensitivity by wavelength |

@@ Digital camera sensors actually mimic the way film works
::dg wells | A photodiode counts photons as stored electrons |

@@ In a {{cmos|CMOS}}
::dg ccdcmos | Ccd reads pixels in series. cmos reads each pixel locally. |

@@ The idea behind the Bayer filter
::dg bayer | The bayer filter mosaic |

@@ We are more sensitive to the green spectrum
::dg shares | 50% green, 25% red, 25% blue |

@@ You might have noticed a new problem.
::dg scene | The scene the lens projects (24 x 16 pixels) |

@@ So we need to perform a process called
::dg mosaic | What the sensor records: one color per pixel |

@@ Where this demosaicing happens is variable
::dg channels | Each channel has holes |

@@ It works, but copying your neighbor's homework
::dg nearest | Demosaic 1: copy the neighbour |

@@ The next step up is bilinear interpolation
::dg bilinear | Demosaic 2: average the neighbours (bilinear) |

@@ And remember, all of this effort goes into reconstructing data
::dg compare | Original, nearest, bilinear (zoom on the pole) |

@@ The next step up is bilinear interpolation
::dg worked | Filling in green at a red pixel |

@@ The next step up is bilinear interpolation
::dg redblue | Filling in red at a blue pixel and at a green pixel |

@@ It works, but copying your neighbor's homework
::dg moire | Fine repeating patterns fool the guess |

@@ The first problem is that the sensor is linear
::dg tone | The sensor is linear. our eyes are not. |

@@ So the camera applies a tone curve
::dg banding | Why: 8 bits have only 256 steps to spend |

@@ Then there's white balance.
::dg wb | White balance: undo the color of the light |

@@ Next, noise.
::dg stack | Stacking frames averages away noise |

@@ Next, noise.
::dg iso | Iso amplifies the noise along with the signal |

@@ This buys a ridiculous amount.
::dg hdr | Hdr: merge short and long exposures |

@@ The "portrait mode" blur is even more brazen.
::dg portrait | Portrait mode: fake the blur from a depth map |

@@ Phone cameras tore that deal up.
::dg burst | The shutter button is late: frames were already being captured |

@@ ## Why they're mostly lying to you
::dg guessed | How much of the color data was measured? |

@@ None of this is a scandal.
::dg rawjpeg | Raw versus jpeg |

@@ None of this is a scandal.
::dg cfa | Other color filter arrays |

@@ But it does mean that a digital image is better understood
::dg recap | A digital photo is an interpretation |
