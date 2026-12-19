<!-- chunk 3137.03113edc9835ce31.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /data-and-compression/bits-bytes-and-binary/hero.png | Converting between number systems | 2400x992

The fundamental unit of information in computing is the {{bit|bit}}, which can have a value of either 0 or 1. Everything you've ever seen on a computer - text, images, videos, applications - has been made up of simple bits.

But how? How do we use this incredibly simple building block to encode information, express functionality and represent complex ideas?

## Why two states?

Computers are electrical circuits, and electricity is fuzzy. A wire carries a voltage anywhere on a continuous scale, and that voltage droops, spikes and wobbles with interference, heat and age. Encoding ten digits as ten voltage levels would leave each digit a thin sliver of the range, and the smallest fluctuation would turn a 3 into a 4. The bit as a unit of information was Claude Shannon's idea, published in 1948 in the paper that started information theory. He defined it as the amount of uncertainty resolved by a choice between two equally likely outcomes, which is why a bit is a measure of information rather than a physical thing. A message of eight bits carries eight such choices, and a thousand bits can name any of a thousand million million possibilities.

::fig /diagrams/bits-bytes-and-binary/levels.png | Ten voltage levels leave almost no room for noise. Two levels leave plenty.

Two states solve that by giving up precision on purpose. Anything above a threshold is a 1, anything below is a 0, and the space between them is a dead zone nobody has to interpret. A signal can lose a third of its amplitude and still read perfectly, which is why a computer works at all in a world full of electric motors and cheap power supplies.

::fig /diagrams/bits-bytes-and-binary/threshold.png | A noisy signal is still read correctly as long as it stays on the correct side of the threshold.

A bit is not a physical object, it is a reading. Nothing in a wire is a zero or a one, the wire holds a voltage and the circuit decides which side of the threshold it fell on. Every number in this chapter is that decision, repeated at enormous speed, and the decision is the only place where the physical world enters the story.

A byte has an order as well as a value, and the order matters more often than people expect. Bit 0 is the least significant and sits at the right, and bit 7 is the most significant and sits at the left. A specification that numbers them the other way produces code that works on one machine and fails on another. Network protocols number bits from the top, processor manuals number them from the bottom, and the confusion is a reliable source of bugs in code that touches hardware.

Word size is the other number worth knowing. A processor's registers hold a fixed number of bits, and that width is what people mean by a 32-bit or a 64-bit machine. Early processors were 4 bits and then 8, the 8086 in 1978 was 16, the 80386 in 1985 was 32, and the move to 64 bits in the 2000s was driven by memory rather than arithmetic.

The reason is addressing. A 32-bit processor can name 4,294,967,296 distinct addresses, so with one byte at each address it can use at most four gigabytes of memory. That limit arrived for real in the mid 2000s, and it is why a 32-bit machine could not use the eight gigabytes you had installed no matter how the memory was arranged.

Eight bits to a byte is an accident that stuck, and the accident has a date. IBM's System/360, announced in 1964, used an 8-bit byte, and the machine's commercial success made the size the default for everyone who came after. Earlier machines used 6, 7, 9 and 12 bit bytes, and a few stubborn designs kept their own sizes into the 1970s.

The margin is not a small engineering nicety, it is the whole design. A modern logic gate treats anything below about 0.8 volts as a zero and anything above about 2 volts as a one, so a signal can be corrupted by more than a volt and still be read correctly. No other numeral system gives you that much room for error for free.

Binary is therefore not a clever invention somebody chose for elegance. It is the system that fails least when the real world gets involved, and every other property in this chapter follows from that one decision. Counting works exactly the way it always has once you accept two digits. In decimal each position is worth ten times the one to its right, and in binary each position is worth two times the one to its right: ones, twos, fours, eights, sixteens.

