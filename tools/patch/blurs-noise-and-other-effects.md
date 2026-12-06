@@ we only need 40 operations per pixel instead of 400
::dg opcount | The separable trick, in multiplications per pixel |

::dg gauss1d | What separable means: the 2D Gaussian is an outer product of two 1D curves |

@@ amplified the *difference*
::dg sharpkernels | A blur kernel vs a sharpen kernel: both sum to 1 |

@@ pushes the bright side brighter and the dark side darker
::dg sharpflat | What a sharpen kernel does on flat regions vs edges, computed on a 1D signal |

@@ that's the amplified edge, overshooting
::dg unsharpflow | The unsharp mask, step by step |

::dg unsharpmath | The unsharp mask in numbers: original, blurred, detail, sharpened |

::dg halos | Too much sharpening: the overshoot becomes visible halos |

::dg unsharpname | Why it is called unsharp: a film-era darkroom trick |

@@ a map of edge strength at every pixel
::dg sobel | The Sobel kernels: difference operators |

::dg edgemaps | Edge detection on a test image: Gx, Gy, magnitude |

::dg edgedir | Edges have a direction too: the gradient |

::dg edgezero | The Laplacian: a zero crossing on every edge |

@@ a 3x3 grid of numbers invented in 1968
::dg cvladder | Edges are the front door of computer vision |

@@ it turns out a network rediscovers them on its own
::dg cnn | First-layer kernels of a trained vision network look like edge detectors |

@@ perfection looks fake
::dg noisetypes | Two kinds of random: white noise vs smooth noise |

@@ scattering the rounding errors randomly
::dg banding | Banding: when smooth becomes striped |

::dg dither | Dithering: hiding the quantization steps with noise |

::dg dithermath | Why dithering works, in one row of pixels |

@@ Ken Perlin got an Academy Award
::dg whitevperlin | Making randomness smooth: white noise vs value noise |

::dg octaves | Fractal noise: octaves stacked |

::dg clouds | Fractal noise in 2D: clouds |

::dg textures | One noise function, many materials: clouds, marble, wood, terrain |

@@ kept alive purely because we like what it says
::dg grain | Film grain: noise as nostalgia |

@@ slide a small grid of numbers over the image, multiply, add, repeat
::dg kernelgallery | Six effects, six kernels, one operation |

::dg emboss | Emboss: fake relief from a diagonal difference |

@@ one idea, applied patiently
::dg tinyprogram | The kernel is a program, convolution is its interpreter |

::dg effectsame | The whole toolbox in one table |

@@ This process, of moving the kernel
::dg slide1d | Sliding a kernel along a row |
@@ Obviously, this gets a bit strange when we are near the edges
::dg edgepad | Edge handling |
@@ There's a clever trick that makes Gaussian blurs much faster
::dg separable | Separable blur |
