<!-- chunk 8511.34f1417a3bfd6324.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /data-and-compression/entropy-and-compression/hero.png | Arithmetic encoding of the string 'AAD' | 2400x1016

I know I say this about a lot of stuff, but compression is truly one of my favorite pieces of computer science. It's just so clever and elegant, and it has such a huge impact on how we use technology every day.

The idea that you can reduce a piece of information down to its smallest possible form, and then reconstruct it perfectly later, is just mind-blowing to me. Not to mention that some of the algorithms we use to do this are just pure genius.

---

## How much information is in a message?

Before we can squash anything, we need to answer an oddly slippery question: how much *stuff* is actually in a piece of data? A file that's a megabyte on disk might hold a megabyte of information, or it might hold a single sentence padded out with a million blank spaces. The size on disk tells you how much room the data takes up, not how much it has to say.

In 1948, an engineer at Bell Labs named Claude Shannon published a paper called *A Mathematical Theory of Communication* that made this idea precise, and in doing so more or less invented the information age. His insight was that information is about **surprise**. If I tell you the sun came up this morning, I've told you almost nothing, because you already knew. If I tell you a coin I flipped landed heads, I've told you something, but not much, because it could only have gone two ways. If I tell you which of 1,024 raffle tickets won, I've told you quite a lot.

Shannon measured this in bits. One bit is the amount of information you get from resolving a fair coin flip - a choice between two equally likely outcomes. Two flips give you two bits, because there are four equally likely outcomes. Ten flips give you ten bits, and 1,024 possible outcomes. Or to flip it around, the number of bits you need is the base-2 logarithm of the number of equally likely possibilities.

::fig /diagrams/entropy-and-compression/coins.png | A table of coin flips, outcomes and bits needed. | 
::fig /diagrams/entropy-and-compression/surprise.png | Three messages arranged from expected to surprising. | 

That's a neat idea, but it gets more interesting when the possibilities *aren't* equally likely. Imagine a weather station that reports one of four conditions: sunny, cloudy, rainy or snowy. The obvious way to encode that is two bits per report: `00`, `01`, `10`, `11`. But if the station sits in a desert and it's sunny 90% of the time, that's wasteful. Most of those reports tell you almost nothing.

Shannon's formula gives the surprise of a single outcome as `-log2(p)`, where `p` is the probability of that outcome. A 50% event carries 1 bit. A 25% event carries 2 bits. A 90% event carries only about 0.15 bits, and a 1% event carries about 6.6 bits. The rarer the outcome, the more it tells you when it happens.

::fig /diagrams/entropy-and-compression/logcurve.png | The surprise of an outcome, minus log base 2 of its probability, plotted against probability. | 

## Entropy

If you average that surprise across every possible outcome, weighted by how often each one happens, you get a single number for the whole source. Shannon called it **entropy**, supposedly on the advice of John von Neumann, who told him nobody really understood the word, so he'd always win arguments with it.

```
H = - sum( p(x) * log2( p(x) ) )   for every symbol x
```

Don't be put off by the maths, because it's doing something very intuitive. Entropy is the average number of bits you *need* to describe one symbol from the source. A fair coin has exactly 1 bit of entropy. A coin that lands heads 99% of the time has only about 0.08 bits, because you can almost always guess what's coming. A source that always says the same thing has an entropy of zero: there's nothing to learn.

::fig /diagrams/entropy-and-compression/coinent.png | Entropy of a coin as its probability of heads changes. | 

Our desert weather station, with probabilities of 90%, 5%, 3% and 2%, works out at roughly 0.62 bits per report. Compare that with the 2 bits we were spending, and you can see how much slack there is.

::fig /diagrams/entropy-and-compression/weather.png | Weather station probabilities as bars, against a fixed 2 bit code and the roughly 0.62 bit entropy. | 

And here's the point that makes entropy so important. Shannon proved that it isn't just a measurement, it's a **hard limit**. No lossless compression scheme, however clever, can on average squeeze a source into fewer bits per symbol than its entropy. It's the floor that every compression algorithm in history is trying to reach, and none can go through.

::fig /diagrams/entropy-and-compression/floor.png | A number line with the entropy floor marked and the impossible region below it. | 

