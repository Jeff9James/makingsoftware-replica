@@ But with only two states, we can be incredibly sloppy
::dg threshold | A noisy signal is still read correctly as long as it stays on the correct side of the threshold.
::dg levels | Ten voltage levels leave almost no room for noise. Two levels leave plenty.

@@ So the binary number `1011` means
::dg places | Decimal and binary place values side by side. Each position is worth a fixed multiple of the one to its right.
::dg count16 | Counting from 0 to 15 in binary, with the hexadecimal digit for each value.

@@ Why eight? Mostly historical accident
::dg byte | One byte with the value of each position. Add up the positions that hold a 1.
::dg ladder | From a single bit to a terabyte, drawn on a log scale.
::dg units | Decimal prefixes and binary prefixes for the same sizes.

@@ It's why colors on the web look like
::dg hex | A byte is two nibbles, and each nibble is one hex digit.
::dg hexdigits | Hex digits A to F cover the values 10 to 15 so that each nibble fits in one character.
::dg hexcolour | A web color is three bytes written in hex: red, green and blue.

@@ Four bytes together (a 32-bit integer) can count past 4 billion
::dg ranges | How many values each integer size can name, signed and unsigned.
::dg overflow | In 8 bits, 255 plus 1 does not become 256. The ninth bit has nowhere to go and the counter wraps.

@@ Negative numbers are more interesting
::dg ring | Three-bit two's complement arranged as a ring. Counting up past 011 lands on 100, the most negative value.
::dg negate | To negate a number: flip every bit, then add 1.

### Adding in binary

Addition works the way you learned it at school, with fewer digits to remember. Add the two bits in a column. If the answer is 2 or more, write down the remainder and carry a 1 to the next column. The only difference is that you hit a carry much sooner: `1 + 1` is already `10`.

::dg addition | Adding 6 and 3 in four bits, with the carries worked out column by column.

A circuit that does this for one column is called a full adder. It takes two input bits and a carry-in, and it produces a sum bit and a carry-out. Chain eight of them and you can add two bytes. Chain sixty-four and you have the adder in a modern CPU. Subtraction reuses the same circuit, because subtracting a number is the same as adding its two's complement. The hardware only needs one kind of arithmetic.

### Bitwise operations

Because numbers are just patterns of bits, you can also operate on the bits themselves. These **bitwise** operations act on each column independently, with no carries. AND keeps a bit only when both inputs have it. OR keeps it when either does. XOR keeps it when exactly one does. NOT flips every bit.

::dg bitwise | The four bitwise operations, and a mask that keeps only the low four bits of a byte.

They look odd, but they are some of the fastest things a processor can do, and they show up everywhere. A **mask** is a pattern of 1s that selects the bits you care about. AND with a mask to read those bits, OR with it to switch them on, and XOR with it to flip them.

That makes a byte a very compact way to store eight yes or no answers. Unix file permissions are the classic example: three bits each for the owner, the group and everyone else, giving a mode like `754`. Graphics code packs flags the same way, and so do network protocols, file formats and game engines.

::dg flags | File permissions as bits. Nine yes/no flags fit in just over one byte.

### Floating point

The scheme that handles fractions and very large or very small numbers is called floating point, and it is standardised as IEEE 754. It splits the bits of a number into three fields. One bit holds the sign. A group of bits holds an **exponent**, which says how far to shift the point. The rest hold the **mantissa**, the significant digits.

::dg float | A 32-bit float is one sign bit, eight exponent bits and 23 mantissa bits.

To store 6.5, write it in binary as `110.1`, then shift the point so there is a single 1 in front of it: `1.101 × 2²`. The sign is 0, the exponent is stored as `2 + 127 = 129` (`10000001`), and the mantissa is `101` followed by zeros. The leading 1 is never stored, because it is always there.

The price of this flexibility is spacing. A float has the same number of values between each pair of powers of two, which means the gaps get wider as the numbers get bigger. Between 1 and 2 you get about 8 million values. Between 1,000,000 and 2,000,000 you get the same 8 million, so the steps are a million times coarser.

::dg floatgaps | Between each pair of powers of two there are the same number of floats, so precision falls as magnitude rises.

It also means many everyday decimal fractions have no exact binary form. `0.1` in binary is a repeating pattern, exactly like one third in decimal, so the stored value is a very close approximation. That is where `0.1 + 0.2` comes from.

::dg pointone | 0.1 repeats forever in binary, so a float stores a rounded version of it.

@@ The oldest costume is ASCII
::dg ascii | The ASCII table. Digits, uppercase and lowercase letters sit in tidy runs.
::dg casebit | An uppercase and a lowercase letter differ in exactly one bit.

@@ Unicode is stored with a clever variable-length encoding
::dg utf8table | How UTF-8 spreads a code point across one to four bytes. The leading bits say how many bytes follow.

### Encoding a character by hand

Take the euro sign, code point `U+20AC`. Written in binary that is `0010 0000 1010 1100`: sixteen bits. Those need three bytes in UTF-8, so we use the three-byte template `1110xxxx 10xxxxxx 10xxxxxx` and pour the sixteen bits into the `x` positions from left to right. The result is `E2 82 AC`.

::dg utf8euro | The euro sign poured into the three-byte UTF-8 template.

A decoder reads this the other way round. It sees a first byte starting with `1110`, knows three bytes belong together, strips the marker bits and glues the rest back into a code point. Because continuation bytes always start with `10`, a decoder that lands in the middle of a string can find the start of the next character straight away. That self-synchronising property is one reason UTF-8 won.

### Endianness

There is one more agreement to make. A number such as `0x12345678` takes four bytes, but which byte goes at the lowest address? Some machines put the big end first (**big-endian**) and some put the little end first (**little-endian**). Network protocols are big-endian. Almost every modern CPU you will meet is little-endian. Neither is more correct, but you have to know which one you are reading or you will read `0x78563412` instead.

::dg endian | The same 32-bit number stored in big-endian and little-endian order.

@@ This is the pattern to notice
::dg samebytes | The same four bytes mean different things depending on how they are read.
::dg bitmap | An 8 by 8 image is eight bytes, one per row.
::dg sound | Sound becomes numbers by measuring air pressure many times a second.

@@ So when we say a computer "runs a program"
::dg fetch | The processor repeatedly fetches an instruction from memory, decodes it, executes it, and moves to the next address.

@@ Two states turned out to be enough
::dg tower | Every layer of a computer is built on the one below, down to voltages that are high or low.
