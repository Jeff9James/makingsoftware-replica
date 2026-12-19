<!-- chunk 8573.b93c872d5a079c28.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/embeddings-and-attention/hero.png | A comparison of an OLED and LCD display | 2400x1244

One of the most difficult parts of human language is that a word's meaning changes depending on the other words around it. We often use the same word to express multiple distinct ideas, and we intuitively understand which idea is being expressed because we just know it.

So how the hell do you teach a computer to understand the vagaries of language and encode the various meanings of any given word? Well the answer is delightfully elegant, if not a bit difficult to wrap your head around.

*This is part three of a three part series explaining how LLMs actually work under the hood.*

---

This is the final part of the series on how LLMs work. We've seen that a neural network is a pile of adjustable dials, and that gradient descent tunes them by following the slope of a cost. What's left is the architecture itself: how do you feed *language* into a network built to process numbers, and how does it work out which words matter to which?

## Words aren't numbers

A neural network can only work with numbers, so the first problem is how to turn text into numbers. The obvious approach is to give every word an ID: `the` is 1, `cat` is 2, `sat` is 3, and so on. It's easy and compact, but it's a terrible thing to feed into a network, because those numbers mean nothing. The network would think `cat` is somehow "between" `the` and `sat`, and twice `the`. IDs are labels, not quantities, and the arithmetic a neuron does on them is meaningless.

::fig /diagrams/embeddings-and-attention/ids.png | Giving every word an id does not work |

A slightly better approach is **one-hot encoding**: if the vocabulary has 50,000 words, represent each word as a list of 50,000 numbers that are all zero except for a single 1 in the word's position. Now no word is bigger than another. But there's a different problem. Every word is exactly as far from every other word. `cat` is as unlike `kitten` as it is like `carburettor`, and nothing in the representation captures the fact that some words are related, and others are not.

::fig /diagrams/embeddings-and-attention/onehot.png | One-hot encoding |

What we want is a representation where words with similar meanings have similar numbers. And remarkably, we can get one by letting the network learn it.

## Tokens

First, a note on what we call a "word". Language models don't actually work with whole words. A fixed vocabulary of words can't handle names, typos, new slang or other languages, and if you include every rare word, the vocabulary becomes enormous. Instead they work with **tokens**: chunks of text that might be a whole common word, a piece of a rarer one, or a single character.

The usual method, **byte pair encoding**, builds the vocabulary from data. You start with individual characters (or bytes). Then you look through a huge pile of text for the pair of tokens that most often appear next to each other, and merge them into a new token. Then you do it again, and again, tens of thousands of times. Common sequences like `th`, then `the`, then ` the` (with a leading space) become single tokens, while rare words are left as several smaller pieces.

::fig /diagrams/embeddings-and-attention/bpe.png | Byte pair encoding builds a vocabulary |

```
"unbelievably"  ->  "un" "believ" "ably"
"the"           ->  "the"
"Hollick"       ->  "Hol" "lick"
```

If you recall Huffman coding from the chapter on compression, the thinking is very similar: the common things get short representations. Typical vocabularies have between 30,000 and 200,000 tokens, and an English word averages roughly 1.3 tokens. It's also the reason language models are famously bad at tasks like counting the letters in a word: they never see the letters, only token IDs.

::fig /diagrams/embeddings-and-attention/tokex.png | Tokens in practice |

## Embeddings

Now to the central idea. We give each token in the vocabulary its own **vector**: a list of numbers, perhaps 768 or 4,096 of them. This is the token's **embedding**. We store them in a big table, one row per token, and looking up a token is just a matter of fetching its row.

::fig /diagrams/embeddings-and-attention/embtable.png | The embedding table |

At the start, the numbers in the table are random, so the embeddings mean nothing. But, and this is the clever part, they're just weights like any other. They're part of the network, so during training they receive gradients and get nudged to reduce the cost. If putting `cat` and `kitten` closer together helps the network predict the next word, backpropagation will quietly move them that way. After training on trillions of words, the embedding table has been shaped into something quite remarkable.

::fig /diagrams/embeddings-and-attention/embtrain.png | Embeddings start random and settle into meaning |

You can think of each embedding as a point in a high-dimensional space, a position on a very big map of meaning. Words with similar meanings or uses end up close together. `cat`, `kitten` and `dog` form a cluster, `Tuesday`, `Wednesday` and `Friday` another, and `run`, `ran` and `running` sit together too. And it isn't only proximity that's meaningful: *directions* in this space carry meaning as well.

::fig /diagrams/embeddings-and-attention/semmap.png | A map of meaning |

