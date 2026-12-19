<!-- chunk 8573.b93c872d5a079c28.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/embeddings-and-attention/hero.png | A comparison of an OLED and LCD display | 2400x1244

One of the most difficult parts of human language is that a word's meaning changes depending on the other words around it. We often use the same word to express multiple distinct ideas, and we intuitively understand which idea is being expressed because we just know it.

So how the hell do you teach a computer to understand the vagaries of language and encode the various meanings of any given word? Well the answer is delightfully elegant, if not a bit difficult to wrap your head around.

*This is part three of a three part series explaining how LLMs actually work under the hood.*

This is part three of the series on how LLMs work. The last part ended with a model that could adjust its weights to lower a loss, and left open what those weights were arranged to do. The answer starts with a problem that has nothing to do with neural networks, which is how to turn a word into something arithmetic can touch.

## Words as points

A model cannot do anything with the string of characters in a word, so the first job is to turn each word into numbers. The naive version is one-hot encoding: give every word in the vocabulary a position, and represent a word as a vector of zeros with a single one in its place. It works, and it is useless on its own.

The one-hot version is worth keeping in mind because it is what a lookup table actually does. Looking up a row in the embedding table is the same arithmetic as multiplying a one-hot vector by the table, and the implementation skips the multiplication because almost all of it is zero. The two descriptions are the same operation at different costs.

::fig /diagrams/embeddings-and-attention/onehot.png | One-hot encoding gives every word its own column of zeros with a single 1 in it.

The uselessness is easy to see once you try arithmetic on it. Two one-hot vectors for different words are the same distance apart as any other two, so cat is as similar to dog as it is to helicopter. Nothing about meaning survives the encoding, and every pair of words looks equally unrelated. The ids are also why a model can be confused by things a human finds trivial. A number written as 1,000 may tokenise differently from the same number written as 1000. A word with a leading space is a different token from the same word without one, which is why a stray space changes the answer. None of that is visible in the text, and all of it changes what the model sees.

::fig /diagrams/embeddings-and-attention/ids.png | Token ids are just positions in a list. The numbers carry no meaning of their own.

The fix is to learn the vectors instead of assigning them. Give every word a row of, say, 768 numbers, start those numbers at random, and let training move them. The table of all those rows is the embedding matrix, and it has one row per token in the vocabulary. Before any of that, the text has to be cut into tokens, and the cutting is a learned compromise. Byte pair encoding starts from single characters and repeatedly merges the most frequent adjacent pair, so common words end up as one token and rare words are split into pieces. The vocabulary that comes out has a few tens of thousands of entries, and the pieces are chunks of words rather than words.

The scheme explains behaviour that looks like a bug. A model that has never seen a word can still handle it, because the word arrives as pieces it has seen before, and the pieces carry most of what the word means. A model that miscounts the letters in a word is doing something reasonable, because it never saw the letters, only the pieces. A service that charges for tokens rather than words is charging for the units it processes. The vocabulary sizes are worth knowing because they set the scale of everything else. GPT-2 used 50,257 tokens, BERT used 30,522, and the Llama models use 32,000. A larger vocabulary means shorter sequences for the same text and a bigger embedding table, which is the trade a compression scheme makes.

::fig /diagrams/embeddings-and-attention/embtable.png | The embedding table: one row of numbers per token, learned rather than assigned.

The learning happens because the embedding is the first layer of the network rather than a preprocessing step. A word's vector is looked up, passed forward through everything else, and whatever gradient comes back for that vector is applied to the row. Words that need to behave similarly get pushed towards similar rows, because that is the arrangement that lowers the loss.

The width of the table's rows is a separate decision from the number of rows. GPT-2 small uses 768 numbers per token and GPT-3 uses 12,288, and the width is what people mean by the size of the model's hidden state. A wider model can hold more distinctions per token, and it costs quadratically more in the matrices that process it.

The table is also where a model's memory of rare words is thinnest. A common word appears millions of times in the training data and its row is pulled by every one of those appearances. A rare word appears a few times, its row barely moves from where it started, and the model's behaviour on it is close to a guess dressed up as knowledge.

::fig /diagrams/embeddings-and-attention/embtrain.png | The gradient flows back into the table, so the rows move towards whatever arrangement lowers the loss.

