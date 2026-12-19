@@ So the people developing the UPC standard
::dg strip | The anatomy of a upc-a barcode: 036000291452 |

@@ Both the black bars and white gaps have variable widths
::dg digits | Every digit has a 7-module pattern |

@@ Both the black bars and white gaps have variable widths
::dg widths | Four possible widths, because each digit has 2 bars and 2 gaps |

@@ The right hand side of the barcode holds
::dg check | The check digit |

@@ Next to the mirror is an optical sensor
::dg signal | What the scanner senses: light bouncing back |

@@ You might think, "yeah that's simple enough"
::dg guardcal | The guard tells the scanner how big one module is |

@@ The right hand side of the barcode holds
::dg invert | Left and right halves use opposite polarity |

@@ One last quiet piece of design
::dg quiet | The quiet zone |

@@ ## Going 2D
::dg redund | A 1d code repeats itself vertically |

@@ A QR code goes two-dimensional
::dg compare | 1d versus 2d |

@@ The design problem is much harder, though.
::dg anatomy | The anatomy of a qr code (version 1, 21 x 21 modules) |

@@ The three big squares in the corners are finder patterns.
::dg finder | The finder pattern: 1 : 1 : 3 : 1 : 1 |

@@ The three big squares in the corners are finder patterns.
::dg rotate | The ratio survives rotation |

@@ Once the grid is calibrated
::dg versions | Qr versions grow by 4 modules per side |

@@ Once the grid is calibrated
::dg numeric | Packing digits: numeric mode ("01234567") |

@@ Once the grid is calibrated
::dg modes | Qr encoding modes |

@@ Once the grid is calibrated
::dg zigzag | Data is read in a zigzag, two modules wide |

@@ When a QR code is generated
::dg ecc | Four error correction levels |

@@ ## Error correction, or: how to put a logo in a QR code
::dg codewords | Data codewords plus error correction codewords |

@@ When a QR code is generated
::dg poly | The idea behind reed-solomon: points determine a curve |

@@ Here is the party trick everyone has seen
::dg logo | Why a logo in the middle still scans |

@@ There is one more subtle problem, which is that the data itself might produce awkward patterns.
::dg masks | The eight mask patterns (0 to 7) |

@@ There is one more subtle problem, which is that the data itself might produce awkward patterns.
::dg maskeffect | Masking breaks up awkward patterns |

@@ Think about what is being defended against there
::dg format | Format information: how to read the rest |

@@ ## Why the QR code won
::dg encodeflow | From text to qr code |

@@ The QR code was invented in 1994
::dg history | Two generations of printed data |
