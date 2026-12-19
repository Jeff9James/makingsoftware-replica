<!-- chunk 8573.b93c872d5a079c28.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/embeddings-and-attention/hero.png | A comparison of an OLED and LCD display | 2400x1244

One of the most difficult parts of human language is that a word's meaning changes depending on the other words around it. We often use the same word to express multiple distinct ideas, and we intuitively understand which idea is being expressed because we just know it.

So how the hell do you teach a computer to understand the vagaries of language and encode the various meanings of any given word? Well the answer is delightfully elegant, if not a bit difficult to wrap your head around.

*This is part three of a three part series explaining how LLMs actually work under the hood.*

This is part three of the series on how LLMs work. The last part ended with a model that could adjust its weights to lower a loss, and left open what those weights were arranged to do. The answer starts with a problem that has nothing to do with neural networks, which is how to turn a word into something arithmetic can touch.

## Words as points

A model cannot do anything with the string of characters in a word, so the first job is to turn each word into numbers. The naive version is one-hot encoding: give every word in the vocabulary a position, and represent a word as a vector of zeros with a single one in its place. It works, and it is useless on its own.

::fig /diagrams/embeddings-and-attention/onehot.png | One-hot encoding gives every word its own column of zeros with a single 1 in it.

The uselessness is easy to see once you try arithmetic on it. Two one-hot vectors for different words are the same distance apart as any other two, so cat is as similar to dog as it is to helicopter. Nothing about meaning survives the encoding, and every pair of words looks equally unrelated.

::fig /diagrams/embeddings-and-attention/ids.png | Token ids are just positions in a list. The numbers carry no meaning of their own.

The fix is to learn the vectors instead of assigning them. Give every word a row of, say, 768 numbers, start those numbers at random, and let training move them. The table of all those rows is the embedding matrix, and it has one row per token in the vocabulary. Before any of that, the text has to be cut into tokens, and the cutting is a learned compromise. Byte pair encoding starts from single characters and repeatedly merges the most frequent adjacent pair, so common words end up as one token and rare words are split into pieces. The vocabulary that comes out has a few tens of thousands of entries, and the pieces are chunks of words rather than words.

The scheme explains behaviour that looks like a bug. A model that has never seen a word can still handle it, because the word arrives as pieces it has seen. A model that miscounts the letters in a word is doing something reasonable, because it never saw the letters, only the pieces. A service that charges for tokens rather than words is charging for the units it processes. The vocabulary sizes are worth knowing because they set the scale of everything else. GPT-2 used 50,257 tokens, BERT used 30,522, and the Llama models use 32,000. A larger vocabulary means shorter sequences for the same text and a bigger embedding table, which is the trade a compression scheme makes.

::fig /diagrams/embeddings-and-attention/embtable.png | The embedding table: one row of numbers per token, learned rather than assigned.

The learning happens because the embedding is the first layer of the network rather than a preprocessing step. A word's vector is looked up, passed forward through everything else, and whatever gradient comes back for that vector is applied to the row. Words that need to behave similarly get pushed towards similar rows, because that is the arrangement that lowers the loss.

The width of the table's rows is a separate decision from the number of rows. GPT-2 small uses 768 numbers per token and GPT-3 uses 12,288, and the width is what people mean by the size of the model's hidden state. A wider model can hold more distinctions per token, and it costs quadratically more in the matrices that process it.

::fig /diagrams/embeddings-and-attention/embtrain.png | The gradient flows back into the table, so the rows move towards whatever arrangement lowers the loss.

The result is a space where distance means something. Words used in similar contexts end up near each other, which is the distributional idea from linguistics made arithmetic: you shall know a word by the company it keeps. A cat and a dog end up closer to each other than either is to a carburettor.

::fig /diagrams/embeddings-and-attention/semmap.png | A learned embedding space, projected to two dimensions. Similar words cluster.

::fig /diagrams/embeddings-and-attention/dot.png | The dot product measures how much two vectors point the same way.

Similarity is measured with the dot product, or with the cosine of the angle between the vectors if length should not matter. Two vectors pointing the same way have a large positive dot product, two at right angles have zero, and two pointing opposite ways have a negative one. That single number is the whole notion of closeness.

::fig /diagrams/embeddings-and-attention/cosine.png | Cosine similarity ignores length and measures only the angle.

