<!-- chunk 8511.34f1417a3bfd6324.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /data-and-compression/entropy-and-compression/hero.png | Arithmetic encoding of the string 'AAD' | 2400x1016

I know I say this about a lot of stuff, but compression is truly one of my favorite pieces of computer science. It's just so clever and elegant, and it has such a huge impact on how we use technology every day.

The idea that you can reduce a piece of information down to its smallest possible form, and then reconstruct it perfectly later, is just mind-blowing to me. Not to mention that some of the algorithms we use to do this are just pure genius.

---

## How much information is in a message?

Before you can squash anything you have to answer an oddly slippery question, which is how much stuff is actually in a piece of data. A file that is a megabyte on disk might hold a megabyte of information, or it might hold one sentence padded out with a million blank spaces. The size on disk tells you how much room the data takes up, not how much it has to say.

The useful definition comes from Claude Shannon's 1948 paper, and it is built on surprise rather than size. A message carries information in proportion to how unlikely it was. Told that the sun rose this morning, you have learned nothing. Told that it snowed in Mumbai, you have learned something, because the second event is rare and the first is not.

::fig /diagrams/entropy-and-compression/surprise.png | Three messages arranged from expected to surprising |

That intuition turns into a number with one clean rule, which is that independent events should have information that adds up. If you flip a coin and then roll a die, the total surprise should be the surprise of the flip plus the surprise of the roll. The only function with that property is a logarithm, and the base of the logarithm picks the unit. Base two gives bits, which is the unit that matters for computing because a bit is what a wire or a memory cell can hold.

::fig /diagrams/entropy-and-compression/logcurve.png | The surprise of an outcome, minus log base 2 of its probability, plotted against probability |

So the information content of an event with probability p is minus log base two of p. A coin flip with two equally likely outcomes costs one bit. A fair die roll costs about 2.58 bits, because there are six outcomes and log base two of six is not a whole number. A lottery win costs about twenty bits if the odds are a million to one, which sounds like a lot until you remember that a million is only twenty doublings.

Entropy is the average of that quantity over all the possible outcomes, weighted by how often each one happens. For a fair coin it is exactly one bit. For a coin that comes up heads ninety per cent of the time it is about 0.47 bits, because the outcome is predictable and predictability is the enemy of information. A coin that always comes up heads has zero entropy, since you already knew the answer before the flip.

::fig /diagrams/entropy-and-compression/coins.png | A table of coin flips, outcomes and bits needed |

::fig /diagrams/entropy-and-compression/coinent.png | Entropy of a coin as its probability of heads changes |

The curve has a shape worth remembering. It peaks at one bit when the coin is fair, falls to zero at both extremes, and is symmetric because a coin biased towards heads carries the same information as one biased towards tails. Entropy is largest when every outcome is equally likely, which is another way of saying that a uniform distribution is the hardest thing to guess.

::fig /diagrams/entropy-and-compression/weather.png | Weather station probabilities as bars, against a fixed 2 bit code and the roughly 0.62 bit entropy |

That number is a floor, not a target. Shannon's source coding theorem says that no lossless code can use fewer bits per symbol than the entropy of the source, on average, and that codes exist which get arbitrarily close. It also says the reverse, which is that any code shorter than the entropy must lose information. A file that claims to compress below its entropy is either lying or has a model that knows something you did not account for.

::fig /diagrams/entropy-and-compression/floor.png | A number line with the entropy floor marked and the impossible region below it |

This is why compression is not magic. The entropy of a source is a property of the source, and no algorithm changes it. What an algorithm does is find a representation that approaches the floor, and the difference between a good compressor and a great one is how much of the structure in the data its model captures. A text file and a JPEG of the same photograph can both be compressed, and the amounts differ wildly because the structure in them differs.

::fig /diagrams/entropy-and-compression/random.png | Repeating data, English text and random bits shrink by very different amounts |

Random data is the extreme case. If every byte is independent and uniformly distributed, the entropy is eight bits per byte and no compressor can do anything with it. This is the reason an encrypted file does not compress, and it is a useful test: if your compressor shrinks an encrypted archive, something is wrong with either the cipher or the compressor.

There is a proof that no compressor can win everywhere, and it is short enough to hold in your head. Consider every file of two bytes, of which there are sixty-five thousand five hundred and thirty-six. Now consider every file of one byte, of which there are two hundred and fifty-six. If every two-byte file compressed to one byte or less, then by the pigeonhole principle many different inputs would have to map onto the same output, and the decompressor would have no way to tell which one to restore.