This also gives us a nice way to think about randomness. Truly random data has the highest possible entropy, because every bit is a surprise, which is exactly why random data can't be compressed. If you've ever zipped a file that was already zipped and watched it get slightly *bigger*, you've run into Shannon's wall.

::fig /diagrams/entropy-and-compression/random.png | Repeating data, English text and random bits shrink by very different amounts. | 

## Counting arguments

There's an even simpler way to see why you can't compress everything, and it doesn't need any probability at all. It's called the pigeonhole principle, and it's the sort of thing that sounds too obvious to matter until it demolishes a whole industry.

There are only 256 possible one-byte files, but 65,536 possible two-byte files. Suppose you built a compressor that shrinks *every* two-byte file down to one byte. Then you'd have 65,536 inputs mapping to 256 outputs, so many different inputs must share an output, and your decompressor would have no way of knowing which one you started with. A compressor that makes some files smaller *must* make others bigger, or at best leave them the same size.

::fig /diagrams/entropy-and-compression/pigeon.png | Many two byte files must map onto fewer one byte files. | 

Every few years someone announces a revolutionary algorithm that compresses any data, repeatedly, down to almost nothing. It is always wrong, and the pigeonhole principle is why. What real compressors do is make the files we *care about* smaller, at the cost of making the files nobody cares about (random noise) slightly larger. They work because real data is full of patterns, and patterns are just another word for low entropy.

::fig /diagrams/entropy-and-compression/slack.png | The two places compression finds slack: unequal symbols and dependent symbols. | 

## Finding patterns

So how do we exploit those patterns? Broadly there are two places to look for slack, and almost every compression scheme is a combination of both.

The first is that **symbols aren't equally likely**. In English text, `e` turns up all the time and `z` hardly ever, yet in ASCII both take up eight bits. If we gave common symbols short codes and rare symbols long ones, the average would drop.

::fig /diagrams/entropy-and-compression/letters.png | Approximate letter frequencies in English as bars, with E far above Z. | 

The second is that **symbols aren't independent**. In English, a `q` is nearly always followed by a `u`. The word `the` shows up over and over. In a photo of the sky, one blue pixel is probably followed by another blue pixel. The context tells you what's coming, so a lot of what you're storing is redundant.

Let's tackle them one at a time, starting with the first.

::fig /diagrams/entropy-and-compression/fax.png | One row of a fax drawn as squares, grouped into runs. | 

## Run-length encoding

The simplest trick in the book is to exploit repetition directly. If a piece of data contains the same value many times in a row, don't store each copy, store the value once and a count of how many times it repeats.

```
WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW
```

That's 67 characters. Run-length encoded it becomes:

```
12W1B12W3B24W1B14W
```

Eighteen characters, from a simple scan. This is called **run-length encoding**, or RLE, and it's about as old as digital data itself. It was used in the fax machines of the 1980s, where a page of text is mostly long runs of white with the occasional short run of black, and it's still lurking inside formats like BMP, TIFF and PackBits.

::fig /diagrams/entropy-and-compression/rle.png | Run-length encoding turns 67 characters into 18. | 

It's also a very good lesson in the limits of a technique. RLE is brilliant on data with long runs and terrible on data without them. Run it on `ABCDEF` and you get `1A1B1C1D1E1F`, which is twice the size. A decent implementation has to notice this and fall back to storing the data as it is.

::fig /diagrams/entropy-and-compression/rlebad.png | Run-length encoding doubles the size of ABCDEF. | 

## Variable-length codes

Now for the first big idea, which is to give common symbols short codes. This is nothing new: Morse code did exactly this in the 1830s. The most common letter in English, `e`, is a single dot. The rare `q` is dash-dash-dot-dash. Samuel Morse worked out which letters to prioritise by counting the pieces of type in a printer's type-case, which is a surprisingly good way to get a frequency table in the 1830s.

::fig /diagrams/entropy-and-compression/morse.png | A table of Morse codes: short ones for common letters, long for rare ones. | 

But Morse has a problem we need to solve if we want to use it on computers. Morse relies on *pauses* between letters. Without them, `.-` could be `A`, or it could be `E` followed by `T`. A computer only has ones and zeros, and no silence, so we need a code where the end of one symbol is unambiguous without a separator.