Search is the application that made embeddings famous outside machine learning. A search engine that compares vectors finds documents that mean the same thing as the query without sharing a word with it, which keyword search cannot do. The same idea powers recommendation, deduplication and the retrieval half of every system that answers questions from a document collection. Doing it at scale is a different problem from doing it once. Comparing a query with ten million vectors is ten million multiplications, which is slow, so the vectors are indexed in a structure that narrows the search to a few thousand candidates. The index trades a small amount of accuracy for a large amount of speed.

::fig /diagrams/embeddings-and-attention/search.png | A search over the table: compare the query vector with every row and keep the closest.

The famous demonstration is that directions carry meaning as well as positions. Take the vector for king, subtract man, add woman, and the nearest word to the result is queen. Tomas Mikolov and colleagues published that result in 2013, and it is the moment the field became convinced that vectors could hold semantics.

::fig /diagrams/embeddings-and-attention/kingqueen.png | King minus man plus woman lands near queen. Directions in the space carry meaning.

Word2vec, published by Mikolov and colleagues in 2013, made this practical, and its training objective is worth knowing because it is so simple. Take a word and a neighbour from a real sentence, and train the model to tell that pair apart from a random pair. Nothing in the objective mentions meaning, and the vectors that result arrange themselves by meaning anyway. GloVe, published by Jeffrey Pennington and colleagues in 2014, reached a similar space from a different direction, by factorising a matrix of how often words co-occur. The two methods produce comparable spaces, which is evidence that the structure is in the language rather than in the algorithm.

::fig /diagrams/embeddings-and-attention/analogy.png | The same arithmetic works for capitals, tenses and plurals, with varying accuracy.

The result is more fragile than the demonstration suggests. It holds for well-represented relations and fails for most others, and the nearest neighbour to a computed vector is often not the word you wanted. It is a real property of the space rather than a party trick, and it is not a general purpose calculator for meaning. The single vector is also the limitation that the rest of this chapter exists to fix. A word like bank has one row in the table, so the vector for bank is an average of the financial institution and the side of a river. Nothing in the table can tell you which one is meant, because the table has no access to the sentence.

::fig /diagrams/embeddings-and-attention/bank.png | One row per word means one vector for bank, blending the river and the money.

## Attention

The way out is to let every word look at the words around it and adjust its vector accordingly. That operation is attention, and it is the reason a modern language model can tell the two banks apart without being told which one is coming. The mechanism starts with three projections of each word's vector. A query asks what this word is looking for, a key says what each word has to offer, and a value is what actually gets passed along if the word is chosen. All three are produced by multiplying the word's vector by a learned matrix, which is why they are called projections rather than separate embeddings.

::fig /diagrams/embeddings-and-attention/qkv.png | Each token produces a query, a key and a value by multiplying its vector by three learned matrices.

The score between two words is the dot product of one's query with the other's key, which is the same similarity measure as before. A high score means this word is looking for something that word has. The scores for one word against every word in the sentence form a row of numbers. The three projections are learned along with everything else, and nothing forces them to specialise in the way the names suggest. What training enforces is that the combination works: a query that matches a key gets that key's value, and the loss rewards the arrangement that helps predict the next token. The names describe a role rather than a mechanism.

::fig /diagrams/embeddings-and-attention/proj.png | Queries, keys and values are three different views of the same vector.

Those scores are turned into weights by a softmax, which exponentiates them and divides by the total so they sum to one. The weights are then used to take a weighted average of the value vectors, and that average is the new vector for the word. A word that pays attention to two others gets a blend of what they carry.

Written out, the operation is four lines: multiply the queries by the transposed keys, divide by the square root of the head width, softmax each row, and multiply by the values. The whole of attention is that, and every diagram in this chapter is a picture of one of those four steps. The shapes are worth following once. A sequence of n tokens becomes an n by d matrix of queries, and multiplying it by the transposed keys gives an n by n matrix of scores. That matrix is the quadratic cost, and the softmax runs along each of its rows so that every token's weights sum to one.

::fig /diagrams/embeddings-and-attention/four.png | The four steps: score every pair, scale, softmax the scores into weights, and mix the values.

The scaling step is a small detail with a real reason. Dot products of high dimensional vectors grow with the dimension, so in a model with 768 dimensions the scores can be large enough that the softmax saturates and every weight goes to one word. Dividing by the square root of the dimension keeps the scores in a range where the softmax has a useful gradient.