::fig /diagrams/entropy-and-compression/pigeon.png | Many two byte files must map onto fewer one byte files |

So for every compressor there must exist files that grow when compressed, and in practice they are easy to find. Feed a compressor random data and it will add a header and some framing and hand you back something slightly larger. That is not a bug. It is a consequence of the counting argument, and it is why every serious format has a stored mode that gives up and writes the bytes unchanged.

The practical version of the argument is that compression works by finding slack, and there are exactly two kinds. The first is unequal symbol frequencies, where some values appear far more often than others and a code that gives the common ones fewer bits wins. The second is dependence, where the next value can be predicted from the ones before it, and a code that encodes only the surprise wins. Every algorithm in this chapter is one of those two ideas, or both of them stacked.

::fig /diagrams/entropy-and-compression/slack.png | The two places compression finds slack: unequal symbols and dependent symbols |

English text has both. The letter E appears far more often than Z, and the letter after Q is almost always U. That is why a text file compresses to a third of its size while a compressed archive of the same length does not compress at all. It is also why a JPEG of a photograph is smaller than the raw pixels by an order of magnitude, while a JPEG of noise is not.

::fig /diagrams/entropy-and-compression/letters.png | Approximate letter frequencies in English as bars, with E far above Z |
## Finding patterns

The simplest way to exploit dependence is to notice that the same value repeats. A fax is the canonical example, because a scanned page is mostly white and each row of pixels is a long run of identical values interrupted by a few dark ones. Write down each run as a length and a value, and the row gets much shorter without any cleverness at all.

::fig /diagrams/entropy-and-compression/fax.png | One row of a fax drawn as squares, grouped into runs |

Run-length encoding is that idea in its entirety, and it is the algorithm behind the compression in fax machines, in BMP files and in the enormous sprites of early video games. It is fast, it needs no model, and it is trivially decodable. It is also useless on data that does not repeat in runs, because every change of value costs a length and a value where the original cost a single byte.

::fig /diagrams/entropy-and-compression/rle.png | Run-length encoding turns 67 characters into 18 |

That failure matters, because it is the first appearance of a theme that runs through the chapter. A compressor is a bet about the structure of the data, and every bet loses on the wrong input. RLE doubles the size of a string that alternates between two values, which is why a format that uses it always has a fallback mode. It is also why a good general purpose compressor is a collection of bets with a mechanism for choosing between them.

::fig /diagrams/entropy-and-compression/rlebad.png | Run-length encoding doubles the size of ABCDEF |

Variable-length codes attack the other kind of slack, which is unequal frequency. Common symbols should get short codes and rare symbols should get long ones, so that the average length lands closer to the entropy. Morse code is the familiar example, and its design shows the principle plainly: E is a single dot because E is the most common letter in English, and Q is dash dash dot dash because Q is rare.

::fig /diagrams/entropy-and-compression/morse.png | A table of Morse codes: short ones for common letters, long for rare ones |

Morse has a flaw that every code designer after it had to fix, which is that it is not uniquely decodable without the gaps. The sequence dot dash can be read as A, or as E followed by T, and the only thing separating them is the timing of the pause. That works for a human operator and it fails for a machine, which is why digital codes add a constraint: no codeword may be a prefix of another.

::fig /diagrams/entropy-and-compression/ambig.png | The Morse sequence dot dash could be A, or E followed by T |

A prefix-free code is uniquely decodable by construction. Read bits from the stream one at a time, and the moment the bits match a codeword, emit that symbol and start again. There is never a choice to make, because no codeword can be the beginning of a longer one. The same idea drawn as a tree is easier to see: symbols live at the leaves, and decoding is a walk from the root that stops when it hits a leaf.

::fig /diagrams/entropy-and-compression/badcode.png | A code where C starts with the code for A is ambiguous |

::fig /diagrams/entropy-and-compression/codetree.png | A prefix-free code drawn as a binary tree with symbols on the leaves |

::fig /diagrams/entropy-and-compression/decodestream.png | A bit stream decoded left to right into symbols |

Huffman coding, published in 1952, finds the best prefix-free code for a known set of frequencies, and it is one of the few algorithms in computer science that is provably optimal at what it does. The method is almost embarrassingly simple. Put every symbol in a pool weighted by its frequency, repeatedly take the two lightest, join them under a new node whose weight is their sum, and put that node back. When one node is left, it is the tree.

