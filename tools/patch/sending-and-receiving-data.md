@@ we actually need go from 0v to 5v twice in that time
::dg manchester2 | Manchester coding: two 1s in a row need two up-transitions |

@@ the receiver can use these regular edges to continuously resynchronize its internal clock
::dg resync | The receiver re-locks its clock on every transition |

@@ At 10Mbps, we receive 10 million bits every second so the symbol rate is 100 nano seconds
::dg voltsymbols | Real Ethernet signals swing between +1v and -1v |

@@ it allows the carries to propagate to the higher bits without the need to buffer the signal
::dg lsb | Bits go out least-significant-first |

@@ Everything after the frame delimiter should be read in 8 bit chunks
::dg framediagram | Anatomy of an Ethernet frame |

@@ but continue listening for the preamble of the next frame
::dg silence | On the wire: bursts bracketed by silence |

@@ in theory no two network cards on Earth share one
::dg macanatomy | A MAC address, taken apart |

@@ ignored the ones that weren't for it
::dg sharedcable | The shared-cable days: everyone hears everything |

@@ the network literally teaches itself its own topology
::dg switchlearn | The switch teaches itself the map |

::dg switchflood | Unknown destination? Flood once, then remember |

@@ phase modulation shifts the wave's timing forward or back
::dg carrier | A carrier wave: perfect, smooth, and saying nothing |

::dg modulation | Three ways to modulate a carrier: AM, FM, PM |

@@ which is a big part of why your connection got faster without the radio spectrum changing
::dg qam | Squeezing more bits into each wiggle |

@@ so one noisy channel only dents your speed instead of killing it
::dg channels | Many narrow channels at once |

@@ Politeness as a protocol
::dg csma | Politeness as a protocol: listen, wait, try again |

@@ without a single human getting involved
::dg recap | A pile of small, local agreements |
