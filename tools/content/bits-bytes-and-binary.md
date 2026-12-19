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

::fig /diagrams/bits-bytes-and-binary/threshold.png | A noisy signal is still read correctly as long as it stays on the correct side of the threshold.
::fig /diagrams/bits-bytes-and-binary/levels.png | Ten voltage levels leave almost no room for noise. Two levels leave plenty.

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

::fig /diagrams/bits-bytes-and-binary/places.png | Decimal and binary place values side by side. Each position is worth a fixed multiple of the one to its right.
::fig /diagrams/bits-bytes-and-binary/count16.png | Counting from 0 to 15 in binary, with the hexadecimal digit for each value.

This positional trick is so familiar in decimal that we forget it's a trick at all. There's no reason the rightmost digit has to be the ones, other than convention - which is why the same scheme works with any base. Binary is just base 2, and it turns out addition, subtraction, multiplication and division all work exactly the way you learned in school, only with a much smaller multiplication table.

## Bytes and the gang

A single bit can't say much, so we bundle them. Eight bits make a *byte*, and with eight positions we can count from 0 to 255 - 256 distinct values.

Why eight? Mostly historical accident. Early computers used all sorts of sizes, but the 8-bit byte won out and now it's so deeply baked into everything that we'll probably never escape it. Memory is measured in it, files are measured in it, and every character you're reading right now is stored as one or more bytes.

::fig /diagrams/bits-bytes-and-binary/byte.png | One byte with the value of each position. Add up the positions that hold a 1.
::fig /diagrams/bits-bytes-and-binary/ladder.png | From a single bit to a terabyte, drawn on a log scale.
::fig /diagrams/bits-bytes-and-binary/units.png | Decimal prefixes and binary prefixes for the same sizes.

From there it's just SI prefixes all the way up: a kilobyte is about a thousand bytes, a megabyte about a million, a gigabyte about a billion. I say "about" because computing has an awkward habit of using powers of two - a kilobyte is sometimes 1000 bytes and sometimes 1024, depending on who you ask, which has caused more confusion and false advertising lawsuits than you'd expect.

You'll also meet *hexadecimal* - base 16 - which is just a compact way to write bytes. One byte is exactly two hex digits, so hex lets programmers read binary without drowning in 1s and 0s. It's why colors on the web look like `#FF6600`: that's just three bytes, one each for red, green and blue, wearing a trench coat.

::fig /diagrams/bits-bytes-and-binary/hex.png | A byte is two nibbles, and each nibble is one hex digit.
::fig /diagrams/bits-bytes-and-binary/hexdigits.png | Hex digits A to F cover the values 10 to 15 so that each nibble fits in one character.
::fig /diagrams/bits-bytes-and-binary/hexcolour.png | A web color is three bytes written in hex: red, green and blue.

## Representing numbers

So we can count from 0 to 255 with a byte. Big deal. What about bigger numbers, negative numbers, or numbers with decimal points?

Bigger numbers are easy: just use more bytes. Four bytes together (a 32-bit integer) can count past 4 billion. Eight bytes gets you to numbers so large they're hard to name.

::fig /diagrams/bits-bytes-and-binary/ranges.png | How many values each integer size can name, signed and unsigned.
::fig /diagrams/bits-bytes-and-binary/overflow.png | In 8 bits, 255 plus 1 does not become 256. The ninth bit has nowhere to go and the counter wraps.

Negative numbers are more interesting. The scheme that won is called *two's complement*, and it's genuinely clever. Instead of spending one bit on a plus/minus sign, we arrange the numbers so that the counting pattern wraps around: adding 1 to the largest positive value rolls over into the most negative one. The beautiful result is that the hardware doesn't need to know whether a number is negative or not - the exact same addition circuit works for both. One piece of silicon handles everything, for free.

::fig /diagrams/bits-bytes-and-binary/ring.png | Three-bit two's complement arranged as a ring. Counting up past 011 lands on 100, the most negative value.
::fig /diagrams/bits-bytes-and-binary/negate.png | To negate a number: flip every bit, then add 1.

### Adding in binary

Addition works the way you learned it at school, with fewer digits to remember. Add the two bits in a column. If the answer is 2 or more, write down the remainder and carry a 1 to the next column. The only difference is that you hit a carry much sooner: `1 + 1` is already `10`.