::fig /diagrams/entropy-and-compression/hstart.png | Counting the symbols in ABRACADABRA |

::fig /diagrams/entropy-and-compression/hm1.png | Merging the two rarest symbols, C and D |

::fig /diagrams/entropy-and-compression/hm2.png | Merging B and R |

::fig /diagrams/entropy-and-compression/hm3.png | Merging CD with BR, then the last two |

The reason it is optimal is an exchange argument. In any optimal code the two least frequent symbols must be siblings at the deepest level, because if they were not you could swap them with something deeper and shorten the code without lengthening anything else. Merging them and solving the smaller problem recursively is what the algorithm does, so by induction the tree it builds is optimal.

::fig /diagrams/entropy-and-compression/htree.png | The finished Huffman tree with the code for each letter |

::fig /diagrams/entropy-and-compression/hbits.png | Bits needed for ABRACADABRA in ASCII, fixed 3 bit codes and Huffman |

Huffman has one limitation that matters in practice, which is that it spends a whole number of bits per symbol. A symbol that appears ninety per cent of the time deserves about 0.15 bits, and the best Huffman can do is give it one bit, so the code is up to a bit per symbol worse than the entropy. For a large alphabet that waste is small, and for a binary source it is enormous, which is why Huffman is rarely used alone on data with a skewed binary distribution.

::fig /diagrams/entropy-and-compression/hwaste.png | A 90 percent symbol deserves 0.15 bits but Huffman spends a whole bit |

The other practical problem is that Huffman needs the frequencies before it can build the tree, so the table has to travel with the compressed data. A table of two hundred and fifty-six code lengths costs a few hundred bytes, which is nothing on a megabyte and a disaster on a small file. That is why formats that use Huffman either fix the table in advance, as JPEG does with its standard tables, or compress the table itself, as DEFLATE does.

Arithmetic coding removes the whole-number limitation by giving up on the idea of a codeword per symbol. Instead it represents the entire message as a single number between zero and one, and it narrows that interval as it reads. Start with the range from zero to one, split it into chunks proportional to each symbol's probability, and pick the chunk belonging to the first symbol. Then split that chunk the same way for the second symbol, and keep going.

::fig /diagrams/entropy-and-compression/arith0.png | The interval from 0 to 1 split into chunks by probability |

::fig /diagrams/entropy-and-compression/arith1.png | Zooming into the chunk for the first A |

::fig /diagrams/entropy-and-compression/arith2.png | Zooming into the chunk for the second A |

::fig /diagrams/entropy-and-compression/arith3.png | Zooming into the chunk for D, leaving the interval 0.288 to 0.36 |

The message is now any number inside the final interval, and the encoder writes the shortest binary fraction that falls inside it. The decoder does the reverse: it takes the number, works out which chunk it falls in, emits that symbol, narrows the interval, and repeats. No codeword needs to be a whole number of bits, so the output can approach the entropy as closely as the precision allows.

::fig /diagrams/entropy-and-compression/arithdec.png | A number falling into the chunk for A, which the decoder reads |

::fig /diagrams/entropy-and-compression/arithwidth.png | The interval width shrinking with each symbol |

That is a real gain over Huffman, and it is why arithmetic coding appears in the formats that care most about the last few per cent: JPEG 2000, H.264, and the CABAC coder inside HEVC and AV1. The cost is that it is fiddly to implement. The interval shrinks until it can no longer be represented, so the encoder has to renormalise by emitting bits and rescaling. Every step has to be done in integer arithmetic with exact bounds, or the encoder and decoder drift apart.

The other cost is historical rather than technical. Arithmetic coding was covered by patents for years, which is why older web formats used Huffman tables and why a generation of engineers learned Huffman and never learned arithmetic. The patents expired, and the modern codecs use the better method, which is a reminder that the algorithms that win are not always the ones that are best.
## Dictionaries

Everything so far has been about symbols and their frequencies. The next idea ignores symbols and looks for repeated strings, which is the kind of structure text and code have in abundance. The LZ77 algorithm, published by Lempel and Ziv in 1977, keeps a sliding window over the last few thousand bytes of input and, at each position, looks for the longest match it has already seen.