The same positional idea runs in the other direction too, which is where fractions come from. A position to the right of the point is worth a half, then a quarter, then an eighth, so a binary fraction is a sum of halves. That is why a number like three eighths is exact in binary and a number like one tenth is not, and the whole of floating point in the next section follows from it.

::fig /diagrams/bits-bytes-and-binary/places.png | Decimal and binary place values side by side. Each position is worth a fixed multiple of the one to its right.

So the binary number 1011 means one eight, zero fours, one two and one one, which is eleven. Reading binary is adding up the positions that hold a 1, and nothing more complicated than that happens anywhere in this chapter. A programmer who has read a few thousand of these stops converting and starts recognising shapes. Every other number in this chapter is that same sum with more positions in it.

::fig /diagrams/bits-bytes-and-binary/count16.png | Counting from 0 to 15 in binary, with the hexadecimal digit for each value.

The positional trick is so familiar in decimal that we forget it is a trick at all. Nothing about the rightmost digit makes it the ones, it is pure convention, which is why the same scheme works in any base. Binary is base 2, and addition, subtraction, multiplication and division all work the way you learned at school, with a much smaller multiplication table. A single bit cannot say much, so we bundle them. Eight bits make a byte, and eight positions count from 0 to 255, which is 256 distinct values. The size is a historical accident rather than a mathematical necessity, and it stuck so deeply that memory, files and every character on this page are measured in it.

A byte is also the smallest unit a computer usually addresses, which is a separate decision from the arithmetic. Memory is a long row of numbered bytes, a pointer is the number of one of them, and a program that wants a single bit has to read a byte, change it and write it back. That read and write is why flags are usually packed into a word rather than stored one bit at a time.

::fig /diagrams/bits-bytes-and-binary/byte.png | One byte with the value of each position. Add up the positions that hold a 1.

From there the prefixes climb. A kilobyte is about a thousand bytes, a megabyte about a million, and a gigabyte about a billion, and the word about is doing real work in that sentence. Computing has used powers of two for so long that a kilobyte has meant both 1000 and 1024 bytes, and the gap between those two readings grows to seven percent by the time you reach a gigabyte.

Network speeds are quoted in bits and storage is quoted in bytes, which produces a factor of eight that catches people out every day. A hundred megabit connection moves twelve and a half megabytes a second, so a one gigabyte file takes about eighty seconds at full speed. The units are not wrong, they measure different things, and the marketing prefers the larger number.

::fig /diagrams/bits-bytes-and-binary/units.png | Decimal prefixes and binary prefixes for the same sizes.

The confusion was worth a lawsuit or two. Drive manufacturers used the decimal reading because it made their drives look bigger. Operating systems reported the binary one because that is what the file system counted, so a 500 gigabyte drive showed up as 465 gigabytes in the file manager. The standards bodies settled it in 1998 by inventing kibibyte and mebibyte for the powers of two, which almost nobody says out loud.

::fig /diagrams/bits-bytes-and-binary/ladder.png | From a single bit to a terabyte, drawn on a log scale.

Hexadecimal is the other notation you will meet, and it exists for one reason. One byte is exactly two hex digits, so a programmer can read a byte at a glance instead of counting eight characters of ones and zeros. Base 16 needs sixteen symbols, so the digits run 0 to 9 and then A to F. It is shorter to type than binary and it keeps the byte boundary visible, which is the whole argument for it.

::fig /diagrams/bits-bytes-and-binary/hexdigits.png | Hex digits A to F cover the values 10 to 15 so that each nibble fits in one character.

::fig /diagrams/bits-bytes-and-binary/hex.png | A byte is two nibbles, and each nibble is one hex digit.

That is why colours on the web look like #FF6600. The value is three bytes, one each for red, green and blue, and each pair of hex digits is one of them. Nothing about the colour is special, it is just a number written in a notation that keeps the bytes visible. Packed formats are where the byte layout becomes a performance decision. A pixel stored as 8888 uses four bytes, one each for red, green, blue and transparency, and a pixel stored as 565 uses two, with five bits for red, six for green and five for blue. The second halves the memory and the bandwidth, at the cost of a palette with visible steps in it.