::fig /diagrams/entropy-and-compression/ambig.png | The Morse sequence dot dash could be A, or E followed by T. | 

The way to guarantee that is to make sure that **no code is the start of any other code**. This is called a **prefix-free code**. If `A` is `0` and `B` is `10`, then `C` can be `110` or `111`, but it can never be `01`, because that starts with `0`, which is already `A`. With a prefix-free code you can read the stream from left to right, and the moment the bits you've read match a code, you know that symbol is done.

::fig /diagrams/entropy-and-compression/badcode.png | A code where C starts with the code for A is ambiguous. | 

A nice way to picture a prefix-free code is as a {{binary-tree|binary tree}}. Start at the root and treat each `0` as "go left" and each `1` as "go right". Put the symbols at the *leaves* of the tree and the code for each symbol is simply the path you walked to get there. Since symbols only live on leaves, no code can be a prefix of another.

::fig /diagrams/entropy-and-compression/codetree.png | A prefix-free code drawn as a binary tree with symbols on the leaves. | 
::fig /diagrams/entropy-and-compression/decodestream.png | A bit stream decoded left to right into symbols. | 

Now the question is how to build the *best* tree for a given set of frequencies. And this is where we meet one of my favourite stories in computer science.

## Huffman coding

In 1951, David Huffman was a graduate student in Robert Fano's information theory class at MIT. Fano gave his students a choice: take the final exam, or solve an open problem and write a term paper. The problem was how to find the most efficient prefix-free code. Fano himself, along with Shannon, had devised a method that was good but wasn't always optimal, and nobody had proved whether anything better was possible.

Huffman worked on it for weeks, got nowhere, and was about to give up and study for the exam when the answer came to him. It was so simple that he later said he'd never have tried if he'd known how many great minds had already failed at it. His method, {{huffman-coding|Huffman coding}}, is provably the best possible prefix code for a given set of symbol frequencies, and it's still used today.

The trick is to build the tree from the bottom up. Here's the recipe:

1. Count how often each symbol appears.

2. Treat each symbol as its own little tree, labelled with its frequency.

3. Take the two trees with the lowest frequencies and join them under a new parent, whose frequency is the sum of the two.

4. Repeat step 3 until only one tree is left.

Let's try it on the word `ABRACADABRA`. There are 11 letters: five `A`, two `B`, two `R`, one `C` and one `D`.

::fig /diagrams/entropy-and-compression/hstart.png | Counting the symbols in ABRACADABRA. | 
::fig /diagrams/entropy-and-compression/hm1.png | Merging the two rarest symbols, C and D. | 
::fig /diagrams/entropy-and-compression/hm2.png | Merging B and R. | 
::fig /diagrams/entropy-and-compression/hm3.png | Merging CD with BR, then the last two. | 
::fig /diagrams/entropy-and-compression/htree.png | The finished Huffman tree with the code for each letter. | 

Reading off the codes by walking the tree, we end up with something like `A = 0`, `B = 100`, `R = 101`, `C = 110`, `D = 111`. The common `A` gets a single bit and the rare letters get three.

::fig /diagrams/entropy-and-compression/hbits.png | Bits needed for ABRACADABRA in ASCII, fixed 3 bit codes and Huffman. | 

Add it up: five A's at 1 bit, plus six other letters at 3 bits each, makes 5 + 18 = 23 bits. The same word in plain ASCII is 88 bits, and even with a fixed 3-bit code that would only need to distinguish five letters it would be 33 bits. We've saved a lot, and we can prove that nobody could do better with a code that gives every letter its own whole number of bits.

Notice what the algorithm is doing. By always merging the two *rarest* symbols, it pushes them deepest into the tree, so they end up with the longest codes, and the common symbols stay close to the root with short ones. It's a greedy strategy, and the remarkable part is that for this problem, being greedy is provably optimal.

There's a catch, though, and it's a subtle one. A decoder needs the tree to read the bits, so the tree has to be stored alongside the data. For a big file that overhead is negligible, but for a short message it can eat all your savings. Formats like DEFLATE get around this by storing only the code *lengths*, and rebuilding the codes in a standard order on both ends.