::fig /diagrams/entropy-and-compression/lzwindow.png | A sliding window over text with a match found earlier in the window |

When it finds one, it emits a pair: how far back the match starts, and how long it is. When it does not, it emits the byte literally. The output is a stream of literals and back-references, and the decoder rebuilds the original by copying from the window as it goes. There is no entropy coding in the base algorithm at all, and yet it compresses text well, because a repeated phrase becomes two small numbers.

::fig /diagrams/entropy-and-compression/lzout.png | LZ77 output mixing literals and distance length pairs |

The overlap trick is the part that looks wrong and is not. If the copy length is larger than the distance back, the decoder copies bytes it has just written, which means a run of a single character can be encoded as a distance of one and a length of a thousand. That is how LZ77 gets run-length encoding for free, and why the format needs no separate mechanism for long runs.

::fig /diagrams/entropy-and-compression/lzoverlap.png | A copy longer than its distance repeats the last character |

LZ78, published a year later, took the other approach and built an explicit dictionary of strings as it read, giving each new string a number. That became LZW, the algorithm inside GIF and inside the compress utility of early Unix. LZW is fast and simple, and it has a licensing history that explains why GIF spent a decade surrounded by patent trouble and why PNG exists at all.

DEFLATE is what you meet most often, because it is inside gzip, zlib, PNG and ZIP. It is LZ77 followed by Huffman coding, which means it exploits both kinds of slack in sequence: the LZ stage removes repeated strings and the Huffman stage squeezes the symbol frequencies of the result.

::fig /diagrams/entropy-and-compression/deflate.png | DEFLATE runs LZ77 then Huffman coding |

The detail that makes DEFLATE work is that it uses two separate Huffman trees, one for literals and match lengths and one for distances, because the distributions are completely different. A match length of three is common and a distance of one is common, but they are not the same kind of number and they should not share a code space. DEFLATE also builds its trees per block and stores them compactly at the head of the block, so the code adapts to the data without a large fixed cost.

::fig /diagrams/entropy-and-compression/deflateblock.png | Inside a DEFLATE block: a literal and length tree, a distance tree and the symbols |

Modern compressors are refinements of the same two ideas rather than replacements. LZMA, inside 7-Zip and xz, uses a much larger window, a range coder instead of Huffman, and a context model that predicts the next byte from the previous ones. Zstandard trades some ratio for speed and is now the default in a lot of infrastructure, because decompression speed matters more than the last few per cent of size when you are serving a request. Brotli is tuned for the web and ships a built-in dictionary of common HTML and JavaScript fragments.

::fig /diagrams/entropy-and-compression/timeline.png | Compression formats from LZ77 to Zstandard |

The most powerful compressors do not look for repeated strings at all. They build a model that predicts the next symbol, and they encode only how wrong the prediction was. This is the idea behind PPM, context mixing and the family of compressors that win the Hutter Prize, and it is also, more or less exactly, what a language model does.

::fig /diagrams/entropy-and-compression/modelcoder.png | A model predicts the next symbol and an arithmetic coder turns that into bits |

A context model in a compressor is a table of statistics: given the last few symbols, what came next last time. PPM uses contexts of increasing length, falling back to shorter ones when a long context has not been seen. Context mixing runs several models at once, each with a different idea about what matters, and combines their predictions with weights that are learned as it goes.

::fig /diagrams/entropy-and-compression/paq.png | Several models vote and a small neural network weighs them into one prediction |

The results are remarkable and they explain something about large language models that is easy to miss. A text compressor that predicts the next token from context is doing the same computation as a language model, and the compression ratio is a direct measure of how well the model understands the text. When a paper reports that a model compresses a corpus to a certain number of bits per byte, it is reporting predictive power in the only unit that has a lower bound.

::fig /diagrams/entropy-and-compression/llmcomp.png | A language model feeding an arithmetic coder |

There is a practical limit on all of this, which is that decompression has to be possible. A compressor that uses a model has to reproduce the model's state exactly at decode time, so the decoder must run the same computation in the same order. That is why a huge neural model makes a poor general purpose compressor: it may predict beautifully, but the decoder has to run the model too, and that cost is paid on every file.

Burrows-Wheeler is the odd one out, and it is worth a paragraph because it looks like magic until you see the trick. Take the input, generate every rotation of it, sort the rotations, and write down the last column. The result is a string in which identical characters cluster together, because the sorted order puts similar contexts next to each other. Compress that with a move-to-front transform and a Huffman coder and the ratio beats DEFLATE on text. bzip2 is that whole pipeline, and the reason it never displaced gzip is that it is much slower and needs the entire block in memory.