::fig /diagrams/bits-bytes-and-binary/hexcolour.png | A web color is three bytes written in hex: red, green and blue.

## Representing numbers

A byte counts to 255, which is not far. Bigger numbers are the easy case, because you use more bytes. Two bytes reach 65,535, four bytes reach past four billion, and eight bytes reach a number with nineteen digits in it. Each of those sizes has a name in every language, and the names disagree about which size is which. The jump from one byte to two doubles the range, and every step after that doubles it again.

Languages name those sizes differently, and the names lie often enough to matter. A long is 32 bits on Windows and 64 on Linux, and an int is 16 bits on some small processors and 32 on everything else. A byte is 8 bits by definition, but a char is not a byte in Java. Code that assumes a size is code that will one day run somewhere it was not tested.

::fig /diagrams/bits-bytes-and-binary/ranges.png | How many values each integer size can name, signed and unsigned.

The ranges are worth remembering, because they are the source of a class of bug that has followed computing for fifty years. In eight bits, 255 plus 1 does not become 256. The ninth bit has nowhere to go, so the counter wraps to zero, and a car odometer rolls over in exactly the same way. The most famous scheduled failure of a signed 32-bit counter is the Unix timestamp. Time on Unix systems is counted in seconds since the first of January 1970, stored as a signed 32-bit integer, which runs out on the nineteenth of January 2038 at 03:14:07 UTC. Every system that stores time that way will wrap to a date in 1901, and the work to replace those fields has been underway since the late 1990s.

::fig /diagrams/bits-bytes-and-binary/overflow.png | In 8 bits, 255 plus 1 does not become 256. The ninth bit has nowhere to go and the counter wraps.

Negative numbers are more interesting, and the scheme that won is called two's complement. Instead of spending one bit on a sign, the numbers are arranged so that the counting pattern wraps from the largest positive value into the most negative one, and the same addition circuit handles both without knowing which it has. The wrap is not a quirk of the design, it is the design, and it is why the sign bit flips at the halfway point.

::fig /diagrams/bits-bytes-and-binary/ring.png | Three-bit two's complement arranged as a ring. Counting up past 011 lands on 100, the most negative value.

A signed byte therefore runs from minus 128 to 127, and the asymmetry is not an oversight. There is one more negative number than positive, because zero takes the pattern that would otherwise be minus zero, and taking the absolute value of the most negative number gives that same number back.

To negate a number you flip every bit and add one, which sounds arbitrary until you try it. In four bits, 3 is 0011, flipping gives 1100, adding one gives 1101, and that pattern is minus 3 because 3 plus 13 is 16, which is zero in four bits. The arithmetic is consistent, which is all the hardware needs. The same trick works at any width, which is why negation costs one instruction on every processor ever built.

::fig /diagrams/bits-bytes-and-binary/negate.png | To negate a number: flip every bit, then add 1.

Addition itself works the way you learned at school, with fewer digits to remember. Add the two bits in a column, write down the remainder and carry a 1 to the next column when the answer reaches two. The only difference from decimal is that you hit a carry much sooner, because 1 plus 1 is already 10. Carry the one and the columns resolve left to right, exactly as they do on paper.

::fig /diagrams/bits-bytes-and-binary/addition.png | Adding 6 and 3 in four bits, with the carries worked out column by column.

The circuit that does this for one column is called a full adder. It takes two input bits and a carry in, and it produces a sum bit and a carry out. Chain eight of them and you can add two bytes, chain sixty-four and you have the adder in a modern processor, and subtraction reuses the same circuit by adding a two's complement value instead.