::fig /diagrams/embeddings-and-attention/scale.png | Without scaling the softmax saturates. Dividing by the square root of the dimension keeps it usable.

The softmax is what makes the weights a competition rather than a set of independent scores. Raising one score lowers every other weight in the row, so attention always divides a fixed budget of one between the words available. That is why a head which attends strongly to one word is, by construction, ignoring the rest.

::fig /diagrams/embeddings-and-attention/heat.png | The attention weights for a sentence, drawn as a heat map. Each row sums to one.

The weights are the part worth looking at, because they are interpretable in a way that most of a network is not. A pronoun attends to the noun it refers to, a verb attends to its subject, and an adjective attends to the noun it modifies. Nobody programmed any of that, and it falls out of the training objective.

::fig /diagrams/embeddings-and-attention/patterns.png | Different heads learn different patterns: the previous token, the subject, the punctuation.

::fig /diagrams/embeddings-and-attention/itanimal.png | The word it attends to animal rather than to the street, which is the resolution of an ambiguity.

One attention operation is called a head, and a layer runs several heads in parallel on different projections of the same vector. Each head has its own query, key and value matrices, so each can specialise, and the outputs are concatenated and projected back to the original width. The number of heads divides the model width rather than adding to it. A model with a width of 768 and twelve heads gives each head 64 dimensions, so the concatenated output is the same width as the input and the block's cost does not change. Fewer, wider heads see fewer relations; more, narrower heads see more of them with less capacity each.

::fig /diagrams/embeddings-and-attention/heads.png | Several heads run in parallel, each with its own projections, and their outputs are concatenated.

::fig /diagrams/embeddings-and-attention/ctx.png | Attention rewrites each vector using its context, so the same word gets different vectors in different sentences.

The cost of all this is quadratic in the length of the sequence, because every word is compared with every other word. Doubling the context quadruples the attention work, which is why long context models are expensive and why so much effort goes into approximations that avoid the full comparison. This is also the point where the residual stream becomes the useful way to think about a transformer. Every block reads from the stream, computes something, and adds its result back, so the vector for a token is a running sum of contributions from every layer rather than a value that gets replaced. Nothing is overwritten, and the final prediction is read off the sum.

::fig /diagrams/embeddings-and-attention/order.png | Attention on its own has no notion of order, which is why the next section exists.

## Position, and the block

Attention has no sense of order, which is a problem for language. The sentence the dog bit the man and the sentence the man bit the dog contain the same words and would produce the same attention weights, because nothing in the operation cares where a word sits.

::fig /diagrams/embeddings-and-attention/posenc.png | A positional signal is added to each word's vector so that order survives the attention.

The first fix, published with the transformer in 2017, was to add a pattern of sines and cosines to each word's vector, with a different frequency for each dimension. The pattern for position ten is different from the pattern for position eleven, and the difference is the same for every pair of adjacent positions, which lets the model learn relative offsets.

The modern fix is rotary position embedding, published by Jianlin Su and colleagues in 2021. Instead of adding anything, it rotates the query and key vectors by an angle proportional to their position, so the dot product between two words depends on the difference in their positions rather than on either one alone. That property is what lets a model trained on short sequences handle longer ones.

The second problem is that a language model must not see the future. When it is predicting the next token, the tokens after the current position do not exist yet, so the attention weights for them are set to zero before the softmax. That mask is a matrix of minus infinity above the diagonal, and it is the difference between a model that can generate text and one that can only look at it.

::fig /diagrams/embeddings-and-attention/mask.png | The causal mask: a token may attend to itself and to everything before it, and nothing after.

::fig /diagrams/embeddings-and-attention/maskmath.png | Adding minus infinity before the softmax drives the weight for a future token to exactly zero.

Attention on its own is a mixing operation, and a stack of mixing operations is still linear. The thing that makes a transformer more than a smoothing filter is the small feed forward network that follows each attention layer, which is two linear layers with a nonlinearity between them and is applied to each position separately. The feed forward network inside the block is where most of the parameters live. It expands the width by a factor of four, applies a nonlinearity, and projects back down, so a model with a width of 768 has an inner layer of 3,072. Two thirds of the weights in a transformer sit in those two matrices.

The division of labour that emerged from interpretability work is that attention moves information between tokens and the feed forward layer processes what has arrived. A head can bring the subject of a sentence next to a verb, and the feed forward layer can decide what the combination implies. Neither is useful alone, and the residual connection lets both contribute to the same stream.