The second catch is more fundamental. Huffman coding has to give every symbol a *whole* number of bits. But Shannon's formula says that a symbol with a 90% probability deserves only 0.15 bits, and you can't spend a fifth of a bit. Huffman rounds it up to one, which is more than six times too many. For skewed sources, that rounding wastes a lot.

::fig /diagrams/entropy-and-compression/hwaste.png | A 90 percent symbol deserves 0.15 bits but Huffman spends a whole bit. | 

## Arithmetic coding

The fix for that wasted fraction is one of the most beautiful ideas in the whole subject, and it involves abandoning the notion of giving each symbol its own code altogether.

**Arithmetic coding** encodes an entire message as a single number between 0 and 1. The more probable the message, the fewer digits that number needs.

Here's how it works. Start with the interval from 0 to 1. Divide it into chunks, one per symbol, with each chunk's width equal to that symbol's probability. Say we have three symbols with `A` at 60%, `B` at 20% and `D` at 20%:

::fig /diagrams/entropy-and-compression/arith0.png | The interval from 0 to 1 split into chunks by probability. | 

To encode the first symbol, pick the chunk that matches it. If the message starts with `A`, we zoom into the range 0 to 0.6, and that becomes our new whole. Then we divide *that* range up in the same proportions, and pick the chunk for the second symbol.

::fig /diagrams/entropy-and-compression/arith1.png | Zooming into the chunk for the first A. | 
::fig /diagrams/entropy-and-compression/arith2.png | Zooming into the chunk for the second A. | 
::fig /diagrams/entropy-and-compression/arith3.png | Zooming into the chunk for D, leaving the interval 0.288 to 0.36. | 

The message `AAD` narrows us down to the range between 0.288 and 0.36. *Any* number in that range identifies the message uniquely, so we can just pick the one that needs the fewest bits to write down. The decoder reverses the process: it checks which chunk the number falls into to get the first symbol, zooms in, and repeats.

::fig /diagrams/entropy-and-compression/arithdec.png | A number falling into the chunk for A, which the decoder reads. | 

Look at what happened to the interval. Every symbol shrinks it by that symbol's probability, so after the whole message the interval's width is the *product* of all the probabilities. And the number of bits you need to name a point in an interval of width `w` is about `-log2(w)`, which is the sum of each symbol's `-log2(p)`. That's exactly Shannon's surprise, added up, fractions and all. Arithmetic coding gets within a hair of the entropy limit, without ever rounding a symbol up to a whole bit.

::fig /diagrams/entropy-and-compression/arithwidth.png | The interval width shrinking with each symbol. | 

In practice you can't use real numbers with infinite precision, so implementations work with integers and shuffle out the leading bits as soon as they're settled, which keeps the working range from becoming unmanageably small. It's fiddly, but it works, and it's the engine inside many modern formats. A close relative called *asymmetric numeral systems* (ANS), invented by Jarosław Duda in the 2010s, gets the same compression with the speed of Huffman, and it now powers Zstandard and parts of JPEG XL.

Arithmetic coding has one other superpower: because the coder and the *model* of the probabilities are separate, you can swap in any model you like. A smarter model that predicts the next symbol better makes the output smaller, without changing the coder at all. That separation is the key to how the best compressors work, and we'll come back to it.

## Dictionaries

So far we've only used the fact that some *symbols* are common. But real data has repetition at a larger scale: words, phrases, whole sentences that show up again and again. Think of how many times the word `the` appears in this very chapter, or how many times an HTML page repeats `<div class=`.

In 1977, Abraham Lempel and Jacob Ziv, working in Israel, published a paper describing a remarkably simple way to exploit this. Their idea was: don't write something out again if you've already written it. Just point back to the earlier copy.

::fig /diagrams/entropy-and-compression/lzwindow.png | A sliding window over text with a match found earlier in the window. | 

This family of methods is known by their initials, LZ, and the original is called **LZ77**. The compressor keeps a *sliding window* of the most recent data it has seen, say the last 32 kilobytes. As it reads along, it looks for the longest string at the current position that also appears earlier in that window. When it finds one, instead of writing the text out it writes a pair of numbers: how far back to look (the *distance*) and how many characters to copy (the *length*). Otherwise it writes the next character as it is.

```
Input:   the cat sat on the mat and the cat ran

Output:  the cat sat on <12,4>mat and <24,8>ran
         (copy 4 chars from 12 back: "the ")
         (copy 8 chars from 24 back: "the cat ")
```

