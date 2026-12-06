@@ we care about the relationship between the input size and the number of steps
::dg growthchart | The whole zoo on one chart (log scale) |

@@ doubling the input only adds one extra step
::dg doubleinput | What happens when you double the input? |

@@ databases fast at scale. Their indexes are actually trees
::dg dbindex | Database indexes: binary search, grown into a tree |

@@ is it worth sorting a list just so you can binary search it
::dg sortonce | Sort once, search forever |

@@ Linear algorithms grow linearly with input typically because they need to process each
::dg millionvs | Why constants die but exponents kill |

@@ The simplest version is the lookup table
::dg lookup | The lookup table: compute once, read forever |

@@ Caching is the same idea wearing a suit
::dg cachebet | Every cache is the same bet |

@@ because of {{locality-of-reference|locality of reference}} - programs, like people, are creatures of habit
::dg locality | Locality of reference: programs pace the same patch of memory |

@@ Memorising the answer is usually cheaper than finding it again
::dg recompute | The real question: what am I recomputing? |

@@ An O(n) algorithm that does fifty operations per item is slower than an O(n²) algorithm that does one
::dg constants | Big O ignores constants - so "worse" can win for ages |

@@ real sorting libraries switch strategies depending on the size of the list
::dg switchsort | Real sorting libraries switch strategies by size |

@@ {{memory-hierarchy|memory hierarchy}} means that *where* your data lives often matters more
::dg memhierarchy | The memory hierarchy: where your data lives is the real speed limit |

@@ a memory-access pinball machine
::dg pinball | Memory-access pinball vs a clean scan |

@@ The only way to know is to measure
::dg measure | Where you think the time goes vs where it goes |

@@ Make the 50% portion infinitely fast and you've only doubled the program
::dg amdahl | Amdahl's Law: make 90% instant, and you get... 10x |

@@ throwing more cores at a problem has diminishing returns
::dg amdahlcurve | Throwing more cores at it: diminishing returns |

@@ the serial part of your program, the part that can't be parallelised, eventually becomes the whole story
::dg serialpart | As cores multiply, the serial part is all that's left |

@@ such a reliable way to waste a week
::dg optwrong | Optimising the fun thing instead of the slow thing |

@@ fast code is mostly about *doing less work*
::dg recap | So what makes code fast? |

@@ With logarithmic algorithms the time grows
::dg bsteps | Binary search, step by step |
@@ To sort our list, we split it in half
::dg mergetree | Merge sort |
@@ Let's scale it down.
::dg birthday | Pairs grow quadratically |
@@ An `O(1)` algorithm takes the same number
::dg hashlookup | A hash table lookup |