The result is a space where distance means something. Words used in similar contexts end up near each other, which is the distributional idea from linguistics made arithmetic: you shall know a word by the company it keeps. A cat and a dog end up closer to each other than either is to a carburettor. The number of dimensions is a choice with no correct answer. Too few and different words are forced to share a row, so bank and river and money all collapse together. Too many and the table is mostly empty, every pair of words is nearly orthogonal, and the distances stop meaning anything. A few hundred to a few thousand is the range that works. The projection used to draw these pictures is a distortion rather than a view. A two dimensional map of a 768 dimensional space has to throw away almost everything, so the clusters you see are real and the distances between them are not. Two clusters that look far apart on the map may be neighbours in the space.

::fig /diagrams/embeddings-and-attention/semmap.png | A learned embedding space, projected to two dimensions. Similar words cluster.

The dot product is doing two jobs at once, and it is worth separating them. Its magnitude depends on both the angle between the vectors and their lengths, so a long vector scores highly against everything. Normalising the vectors before the comparison removes the length and leaves the direction, which is why cosine similarity is the version people quote. In an embedding table the lengths carry real information, so the choice is not always obvious.

::fig /diagrams/embeddings-and-attention/dot.png | The dot product measures how much two vectors point the same way.

Similarity is measured with the dot product, or with the cosine of the angle between the vectors if length should not matter. Two vectors pointing the same way have a large positive dot product, two at right angles have zero, and two pointing opposite ways have a negative one. That single number is the whole notion of closeness, and every search and every attention weight in the rest of this chapter is built on it.

::fig /diagrams/embeddings-and-attention/cosine.png | Cosine similarity ignores length and measures only the angle.

Search is the application that made embeddings famous outside machine learning. A search engine that compares vectors finds documents that mean the same thing as the query without sharing a word with it, which keyword search cannot do. The same idea powers recommendation, deduplication and the retrieval half of every system that answers questions from a document collection, which is most of them. Doing it at scale is a different problem from doing it once. Comparing a query with ten million vectors is ten million multiplications, which is slow, so the vectors are indexed in a structure that narrows the search to a few thousand candidates. The index trades a small amount of accuracy for a large amount of speed. The same vector machinery is how a model can be given documents it was never trained on. Retrieve the passages whose vectors are closest to the question, paste them into the prompt, and the attention layers will mix them into the answer. Nothing about the model changes, which is why the technique spread faster than any retraining would have.

::fig /diagrams/embeddings-and-attention/search.png | A search over the table: compare the query vector with every row and keep the closest.

The famous demonstration is that directions carry meaning as well as positions. Take the vector for king, subtract man, add woman, and the nearest word to the result is queen. Tomas Mikolov and colleagues published that result in 2013, and it is the moment the field became convinced that vectors could hold semantics. The same trick works across modalities, which is the result that made embeddings general. CLIP, published by Alec Radford and colleagues at OpenAI in 2021, trains an image encoder and a text encoder together. A picture and its caption land in the same space, so a description can be compared with a photograph. After that, a search for a description finds photographs, and the vector for a picture can be subtracted from the vector for a word.

::fig /diagrams/embeddings-and-attention/kingqueen.png | King minus man plus woman lands near queen. Directions in the space carry meaning.

Word2vec, published by Mikolov and colleagues in 2013, made this practical, and its training objective is worth knowing because it is so simple. Take a word and a neighbour from a real sentence, and train the model to tell that pair apart from a random pair. Nothing in the objective mentions meaning, and the vectors that result arrange themselves by meaning anyway. GloVe, published by Jeffrey Pennington and colleagues in 2014, reached a similar space from a different direction, by factorising a matrix of how often words co-occur. The two methods produce comparable spaces, which is evidence that the structure is in the language rather than in the algorithm.

::fig /diagrams/embeddings-and-attention/analogy.png | The same arithmetic works for capitals, tenses and plurals, with varying accuracy.

The result is more fragile than the demonstration suggests. It holds for well-represented relations and fails for most others, and the nearest neighbour to a computed vector is often not the word you wanted. It is a real property of the space rather than a party trick, and it is not a general purpose calculator for meaning. The single vector is also the limitation that the rest of this chapter exists to fix. A word like bank has one row in the table, so the vector for bank is an average of the financial institution and the side of a river. Nothing in the table can tell you which one is meant, because the table has no access to the sentence.