::fig /diagrams/embeddings-and-attention/block.png | One transformer block: attention, then a feed forward network, each wrapped in a residual connection and a normalisation.

Both parts are wrapped in a residual connection, so the output of each is added to its input rather than replacing it. That addition is the reason a network with ninety-six layers can be trained at all, because the gradient has a path back to the start that does not pass through any of the layers. Depth is what turns the block into a model. The early layers attend locally, resolving pronouns and picking up the nearest useful words, and the later layers attend more abstractly, tracking the topic of a paragraph or the state of a calculation. Nothing assigns those roles, and the pattern is consistent enough across models to be treated as a finding.

::fig /diagrams/embeddings-and-attention/stack.png | The stack: the same block repeated, with the residual stream carrying information up the layers.

The width of the model and the number of blocks are the two numbers that define its size. GPT-2 small is twelve blocks wide with a model width of 768 and twelve heads per block, and GPT-3 is ninety-six blocks with a width of 12,288 and ninety-six heads, which is about 175 billion parameters in total.

::fig /diagrams/embeddings-and-attention/final.png | The last block's output, one vector per token, ready to be turned into a prediction.

## What comes out

The output of the last block is a vector for each token, and a language model needs a probability for every token in the vocabulary. That is one more matrix multiply, by a matrix the same shape as the embedding table, which turns each vector into a score for every possible next token. The scores are called logits, and they are not probabilities until a softmax turns them into one. The softmax is the same operation as in attention, and the temperature is a divisor applied to the logits before it, which flattens or sharpens the distribution without changing the order.

Sampling is the step that turns a distribution into text, and the choice of method changes the output more than the temperature does. Taking the single most likely token every time produces a loop, because the most likely continuation of a loop is the loop. Sampling produces variety, and the truncation schemes that keep only the top few candidates get variety without nonsense.

::fig /diagrams/embeddings-and-attention/temp.png | Temperature divides the logits before the softmax. A low temperature sharpens, a high one flattens.

A temperature of zero is the limit where the model always picks the single most likely token, which is deterministic and repetitive. A temperature of one is the distribution the model was trained to produce, and anything above one flattens it towards uniform, which produces text that is surprising and often incoherent. The unembedding matrix is often tied to the embedding matrix, so the same numbers are used to turn a token into a vector and a vector into a token. That saves a large fraction of the parameters in a small model, and it encodes a reasonable assumption, which is that a word's meaning and its likelihood should live in the same space.

The arithmetic of one forward pass is worth a rough count, because it explains why the hardware matters so much. A model with a hundred billion parameters does about two hundred billion multiply and add operations per token, since each parameter is used once. Generating a hundred words is therefore tens of trillions of operations, and a graphics card is involved because it does those in parallel.

::fig /diagrams/embeddings-and-attention/stages.png | The whole forward pass: tokenise, embed, add position, run the blocks, unembed, sample.

Generation runs that forward pass once per token, and the naive version recomputes everything from scratch for every new token. The key value cache is the fix: the keys and values for tokens already processed do not change, so they are stored and reused, and each new token only computes its own query against the stored ones.

::fig /diagrams/embeddings-and-attention/kv.png | The key value cache keeps what earlier tokens already computed, so each new token costs one step rather than a full pass.

The cache is why memory is the binding constraint on long conversations. Its size grows with the context length, the number of layers, the number of heads and the width of each head, and for a large model with a long context it can exceed the memory used by the weights themselves.

::fig /diagrams/embeddings-and-attention/recap.png | The whole chapter in one picture: words to vectors, vectors to context, context to a prediction.

The thing worth taking away is that none of this is a model of language in the linguistic sense. There is no grammar, no parse tree and no notion of a sentence. There is a table of vectors that moved because moving them lowered a loss, and an operation that lets each vector look at its neighbours, and a stack of those operations deep enough to build up the kind of structure that grammar describes.

That is why the same machinery handles code, arithmetic and prose without any change. A transformer does not know what a word is, it knows which vectors have been useful in which company, and the attention weights are the mechanism by which the company is taken into account. The cost of the design is the quadratic attention and the enormous parameter count, and the benefit is that one architecture replaced almost every specialised system in the field within five years. Everything in the next chapters of this series is a variation on the block described here, and the variations are mostly about how to make it bigger, cheaper or longer.