The famous example comes from the word2vec model, published by Tomáš Mikolov and colleagues at Google in 2013. Take the vector for `king`, subtract the vector for `man`, add the vector for `woman`, and the closest word to the result is `queen`.

::fig /diagrams/embeddings-and-attention/kingqueen.png | King - man + woman = queen |

```
king - man + woman ≈ queen
Paris - France + Italy ≈ Rome
```

Nobody told the model about gender or capital cities. But there's a consistent direction in the space that carries "male to female", and another that carries "country to capital", because that's the most efficient way of arranging the words so as to predict their neighbours. The geometry of the space has absorbed the structure of the language.

::fig /diagrams/embeddings-and-attention/analogy.png | Directions carry ideas |

## Measuring similarity

::fig /diagrams/embeddings-and-attention/dot.png | The dot product measures alignment |

If meaning is position, then similarity is distance. There are a few ways to measure how close two vectors are, but the one that's used the most is the **dot product**, which we've met before in the chapter on lighting. Multiply the two vectors element by element, and add up the results.

```
a · b = a1*b1 + a2*b2 + a3*b3 + ...
```

If the vectors point in the same direction, the dot product is large and positive. If they're at right angles, it's zero, and if they point in opposite directions, it's negative. Divide by the lengths of the two vectors, and what you're left with is the **cosine similarity**, the cosine of the angle between them: 1 means identical direction, 0 means unrelated, and -1 means opposite.

::fig /diagrams/embeddings-and-attention/cosine.png | Dot product formula, then cosine |

This simple operation is used everywhere in modern AI. A search engine can turn a query and every document into embeddings, and return the documents whose vectors are the closest to the query's, matching on meaning rather than keywords. The dot product is also, as we're about to see, the core of attention.

::fig /diagrams/embeddings-and-attention/search.png | Search by meaning |

## The meaning problem

But the table of embeddings has a flaw, and it's the very one we started this series with. A token's row in the table is the same wherever it appears. The word `bank` gets one vector, whether it's in "she sat on the river bank" or "he deposited cash at the bank". The embedding is some blurry average of every sense of the word, and it can't know which one is meant.

::fig /diagrams/embeddings-and-attention/bank.png | One word, one row, two meanings |

Humans solve this effortlessly by looking at the surroundings. We know that "river" implies the first meaning, and "cash" implies the second. So what we need is some way for each word to *look at the other words in the sentence* and update its own meaning based on what it finds. The initial embedding is only a starting point, a first guess, which needs to be refined by context.

That's precisely what attention does.

::fig /diagrams/embeddings-and-attention/ctx.png | Context turns a generic vector into a specific one |

## Attention

The idea is to let every token ask a question of all the other tokens, collect the answers, and use them to update itself. Let's make this concrete with the sentence "the animal didn't cross the street because it was too tired". What does `it` refer to? To a human, it's obviously the animal, and the model needs to work this out too. When processing the word `it`, it needs to look back across the sentence, find `animal`, and pull some of that meaning into its own representation.

::fig /diagrams/embeddings-and-attention/itanimal.png | What does "it" refer to? |

To make this work, each token's vector is used in three different ways, which are called the **query**, the **key** and the **value**. It helps to think of a library or a database:

::fig /diagrams/embeddings-and-attention/qkv.png | Query, key and value |

- The **query** is what a token is *looking for*. For `it`, the query is something like "I'm a pronoun; I need a noun that's a living thing, and singular".

- The **key** is what each token *advertises about itself*, like a label on a filing card. `animal`'s key says "I'm a singular noun, and a living thing".

- The **value** is the *actual information* that a token hands over if someone decides it's relevant: the content to be copied across.

The three are produced by multiplying the token's embedding by three different weight matrices, `W_Q`, `W_K` and `W_V`, which are learned during training, like all the other weights:

::fig /diagrams/embeddings-and-attention/proj.png | Three learned matrices make q, k and v |

```
query = embedding × W_Q
key   = embedding × W_K
value = embedding × W_V
```

The process for each token goes in four steps.

::fig /diagrams/embeddings-and-attention/four.png | Attention in four steps |

**Step 1: score.** Take the token's query, and compare it with the key of every token in the sentence by using a dot product. A large score means the key matches what the query was looking for. `it` would get a high score against `animal`, and a low one against `the` or `street`.

**Step 2: scale.** Divide each score by the square root of the key's dimension. Without it, the dot products grow large in high dimensions, which pushes the softmax into the extreme parts where it's almost all-or-nothing and its gradients vanish. It's a small detail, but the training would fall over without it.