The blend is not a bug that attention fixes, it is the reason the table alone is not a model. A static embedding is a summary of every context the word has appeared in, and the summary is the best a single vector can do. Attention does not change the row, it computes a new vector from it for this sentence.

::fig /diagrams/embeddings-and-attention/bank.png | One row per word means one vector for bank, blending the river and the money.

## Attention

The way out is to let every word look at the words around it and adjust its vector accordingly. That operation is attention, and it is the reason a modern language model can tell the two banks apart without being told which one is coming. The mechanism starts with three projections of each word's vector. A query asks what this word is looking for, a key says what each word has to offer, and a value is what actually gets passed along if the word is chosen. All three are produced by multiplying the word's vector by a learned matrix, which is why they are called projections rather than separate embeddings.

The names come from information retrieval and they are a decent guide. A query is what you are looking for, a key is a label on something that might match, and a value is the content you get back when it does. The difference from a database is that the match is a similarity rather than an equality, and the result is a blend of every value.

::fig /diagrams/embeddings-and-attention/qkv.png | Each token produces a query, a key and a value by multiplying its vector by three learned matrices.

The score between two words is the dot product of one's query with the other's key, which is the same similarity measure as before. A high score means this word is looking for something that word has. The scores for one word against every word in the sentence form a row of numbers. The three projections are learned along with everything else, and nothing forces them to specialise in the way the names suggest. What training enforces is that the combination works: a query that matches a key gets that key's value, and the loss rewards the arrangement that helps predict the next token. The names describe a role rather than a mechanism.

::fig /diagrams/embeddings-and-attention/proj.png | Queries, keys and values are three different views of the same vector.

Those scores are turned into weights by a softmax, which exponentiates them and divides by the total so they sum to one. The weights are then used to take a weighted average of the value vectors, and that average is the new vector for the word. A word that pays attention to two others gets a blend of what they carry.

Written out, the operation is four lines: multiply the queries by the transposed keys, divide by the square root of the head width, softmax each row, and multiply by the values. The whole of attention is that, and every diagram in this chapter is a picture of one of those four steps. The shapes are worth following once. A sequence of n tokens becomes an n by d matrix of queries, and multiplying it by the transposed keys gives an n by n matrix of scores. That matrix is the quadratic cost, and the softmax runs along each of its rows so that every token's weights sum to one.

::fig /diagrams/embeddings-and-attention/four.png | The four steps: score every pair, scale, softmax the scores into weights, and mix the values.

The scaling step is a small detail with a real reason. Dot products of high dimensional vectors grow with the dimension, so in a model with 768 dimensions the scores can be large enough that the softmax saturates and every weight goes to one word. Dividing by the square root of the dimension keeps the scores in a range where the softmax has a useful gradient.

The square root is not a magic number, it is what makes the variance of the scores independent of the width. A dot product of two random vectors with d dimensions has a variance of d, so dividing by the square root brings it back to one. Any other divisor would make the softmax either too flat or too sharp at some widths and not others.

::fig /diagrams/embeddings-and-attention/scale.png | Without scaling the softmax saturates. Dividing by the square root of the dimension keeps it usable.

The softmax is what makes the weights a competition rather than a set of independent scores. Raising one score lowers every other weight in the row, so attention always divides a fixed budget of one between the words available. That is why a head which attends strongly to one word is, by construction, ignoring the rest. Attention weights are the most inspected numbers in the whole model, and they are also the most over-interpreted. A high weight means a token's value was mixed in strongly at that step, not that the model understood the relationship. The weights at one layer are inputs to the next, and the explanation of a decision is spread across all of them.

::fig /diagrams/embeddings-and-attention/heat.png | The attention weights for a sentence, drawn as a heat map. Each row sums to one.

The weights are the part worth looking at, because they are interpretable in a way that most of a network is not. A pronoun attends to the noun it refers to, a verb attends to its subject, and an adjective attends to the noun it modifies. Nobody programmed any of that, and it falls out of the training objective. The head that attends to the previous token is the one worth knowing about, because it is the component that induction heads are built from. A previous token head copies information from one position to the one after it, and a pair of such heads can implement a rule that says after this pattern comes that one. That mechanism is the leading explanation for how a model learns from examples inside its own context.

::fig /diagrams/embeddings-and-attention/patterns.png | Different heads learn different patterns: the previous token, the subject, the punctuation.

