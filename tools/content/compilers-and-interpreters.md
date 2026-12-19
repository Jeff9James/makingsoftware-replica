<!-- chunk 2873.a03a434fa77fb691.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /code-and-compilation/what-is-a-compiler/hero.png | A diagram showing the steps involved in code compilation. | 2400x926

Have you ever stopped to think about how code actually runs? I mean, how does a program that you write in a programming language get turned into something that the computer can understand and execute? Well it has to be turned into machine code, which is a series of instructions that the computer can understand and execute.

There are two main ways to do this: compilation and interpretation. Compilation is the process of translating code from a high-level programming language into machine code, while interpretation is the process of executing code directly, without the need for a separate compilation step.

---

Both approaches end up in the same place, a processor doing arithmetic on bytes, but they get there by very different routes, and the differences explain a lot about why some languages are fast, some are flexible, and the best ones are a bit of both.

## Compilers

A **compiler** is a program that reads the source code of a program, in full, and writes out a new file in another language, usually machine code. Once it's done, the compiler's job is finished. You can delete the source, send the output to a friend, and it'll run on their machine without them having a compiler at all.

It's tempting to think of this as a single translation step, but real compilers work as a pipeline of stages, each of which hands a different representation of the program to the next. Most of them have the same overall shape.

::fig /diagrams/compilers-and-interpreters/routes.png | Source code reaching a running program by compiling once or by interpreting every time. | 
::fig /diagrams/compilers-and-interpreters/pipeline.png | The stages of a compiler: lexer, parser, semantic analysis, IR, optimiser, back end, linker. | 

### Front end: understanding the text

We covered the first part in the chapter on what code is. The **lexer** chops the source text into tokens, and the **parser** assembles those tokens into an abstract syntax tree following the grammar of the language. If you've made a typo, like a missing bracket, this is where the compiler gives up and gives you a syntax error.

Then comes **semantic analysis**, where the compiler checks that the program *makes sense*, not just that it's grammatical. "Colourless green ideas sleep furiously" is a valid English sentence that means nothing, and the equivalent in code is something like `"hello" * true`. The compiler walks the tree, keeping a table of every name that's been declared and what it refers to, and checks that each use agrees with its declaration. Does this variable exist? Is it the right type? Does this function get the number of arguments it expects? Most of the errors you meet in a statically typed language come from this stage.

::fig /diagrams/compilers-and-interpreters/errors.png | A syntax error caught by the parser versus a semantic error caught later. | 
::fig /diagrams/compilers-and-interpreters/symtab.png | The table of names that semantic analysis checks every use against. | 

### The middle: intermediate representation

The next step is the one that makes modern compilers so clever. Instead of translating the tree straight into machine code, the compiler converts it into an **intermediate representation**, or IR, which is a simple, uniform language that's neither the source language nor the target machine.

```
// source
total = price * 3 + 2

// IR (three-address code)
t1 = price * 3
t2 = t1 + 2
total = t2
```

Every instruction does one small thing, with at most one operation and a couple of operands. It looks a lot like assembly, but without any particular processor in mind and with an unlimited supply of temporary variables.

::fig /diagrams/compilers-and-interpreters/ir.png | A line of source turned into three-address code. | 

The reason for this extra layer is a lovely piece of arithmetic. Suppose you want to support 5 languages and 4 processors. If every language had its own compiler for every processor, that's 20 compilers to write. But if all 5 languages compile to a shared IR, and the IR compiles to each of the 4 processors, you only need 9 pieces. This is the idea behind **LLVM**, the compiler framework that sits underneath Clang, Rust, Swift and many others. A new language only has to produce LLVM IR, and gets optimised code for ARM, x86 and RISC-V for free.

::fig /diagrams/compilers-and-interpreters/llvm.png | Five languages and four processors joined through one shared IR. | 

