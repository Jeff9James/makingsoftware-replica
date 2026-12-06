@@ Instructions in a program depend on each other
::dg depend | Dependency chains fill the pipeline with bubbles |

@@ Modern CPUs are less "fast calculators" and more "extremely anxious fortune tellers"
::dg fortune | Branch prediction: guess, run ahead, pray |

@@ could you spend that silicon on raw calculation instead?
::dg siliconcpu | What a CPU's silicon is actually spent on |

@@ they're almost rude about how easy they are to split up
::dg pixelindep | Every pixel: same math, different inputs, zero dependencies |

@@ all running the same instruction on different data at the same time
::dg stadium | Two philosophies: a few genius chefs vs a stadium of sandwich makers |

@@ One instruction decoder drives 32 ALUs at a time
::dg simt | SIMT: one instruction, 32 lanes of data |

::dg samemath | The same instruction, a stadium of data |

@@ it's why GPU programmers write code that looks allergic to `if` statements
::dg divergence | Warp divergence: both branches run, one after the other |

::dg maskoff | Masking: the lanes that sit out |

::dg uniform | Fast precisely when the work is uniform |

@@ each needing reads and writes to memory
::dg feed | Feeding the beast: half a billion pixels a second |

@@ an order of magnitude more than a CPU gets
::dg bandwidth | Memory bandwidth: an order of magnitude apart |

::dg gddr | Why graphics cards are their own board |

@@ the hardware runs it across millions of them simultaneously
::dg shadertypes | The two shaders you actually write |

@@ You write the body of the loop, and the hardware is the loop
::dg noloop | You don't write the loop; the hardware is the loop |

@@ every entry of the result is an independent {{dot-product|dot product}}
::dg matmul | Matrix multiply: every output cell is an independent dot product |

::dg dotproduct | One dot product, up close |

@@ A GPU can do thousands at once while a CPU is still warming up its fortune-telling machinery
::dg aitrain | Training a neural network is matrix math on repeat |

@@ does simple things at an absurd scale
::dg bargain | Two answers to the same question |

::dg bothchips | Why your computer has both |

@@ before you accidentally run a stadium's worth of sandwich makers on a recipe for one
::dg whichone | Knowing which bet your problem matches |

@@ This process of fetching, decoding and executing
::dg fetchcycle | The fetch-decode-execute cycle |
@@ The solution was **
::dg pipetime | Pipelined vs not |
@@ So the GPU makes a very different trade
::dg corescmp | CPU cores vs GPU cores |
@@ The model is called SIMT
::dg warp | A warp |