The ambiguity resolution is the clearest demonstration of why the whole chapter exists. In the sentence about the animal that did not cross the street because it was too tired, the word it borrows meaning from animal. In the version where the street was too wide, the same word borrows from street instead. One row in the embedding table, two different vectors after attention, and nothing in the model that knows either word means anything.

::fig /diagrams/embeddings-and-attention/itanimal.png | The word it attends to animal rather than to the street, which is the resolution of an ambiguity.

One attention operation is called a head, and a layer runs several heads in parallel on different projections of the same vector. Each head has its own query, key and value matrices, so each can specialise, and the outputs are concatenated and projected back to the original width. The number of heads divides the model width rather than adding to it. A model with a width of 768 and twelve heads gives each head 64 dimensions, so the concatenated output is the same width as the input and the block's cost does not change. Fewer, wider heads see fewer relations; more, narrower heads see more of them with less capacity each.

::fig /diagrams/embeddings-and-attention/heads.png | Several heads run in parallel, each with its own projections, and their outputs are concatenated.

This is where the transformer replaced what came before it, and the comparison is worth knowing. A recurrent network read a sentence one word at a time, carrying a hidden state forward, so information about the first word had to survive every step in between. Attention lets the first word be read again at the last word, which is why long dependencies stopped being a special problem.

The other advantage is parallelism. A recurrent network cannot process word five until it has processed word four, so a graphics card has nothing to do with the rest of the sentence. Attention computes every position at once, because the scores for all pairs can be computed in one matrix multiply, which is the reason the architecture could be scaled by adding hardware. The paper that introduced it was published by Ashish Vaswani and colleagues in 2017 under the title Attention Is All You Need, and the title was the argument. The recurrent machinery that everyone assumed was necessary turned out to be replaceable by a mechanism that only ever compares pairs, and the field changed direction within a year.

::fig /diagrams/embeddings-and-attention/ctx.png | Attention rewrites each vector using its context, so the same word gets different vectors in different sentences.

The cost of all this is quadratic in the length of the sequence, because every word is compared with every other word. Doubling the context quadruples the attention work, which is why long context models are expensive and why so much effort goes into approximations that avoid the full comparison. This is also the point where the residual stream becomes the useful way to think about a transformer. Every block reads from the stream, computes something, and adds its result back, so the vector for a token is a running sum of contributions from every layer rather than a value that gets replaced. Nothing is overwritten, and the final prediction is read off the sum.

::fig /diagrams/embeddings-and-attention/order.png | Attention on its own has no notion of order, which is why the next section exists.

## Position, and the block

Attention has no sense of order, which is a problem for language. The sentence the dog bit the man and the sentence the man bit the dog contain the same words and would produce the same attention weights, because nothing in the operation cares where a word sits. The sinusoidal encoding is worth a moment because it is the kind of idea that looks arbitrary until you see the constraint. The pattern has to be different for every position, it has to be computable for a position the model never saw in training, and it has to make relative offsets easy to learn. Sines and cosines at geometrically spaced frequencies satisfy all three, which is why the same formula is still in the textbooks. Rotary embeddings also explain why context lengths could grow. Because the rotation depends only on the difference in position, a model trained on sequences of two thousand tokens can be extended to eight thousand by slowing the rotation down, which is what the interpolation methods do. The weights do not change, and the model's sense of distance is rescaled.

::fig /diagrams/embeddings-and-attention/posenc.png | A positional signal is added to each word's vector so that order survives the attention.

The first fix, published with the transformer in 2017, was to add a pattern of sines and cosines to each word's vector, with a different frequency for each dimension. The pattern for position ten is different from the pattern for position eleven, and the difference is the same for every pair of adjacent positions, which lets the model learn relative offsets.

The modern fix is rotary position embedding, published by Jianlin Su and colleagues in 2021. Instead of adding anything, it rotates the query and key vectors by an angle proportional to their position, so the dot product between two words depends on the difference in their positions rather than on either one alone. That property is what lets a model trained on short sequences handle longer ones.

The second problem is that a language model must not see the future. When it is predicting the next token, the tokens after the current position do not exist yet, so the attention weights for them are set to zero before the softmax. That mask is a matrix of minus infinity above the diagonal, and it is the difference between a model that can generate text and one that can only look at it.

