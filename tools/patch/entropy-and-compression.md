@@ Or to flip it around, the number of bits you need is the base-2 logarithm
::dg coins | A table of coin flips, outcomes and bits needed. | 
::dg surprise | Three messages arranged from expected to surprising. | 

@@ The rarer the outcome, the more it tells you when it happens.
::dg logcurve | The surprise of an outcome, minus log base 2 of its probability, plotted against probability. | 

@@ Compare that with the 2 bits we were spending
::dg weather | Weather station probabilities as bars, against a fixed 2 bit code and the roughly 0.62 bit entropy. | 

@@ A source that always says the same thing has an entropy of zero
::dg coinent | Entropy of a coin as its probability of heads changes. | 

@@ It's the floor that every compression algorithm in history is trying to reach
::dg floor | A number line with the entropy floor marked and the impossible region below it. | 

@@ you've run into Shannon's wall.
::dg random | Repeating data, English text and random bits shrink by very different amounts. | 

@@ A compressor that makes some files smaller *must* make others bigger
::dg pigeon | Many two byte files must map onto fewer one byte files. | 

@@ patterns are just another word for low entropy.
::dg slack | The two places compression finds slack: unequal symbols and dependent symbols. | 

@@ If we gave common symbols short codes and rare symbols long ones, the average would drop.
::dg letters | Approximate letter frequencies in English as bars, with E far above Z. | 

@@ Let's tackle them one at a time, starting with the first.
::dg fax | One row of a fax drawn as squares, grouped into runs. | 

@@ Eighteen characters, from a simple scan.
::dg rle | Run-length encoding turns 67 characters into 18. | 

@@ A decent implementation has to notice this and fall back to storing the data as it is.
::dg rlebad | Run-length encoding doubles the size of ABCDEF. | 

@@ which is a surprisingly good way to get a frequency table in the 1830s.
::dg morse | A table of Morse codes: short ones for common letters, long for rare ones. | 

@@ A computer only has ones and zeros, and no silence
::dg ambig | The Morse sequence dot dash could be A, or E followed by T. | 

@@ you know that symbol is done.
::dg badcode | A code where C starts with the code for A is ambiguous. | 

@@ no code can be a prefix of another.
::dg codetree | A prefix-free code drawn as a binary tree with symbols on the leaves. | 
::dg decodestream | A bit stream decoded left to right into symbols. | 

@@ Let's try it on the word `ABRACADABRA`.
::dg hstart | Counting the symbols in ABRACADABRA. | 
::dg hm1 | Merging the two rarest symbols, C and D. | 
::dg hm2 | Merging B and R. | 
::dg hm3 | Merging CD with BR, then the last two. | 
::dg htree | The finished Huffman tree with the code for each letter. | 

@@ The common `A` gets a single bit and the rare letters get three.
::dg hbits | Bits needed for ABRACADABRA in ASCII, fixed 3 bit codes and Huffman. | 

@@ Huffman rounds it up to one, which is more than six times too many.
::dg hwaste | A 90 percent symbol deserves 0.15 bits but Huffman spends a whole bit. | 

@@ Say we have three symbols with `A` at 60%, `B` at 20% and `D` at 20%:
::dg arith0 | The interval from 0 to 1 split into chunks by probability. | 

@@ and pick the chunk for the second symbol.
::dg arith1 | Zooming into the chunk for the first A. | 
::dg arith2 | Zooming into the chunk for the second A. | 
::dg arith3 | Zooming into the chunk for D, leaving the interval 0.288 to 0.36. | 

@@ The decoder reverses the process
::dg arithdec | A number falling into the chunk for A, which the decoder reads. | 

@@ which is the sum of each symbol's `-log2(p)`.
::dg arithwidth | The interval width shrinking with each symbol. | 

@@ Their idea was: don't write something out again if you've already written it.
::dg lzwindow | A sliding window over text with a match found earlier in the window. | 

@@ (copy 8 chars from 24 back: "the cat ")
::dg lzout | LZ77 output mixing literals and distance length pairs. | 

@@ LZ77 contains run-length encoding as a special case, for free.
::dg lzoverlap | A copy longer than its distance repeats the last character. | 

@@ runs LZ77 first to remove repeated strings
::dg deflate | DEFLATE runs LZ77 then Huffman coding. | 
::dg deflateblock | Inside a DEFLATE block: a literal and length tree, a distance tree and the symbols. | 

@@ find repeats, then entropy-code what's left.
::dg timeline | Compression formats from LZ77 to Zstandard. | 

@@ The better the prediction, the better the compression.
::dg modelcoder | A model predicts the next symbol and an arithmetic coder turns that into bits. | 

@@ The combined prediction goes into an arithmetic coder.
::dg paq | Several models vote and a small neural network weighs them into one prediction. | 

@@ to compress something well, you have to understand it.
::dg llmcomp | A language model feeding an arithmetic coder. | 

@@ That's essential for text, code, and spreadsheets
::dg lossy | Lossless and lossy compression compared. | 

@@ The usual structure of a lossy codec is a pipeline of three steps:
::dg senses | What people cannot perceive in sound, colour and detail. | 

@@ All those zeros are extremely cheap to store.
::dg lossypipe | The lossy pipeline: transform, quantise, entropy code. | 
::dg quant | A block of values before and after rounding small ones to zero. | 

@@ re-expresses each 8×8 block of pixels as a sum of waves
::dg dct | Slow, medium and fast waves that add up to a block. | 

@@ so there's no perfect compressor, and we can never know how close to the limit we are.
::dg kolm | The digits of pi look random but a short program produces them. | 