::fig /diagrams/embeddings-and-attention/scale.png | Why divide by sqrt(d)? |

**Step 3: softmax.** Run the scores through the softmax function from the first part, to turn them into positive weights that add up to 1. These **attention weights** say what fraction of its attention each token pays to every other. For `it`, perhaps 70% might go to `animal`, 10% to `street` and the rest spread thinly.

**Step 4: blend.** Multiply each token's value by its attention weight, and add them all up. The result is a new vector for the token: a weighted mix of the information from the tokens it paid attention to. In our example, the new vector for `it` now includes a good share of the meaning of `animal`.

::fig /diagrams/embeddings-and-attention/worked.png | A worked example for the word "it" |

The whole thing fits in a single line of maths:

```
Attention(Q, K, V) = softmax( Q × Kᵀ / √d ) × V
```

If you've followed the earlier chapters, you've seen every piece of it. It's a few matrix multiplications and a softmax. That's why it works so well on GPUs: all the queries, keys and values for a whole sentence can be computed at once, in parallel, as big matrix multiplications.

## Attention as a table

It's often useful to draw the attention weights as a grid, with one row for each token doing the looking and one column for each token being looked at. Each row adds up to 1.

::fig /diagrams/embeddings-and-attention/heat.png | Attention as a grid: each row sums to 1 |

Every row is a little probability distribution over the sentence, and the picture that emerges when you look at these grids for a trained model is wonderfully diverse. Some patterns look at the previous word, some link verbs to their subjects, some line up opening and closing brackets in code, and some connect a pronoun back to its noun. Nobody designed these patterns. They're what gradient descent found to be useful.

::fig /diagrams/embeddings-and-attention/patterns.png | Different heads, different patterns |

## Multiple heads

One attention pattern isn't enough, because a word can relate to others in many different ways at once. In "the animal didn't cross the street because it was too tired", the word `tired` relates to `animal` as the thing that's tired, to `because` as a reason, and to `was` as part of the same verb phrase. A single softmax has to share one attention budget across all of those.

The solution is **multi-head attention**: run several attention operations in parallel, each with its own separate `W_Q`, `W_K` and `W_V`, and let each learn to look for something different. A model might have 32 or 96 of these heads in each layer, and each one works on a smaller slice of the vector. Then the outputs of all the heads are glued together and mixed with another matrix. Since each head is small, the total cost is about the same as one big head, but the model gets many different kinds of relationships in each layer.

::fig /diagrams/embeddings-and-attention/heads.png | Multi-head attention |

## Where's the order?

There's a subtle gap in what we've described. Attention looks at the tokens as an unordered collection: nothing so far says that one comes before another. The scores are the same whatever order the tokens come in, so "the dog bit the man" and "the man bit the dog" would give the same result. For language, that won't do.

::fig /diagrams/embeddings-and-attention/order.png | Attention alone cannot tell order |

The fix is to add **position information**. In the original transformer paper, each position in the sequence had its own vector, built from sine and cosine waves of different frequencies, added to the token's embedding before anything else happens. Each position gets a distinct pattern, a bit like the way a binary counter uses a different mix of bits for every number, and the network can learn to use it. Modern models mostly use a variant called **rotary position embeddings** (RoPE), which, rather than adding something, rotates the query and key vectors by an angle that depends on their position, so that the dot product between them naturally depends on how far apart the tokens are.

::fig /diagrams/embeddings-and-attention/posenc.png | Positional encoding: waves of different speeds |

## Masking: no peeking

For a model that writes text, there's one more rule. When it's predicting the next token, it must only be able to see the tokens that come *before* it. If it could look ahead, it could cheat by simply copying the answer, and learn nothing useful.

This is done with a **causal mask**. Before the softmax, any score that would let a token look at a later position is set to minus infinity, so that after the softmax the weight is exactly zero.

::fig /diagrams/embeddings-and-attention/mask.png | The causal mask |

This also yields a very nice property for training. A sentence of 1,000 tokens contains 1,000 separate prediction problems: given the first token, predict the second; given the first two, predict the third, and so on. With the causal mask, the model can handle all of them in a *single pass*, and gets 1,000 training signals from each sentence.

::fig /diagrams/embeddings-and-attention/maskmath.png | Masking inside the softmax |

## The transformer block

Attention is the star, but it isn't the only component. A transformer is built from a **block** that's repeated dozens of times, and each block has two main parts.

::fig /diagrams/embeddings-and-attention/block.png | One transformer block |