Modern compilers often use a form called **static single assignment** (SSA), where every variable is assigned exactly once. If the source code says `x = 1; x = x + 1`, the IR renames them `x1 = 1; x2 = x1 + 1`. It looks like a pointless fussiness, but it makes it trivially obvious where every value comes from and where it's used, which turns out to be exactly the information the optimiser wants.

::fig /diagrams/compilers-and-interpreters/ssa.png | The same code before and after static single assignment. | 

### Optimisation

Here the compiler gets to be smarter than the programmer. It rewrites the IR into something that does the same thing, but faster or smaller, and it applies dozens of transformations in sequence. Here are a few of the classic ones.

**Constant folding.** If the compiler can work something out in advance, it does. The expression `60 * 60 * 24` is turned into `86400` at compile time, so the program never does the multiplication when it runs.

::fig /diagrams/compilers-and-interpreters/fold.png | Constant folding turns 60 * 60 * 24 into 86400. | 

**Dead code elimination.** If the result of a computation is never used, or a branch can never be taken, the compiler deletes it.

::fig /diagrams/compilers-and-interpreters/dead.png | Unused computations and impossible branches are deleted. | 
::fig /diagrams/compilers-and-interpreters/cse.png | A repeated sum computed once and reused. | 

**Common subexpression elimination.** If the same calculation appears twice, compute it once and reuse the result.

**Inlining.** Calling a function has a cost: arguments are put in place, the program jumps, a stack frame is set up, and then it all happens in reverse for the return. For a small function, the compiler can paste its body straight into the caller, removing the overhead altogether. And it matters more than the saved jump, because once the code is in place, all the other optimisations can see across the boundary and fold the pieces together.

::fig /diagrams/compilers-and-interpreters/inline.png | A function call replaced by its body. | 

**Loop optimisations.** Since programs spend most of their time in loops, a lot of effort goes there. *Loop-invariant code motion* pulls out a calculation that gives the same result on every iteration and does it once before the loop. *Loop unrolling* repeats the body several times per iteration to cut down on the number of jumps. And *vectorisation* turns a loop that adds numbers one at a time into one that uses SIMD instructions to add four or eight at once, as we saw in the chapter on what makes code fast.

::fig /diagrams/compilers-and-interpreters/licm.png | A calculation hoisted out of a loop. | 
::fig /diagrams/compilers-and-interpreters/unroll.png | A loop unrolled to fewer iterations. | 
::fig /diagrams/compilers-and-interpreters/simd.png | Scalar adds versus SIMD adds. | 

Take this innocent function:

```
int sum_to(int n) {
    int total = 0;
    for (int i = 1; i <= n; i++) total += i;
    return total;
}
```

A good optimising compiler like Clang will notice what the loop is computing, and replace the entire loop with the closed formula `n * (n + 1) / 2`. A loop that took thousands of steps becomes three instructions. That kind of thing is the reason that turning optimisations on can make a program run ten times faster, and it's why you should write clear code and let the compiler do its job rather than hand-tuning the details.

::fig /diagrams/compilers-and-interpreters/sumloop.png | A summing loop replaced by a closed formula. | 

The optimiser is also very careful, and everything it does has to follow one golden rule, the **as-if rule**: the compiled program must behave exactly *as if* it did what the source said, at least for everything that can be observed. It can reorder, merge and delete anything it likes, as long as nobody could tell the difference. This is also why, when you debug an optimised build, variables seem to disappear and the code seems to jump around: the machine code no longer resembles the source very closely.

::fig /diagrams/compilers-and-interpreters/asif.png | The as-if rule: same observable behaviour, free reordering. | 

### Back end: making machine code

Finally the **back end** turns the optimised IR into instructions for a specific processor. This part has its own set of puzzles.

**Instruction selection** is picking which machine instructions to use for each piece of IR. A processor may offer a single instruction that does a multiply and an add together, and the compiler has to spot the pattern.

::fig /diagrams/compilers-and-interpreters/isel.png | Two IR instructions fused into one multiply-add. | 