::fig /diagrams/bits-bytes-and-binary/addition.png | Adding 6 and 3 in four bits, with the carries worked out column by column.

A circuit that does this for one column is called a full adder. It takes two input bits and a carry-in, and it produces a sum bit and a carry-out. Chain eight of them and you can add two bytes. Chain sixty-four and you have the adder in a modern CPU. Subtraction reuses the same circuit, because subtracting a number is the same as adding its two's complement. The hardware only needs one kind of arithmetic.

### Bitwise operations

Because numbers are just patterns of bits, you can also operate on the bits themselves. These **bitwise** operations act on each column independently, with no carries. AND keeps a bit only when both inputs have it. OR keeps it when either does. XOR keeps it when exactly one does. NOT flips every bit.

::fig /diagrams/bits-bytes-and-binary/bitwise.png | The four bitwise operations, and a mask that keeps only the low four bits of a byte.

They look odd, but they are some of the fastest things a processor can do, and they show up everywhere. A **mask** is a pattern of 1s that selects the bits you care about. AND with a mask to read those bits, OR with it to switch them on, and XOR with it to flip them.

That makes a byte a very compact way to store eight yes or no answers. Unix file permissions are the classic example: three bits each for the owner, the group and everyone else, giving a mode like `754`. Graphics code packs flags the same way, and so do network protocols, file formats and game engines.

::fig /diagrams/bits-bytes-and-binary/flags.png | File permissions as bits. Nine yes/no flags fit in just over one byte.

### Floating point

The scheme that handles fractions and very large or very small numbers is called floating point, and it is standardised as IEEE 754. It splits the bits of a number into three fields. One bit holds the sign. A group of bits holds an **exponent**, which says how far to shift the point. The rest hold the **mantissa**, the significant digits.

::fig /diagrams/bits-bytes-and-binary/float.png | A 32-bit float is one sign bit, eight exponent bits and 23 mantissa bits.

To store 6.5, write it in binary as `110.1`, then shift the point so there is a single 1 in front of it: `1.101 × 2²`. The sign is 0, the exponent is stored as `2 + 127 = 129` (`10000001`), and the mantissa is `101` followed by zeros. The leading 1 is never stored, because it is always there.

The price of this flexibility is spacing. A float has the same number of values between each pair of powers of two, which means the gaps get wider as the numbers get bigger. Between 1 and 2 you get about 8 million values. Between 1,000,000 and 2,000,000 you get the same 8 million, so the steps are a million times coarser.

::fig /diagrams/bits-bytes-and-binary/floatgaps.png | Between each pair of powers of two there are the same number of floats, so precision falls as magnitude rises.

It also means many everyday decimal fractions have no exact binary form. `0.1` in binary is a repeating pattern, exactly like one third in decimal, so the stored value is a very close approximation. That is where `0.1 + 0.2` comes from.

::fig /diagrams/bits-bytes-and-binary/pointone.png | 0.1 repeats forever in binary, so a float stores a rounded version of it.

Numbers with decimal points are where things get hairy. The standard answer, *floating point*, works like scientific notation in binary: some bits store the significant digits and some store where the point goes. It covers an enormous range, but at a cost - most decimal fractions can't be represented exactly, so `0.1 + 0.2` famously isn't quite `0.3`. Not a bug, just the price of squeezing the infinite number line into 32 or 64 bits. Every programmer learns this the hard way exactly once.

## Representing text

Numbers are only the start. Text is just numbers wearing costumes.

The oldest costume is ASCII, from the 1960s: the number 65 means `A`, 66 means `B`, 97 means `a`, and so on. One byte per character, 128 characters total. Enough for English, and absolutely nothing else.

::fig /diagrams/bits-bytes-and-binary/ascii.png | The ASCII table. Digits, uppercase and lowercase letters sit in tidy runs.
::fig /diagrams/bits-bytes-and-binary/casebit.png | An uppercase and a lowercase letter differ in exactly one bit.

Which was a problem, because it turns out other languages exist. After a messy few decades of incompatible extensions, we got Unicode, which assigns a number to basically every character in every writing system - over 140,000 of them so far, including the emoji. Unicode is stored with a clever variable-length encoding called UTF-8, where common characters take one byte and rarer ones take up to four. The byte for `A` is still 65, though. Sixty years of backwards compatibility, still holding.