First is the attention layer we've just described, where the tokens exchange information. Second is a **feed-forward network**, an ordinary two-layer neural network of the type we looked at in part one, which is applied to each token's vector on its own. If attention is where tokens *communicate*, the feed-forward layer is where each one *thinks* about what it's heard. This part holds about two thirds of the model's parameters, and is where a lot of the stored knowledge of facts seems to be kept.

Wrapped around both of these are two other tricks that make deep stacks trainable. **Residual connections** add the input of each part back to its output, so that each layer only has to learn a small *change* to the vector rather than rebuilding it. It gives the gradients a direct path from the top of the network to the bottom, which cures the vanishing gradient problem. And **layer normalisation** rescales the numbers at each step to keep them in a well-behaved range.

Stack a block on top of another, and another, perhaps 32 for a mid-sized model and over 100 for the largest. The vector for each token travels up through the stack, getting refined by each layer. In the early layers, the representation tends to capture surface features like spelling and syntax. In the middle ones, the facts and relationships, and in the later layers, it's shaped towards the specific prediction of the next token.

::fig /diagrams/embeddings-and-attention/stack.png | The stack: blocks on blocks |

## The final step

At the top of the stack, each token's vector has been through dozens of rounds of attention and thinking, and absorbed the context around it. To predict the next token, we take the vector at the *last* position, and multiply it by a big matrix, often the embedding table reused in reverse, to get one score for every token in the vocabulary. These raw scores are called **logits**. Softmax turns them into probabilities.

::fig /diagrams/embeddings-and-attention/final.png | From a vector to a word |

```
"The capital of France is"  →  " Paris": 0.92, " a": 0.02, " the": 0.01, ...
```

Then we have to choose a token. We could always pick the most probable one, which gives consistent but often dull and repetitive text. More usually we *sample* from the distribution, with a setting called **temperature** to control how adventurous it is. A low temperature sharpens the distribution so the top choices dominate, and a high temperature flattens it so that unlikely tokens get a chance. The chosen token is appended to the text, and the whole process runs again to find the one after it.

::fig /diagrams/embeddings-and-attention/temp.png | Temperature |

Doing this from scratch for every token would be wasteful, since the keys and values for the earlier tokens haven't changed. So models keep them in memory, the **KV cache**, and for each new token only compute its own query, key and value. It's why a model has a limit on its **context window**, the number of tokens it can attend to at once. The cost of attention grows with the square of the length, since every token looks at every other, and the KV cache grows with every token, so long contexts take a lot of memory.

::fig /diagrams/embeddings-and-attention/kv.png | The kv cache |

## From predictor to assistant

The model we've described is trained only to predict the next token of text taken from the internet. That's called **pre-training**, and it gives you a **base model**, which is a remarkably good autocomplete. Ask it a question, and it might continue with more questions, because that's what often follows a question online.

::fig /diagrams/embeddings-and-attention/stages.png | From predictor to assistant |

To turn it into something like ChatGPT, there are further stages of training. In **fine-tuning**, the model is trained on examples of good conversations, written by people, to learn the format of being a helpful assistant. Then, in **reinforcement learning from human feedback**, people compare pairs of the model's answers and say which is better, and the model is nudged to produce more of the kind that people prefer. It's still the same architecture, the same attention, and the same gradient descent, but now with a different thing to minimise.

## What's really going on?

It's fair to wonder whether all of this really amounts to understanding. We've just walked through every step: tokens, vectors, dot products, softmax, blending and a few matrix multiplications repeated a hundred times. There's no step where meaning is explicitly stored, and no moment where anyone told the model what a cat is.

And yet. By being forced to predict the next token, the network is pressured to build internal structure that represents the world described by the text. Researchers have found directions in its vectors that correspond to concepts, circuits that carry out specific tasks like copying a name from earlier in the text, and in some cases internal maps of things like board games and geography. Whether that counts as understanding is a question I'll leave to philosophers, but it's certainly more than a table of word frequencies.

What I find remarkable is how *small* the core ideas are. A neuron is a weighted sum. A network is layers of them. Learning is nudging weights downhill. Attention is a dot product followed by a softmax. Embeddings are points in space. None of this is deeply mysterious, and you could write a working transformer in a few hundred lines of code. The astonishing part is what happens when you scale these simple pieces up to hundreds of billions of parameters and show them most of the written words humans have produced.

::fig /diagrams/embeddings-and-attention/recap.png | The whole series in five lines |

That's the real lesson of the last decade of AI. The recipe was simple enough to fit in a short series of articles. It took the data, the hardware and the nerve to scale it up before anyone discovered how much it could do.
