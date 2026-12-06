<!-- chunk 6296.1a976a16b6c8f966.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /code-and-compilation/what-is-code/hero.png | Morse code represented as a binary tree. | 2400x1298

Before we can understand how code runs, we first need to understand what code actually is. At its most basic level, code is just a set of instructions that a computer can understand and execute.

These instructions are typically written in a programming language - which is an abstraction that allows us to express the instructions in a way we can easily read. But why are there so many different programming languages? And what makes some of them better suited to certain tasks than others?

---

The answer to the second question turns out to be the same as the answer to the first, so let's start at the very bottom and work our way up.

## Speaking the machine's language

A processor can't read Python, or JavaScript, or even C. All it understands is a small set of operations baked into its silicon, each one identified by a number. Add these two registers. Load a value from this memory address. Jump to this other instruction if the last result was zero. That set is the processor's **instruction set**, and the numbers that encode it are **machine code**.

If you could look at the memory of a running program, you'd see nothing but bytes. A sequence like this, for an x86 processor:

```
B8 05 00 00 00    ; put the number 5 in a register
83 C0 03          ; add 3 to it
C3                ; return
```

Those bytes are the program. There's no secret layer underneath: the processor reads the first byte, decodes it as an instruction, does what it says, and moves on to the next. Everything your computer has ever done, from rendering this page to decoding a video, boils down to billions of these simple steps every second.

That's a very nice machine, but a very bad thing for a person to write. Early programmers did it anyway, flipping switches on front panels or punching holes in cards, and working out jump addresses by hand. Insert one instruction in the middle of your program and every address after it shifts, so you had to go back and fix them all. It's the sort of drudgery that makes people invent better tools.

## Assembly

The first improvement was almost embarrassingly simple: give each instruction a name people could remember. Instead of `B8`, write `mov`. Instead of `83 C0`, write `add`. A program called an **assembler** reads those names and translates them back into the numbers.

```
mov eax, 5
add eax, 3
ret
```

That's **assembly language**, and it maps one-to-one onto machine code. It's still the processor's language, only with labels you can read. The assembler also took over the awful bookkeeping: you could write `loop_start:` as a label, jump to it by name, and let the assembler work out the address, however many instructions you later added.

But assembly has a stubborn drawback, which is that it belongs to a particular processor. An ARM chip has different instructions and different registers from an x86 one, so a program written in x86 assembly has to be rewritten from scratch to run on anything else. And it forces you to think at the machine's level: you don't write "add up the prices", you write which register holds what, and when to move it to memory.

## Abstraction

The big leap was realising that the computer could do the translation work itself, not just from names to numbers, but from *ideas* to instructions. In the 1950s, Grace Hopper built one of the first compilers, and John Backus's team at IBM produced FORTRAN, whose designers wanted to let scientists write formulas that looked like formulas:

```
X = (-B + SQRT(B**2 - 4.0*A*C)) / (2.0*A)
```

One line of that becomes dozens of machine instructions: loading values, multiplying, calling a square root routine, dividing and storing the answer. You no longer say how to do the sum, only what you want, and the compiler decides which registers to use. Programmers were famously sceptical at first, convinced that a machine could never produce code as good as a human's. But the compilers were good enough, and the saving in time was so large that nobody went back.

That's what a high-level language is: **an abstraction**. It hides the details of the machine so that you can think in terms of the problem. Variables instead of registers. Loops instead of jumps. Functions instead of hand-managed stack frames. Every layer in computing works this way, with each one hiding the mess of the one below, and a programming language is simply the most visible example.

## Why so many languages?

Which brings us back to the question we started with. If the goal is just to describe instructions, why are there thousands of programming languages?

Because every abstraction is a trade-off. When you hide something, you make some things easier and some things harder, and no single choice suits everything.

Consider the question of **how close to the machine you want to be**. C gives you direct control over memory and compiles to tight, predictable machine code. You can write an operating system in it. But it will let you read memory that doesn't belong to you, and a lot of the world's security holes are the result. Python sits far above, doing memory management for you and letting you write in a few lines what takes pages in C. But it runs far slower, and you're a long way from the hardware. Neither is better; they're optimised for different jobs.

Then there's **how you think about the problem**. Languages encourage different styles, which are known as paradigms:

- In **imperative** languages like C, you tell the machine a sequence of steps and change its state as you go.

- In **object-oriented** languages like Java, you model your program as a collection of objects that bundle data with the operations that work on it.

- In **functional** languages like Haskell, you build programs from functions that take inputs and return outputs, without changing anything along the way, which makes them easier to reason about and to run in parallel.

- In **declarative** languages like SQL, you describe the result you want and leave it to the system to work out how to get it.

Each of these is a different lens, and a problem that is awkward in one can be natural in another. Describing the shape of a web page is a lot easier in HTML than in a series of drawing commands. Querying a database is far easier in SQL than writing nested loops by hand.