::fig /diagrams/bits-bytes-and-binary/utf8table.png | How UTF-8 spreads a code point across one to four bytes. The leading bits say how many bytes follow.

### Encoding a character by hand

Take the euro sign, code point `U+20AC`. Written in binary that is `0010 0000 1010 1100`: sixteen bits. Those need three bytes in UTF-8, so we use the three-byte template `1110xxxx 10xxxxxx 10xxxxxx` and pour the sixteen bits into the `x` positions from left to right. The result is `E2 82 AC`.

::fig /diagrams/bits-bytes-and-binary/utf8euro.png | The euro sign poured into the three-byte UTF-8 template.

A decoder reads this the other way round. It sees a first byte starting with `1110`, knows three bytes belong together, strips the marker bits and glues the rest back into a code point. Because continuation bytes always start with `10`, a decoder that lands in the middle of a string can find the start of the next character straight away. That self-synchronising property is one reason UTF-8 won.

### Endianness

There is one more agreement to make. A number such as `0x12345678` takes four bytes, but which byte goes at the lowest address? Some machines put the big end first (**big-endian**) and some put the little end first (**little-endian**). Network protocols are big-endian. Almost every modern CPU you will meet is little-endian. Neither is more correct, but you have to know which one you are reading or you will read `0x78563412` instead.

::fig /diagrams/bits-bytes-and-binary/endian.png | The same 32-bit number stored in big-endian and little-endian order.

This is the pattern to notice: every kind of data is an *agreement* about what the numbers mean. An image is numbers we agreed to interpret as pixel colors. Audio is numbers we agreed to interpret as air pressure. A font file is numbers we agreed to interpret as curves. The bits don't know what they represent. The meaning lives entirely in the convention, and the convention lives in our software.

::fig /diagrams/bits-bytes-and-binary/samebytes.png | The same four bytes mean different things depending on how they are read.
::fig /diagrams/bits-bytes-and-binary/bitmap.png | An 8 by 8 image is eight bytes, one per row.
::fig /diagrams/bits-bytes-and-binary/sound.png | Sound becomes numbers by measuring air pressure many times a second.

## Representing instructions

Here's where it gets slightly spooky. Not only is all *data* just bits - the instructions that process that data are bits too.

To a CPU, a program is a long list of numbers, where each number (or short sequence) means something like "add these two values" or "jump to this instruction" or "copy this to memory". These are called {{logic-gate|machine instructions}}, and each CPU design has its own dictionary of them.

So when we say a computer "runs a program", what's literally happening is: the CPU reads a number from memory, looks up what it means, does the thing, and moves to the next one. Billions of times per second. Everything else - apps, games, operating systems, this website - is an elaborate tower of abstractions built on top of that dumb little loop.

::fig /diagrams/bits-bytes-and-binary/fetch.png | The processor repeatedly fetches an instruction from memory, decodes it, executes it, and moves to the next address.

We'll spend a lot of time in later chapters climbing that tower. But it always bottoms out here, at bits being read and written by circuits.

## The unreasonable power of 0 and 1

Let's take stock, because the claim is genuinely audacious. Text, images, video, sound, programs, this sentence, your memories of that sentence if you bookmark it - all of it is, at the bottom, the presence or absence of a tiny charge, repeated an unfathomable number of times.

It's tempting to think of binary as a limitation computers suffer from. But it's the opposite. Because everything is the same kind of thing - just bits - the same hardware can store anything, the same wires can carry anything, and the same operations can transform anything. A computer doesn't need a special part for music and another for photos. It just needs to be very, very good at flipping bits.

Two states turned out to be enough for everything we've ever wanted to say. And honestly, it's not obvious why that should be true - but here we are.

::fig /diagrams/bits-bytes-and-binary/tower.png | Every layer of a computer is built on the one below, down to voltages that are high or low.

---

## Text is a code, not a fact

Everything above is about numbers. Text is the part people assume is simple, and it is where the abstractions leak.

A character is not a byte. A character is a **code point**, a number assigned by a standard, and Unicode currently defines about 155,000 of them. The letter A is code point 65. The emoji you sent this morning is a code point somewhere above 128,000. None of that says anything about how many bytes it takes to store.