::fig /diagrams/entropy-and-compression/lzout.png | LZ77 output mixing literals and distance length pairs. | 

The decoder is wonderfully simple. It just reads the stream. If it sees a literal, it writes it out. If it sees a distance and a length, it copies that many characters from that far back in its *own output*. There's no table to send and no tree to rebuild, because the data itself acts as the dictionary.

There's a lovely trick hiding in there as well. The length is allowed to be *longer* than the distance, which sounds impossible but isn't. If you copy "5 characters from 1 back", you copy the last character, then since that's now part of the output, you copy it again, and again. A single `<1,5>` after an `a` gives you `aaaaaa`. LZ77 contains run-length encoding as a special case, for free.

::fig /diagrams/entropy-and-compression/lzoverlap.png | A copy longer than its distance repeats the last character. | 

Variants of the idea are everywhere. LZ78 builds an explicit dictionary of phrases as it goes, and the **LZW** variant of that, tweaked by Terry Welch in 1984, was the compression behind GIF and the old Unix `compress` command. It also became the subject of a famously messy patent dispute that is the reason the PNG format exists.

## DEFLATE

The most widely used compression format in the world is a marriage of the two ideas we've just seen. **DEFLATE**, designed by Phil Katz for his PKZIP program in 1989, runs LZ77 first to remove repeated strings, then runs Huffman coding over the result to squeeze the symbols that are left.

::fig /diagrams/entropy-and-compression/deflate.png | DEFLATE runs LZ77 then Huffman coding. | 
::fig /diagrams/entropy-and-compression/deflateblock.png | Inside a DEFLATE block: a literal and length tree, a distance tree and the symbols. | 

It's in ZIP files, in gzip, in PNG images, and in the HTTP responses that carry most of the web. When your browser asks for a page, there's a good chance the server has DEFLATEd it first, and the browser inflates it before it ever gets to see the HTML.

DEFLATE's output is a series of blocks, and each block has its own pair of Huffman trees. One tree encodes both the literal characters and the match *lengths* in a single alphabet, and the other encodes the *distances*. That's a clever bit of economy: since a literal and a length never appear in the same position, they can share a code space, and a single decode step tells you which kind of thing comes next.

Because each block has its own tree, the compressor is free to adapt as the data changes. If a file starts out as English text and turns into a table of numbers halfway through, DEFLATE can switch to a different set of codes at the boundary.

Modern formats have moved on. **Brotli**, built by Google and now supported by every browser, adds a big built-in dictionary of common web strings like `<!DOCTYPE html>` and `function(`, so even the first occurrence of a common phrase can be a reference. **Zstandard** from Facebook uses larger windows and ANS coding to get a better ratio at remarkable speed, and it's increasingly the default in Linux distributions and databases. They're better, but if you understand DEFLATE you understand the skeleton of all of them: find repeats, then entropy-code what's left.

::fig /diagrams/entropy-and-compression/timeline.png | Compression formats from LZ77 to Zstandard. | 

## Predicting the future

Let's return to that idea of separating the model from the coder, because it points to the real frontier of compression. All compression is really prediction. A compressor that can guess what comes next with high confidence only needs to spend a fraction of a bit confirming that it guessed right. The better the prediction, the better the compression.

::fig /diagrams/entropy-and-compression/modelcoder.png | A model predicts the next symbol and an arithmetic coder turns that into bits. | 

Huffman coding uses the crudest possible model: it just remembers how common each symbol is overall. LZ77 uses a slightly cleverer one: if I've seen this string before, I'll probably see it again. But you can go much further.

A **context-mixing** compressor, like the PAQ family, maintains dozens of different models at once. One looks at the last character, one at the last two, one at the last six, one at the current word, one at the position within a line. Each makes its own prediction for the next *bit*, and a small neural network learns how much to trust each one for the data at hand. The combined prediction goes into an arithmetic coder.

::fig /diagrams/entropy-and-compression/paq.png | Several models vote and a small neural network weighs them into one prediction. | 

The results are remarkable. On text, PAQ-style compressors regularly beat the best dictionary compressors by a quarter or more. The price is speed: they can be thousands of times slower, so they live mostly in compression contests and archives rather than your operating system.