The mask is also what makes training efficient. A model can be shown a whole document at once and asked to predict every next token in it, because the mask stops each position from seeing the answer. One pass over a thousand tokens gives a thousand training examples, which is why a language model can be trained on text at all.

::fig /diagrams/embeddings-and-attention/mask.png | The causal mask: a token may attend to itself and to everything before it, and nothing after.

Flash attention is the modern answer to the cost of that matrix, published by Tri Dao and colleagues in 2022. It never materialises the full n by n scores, computing them in tiles that fit in the processor's cache and combining the partial results. The arithmetic is identical and the memory drops from quadratic to linear, which is what made long contexts practical.

::fig /diagrams/embeddings-and-attention/maskmath.png | Adding minus infinity before the softmax drives the weight for a future token to exactly zero.

Attention on its own is a mixing operation, and a stack of mixing operations is still linear. The thing that makes a transformer more than a smoothing filter is the small feed forward network that follows each attention layer, which is two linear layers with a nonlinearity between them and is applied to each position separately. The feed forward network inside the block is where most of the parameters live. It expands the width by a factor of four, applies a nonlinearity, and projects back down, so a model with a width of 768 has an inner layer of 3,072. Two thirds of the weights in a transformer sit in those two matrices.

The division of labour that emerged from interpretability work is that attention moves information between tokens and the feed forward layer processes what has arrived. A head can bring the subject of a sentence next to a verb, and the feed forward layer can decide what the combination implies. Neither is useful alone, and the residual connection lets both contribute to the same stream.

The normalisation sits before each sub-layer in most modern models, which is a change from the original ordering and a more stable one. Layer normalisation rescales the vector for each token to have zero mean and unit variance across its features, so the numbers entering the next block are in a predictable range. Without it, a deep stack drifts until the values are either tiny or enormous.

The block is also where width and depth trade against each other. A wide model with few layers can hold a lot of information per token, and a deep model with narrow layers can perform more sequential steps of reasoning. The evidence so far is that depth buys more than width per parameter, which is why the largest models are both deep and wide.

::fig /diagrams/embeddings-and-attention/block.png | One transformer block: attention, then a feed forward network, each wrapped in a residual connection and a normalisation.

Both parts are wrapped in a residual connection, so the output of each is added to its input rather than replacing it. That addition is the reason a network with ninety-six layers can be trained at all, because the gradient has a path back to the start that does not pass through any of the layers. Depth is what turns the block into a model. The early layers attend locally, resolving pronouns and picking up the nearest useful words, and the later layers attend more abstractly, tracking the topic of a paragraph or the state of a calculation. Nothing assigns those roles, and the pattern is consistent enough across models to be treated as a finding. The residual stream also explains why so few parameters are needed for a small change in behaviour. Fine tuning nudges the stream rather than rewriting it, and an adapter that adds a small matrix beside each attention projection can shift the model's style without touching the knowledge underneath. That is the whole basis of the cheap customisation methods.

::fig /diagrams/embeddings-and-attention/stack.png | The stack: the same block repeated, with the residual stream carrying information up the layers.

The width of the model and the number of blocks are the two numbers that define its size. GPT-2 small is twelve blocks deep with a model width of 768 and twelve heads per block. GPT-3 is ninety-six blocks with a width of 12,288 and ninety-six heads, which is about 175 billion parameters in total. Counting parameters explains where the size of a model comes from. Each block has four matrices in its attention and two in its feed forward layer, and their sizes are set by the width. A block at width 768 holds about seven million parameters, so twelve of them plus the embedding table is the 124 million of GPT-2 small, and ninety-six blocks at width 12,288 is the 175 billion of GPT-3. Only the last position's vector is used for the next token prediction, which is a detail that matters for efficiency. A model trained on a document produces a prediction at every position, and the loss averages over all of them, so one forward pass over a thousand tokens yields a thousand training signals. Generating text reads one of them.

::fig /diagrams/embeddings-and-attention/final.png | The last block's output, one vector per token, ready to be turned into a prediction.

## What comes out

The output of the last block is a vector for each token, and a language model needs a probability for every token in the vocabulary. That is one more matrix multiply, by a matrix the same shape as the embedding table, which turns each vector into a score for every possible next token. The scores are called logits, and they are not probabilities until a softmax turns them into one. The softmax is the same operation as in attention, and the temperature is a divisor applied to the logits before it, which flattens or sharpens the distribution without changing the order.