**Register allocation** is deciding where the values live. The IR pretends there are infinitely many variables, but a processor only has a handful of registers, 16 or 32 in most designs, and accessing a register is vastly faster than reading memory. The compiler has to choose which values to keep in registers at each point, and which to *spill* out to the stack when it runs out. It's a famously difficult problem, the equivalent of colouring a map: values that are alive at the same time can't share a register, so you build a graph where those values are connected, and try to colour it with as many colours as you have registers.

::fig /diagrams/compilers-and-interpreters/regalloc.png | A register allocation graph coloured with registers. | 

**Instruction scheduling** reorders the instructions so that the processor's pipeline stays full, so that a slow load is started early and the processor works on something else while it waits for the answer.

::fig /diagrams/compilers-and-interpreters/sched.png | Instructions reordered so the processor does useful work while a load is pending. | 

At the end of this process we have the assembly code, and an assembler turns it into an object file. A last tool, the **linker**, joins together all the pieces of the program, your own object files and the libraries they use, fixes up the addresses so that the calls between them point to the right places, and produces the final executable.

::fig /diagrams/compilers-and-interpreters/linker.png | The linker joining object files and libraries into an executable. | 

## Interpreters

An **interpreter** takes the opposite approach. It doesn't produce a new program at all. Instead, it reads the source code and carries out its instructions directly, there and then, every time you run it.

The simplest kind is the **tree-walking interpreter**. It does the same lexing and parsing as the compiler, to get an abstract syntax tree, and then it simply walks the tree and does what each node says. To evaluate `price * 3 + 2`, it visits the `+` node, which tells it to evaluate its two children first. It visits `*`, which asks for its children, looks up `price` in a table of variables, finds the `3`, multiplies, and returns the result up to the `+`, which then adds 2.

::fig /diagrams/compilers-and-interpreters/treewalk.png | A tree-walking interpreter evaluating price times 3 plus 2 step by step. | 

```
function evaluate(node):
    if node is a number:     return node.value
    if node is a variable:   return lookup(node.name)
    if node is an addition:  return evaluate(node.left) + evaluate(node.right)
    if node is a multiply:   return evaluate(node.left) * evaluate(node.right)
```

That's really all there is, and you can write a working interpreter for a small language in an afternoon. This simplicity is the main strength of the approach. There's no separate build step, so you can change a line and rerun immediately, or even type commands one at a time into a REPL (read-eval-print loop) and see each result as you go. Errors can be reported with the precise state of the program at the time, and the same program runs on any machine that has the interpreter, since the interpreter takes care of the differences.

::fig /diagrams/compilers-and-interpreters/repl.png | The read, eval, print loop. | 

The price is speed. Every time the interpreter runs a node, it has to inspect what kind of node it is, follow pointers around the tree, and look up variables by name. All of that happens on every iteration of every loop, and none of it was done in advance. A tree-walking interpreter is commonly 50 to 100 times slower than the compiled equivalent.

::fig /diagrams/compilers-and-interpreters/speed.png | Rough relative speed of tree-walking, bytecode, JIT and ahead-of-time execution. | 

### Bytecode

A common way to speed things up is to add a middle step. Rather than walk the tree directly, the interpreter first compiles the program into **bytecode**: a compact, linear list of simple instructions for an imaginary machine, designed to be fast to interpret. The loop then runs over that list rather than a tree.

Our example `price * 3 + 2` might become:

```
LOAD  price
PUSH  3
MUL
PUSH  2
ADD
STORE total
```

This is a **stack machine**: each instruction takes its arguments from the top of a stack, and pushes its result back. It's a simple design, since no registers need to be allocated, and it produces compact code. The interpreter itself is just a big loop with a `switch` statement, reading one instruction at a time, doing what it says, and moving on to the next.

::fig /diagrams/compilers-and-interpreters/stackvm.png | A stack machine running the bytecode for price times 3 plus 2. | 

