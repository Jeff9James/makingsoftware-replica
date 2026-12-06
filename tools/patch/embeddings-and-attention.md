@@ The obvious approach is to give every word an ID
::dg ids | Giving every word an id does not work |

@@ A slightly better approach is **one-hot encoding**
::dg onehot | One-hot encoding |

@@ The usual method, **byte pair encoding**
::dg bpe | Byte pair encoding builds a vocabulary |

@@ If you recall Huffman coding
::dg tokex | Tokens in practice |

@@ Now to the central idea.
::dg embtable | The embedding table |

@@ At the start, the numbers in the table are random
::dg embtrain | Embeddings start random and settle into meaning |

@@ You can think of each embedding as a point
::dg semmap | A map of meaning |

@@ The famous example comes from the word2vec model
::dg kingqueen | King - man + woman = queen |

@@ Nobody told the model about gender
::dg analogy | Directions carry ideas |

@@ ## Measuring similarity
::dg dot | The dot product measures alignment |

@@ If the vectors point in the same direction
::dg cosine | Dot product formula, then cosine |

@@ This simple operation is used everywhere in modern AI.
::dg search | Search by meaning |

@@ But the table of embeddings has a flaw
::dg bank | One word, one row, two meanings |

@@ That's precisely what attention does.
::dg ctx | Context turns a generic vector into a specific one |

@@ The idea is to let every token ask a question
::dg itanimal | What does "it" refer to? |

@@ To make this work, each token's vector is used
::dg qkv | Query, key and value |

@@ The three are produced by multiplying
::dg proj | Three learned matrices make q, k and v |

@@ The process for each token goes in four steps.
::dg four | Attention in four steps |

@@ **Step 4: blend.**
::dg worked | A worked example for the word "it" |

@@ **Step 2: scale.**
::dg scale | Why divide by sqrt(d)? |

@@ It's often useful to draw the attention weights as a grid
::dg heat | Attention as a grid: each row sums to 1 |

@@ Every row is a little probability distribution
::dg patterns | Different heads, different patterns |

@@ The solution is **multi-head attention**
::dg heads | Multi-head attention |

@@ There's a subtle gap in what we've described.
::dg order | Attention alone cannot tell order |

@@ The fix is to add **position information**.
::dg posenc | Positional encoding: waves of different speeds |

@@ This is done with a **causal mask**.
::dg mask | The causal mask |

@@ This also yields a very nice property for training.
::dg maskmath | Masking inside the softmax |

@@ Attention is the star, but it isn't the only component.
::dg block | One transformer block |

@@ Stack a block on top of another
::dg stack | The stack: blocks on blocks |

@@ At the top of the stack, each token's vector
::dg final | From a vector to a word |

@@ Then we have to choose a token.
::dg temp | Temperature |

@@ Doing this from scratch for every token would be wasteful
::dg kv | The kv cache |

@@ The model we've described is trained only to predict
::dg stages | From predictor to assistant |

@@ What I find remarkable is how *small* the core ideas are.
::dg recap | The whole series in five lines |
