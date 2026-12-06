@@ Those bytes are the program.
::dg decode | One x86 instruction as bytes: the opcode B8 and the four operand bytes encoding the number 5. | 
::dg registers | Registers are a handful of named boxes the processor shuffles numbers between. | 
::dg cycle | The fetch, decode, execute loop the processor repeats billions of times per second. | 

@@ That's **assembly language**, and it maps one-to-one onto machine code.
::dg asmmap | Each line of assembly becomes exactly one machine code instruction. | 
::dg labels | The assembler resolves labels like start into real addresses and recomputes them when the program changes. | 

@@ And it forces you to think at the machine's level
::dg rewrite | The same program in x86 and ARM assembly: different instructions, no automatic translation. | 

@@ One line of that becomes dozens of machine instructions
::dg fanout | One line of FORTRAN fans out into dozens of machine instructions chosen by the compiler. | 

@@ That's what a high-level language is: **an abstraction**.
::dg layers | The stack of abstractions from the problem in your head down to silicon. | 

## One line, all the way down

It is worth following a single line of code through the whole stack, just to see how many translations stand between you and the hardware. Take this Python:

```
total = price * 3 + 2
```

When you run it, Python first does the lexing and parsing described below, turning the text into a small tree: add, whose children are multiply and 2. Then it compiles that tree into its own **bytecode** - a simple, made-up instruction set that no real processor understands, but that is easy for a program to execute. Instructions like LOAD the variable called price, LOAD the number 3, MULTIPLY.

Then Python's interpreter, which is itself a program written in C, walks those bytecode instructions one at a time and carries them out. And that C program was earlier compiled into real machine code, so every step of the walk is ultimately billions of bytes like the `B8` we started with, fetched, decoded and executed by the processor.

Four languages deep: Python to bytecode, bytecode to the actions of a C program, C to machine code, machine code to the processor. It sounds extravagant, and it is - running that one line takes thousands of times more work than the equivalent C. But the computer is so fast that you never notice, and in exchange you get to write `total = price * 3 + 2` instead of managing registers by hand. That is the whole bargain of abstraction, paid in the computer's time instead of yours.

## A note on the text itself

One more layer is easy to miss. Source code is stored as ordinary text files, which means every character you type is itself encoded as bytes, using the same schemes from the chapter on bits and bytes. The letter `t` in `total` is the byte 74 in ASCII, or in UTF-8. The compiler's first job, before it can think about grammar at all, is to decode those bytes back into characters. Code is data all the way down: your program is bytes, the file it lives in is bytes, and the machine code it becomes is bytes. The only thing that changes is who is doing the reading.

@@ Neither is better; they're optimised for different jobs.
::dg spectrum | Languages arranged by how close they sit to the machine, from C to SQL. | 

@@ Each of these is a different lens
::dg paradigms | Four programming paradigms: what you write in each, and example languages. | 

@@ which is exactly what we discovered in the chapter on bits and bytes.
::dg fourbytes | The same four bytes read as an integer, as text, and as a floating point number. | 

@@ Neither is wrong. Static types catch a whole class of bugs early
::dg typetime | Static types surface mistakes at compile time; dynamic types surface them while the program runs. | 

@@ Whitespace is thrown away, and each chunk is labelled with its kind.
::dg lex | Lexing: the line total = price * 3 + 2 chopped into labelled tokens. | 

@@ The result is an **abstract syntax tree**
::dg ast | The abstract syntax tree for total = price * 3 + 2, with multiplication sitting deeper than addition. | 
::dg precedence | Precedence rules settle that (price * 3) + 2 is right and price * (3 + 2) is wrong. | 

@@ Everything else is combinations and refinements of these.
::dg blocks | The six building blocks nearly every language shares. | 

@@ The languages differ in convenience, not in power.
::dg turing | Any Turing complete language can compute exactly what any other can. | 

@@ That one decision is why we have software at all.

This has a strange and lovely consequence: the tools that build software are themselves software. The assembler is a program, so who assembled the first assembler? The answer is a bootstrap. The very first one was written in raw machine code by hand, painfully, exactly once. After that, every better tool could be written using the tool before it: a new assembler written in assembly, a C compiler written in assembly, a better C compiler written in C, a Python interpreter written in C, and so on, layer after layer of tools building their own successors.

Today's toolchains still work like this. The compiler that builds your compiler was itself built by an older compiler, in a chain stretching back decades. Somewhere at the far end of that chain is a person flipping switches or punching cards, and everything since has been automation stacked on automation. When people say software is eating the world, this self-hosting trick is a big part of why it can: each generation of tools makes the next one cheaper to build.

::dg stored | The stored-program concept: instructions and data share one memory, and the processor reads both. | 

@@ the instructions and the data they work on live side by side in the same memory.

@@ END
::dg chain | The chain of translations from source text to bytes the processor runs. | 