The logical endpoint of this is that a large language model, which is nothing but a very good next-token predictor, is also a very good compressor. Plug one into an arithmetic coder and you can compress text to a smaller size than any conventional algorithm manages. Of course, the model itself is gigabytes, so it only pays off if you're compressing a lot of text, or if the model is already sitting there for other reasons. But it shows how deep the link between compression and understanding really goes: to compress something well, you have to understand it.

::fig /diagrams/entropy-and-compression/llmcomp.png | A language model feeding an arithmetic coder. | 

## Giving up on perfection

Everything so far has been **{g:lossless-compression|lossless}**: you get back exactly what you put in, bit for bit. That's essential for text, code, and spreadsheets, where a single changed character is a bug. But for images, audio and video, we can often do much better by accepting that perfection isn't necessary.

::fig /diagrams/entropy-and-compression/lossy.png | Lossless and lossy compression compared. | 

The key observation is that human senses are limited. We can't hear sounds above about 20 kHz, and we can't hear a quiet sound that's masked by a louder one nearby in pitch. We can't see small differences in colour as well as we see differences in brightness, and we barely notice fine detail in a busy or moving scene. If we throw away information that nobody can perceive, nobody will miss it.

This is **{g:lossy-compression|lossy compression}**, and it plays by different rules, because now we have a new dial: quality. We can choose how much to throw away, trading file size against fidelity. A lossless compressor has one answer for a given file. A lossy one has a whole curve of answers.

The usual structure of a lossy codec is a pipeline of three steps:

::fig /diagrams/entropy-and-compression/senses.png | What people cannot perceive in sound, colour and detail. | 

1. **Transform** the data into a form where the important information is concentrated in a few values, and the unimportant detail is spread over many small ones.

2. **Quantise** it, by rounding those values off so that the small ones become zero. This is the one step that actually loses information.

3. **Entropy code** the result, using exactly the lossless tools we've already built. All those zeros are extremely cheap to store.

::fig /diagrams/entropy-and-compression/lossypipe.png | The lossy pipeline: transform, quantise, entropy code. | 
::fig /diagrams/entropy-and-compression/quant.png | A block of values before and after rounding small ones to zero. | 

The transform in JPEG is the *discrete cosine transform*, which re-expresses each 8×8 block of pixels as a sum of waves of different frequencies. Smooth areas need only the slow waves, and the fast ones round to zero. In MP3 and AAC it's a similar transform on short slices of sound, and in video, a lot of the saving comes from a different kind of transform altogether: noticing that most of a frame is the same as the last one, so you only need to describe what moved.

::fig /diagrams/entropy-and-compression/dct.png | Slow, medium and fast waves that add up to a block. | 

We have a whole chapter on how this plays out for pictures, so we won't go further here. But notice how the story fits together. Lossy compression isn't a different subject from lossless, it's lossless compression with a clever filter bolted on the front that decides what's safe to throw away first.

## What compression teaches us

It's worth stepping back, because compression tells us something odd about the world. Shannon showed that the amount of information in a message is not a property of the message's size, but of how predictable it is. A million zeros has almost no information. A million random bits has a million bits. And almost everything we care about sits somewhere in the middle: pictures, speech, programs, books, full of structure and pattern, which is exactly what makes them both meaningful *and* compressible.

There's even a deeper idea lurking behind that, from Andrey Kolmogorov, who asked what the "true" size of a piece of data is. His answer was the length of the shortest *program* that produces it. A million digits of pi look random and compress terribly with any of the tools in this chapter, but a short program can generate them all, so their Kolmogorov complexity is tiny. Annoyingly, this number is provably impossible to compute in general, so there's no perfect compressor, and we can never know how close to the limit we are.

::fig /diagrams/entropy-and-compression/kolm.png | The digits of pi look random but a short program produces them. | 

Which is, I think, a slightly comforting place to end. Compression is a field where there's a known floor, a set of tools that get remarkably close to it, and a permanent frontier beyond them where every improvement comes from understanding the data a bit better than the last person did. Every time you stream a film, open a web page or send a photo to a friend, you're leaning on that quiet, elegant bit of mathematics, and on the strange fact that the most efficient way to describe something is to truly understand it.