PNG gets its gains from a different trick, which is prediction rather than coding. Before compressing, each row of pixels is filtered against the row above it, so a smooth gradient becomes a row of zeros and a photograph becomes mostly small numbers. The filtered data then goes through DEFLATE, which handles a stream of small numbers far better than raw pixel values. The filter choice is per row and stored in a byte at the head of the row, which is why an encoder can try several filters and keep the one that compresses best.

Video compression adds a dimension that text does not have, which is time. The encoder does not compress each frame on its own. It compresses one frame fully and then encodes the following frames as a description of how they differ: which blocks moved where, how the brightness changed, what is new. A motion vector is a two-dimensional LZ77 match, and the same intuition applies, because the encoder is finding a piece of the previous picture that matches the current one and writing down where to find it.

Audio has the same two families. FLAC is lossless and does what this chapter describes, which is linear prediction followed by entropy coding: predict the next sample from the previous ones, and encode the difference. Opus is lossy and throws away what the ear will not miss, which is a different problem for a different chapter, but it still ends with an entropy coder squeezing the symbols it decided to send.

Adaptive Huffman coding is the answer to the table problem, and it is rarely used now because arithmetic coding does the job better. Instead of computing frequencies in a pass over the data, the encoder starts with every symbol equally likely and updates the tree as it goes. The decoder rebuilds the same tree from the same symbols, so no table has to be transmitted. The cost is that the tree has to be rebuilt or rebalanced often, which makes it slower than the two-pass version and slower than arithmetic coding.

Small files are where the general purpose compressors struggle, and the modern answer is a trained dictionary. If you know that every file you compress will be a JSON API response with the same field names, you can compress a corpus of those responses once. Ship the resulting dictionary with the decoder and use it as the starting point for every file. Zstandard and Brotli both support this, and it turns a five hundred byte response into a hundred bytes without changing the format at all.

The engineering trade-offs are more interesting than the algorithms, once the algorithms are understood. Decompression speed is usually what matters in a server, because you decompress far more often than you compress, and a format that is ten per cent smaller but twice as slow is the wrong choice. Memory is the second constraint. A larger window finds longer matches and compresses better, but the decoder has to hold the whole window in memory, which is why a phone browser and a backup tool use different settings.

Streaming is the third. A compressor that needs the whole file before it can emit a byte is useless for a network connection, so most formats are designed to emit blocks that can be decoded as they arrive. That is why gzip output is a sequence of independent blocks with a flush marker, and why a video stream can start playing before the file has finished downloading. Every one of those choices costs a little ratio and buys a property that matters more.

There is one more thing worth saying about the difference between lossless and lossy, because the two are often discussed as if one were a better version of the other. Lossless compression is bounded by the entropy of the data, and no cleverness gets past that bound. Lossy compression is bounded by what the viewer will notice, which is a property of human perception rather than of the data. That is why a lossy format can beat the entropy bound so easily. It is not compressing the same information, it is throwing some of it away and calling the rest the message.

One more idea deserves a paragraph, because it makes compression feel like a magic trick the first time you meet it. A compressor does not have to know what the data means. It only has to predict the next symbol better than chance, and prediction can come from anywhere: a table of frequencies, a match in a window, a model of English, or a trained network. Every improvement in compression over seventy years has come from a better predictor rather than a better coder, and the coders have been close to optimal since the sixties.

That is why the history of the field reads as a sequence of better models. Shannon gave the bound, Huffman gave an optimal code for a fixed model, Lempel and Ziv gave a model that finds its own repetition, and the context mixing compressors gave a model that learns as it reads. Each step found structure the previous one could not see, and each got closer to the entropy of real data without reaching it. The true entropy of English, or of a photograph, is not something anybody knows how to compute.

The practical consequence is that compression is domain knowledge in disguise. A compressor that knows about executable code does better on executables than one that does not, which is why there is a special mode in xz for binaries. A compressor that knows about fonts does better on fonts, and one that knows about DNA does better on DNA. When a compression ratio looks impossible for a general purpose tool, the explanation is almost always that the tool was given a model of the data rather than that it found a loophole in information theory.