Multiplication in binary is shifts and adds, which is why the early processors had no multiply instruction at all. Shifting a number left by one position doubles it, shifting right by one halves it, and multiplying by three is a shift and an add. A compiler for a small processor turns a multiply by a constant into the shortest sequence of shifts and adds it can find, which is why multiplying by 7 is often faster than multiplying by 13.

Division is the same idea in reverse and it is much worse. Shifting right by one halves a number and throws away the bit that falls off the end, so integer division rounds towards zero rather than towards the nearest value. That is why five divided by two is two and minus five divided by two is minus two, and why a language that rounds differently will disagree with C about the sign of the remainder.

Signed and unsigned values share the same bits, and the only difference is how the comparison is done. The pattern 11111111 is 255 when read as unsigned and minus 1 when read as signed, so a comparison that uses the wrong one puts the value at the wrong end of the range. That single mistake has produced more security bugs than any other in the history of C.

The bit tricks that come out of this are worth knowing because they are used everywhere. Clearing the lowest set bit is a single instruction, and so is finding its position on most processors. Counting the set bits in a word is now a hardware instruction rather than the loop it used to be. A hash table that sizes itself to a power of two does it so that a mask can replace a modulo.

Saturation is the alternative to wrapping, and it is what you want in audio and in images. Wrapping 255 plus 1 to zero produces a loud click in a sound file and a black pixel in a bright image, so the library clamps the value at the maximum instead. A graphics format with 8 bits per channel is doing the same arithmetic as a counter, with a different rule for the end of the range. Because numbers are patterns of bits, you can also operate on the bits themselves. The bitwise operations act on each column independently with no carries. AND keeps a bit only when both inputs have it, OR keeps it when either does, XOR keeps it when exactly one does, and NOT flips every bit.

::fig /diagrams/bits-bytes-and-binary/bitwise.png | The four bitwise operations, and a mask that keeps only the low four bits of a byte.

They look odd and they are among the fastest things a processor can do, which is why they show up everywhere. A mask is a pattern of ones that selects the bits you care about, and combining a value with a mask either reads those bits, switches them on or flips them. That makes a byte a compact way to store eight yes or no answers. Unix file permissions are the classic example, with three bits each for the owner, the group and everyone else, giving a mode like 754. Graphics code packs flags the same way, and so do network protocols, file formats and game engines.

::fig /diagrams/bits-bytes-and-binary/flags.png | File permissions as bits. Nine yes/no flags fit in just over one byte.

Fractions need a different scheme entirely, and the one that won is floating point, standardised as IEEE 754 in 1985. It splits the bits into three fields: one sign bit, a group of exponent bits saying how far to shift the point, and the rest holding the significant digits. The three fields are the same three a scientist writes on paper: a sign, an exponent and the significant digits.

::fig /diagrams/bits-bytes-and-binary/float.png | A 32-bit float is one sign bit, eight exponent bits and 23 mantissa bits.

To store 6.5, write it in binary as 110.1, then shift the point so a single 1 sits in front: 1.101 times 2 to the power 2. The sign is 0, the exponent is stored as 2 plus 127, which is 129, and the mantissa is 101 followed by zeros. The leading 1 is never stored, because it is always there.

The price of that flexibility is spacing. A float has the same number of values between each pair of powers of two, so the gaps widen as the numbers grow. Between 1 and 2 there are about eight million values, and between a million and two million there are the same eight million spread over a range a million times wider.

::fig /diagrams/bits-bytes-and-binary/floatgaps.png | Between each pair of powers of two there are the same number of floats, so precision falls as magnitude rises.

It also means many decimal fractions have no exact binary form. A tenth in binary is a repeating pattern, exactly like a third in decimal, so the stored value is the nearest float rather than the number you typed. The gap is about one part in ten million, which is small until it is a bank balance. The error is tiny and it is not random, which is why it accumulates predictably rather than cancelling itself out.

::fig /diagrams/bits-bytes-and-binary/pointone.png | 0.1 repeats forever in binary, so a float stores a rounded version of it.