Sampling is the step that turns a distribution into text, and the choice of method changes the output more than the temperature does. Taking the single most likely token every time produces a loop, because the most likely continuation of a loop is the loop. Sampling produces variety, and the truncation schemes that keep only the top few candidates get variety without nonsense. Top-k and nucleus sampling are the truncation schemes that go with temperature. Keeping only the k most likely tokens, or the smallest set whose probabilities add up to p, removes the long tail where a model's estimates are worst. With a temperature of one and a top-p of 0.9, the output is varied without being random.

::fig /diagrams/embeddings-and-attention/temp.png | Temperature divides the logits before the softmax. A low temperature sharpens, a high one flattens.

A temperature of zero is the limit where the model always picks the single most likely token, which is deterministic and repetitive. A temperature of one is the distribution the model was trained to produce, and anything above one flattens it towards uniform, which produces text that is surprising and often incoherent. The unembedding matrix is often tied to the embedding matrix, so the same numbers are used to turn a token into a vector and a vector into a token. That saves a large fraction of the parameters in a small model, and it encodes a reasonable assumption, which is that a word's meaning and its likelihood should live in the same space.

The arithmetic of one forward pass is worth a rough count, because it explains why the hardware matters so much. A model with a hundred billion parameters does about two hundred billion multiply and add operations per token, since each parameter is used once. Generating a hundred words is therefore tens of trillions of operations, and a graphics card is involved because it does those in parallel.

Batching is the other half of the efficiency story. A graphics card is idle when it processes one sequence, so a server runs dozens at once and pads them to a common length. The padding is wasted arithmetic, which is why the serving systems that avoid it are worth real money, and why the shape of a request changes its cost.

::fig /diagrams/embeddings-and-attention/stages.png | The whole forward pass: tokenise, embed, add position, run the blocks, unembed, sample.

Generation runs that forward pass once per token, and the naive version recomputes everything from scratch for every new token. The key value cache is the fix: the keys and values for tokens already processed do not change, so they are stored and reused, and each new token only computes its own query against the stored ones. The numbers make the memory problem concrete. A model with 32 layers, 32 heads, a head width of 128 and a context of 8,000 tokens stores about two gigabytes of cache per sequence, in 16 bit precision. Serving a hundred conversations at once is therefore two hundred gigabytes of memory before the weights are counted.

The cache is also why the first token of a reply is slow and the rest are fast. The prompt has to be processed in one full pass, which is compute bound, and every token after it reuses the cache and is memory bound. That asymmetry is why time to first token and tokens per second are quoted as separate numbers.

::fig /diagrams/embeddings-and-attention/kv.png | The key value cache keeps what earlier tokens already computed, so each new token costs one step rather than a full pass.

The cache is why memory is the binding constraint on long conversations. Its size grows with the context length, the number of layers, the number of heads and the width of each head, and for a large model with a long context it can exceed the memory used by the weights themselves. The limitations follow from the design and are worth naming. Attention compares every token with every other, so cost grows with the square of the context. There is no memory between conversations, so everything the model knows about you has to be in the prompt. And the training objective rewards plausible continuations, which is not the same thing as true ones. The closing thought is that the architecture is almost embarrassingly simple for what it does. There is a lookup table, four matrix multiplies, a softmax, a small network and an addition, repeated until the model is deep enough. Everything that looks like understanding emerges from that arrangement being trained on enough text, which is either the most impressive fact in computing or the most unsettling, depending on the day.

::fig /diagrams/embeddings-and-attention/recap.png | The whole chapter in one picture: words to vectors, vectors to context, context to a prediction.

The thing worth taking away is that none of this is a model of language in the linguistic sense. There is no grammar, no parse tree and no notion of a sentence. There is a table of vectors that moved because moving them lowered a loss. There is an operation that lets each vector look at its neighbours, and a stack of those operations deep enough to build up the structure that grammar describes.

That is why the same machinery handles code, arithmetic and prose without any change. A transformer does not know what a word is, it knows which vectors have been useful in which company, and the attention weights are the mechanism by which the company is taken into account. The cost of the design is the quadratic attention and the enormous parameter count, and the benefit is that one architecture replaced almost every specialised system in the field within five years. Everything in the next chapters of this series is a variation on the block described here, and the variations are mostly about how to make it bigger, cheaper or longer.