::fig /diagrams/compilers-and-interpreters/vmloop.png | The main loop of a bytecode virtual machine and examples of bytecode formats. | 

Python works this way. When you run a script, CPython compiles your source into bytecode (the `.pyc` files in the `__pycache__` folder are exactly that) and a virtual machine runs it. Java does something similar with `.class` files, and the JVM, and so does C# with the .NET runtime. Both have the extra benefit that bytecode is portable: compile once, run on any machine with a virtual machine.

This is a small blur in the supposedly firm line between compiled and interpreted. Python is *compiled* to bytecode, and the bytecode is *interpreted*. Almost every language implementation involves both, and whether a language is "compiled" or "interpreted" is really a statement about its usual implementation, not about the language itself. You can find a C interpreter, and a compiler for Python.

::fig /diagrams/compilers-and-interpreters/blur.png | Python is compiled to bytecode and the bytecode is interpreted. | 

## Just-in-time compilation

If compiling gives us fast code and interpreting gives us flexibility, the obvious question is whether we can have both. We can, and it's called **just-in-time compilation**, or JIT, and it's why JavaScript went from a slow toy to something that can run entire applications.

A JIT starts by interpreting the program, just like any interpreter. But while it runs, it keeps a count of how often each piece of code runs. Most code is only executed once or twice, and isn't worth the cost of compiling. But a small part of any program, the loops and the functions called thousands of times, accounts for nearly all of the running time. Once a function gets **hot**, the JIT compiles it into real machine code, in memory, on the spot, and from then on the processor runs that directly.

::fig /diagrams/compilers-and-interpreters/jit.png | JIT tiers from interpreter to optimising compiler. | 

The clever part is that the JIT can do things an ordinary ahead-of-time compiler can't, because it can *watch the program run*. In a dynamic language like JavaScript, a function like `add(a, b)` could in theory be called with numbers, strings, or anything. A compiler working from the source alone has to produce code that handles every case. But if the JIT notices that in practice, `add` has only ever been called with integers, it compiles a version that just assumes integers: a single machine instruction with none of the checks.

This is called **speculative optimisation**, and the trick that makes it safe is a **guard**. Before running the fast path, the compiled code quickly checks that the assumption still holds. If someone then calls `add` with a string, the guard fails, and the engine **deoptimises**: it throws away the compiled code, drops back to the slow interpreter, and may try again later with better information. The program is always correct, and it's fast whenever the guesses are right, which they nearly always are.

::fig /diagrams/compilers-and-interpreters/guard.png | A guard checks the assumption before the fast path and deoptimises if it fails. | 

V8, the engine in Chrome and Node, does this in several tiers: a fast-starting interpreter called Ignition, a quick but basic compiler, and an optimising compiler called TurboFan that makes the most aggressive assumptions. Code moves up the tiers as it gets hotter. Java's HotSpot virtual machine does the same, and the name *HotSpot* is exactly this idea. Modern JITs can approach, and sometimes match, the speed of compiled C for the hot parts of a program.

It's not free, of course. A JIT has to spend memory and CPU time on compiling while the program is running, which is why a web page can feel slow in its first few moments, while the engine warms up. And for some environments, JIT is forbidden altogether: iOS doesn't allow apps to create executable memory at runtime, which is why JavaScript runs more slowly in some apps on iPhones than in Safari.

## Ahead-of-time versus just-in-time

So which is better? As always, it depends on what you're optimising.

**Ahead-of-time compilation**, as with C, C++, Rust and Go, gives you fast startup and predictable performance. All the work is done before the program ships, so there's no warm-up, no compiler running alongside, and the user needs nothing but the binary. The compiler can also spend as long as it likes, minutes even, on heavy optimisations. The downside is that it has to be done separately for each target, and that it can't use information that's only available while the program runs.

**Interpretation and JIT** give you flexibility: dynamic features, instant edits, one program that runs everywhere, and optimisations tailored to how the code actually behaves. The downside is the warm-up time, higher memory use, and less predictable speed.