Add that stored value ten times and you get 0.9999999999999999 rather than 1, which is not a bug in your language. It is the arithmetic working exactly as specified, and it is why comparing two floats for equality is a trap that every programmer falls into once. The practical consequences are worth naming. Money should be integer cents, because a cent is exact and a fraction of a dollar is not. Simulations accumulate error over millions of steps, which is why they drift. And anything that loops on a float counter may run one extra time or one fewer, depending on which way the rounding fell. There is a third kind of number worth knowing, which is fixed point. Store the value multiplied by a constant, so 1.23 becomes the integer 1230, and you get exact arithmetic with a known number of decimal places. Every audio codec you have used does this, because an integer is exact and a float is not.

## Representing text

Three bytes per pixel is the reason a raw 4K frame is enormous. A 3840 by 2160 image with three bytes per pixel is 24,883,200 bytes, which is nearly 25 megabytes before any compression, and a video is thirty of those per second. Every image format in the next chapter is an argument about which of those bytes can be thrown away.

Colour depth is the same number seen from the other side. Eight bits per channel gives 256 levels of red, green and blue, which multiplies to about 16.7 million colours, and that is where the phrase 24-bit colour comes from. Ten bits per channel gives a billion, which is what high dynamic range displays use, and it is why an HDR file is larger for the same number of pixels. Text is numbers wearing costumes, and the oldest costume is ASCII, published in 1963. The number 65 means A, 66 means B, 97 means a, and the digits and punctuation fill the ranges between. One byte per character, 128 characters defined, which was enough for English and nothing else.

::fig /diagrams/bits-bytes-and-binary/ascii.png | The ASCII table. Digits, uppercase and lowercase letters sit in tidy runs.

The table is not random, and the runs are the useful part. Uppercase letters are contiguous, digits are contiguous, and subtracting the code for 0 from a digit's code gives the digit's value. That trick was worth real money in the 1970s and it is still in every routine that converts a number from text. The uppercase and lowercase runs sit exactly 32 apart, which means one bit does all the work. Setting bit five of a letter turns it lowercase and clearing it turns it uppercase, so case conversion is one instruction on one bit rather than a table lookup.

::fig /diagrams/bits-bytes-and-binary/casebit.png | An uppercase and a lowercase letter differ in exactly one bit.

ASCII was a problem, because other languages exist. A messy few decades of incompatible extensions followed, each one using the upper half of the byte for a different alphabet, and a document written in one would read as garbage in another. The escape came from separating two ideas that had been tangled together. A character is not a byte. A character is a code point, a number assigned by a standard, and Unicode assigns one to every character in every writing system. There are about 155,000 defined so far, including the emoji, and none of that says how many bytes one takes. The first 128 code points made a different promise, which is that an ASCII file is a valid UTF-8 file with no conversion at all. That is why a text file from 1975 opens correctly today, and why a protocol designed in 1980 can carry modern text without knowing that Unicode exists.

::fig /diagrams/bits-bytes-and-binary/utf8table.png | How UTF-8 spreads a code point across one to four bytes. The leading bits say how many bytes follow.

The encoding is the mapping from code points to bytes, and there are several. UTF-32 uses four bytes for everything, which is simple and wasteful. UTF-16 uses two or four, which is what JavaScript strings are built on, and it is why the length property of a string lies about emoji. UTF-8 uses one to four bytes, and it is what the web runs on. The first 128 code points are encoded as a single byte, and that byte is identical to the old ASCII encoding, which was the design constraint rather than a coincidence. Every existing document and protocol kept working on the day the world switched.

Everything above 128 is a multi-byte sequence where the leading bits of each byte say how many bytes are in it. A first byte starting 1110 means three bytes belong together, and every continuation byte starts with 10, so a decoder can tell where a character begins even if it joins the stream halfway through. Encoding one by hand is the clearest way to see it. The euro sign is code point U+20AC, which in binary is 0010 0000 1010 1100, sixteen bits. Those need three bytes, so the bits are poured into the template 1110xxxx 10xxxxxx 10xxxxxx from left to right, and the result is E2 82 AC.