There is also a lesson about what counts as a good compressor for a job. The Hutter Prize rewards the best compression of a hundred megabytes of Wikipedia text, and the winners are always slow, complicated and useless for anything else. The compressor in your web server is fast, simple and compresses worse, and it is the right choice because it runs a million times a day. Neither is the best compressor in the abstract, because the abstract does not exist: there is only the compressor that fits the constraint you actually have.

Finally, it is worth noticing how much of the modern world is built on the assumption that data compresses. A video stream at four megabits per second is a compressed representation of a scene that would otherwise need a gigabit. A phone that stores a thousand photographs on a chip the size of a fingernail is relying on JPEG. A database that keeps ten years of logs is relying on the fact that logs are repetitive. None of it would work at the raw bit rate, and none of the algorithms that make it work are complicated once you have seen the two ideas at the centre of this chapter.

The leaderboards make the trade visible in a way that prose cannot. On the standard text corpus of a hundred million bytes, gzip lands somewhere near thirty million bytes, bzip2 near twenty-nine, xz near twenty-five, and the best context mixing compressors near twenty. The last five million bytes are worth days of computation and gigabytes of memory, and no web server will ever pay that price. What matters is the shape of the curve: the first twenty per cent of the gain is cheap, the next ten is expensive, and the last five is a research project.

Web compression has settled on a different point on that curve. Brotli and Zstandard both reach most of the gain that DEFLATE misses, both are fast enough to run on every request, and both are supported by every current browser. A static asset compressed with Brotli at maximum settings and served with a cache header costs nothing at runtime, which is why build pipelines compress once and servers just hand over the bytes.

There is one last thing worth knowing about how compression interacts with everything else in a computer. The size of a file is not the only cost. A compressed file has to be decompressed, which takes time and memory, and a badly chosen format can make a program slower even though the file is smaller. That is why a database will sometimes store a column uncompressed: the query reads it more often than it writes it, and the decompression cost is paid on every scan. Compression is a trade between size, speed and memory, and every format picks a different point on that triangle.

Two details decide whether a compressor feels instant or broken in a browser. The first is the difference between compressing a static asset once at build time and compressing a response on every request. The second is whether the compressor can stream, because a page that waits for the whole response before it starts rendering feels slower even if the bytes arrive sooner. Both are the kind of thing that never appears in a compression benchmark and always appears in a performance profile.

None of it changes the underlying arithmetic. Every byte you save is a byte that some model predicted well, and every model is a bet about structure. The field looks like a collection of tricks and is really a single idea applied at different levels of sophistication, which is that the smallest way to say something is to say only what the listener could not have guessed.

## What compression teaches us

Compression is a good place to end a book about how computers work, because it makes the abstract concrete. Entropy is a number you can compute. A model is a set of statistics you can hold in a table. A code is a tree you can walk. Nothing in this chapter needs a leap of faith, and the field can be derived from two observations about data: some symbols are more common than others, and some symbols can be predicted from the ones before them.

The other lesson is about the difference between information and representation. A file is a representation, and its size is a property of the representation rather than of the information inside it. Two files can hold the same information at wildly different sizes, and the job of compression is to find the smallest representation that still allows an exact reconstruction. That is also the job of every other format in this site. A vector image, a video codec and a font are all answers to the same question, which is how little you can write down and still get the thing back.

The strongest general purpose compressors in the world are context mixing machines, and their architecture is worth knowing because it is the same architecture as a small neural network. Take a dozen models, each looking at a different feature: the last byte, the last two bytes, the byte at the same position in the previous line, whether the current position is inside a word. Each produces a probability for the next bit. A mixer weights them, the weights are updated after every bit by gradient descent, and the result feeds an arithmetic coder.

That description would be a fair summary of a language model as well, which is the point. The difference is scale and purpose rather than kind. A compressor's model has to run on the decoder's machine, so it is measured in megabytes and milliseconds. A language model's does not, because the model is shipped once and used for many tasks, so it can be measured in gigabytes and seconds. Both are doing prediction, and both are scored in bits per symbol.

The last lesson is that the answer depends on what you know. A compressor with a better model compresses better, and a model is knowledge about the data. That is why the best compressor for a specific kind of file is always the one written by someone who understands that kind of file, and why a general purpose compressor cannot beat a specialist on the specialist's own data. It is also why the boundary between compression and machine learning has largely dissolved, since both are in the business of predicting what comes next, and both are measured in bits.