::fig /diagrams/compilers-and-interpreters/aotjit.png | A comparison table of ahead-of-time and JIT execution. | 

Many systems mix the two. Android used to JIT its apps, then moved to compiling them ahead of time when installed, and now uses a hybrid that does both. WebAssembly is designed as a compact, low-level bytecode that browsers can compile very quickly, so that code from C or Rust can run on the web at close to native speed. And profile-guided optimisation lets a compiler run your program, record what happened, and use that data to optimise the next ahead-of-time build, borrowing the JIT's best trick without the runtime cost.

## Compilers all the way down

There's a delightful loop at the bottom of all this. Compilers are programs, and programs have to be written in *something*. The first compiler for a language can't be written in that language, because it doesn't exist yet. But once you've got a basic version, you can rewrite the compiler in its own language and compile it with the old one. This is called **bootstrapping**, and it's how most mature languages are built: the Rust compiler is written in Rust, and the C compiler in GCC is mostly written in C and C++.

::fig /diagrams/compilers-and-interpreters/bootstrap.png | A compiler bootstrapped from assembly to a self-compiling version. | 

In 1984, Ken Thompson gave a famous lecture, *Reflections on Trusting Trust*, which pointed out the unsettling consequence. Suppose a compiler was modified to recognise when it was compiling the `login` program, and to quietly insert a back door. And suppose it also recognised when it was compiling *itself*, and inserted the code that does both of these things into the new compiler. You could then delete the evil code from the compiler's source, and every compiler built from it would still carry the infection, with nothing in any source code to find. The only way to be sure was to trust the whole chain of tools all the way back to the beginning. It's a clean demonstration that nobody can verify a system by reading the source alone, and it's the reason projects today work on *reproducible builds* and diverse double-compiling to check.

::fig /diagrams/compilers-and-interpreters/trust.png | The trusting-trust attack: an infected compiler passes the back door to every compiler built from it. | 

## What this means for you

Knowing all this changes the way you see the tools you use. When you hit "build" and wait, you're waiting for a pipeline that is lexing, parsing, type checking, lowering to IR, running a hundred optimisation passes and then selecting instructions, allocating registers and linking. When you run a Python script, you're running a bytecode virtual machine written in C. And when a web page runs fast, there's an engine behind the scenes that has watched your JavaScript, bet on what it will do next, and rewritten it into machine code while you weren't looking.

All of these systems exist because of the same problem we started this chapter with: people want to write in a language that makes sense to *them*, and machines only understand a language that makes sense to *silicon*. The compiler and the interpreter are two answers to that, and the really remarkable thing is just how much cleverness has gone into making the translation, which most of us never think about, invisible.

---

## What a grammar actually is

A parser is not magic and it is not a language model. It is a program that walks a fixed set of rules, and the rules are written down in a notation that is barely more than arithmetic.

A grammar says what a valid program looks like, in terms of smaller pieces:

```
expression := term (('+' | '-') term)*
term       := factor (('*' | '/') factor)*
factor     := NUMBER | '(' expression ')'
```

Read the first line as "an expression is a term, followed by any number of plus-or-minus terms". That single definition is why `2 + 3 * 4` is 14 and not 20: the grammar puts multiplication inside `term`, which is inside `expression`, so `3 * 4` has to be consumed as a term before the addition can happen. Precedence is not a special rule bolted on top; it is a consequence of how the grammar nests.

::interactive parser

The widget above runs exactly this grammar. Type an expression and watch it split into tokens, build a tree, and evaluate. Change the brackets and watch the tree change shape, which is the whole point: the tree is the meaning, and the text is just an encoding of it.

There are two big families of parser. **Recursive descent**, which is what the widget does, is a function per rule that calls the rules below it. It is easy to write by hand, easy to read, and what almost every production compiler uses for the outer layers of the language. **Table-driven** parsers, generated from a grammar by a tool like yacc or ANTLR, handle more complex grammars automatically but are harder to give good error messages, which is why hand-written parsers have made a comeback: the error message is the user interface of a compiler, and it is worth the extra code.