Base64 is the trick used when a channel can only carry text. Three bytes are regrouped into four characters drawn from a set of 64 safe symbols, which inflates the data by a third and makes it survive any transport that can carry ASCII. Email attachments, JSON web tokens and images embedded in a stylesheet all exist because of that conversion.

::fig /diagrams/bits-bytes-and-binary/utf8euro.png | The euro sign poured into the three-byte UTF-8 template.

A decoder reads it the other way round. It sees a first byte beginning with 1110, knows three bytes belong together, strips the marker bits and glues the rest back into a code point. Nothing in the stream has to be counted from the start, which is the property that made UTF-8 win. That self-synchronising behaviour is the difference between a broken file and a broken file you can still read. Drop a byte from a fixed-width encoding and everything after it shifts, so the rest of the document is garbage. Drop a byte from UTF-8 and the decoder resynchronises at the next character boundary, so one character is lost. There is one more agreement to make, which is the order of the bytes. A number such as 0x12345678 takes four bytes, and the question is which one goes at the lowest address. Big-endian machines put the most significant byte first, little-endian machines put the least significant byte first, and neither is more correct.

Control characters are the part of ASCII people forget, and they are the reason text files have a history. A teletype needed instructions as well as letters, so codes 0 to 31 did things like ring a bell, move the carriage to the start of the line and feed a new line of paper. Windows kept the pair of carriage return and line feed while Unix kept only the feed, which is why the same file looks wrong when moved between them.

::fig /diagrams/bits-bytes-and-binary/endian.png | The same 32-bit number stored in big-endian and little-endian order.

Network protocols settled on big-endian, which is why the standard conversion functions are called htons and htonl, for host to network short and host to network long. Almost every processor you will meet is little-endian, which is why the conversion is needed at all. Read four bytes without knowing the order and 0x12345678 becomes 0x78563412. Text has a related problem that surprises people, which is that the same visible character can be encoded two ways. An accented letter can be one code point or a base letter followed by a combining accent, and both render identically. Comparing two strings without normalising them first is a bug waiting for a user with a keyboard from another country.

Emoji made it worse in an entertaining way. A single emoji can be a sequence of code points joined by a zero width joiner, which is how a family or a skin tone variation is built out of parts. The sequence is large in bytes, the length in visible characters is one, and no two languages agree on what to call either number.

## Representing instructions

Data is not the only thing made of bits. The instructions that process the data are bits too, and to a processor a program is a long list of numbers. Each number, or short sequence of numbers, means something like add these two values, jump to this address, or copy this to memory. Each processor design has its own dictionary of those encodings, which is what an instruction set architecture is. An x86 processor and an ARM processor both have an instruction that adds two registers. The bytes that mean it are different, which is why a program built for one will not run on the other.

An instruction is a number with fields inside it, and the layout of those fields is the processor's business. One field says which operation, another says which register, and another holds a constant or an address. x86 instructions are variable length, from one byte to fifteen, while ARM instructions are four bytes each, and the difference is a trade between code density and decoding complexity.

A processor that reads its instructions from the same memory as its data is running a stored program, and that idea is older than the transistor. The machine that made it famous was the Manchester Baby in 1948, and the arrangement it used, with instructions and data in one memory, is still what every computer you own does. So when a computer runs a program, what happens is a loop. The processor reads a number from memory at an address, decodes what it means, does the thing, and moves to the next address. It does that billions of times a second, and everything else is a tower built on top of it. A virtual machine is the same loop implemented in software. Instead of a processor reading machine code, a program reads bytecode and does what each instruction says, which is how Java, C# and Python all work. The instructions are still numbers, the meaning is still a convention, and the only difference is which machine is interpreting.

