<!-- chunk 3137.03113edc9835ce31.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /data-and-compression/bits-bytes-and-binary/hero.png | Converting between number systems | 2400x992

The fundamental unit of information in computing is the {{bit|bit}}, which can have a value of either 0 or 1. Everything you've ever seen on a computer - text, images, videos, applications - has been made up of simple bits.

But how? How do we use this incredibly simple building block to encode information, express functionality and represent complex ideas?

---

## Why two states?

It's worth asking why computers chose binary at all. We have ten fingers and a perfectly good decimal system, so why would we voluntarily limit ourselves to two digits?

The answer is that computers are, at the end of the day, just electrical circuits. And electricity is fuzzy. A wire can carry a voltage anywhere on a continuous scale, and that voltage droops, spikes and wobbles with interference, heat and age. If we tried to encode ten different digits as ten different voltage levels, the levels would have to be tiny slivers of the range, and the tiniest fluctuation would turn a 3 into a 4.

But with only two states, we can be incredibly sloppy. We call anything above some threshold a 1 and anything below it a 0, and leave a huge dead zone in between. A signal can degrade enormously and still be read perfectly. All of modern computing is built on this one trade: we gave up expressive digits and gained bulletproof reliability.

This is worth pausing on, because it's the opposite of how we usually think about technology. Binary isn't a clever invention someone came up with for elegance. It's the system that fails the least when the real world gets involved.

## Counting with two digits

Once you accept you only have 0 and 1, counting works exactly the way it always has - you just run out of digits almost immediately.

In decimal, each position in a number is worth ten times the one to its right: ones, tens, hundreds. In binary, each position is worth *two* times the one to its right: ones, twos, fours, eights, sixteens. We call each position a {{bit|bit}}.

```
binary      decimal
   0000   =    0
   0001   =    1
   0010   =    2   (one two, zero ones)
   0011   =    3
   0100   =    4
   0101   =    5
   0110   =    6
   0111   =    7
   1000   =    8
   1111   =   15
```

So the binary number `1011` means one eight, zero fours, one two and one one - eleven. Reading binary is just adding up the positions that have a 1.

This positional trick is so familiar in decimal that we forget it's a trick at all. There's no reason the rightmost digit has to be the ones, other than convention - which is why the same scheme works with any base. Binary is just base 2, and it turns out addition, subtraction, multiplication and division all work exactly the way you learned in school, only with a much smaller multiplication table.

## Bytes and the gang

A single bit can't say much, so we bundle them. Eight bits make a *byte*, and with eight positions we can count from 0 to 255 - 256 distinct values.

Why eight? Mostly historical accident. Early computers used all sorts of sizes, but the 8-bit byte won out and now it's so deeply baked into everything that we'll probably never escape it. Memory is measured in it, files are measured in it, and every character you're reading right now is stored as one or more bytes.

From there it's just SI prefixes all the way up: a kilobyte is about a thousand bytes, a megabyte about a million, a gigabyte about a billion. I say "about" because computing has an awkward habit of using powers of two - a kilobyte is sometimes 1000 bytes and sometimes 1024, depending on who you ask, which has caused more confusion and false advertising lawsuits than you'd expect.

You'll also meet *hexadecimal* - base 16 - which is just a compact way to write bytes. One byte is exactly two hex digits, so hex lets programmers read binary without drowning in 1s and 0s. It's why colors on the web look like `#FF6600`: that's just three bytes, one each for red, green and blue, wearing a trench coat.

## Representing numbers

So we can count from 0 to 255 with a byte. Big deal. What about bigger numbers, negative numbers, or numbers with decimal points?

Bigger numbers are easy: just use more bytes. Four bytes together (a 32-bit integer) can count past 4 billion. Eight bytes gets you to numbers so large they're hard to name.

Negative numbers are more interesting. The scheme that won is called *two's complement*, and it's genuinely clever. Instead of spending one bit on a plus/minus sign, we arrange the numbers so that the counting pattern wraps around: adding 1 to the largest positive value rolls over into the most negative one. The beautiful result is that the hardware doesn't need to know whether a number is negative or not - the exact same addition circuit works for both. One piece of silicon handles everything, for free.

Numbers with decimal points are where things get hairy. The standard answer, *floating point*, works like scientific notation in binary: some bits store the significant digits and some store where the point goes. It covers an enormous range, but at a cost - most decimal fractions can't be represented exactly, so `0.1 + 0.2` famously isn't quite `0.3`. Not a bug, just the price of squeezing the infinite number line into 32 or 64 bits. Every programmer learns this the hard way exactly once.

## Representing text

Numbers are only the start. Text is just numbers wearing costumes.

The oldest costume is ASCII, from the 1960s: the number 65 means `A`, 66 means `B`, 97 means `a`, and so on. One byte per character, 128 characters total. Enough for English, and absolutely nothing else.

Which was a problem, because it turns out other languages exist. After a messy few decades of incompatible extensions, we got Unicode, which assigns a number to basically every character in every writing system - over 140,000 of them so far, including the emoji. Unicode is stored with a clever variable-length encoding called UTF-8, where common characters take one byte and rarer ones take up to four. The byte for `A` is still 65, though. Sixty years of backwards compatibility, still holding.

This is the pattern to notice: every kind of data is an *agreement* about what the numbers mean. An image is numbers we agreed to interpret as pixel colors. Audio is numbers we agreed to interpret as air pressure. A font file is numbers we agreed to interpret as curves. The bits don't know what they represent. The meaning lives entirely in the convention, and the convention lives in our software.

## Representing instructions

Here's where it gets slightly spooky. Not only is all *data* just bits - the instructions that process that data are bits too.

To a CPU, a program is a long list of numbers, where each number (or short sequence) means something like "add these two values" or "jump to this instruction" or "copy this to memory". These are called {{logic-gate|machine instructions}}, and each CPU design has its own dictionary of them.

So when we say a computer "runs a program", what's literally happening is: the CPU reads a number from memory, looks up what it means, does the thing, and moves to the next one. Billions of times per second. Everything else - apps, games, operating systems, this website - is an elaborate tower of abstractions built on top of that dumb little loop.

We'll spend a lot of time in later chapters climbing that tower. But it always bottoms out here, at bits being read and written by circuits.

## The unreasonable power of 0 and 1

Let's take stock, because the claim is genuinely audacious. Text, images, video, sound, programs, this sentence, your memories of that sentence if you bookmark it - all of it is, at the bottom, the presence or absence of a tiny charge, repeated an unfathomable number of times.

It's tempting to think of binary as a limitation computers suffer from. But it's the opposite. Because everything is the same kind of thing - just bits - the same hardware can store anything, the same wires can carry anything, and the same operations can transform anything. A computer doesn't need a special part for music and another for photos. It just needs to be very, very good at flipping bits.

Two states turned out to be enough for everything we've ever wanted to say. And honestly, it's not obvious why that should be true - but here we are.