The encoding is the mapping from code points to bytes, and there are several. **UTF-32** uses four bytes for everything, which is simple and wasteful. **UTF-16** uses two or four, which is what JavaScript strings are built on and why `.length` lies about emoji. **UTF-8** uses one to four bytes, and it is the one the web runs on, for a reason worth understanding.

In UTF-8, the first 128 code points are encoded as a single byte, and that byte is identical to the old ASCII encoding. This is not a coincidence, it was the design constraint: UTF-8 had to be able to read an ASCII file and produce the same characters, so that every existing document, protocol and program did not have to change on the day the world switched. Everything above 128 is encoded in a multi-byte sequence where the leading bits of each byte say how many bytes are in the sequence, which means a decoder can always tell where a character starts even if it joins the stream halfway through.

That last property is why UTF-8 is so robust in practice. Drop a byte, and the decoder resynchronises at the next character boundary instead of producing garbage forever. Compare that with a fixed-width encoding, where a single lost byte shifts everything after it.

## Floating point: the other way numbers lie

Integers are exact within their range. Fractions are not, and the reason is that the hardware stores them in scientific notation with a fixed number of bits.

An IEEE 754 single-precision float is 32 bits: one sign bit, eight exponent bits, twenty-three fraction bits. That gives you a number with about seven significant decimal digits, a range from roughly 10^-38 to 10^38, and a set of values that is dense near zero and sparse far away. A double is 64 bits with about sixteen digits of precision, which is what most languages give you by default.

The consequence is that 0.1 cannot be represented. In binary, 0.1 is a repeating fraction, exactly like 1/3 is in decimal, so the stored value is the nearest float, which is 0.100000001490116... Add it ten times and you do not get 1, you get 0.9999999999999999. This is not a bug in your language, it is the arithmetic working as specified.

It also means comparison is a trap: `0.1 + 0.2 == 0.3` is false, and the standard advice - compare with a tolerance - is the only correct answer. The places where this bites in practice are money (use integer cents), physics simulations (accumulated error), and anything that loops on a float counter.

There is a third kind of number worth knowing about: fixed point. Store the value multiplied by a constant, so 1.23 becomes the integer 1230, and you get exact arithmetic with a known number of decimal places. Every audio and video codec you have ever used does this, because an integer is exact and a float is not.

## Bitwise operators, and where they earn their place

You can operate on the individual bits of a number with four operators, and they are not an academic curiosity.

`AND` keeps the bits that are set in both operands, `OR` keeps the bits set in either, `XOR` keeps the bits that differ, and `NOT` flips everything. Shift operators move the bits left or right, which multiplies or divides by powers of two.

The classic use is flags: one integer can hold thirty-two yes/no settings, and you test one with `flags & MASK`, set it with `flags |= MASK`, and clear it with `flags &= ~MASK`. A file's permission bits work exactly this way, which is why `chmod 644` is a number and not a list of words.

The second use is packing. A pixel in a 32-bit integer is four bytes, one each for red, green, blue and alpha, and extracting them is three shifts and three masks. This is why image formats, network headers and file formats are all specified in terms of bit fields: at that level you are not storing numbers, you are storing layouts.

::interactive bits

Toggle the bits above and watch the three readings change together. The signed value is the same eight bits as the unsigned one, read under a different convention, which is the whole point: a byte has no type until something decides how to read it.

## Where the bits actually live

One last thing worth knowing, because it explains a class of bug that has confused people for decades.

When a number is wider than one byte, the bytes have to be stored in some order. **Big-endian** stores the most significant byte first, which matches how we write numbers. **Little-endian** stores the least significant byte first, which is what almost every processor you own uses, because it makes the arithmetic slightly cheaper in hardware.

Neither is wrong, and the argument about which is better has been running since the 1970s. What matters is that the two sides agree. A file written on one machine and read on the other will produce a number that is byte-reversed and completely plausible-looking, which is the worst kind of bug. This is why every network protocol specifies its byte order explicitly, and why the phrase "network byte order" exists at all: it is big-endian, and the internet agreed on it so that nobody has to guess.

If you want the version of this where the redundancy gets squeezed out, [entropy and compression](/chapters/entropy-and-compression) is next, and if you want the version where the bits get hidden from people, that is [cryptography](/chapters/cryptography).