::fig /diagrams/bits-bytes-and-binary/fetch.png | The processor repeatedly fetches an instruction from memory, decodes it, executes it, and moves to the next address.

That loop is where the abstraction stops paying off. A modern processor runs several instructions at once, guesses which way a branch will go, and rewrites its own instruction stream as it goes, so the tidy picture is a lie told for teaching purposes. It is still the right lie, because every optimisation is an attempt to make the loop appear faster than it is. The same four bytes can be an integer, a colour, part of a float, or an instruction, and nothing in the bytes says which. The meaning lives entirely in the convention, and the convention lives in the software that reads them.

The clearest demonstration is a debugger. Point it at a region of memory and it will show the same bytes as an integer, a float, a string and a list of instructions, and every one of those readings is correct. The bytes did not change, the lens did, and that is the entire relationship between data and meaning in a computer.

::fig /diagrams/bits-bytes-and-binary/samebytes.png | The same four bytes mean different things depending on how they are read.

That is the pattern worth noticing across this whole chapter. An image is numbers we agreed to interpret as pixel colours, audio is numbers we agreed to interpret as air pressure sampled many times a second, and a font is numbers we agreed to interpret as curves. The bits do not know what they represent. The convention is the only thing separating a photograph from a spreadsheet, and the computer has no access to it.

::fig /diagrams/bits-bytes-and-binary/bitmap.png | An 8 by 8 image is eight bytes, one per row.

::fig /diagrams/bits-bytes-and-binary/sound.png | Sound becomes numbers by measuring air pressure many times a second.

Once you accept that, the design of file formats stops looking arbitrary. A PNG begins with a magic number so a reader can tell it is a PNG, then a header with the width and height, then chunks of compressed pixel data. A WAV begins with the sample rate and the number of channels, because a reader cannot interpret the samples without knowing both. The claim at the start of this chapter was audacious, and it is worth restating with the details in hand. Text, images, video, sound, programs and every sentence you have read here are the presence or absence of a tiny charge, repeated an unfathomable number of times. Nothing in the storage knows what any of it means.

Some of those bits have to survive a power cut, and that requirement produces a different set of technologies. A flash cell stores a bit as charge trapped on a floating gate, a magnetic disk stores it as the direction of a magnetic domain, and an optical disc stores it as a pit that changes how light reflects. All three are physical states read by a convention, and all three degrade in their own way.

::fig /diagrams/bits-bytes-and-binary/tower.png | Every layer of a computer is built on the one below, down to voltages that are high or low.

The trade has a cost that shows up whenever something goes wrong. Because every layer is a convention, a mismatch anywhere in the stack produces a failure that looks like nonsense rather than like an error. A file that is one byte out of step is not half broken, it is entirely broken, and the failure tells you nothing about where the byte went missing.

Error detection is the answer the field settled on, and it is bits all the way down as well. A checksum appends a few bytes computed from the rest, so a reader can tell that something changed even if it cannot tell what. A parity bit does the cheapest version of the same job, and a Hamming code from 1950 does more than detect the error, it locates it.

A cosmic ray is the reason server memory carries extra bits. A high energy particle passing through a memory cell can flip a bit without warning, and at the densities modern chips run at it happens often enough to matter. Error correcting memory detects and repairs those flips, consumer memory usually does not, and the difference is one of the reasons a server costs more than a desktop.

A Hamming code adds overlapping parity bits so that each possible failure produces a distinct pattern of failed checks, and that pattern is the position of the bad bit. It costs a few extra bits per word and it turns a corrupted message into a corrected one, which is why memory in a server carries the extra bits and memory in a phone usually does not.

The final point is that none of this is about computers as such. It is about what happens when a physical system can hold two states and a convention exists for reading them. Clay tablets with marks, telegraph pulses, punched cards and magnetic domains are the same idea in different materials, and every one of them is a promise that a reader will agree about what the marks mean.