## The symbol table is the compiler's memory

A parser can tell you that `x + 1` is well-formed. It cannot tell you whether `x` exists.

That is the job of the next pass, which walks the tree with a **symbol table**: a map from names to what they mean in the current scope. Enter a function and you push a new scope; leave it and you pop. Look up a variable and you search from the innermost scope outwards, which is exactly the rule the language spec describes, and exactly why shadowing works the way it does.

This is also where types are checked, arity is verified, and names are resolved to storage. The output is usually the same tree with annotations attached - this identifier is a local in slot 3, this call targets that function - which the later stages rely on.

## SSA, and why every optimiser uses it

Somewhere in the middle of a good compiler, the program gets rewritten into a form where every variable is assigned exactly once. That form is called **static single assignment**, and it makes almost every optimisation easier to express.

The reason is that in ordinary code, `x = 1` and later `x = 2` are the same name referring to different values, so to know what `x` means at a given line you have to reason about every path that could have reached it. In SSA, each assignment gets a fresh name, so `x1 = 1` and `x2 = 2` are different variables and the data flow is explicit in the names.

The one awkward case is a join: after an if-else, which version of `x` do you use? SSA answers with a **phi node**, a pseudo-instruction that says "this value is x1 if we came from the left and x2 if we came from the right". With that in place, optimisations become local rewrites on a graph: constant folding, dead code elimination, common subexpression elimination, and inlining all become "find a pattern, replace it".

## Registers are the scarce resource

A CPU has a handful of registers and a program has thousands of values. Deciding which values live in registers and which spill to memory is **register allocation**, and it is one of the few parts of a compiler that is provably hard in the worst case: it is graph colouring, which is NP-complete.

Real compilers use heuristics that are good enough: build a graph where two values are connected if they are alive at the same time, then colour it with the number of registers available, spilling the values that do not fit. The spills are cheap and the alternative - keeping everything in memory - is not, which is why a well-allocated loop can be several times faster than the same loop compiled naively.

## What a JIT actually does

An interpreter reads the program and does what it says, one operation at a time. A compiler translates the program once and runs the result. A just-in-time compiler does both, and the reason is that neither is good enough on its own.

Interpreted code is slow because every operation costs a dispatch: read the next bytecode, jump to its handler, do the work, repeat. Compiled code is fast but you pay for compilation up front, which is a bad trade for a script that runs for 200 milliseconds.

A JIT starts by interpreting, then watches. It profiles which functions are hot, which types actually show up at each call site, and which branches are taken. When a function crosses a threshold it compiles that function with the observed types baked in as assumptions - this call site always sees a string, so skip the type check - which is called speculative optimisation.

The assumptions are the interesting part. They can be wrong: the next call might pass a number. So the compiled code has a **guard** that checks the assumption, and a **deoptimisation** path that bails out to the interpreter when it fails. That is why a JavaScript function can run fast for a thousand iterations and then suddenly slow down when you pass it a different type, and it is why "warm up the JIT" is a real thing in benchmarks.

## Reading the output

The most useful thing you can do with this knowledge is look at what a compiler actually produced. Put a small function into [Compiler Explorer](https://godbolt.org), pick a compiler and an optimisation level, and read the assembly side by side with the source. Turn the optimisation off and on and watch the loop disappear, the bounds checks vanish, the function call get inlined.

That exercise teaches more about performance than any amount of theory, because it shows you the gap between what you wrote and what runs. And it explains the advice you have heard for years: the compiler is not stupid, it is working with the information your code gives it. If you want to know why some code is fast, [what makes code fast](/chapters/what-makes-code-fast) is the chapter next door, and if you want to know what the machine is doing with the result, [how a GPU works](/chapters/how-does-a-gpu-work) is the same story with more cores.