And then there's **who it's for**. JavaScript was thrown together in ten days in 1995 so that web pages could do a little scripting, and now it runs in every browser on Earth. Rust was designed to give C-like speed with memory safety checked at compile time. Shader languages exist to run on a GPU. Languages like R and Julia are built for statisticians and scientists. Every one exists because somebody had a problem that the available languages made painful.

## Types

One of the biggest differences between languages is how they treat **types**. A type is a label that says what kind of thing a value is: a whole number, a piece of text, a list of numbers. Underneath, they're all just bytes, and the type tells the program how to interpret them. The same four bytes could be an integer, a floating point number or four characters of text, which is exactly what we discovered in the chapter on bits and bytes.

In a **statically typed** language like Rust, Java or Go, every variable has a type known before the program runs, and the compiler checks that you use things consistently. Try to add a number to a list, and it will refuse to compile. In a **dynamically typed** language like Python or JavaScript, types belong to values, and they're checked only while the program is running. It's quicker to write, but a mistake may sit hidden until the exact line runs and crashes.

Neither is wrong. Static types catch a whole class of bugs early, make tools like autocomplete smarter, and give the compiler the information to generate faster code. Dynamic types let you move quickly and experiment. This is why even dynamic languages have grown optional type checkers, such as TypeScript on top of JavaScript, and why some static languages have inference, so you don't have to write types out yourself.

## From text to structure

You might think that source code is just text, and to your editor it is. But to a language implementation, text is only the starting point. Before anything can run, the computer has to work out what the text *means*.

The first step is **lexing**: chopping the stream of characters into meaningful chunks called tokens. A line like this:

```
total = price * 3 + 2
```

becomes a list: the name `total`, an equals sign, the name `price`, a multiplication sign, the number `3`, a plus sign, the number `2`. Whitespace is thrown away, and each chunk is labelled with its kind.

The next step is **parsing**, which arranges the tokens into a tree according to the grammar of the language. The grammar says that multiplication binds tighter than addition, so `price * 3 + 2` means `(price * 3) + 2`, and not `price * (3 + 2)`. The result is an **abstract syntax tree**, in which each operator is a node and its operands are its children.

The tree is the real representation of the program, and it's the thing everything else works with. We'll look at what happens to it next in the chapter on compilers and interpreters, but notice for now how the same idea keeps appearing. We saw trees in the chapter on Huffman coding and in how a browser structures a page. Hierarchy is how we capture meaning, and the grammar of a programming language is a sort of strict, tiny version of the grammar of English.

## Syntax is the easy part

When people start learning to program, they usually fixate on syntax: where the brackets go, whether you need a semicolon. That's the part that differs most between languages, and it's by far the least important. Once you know one language, picking up another's syntax takes a weekend.

What actually takes years is learning to think in terms of the things that all languages share. Breaking a big problem into small pieces. Choosing a good representation for your data. Knowing when to use a loop and when to use recursion. Understanding what happens when two things try to change the same value at once. Seeing that a function should do one thing and be named for it. These ideas travel with you from language to language.

A good way to see this is that nearly every language has the same small set of building blocks:

- **Values and variables**, to hold data.

- **Expressions**, to compute new values from old ones.

- **Conditionals**, to choose between actions.

- **Loops**, to repeat them.

- **Functions**, to give a name to a piece of work and reuse it.

- **Data structures**, to organise values into lists, maps and trees.

Everything else is combinations and refinements of these. You could write nearly any program using just those pieces, and in fact the mathematicians Alan Turing and Alonzo Church proved something stronger in the 1930s: any computation that *can* be done by any machine can be done by a surprisingly tiny set of operations. Any language that can do conditionals, loops and some memory is **Turing complete**, which means it can compute exactly the same things as every other one. The languages differ in convenience, not in power.

## Code is data

There's a final idea that makes the whole stack hang together. A program is just a sequence of bytes sitting in memory, which means it can be read, copied and changed like any other data. This is the **stored-program concept**, usually credited to John von Neumann's 1945 report on the EDVAC: the instructions and the data they work on live side by side in the same memory.

That one decision is why we have software at all. It's why you can download a new program and run it, why a compiler is just a program that reads text and writes machine code, why an operating system can load other programs, and why an interpreter can read a script and act on it. It's also why a malicious program can pretend to be something harmless, and why security is so hard: the difference between "the data a program works with" and "the instructions it follows" is a convention, and attackers love blurring it.

So when someone asks what code is, the best answer is that it's a description: a precise, structured, mechanical description of what we want to happen, written at whatever level of detail suits us. Between the description and the electrons sits a long chain of translators, each turning one language into the next, until it ends at a stream of bytes the processor can do something with. In the next chapter, we'll follow that chain, and see exactly what a compiler does to get you there.
