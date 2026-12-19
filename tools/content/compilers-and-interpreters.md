<!-- chunk 2873.a03a434fa77fb691.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /code-and-compilation/what-is-a-compiler/hero.png | A diagram showing the steps involved in code compilation. | 2400x926

Have you ever stopped to think about how code actually runs? I mean, how does a program that you write in a programming language get turned into something that the computer can understand and execute? Well it has to be turned into machine code, which is a series of instructions that the computer can understand and execute.

There are two main ways to do this: compilation and interpretation. Compilation is the process of translating code from a high-level programming language into machine code, while interpretation is the process of executing code directly, without the need for a separate compilation step.

Both routes end in the same place, a processor doing arithmetic on bytes, and they get there by very different paths. The differences explain why some languages start fast, why some run fast, and why the ones you reach for every day are a mixture of both. Almost nothing in this chapter is about syntax. It is about the distance between the text you type and the instructions that run, and about who pays for closing it.

## Compilers

A compiler reads the source of a program in full and writes out a new file in another language, usually machine code. When it finishes, its job is done. You can delete the source, hand the output to a friend, and it runs on their machine without a compiler anywhere in sight. That single output file is why the compiled languages feel the way they do. A C program built for x86 on Linux will not run on a phone, because the instructions inside it are for a different processor with a different set of opcodes. Building for each target is the cost, and predictable speed is what the cost buys.

What you run when you type a build command is a driver rather than a compiler, and it exists to hide the pipeline behind a few flags. The C compiler you invoke is usually a small program that runs the preprocessor, then the compiler proper, then the assembler, then the linker, passing temporary files between them. Asking it to stop early is how you see the intermediate stages, which is what the flags for preprocessing only, assembly only and object only are for.

Real compilers are not one program but a pipeline of stages, each handing a different representation of the program to the next. Most of them share the same overall shape, which is a front end that understands the text, a middle that rewrites it, and a back end that emits instructions for one processor. Before the lexer runs, C and C++ put a preprocessor in front of the whole thing, which does textual inclusion and macro expansion and knows nothing about the language. Every include line pastes the contents of another file into yours, which is why a program that includes a large header spends most of its build time reading the same text over and over. Templates make it worse, because each one is instantiated separately in every file that uses it.

::fig /diagrams/compilers-and-interpreters/routes.png | Source code reaching a running program by compiling once or by interpreting every time. | 

::fig /diagrams/compilers-and-interpreters/pipeline.png | The stages of a compiler: lexer, parser, semantic analysis, IR, optimiser, back end, linker. | 

The first stage is the lexer, which chops the source into tokens: names, numbers, punctuation, keywords. It is the simplest part of the whole pipeline, and it is usually built from regular expressions compiled into a state machine, because the rules are about characters and characters are easy. A lexer also has to decide where one token ends and the next begins, and the usual rule is to take the longest match it can. That is why a language with both a single equals sign and a double equals sign reads the second one as a comparison rather than two assignments in a row. Keywords are handled by matching the identifier first and then looking it up in a table, which is why a language can reserve a word in one version and release it in the next.

The second stage is the parser, which assembles those tokens into a tree that records what the program is made of. The tree is called an abstract syntax tree, and it throws away everything that was only there for humans, such as spacing, comments and the choice between one spelling of a keyword and another. The parser follows a grammar, and a grammar is a set of rules that says what a valid program looks like in terms of smaller pieces. Here is a real one, small enough to read in a few seconds.

```
expression := term (('+' | '-') term)*
term       := factor (('*' | '/') factor)*
factor     := NUMBER | '(' expression ')'
```

Read the first line as an expression is a term followed by any number of plus or minus terms. That definition is the reason 2 + 3 * 4 is 14 and not 20, and it is the whole of the language's precedence rules in three lines of text. There is no table of operator priorities hiding behind it, because the nesting already says everything that needs saying. Multiplication lives inside term, which lives inside expression, so 3 * 4 has to be consumed as a term before the addition can happen.

::interactive parser

Precedence is therefore not a rule bolted on top of the parser. It falls out of how the rules nest, which is why a language with twenty operators does not need twenty special cases. The grammar says what binds tighter, and the parser obeys the shape of the tree. Most hand-written parsers are recursive descent, which means one function per rule, and each function calls the rules below it. It is easy to write, easy to read and easy to give good error messages from, which is why the outer layers of almost every production compiler are written that way.

Error recovery is the part of parsing nobody plans for and everybody notices. A parser that stops at the first mistake gives one error per build, so most of them try to guess what was meant, skip to the next statement and carry on. That guess is why a missing brace produces a page of complaints about the lines below it rather than one complaint about the brace.

The alternative is a table-driven parser, generated from the grammar by a tool like yacc or ANTLR. Those handle more grammars automatically, and they were the default for years, but they are awkward to make helpful when something goes wrong. A compiler's error message is the part of it people actually meet, so the hand-written parser came back. After parsing comes semantic analysis, where the compiler checks that the program makes sense rather than merely being grammatical. The distinction matters, because plenty of programs parse perfectly and mean nothing. The sentence about colourless green ideas sleeping furiously is valid English that says nothing, and the code equivalent is something like multiplying a string by a boolean.

To catch that, the compiler walks the tree with a symbol table, a map from names to what they mean in the current scope. Enter a function and a new scope is pushed, leave it and the scope is popped, and a lookup searches from the innermost scope outwards. That search order is the language's scoping rule, and it is why a local variable shadows a global one with the same name.

::fig /diagrams/compilers-and-interpreters/symtab.png | The table of names that semantic analysis checks every use against. | 

Semantic analysis is also where types are checked, arity is verified and every name is resolved to storage. Most of the errors you meet in a statically typed language come from this pass, including the ones that read as if the compiler knew what you meant and refused anyway. It did know, and it refused because the two halves of your expression disagree.

::fig /diagrams/compilers-and-interpreters/errors.png | A syntax error caught by the parser versus a semantic error caught later. | 

Type inference does not remove this pass, it only moves the typing from your fingers to the compiler's working memory. A language that infers types still has to assign one to every expression before it can check that the program makes sense. The error you get is the same error, reported where the inference failed rather than where you wrote the annotation. The next stage is where modern compilers earn their reputation. Instead of translating the tree straight to machine code, they lower it to an intermediate representation, a simple uniform language that is neither the source language nor the target machine.

```
// source
total = price * 3 + 2

// IR (three-address code)
t1 = price * 3
t2 = t1 + 2
total = t2
```

Every instruction in that form does one small thing, with at most one operation and a couple of operands. It looks like assembly, but it names no particular processor and it has an unlimited supply of temporary variables to work with. The reason for the extra layer is a piece of arithmetic worth doing out loud. Five languages and four processors, each with its own compiler, is twenty compilers to write and maintain. Five languages that all compile to a shared representation, plus four back ends from that representation to the processors, is nine pieces of work instead of twenty.

::fig /diagrams/compilers-and-interpreters/ir.png | A line of source turned into three-address code. | 

::fig /diagrams/compilers-and-interpreters/llvm.png | Five languages and four processors joined through one shared IR. | 

This is the idea behind LLVM, which Chris Lattner started at the University of Illinois and published in 2004. Clang, Rust, Swift and many others produce LLVM's representation, and LLVM turns it into code for x86, ARM, RISC-V and the rest. A new language only has to reach the shared form, and it inherits optimised code for every processor the framework supports.

Modern compilers usually use a form called static single assignment, where every variable is assigned exactly once. If the source says x = 1 and then x = x + 1, the representation renames them to x1 and x2. That looks fussy until you try to reason about the original. With one assignment per name, every value has a single definition and a known list of uses. The awkward case is a join, where an if and an else each assign a version of the same variable. The answer is a phi node, a pseudo-instruction that says this value came from the left and that one from the right. Ron Cytron and colleagues described the construction in 1991, and it is still the form every optimiser wants.

::fig /diagrams/compilers-and-interpreters/ssa.png | The same code before and after static single assignment. | 

Optimisation is the stage where the compiler gets to be cleverer than the person who wrote the code. It rewrites the representation into something that does the same thing but faster or smaller, and it applies dozens of transformations in sequence rather than one large one. Constant folding is the easiest to explain. If the compiler can work a value out in advance, it does, so 60 * 60 * 24 becomes 86400 in the output and the program never does that multiplication at runtime.

::fig /diagrams/compilers-and-interpreters/fold.png | Constant folding turns 60 * 60 * 24 into 86400. | 

Dead code elimination removes computations whose results nobody reads, along with branches that can never be taken. It also removes code that is unreachable because an earlier branch always exits, which is how a compiler quietly deletes the second half of a function you thought was running. The transformation is only safe because of the as-if rule, and it is why a breakpoint placed in a dead branch may never be hit even in a build with optimisation turned off.

::fig /diagrams/compilers-and-interpreters/dead.png | Unused computations and impossible branches are deleted. | 

Common subexpression elimination finds the same calculation written twice and computes it once. If two branches compute the same value from the same inputs, the compiler can compute it once before the branch and keep the answer in a register. That is a change you would never write by hand, because it makes the source worse to read. Inlining takes a small function and pastes its body into the caller, which removes the argument shuffling and the jump, and more importantly lets every other optimisation see across the boundary that used to be there.

::fig /diagrams/compilers-and-interpreters/cse.png | A repeated sum computed once and reused. | 

::fig /diagrams/compilers-and-interpreters/inline.png | A function call replaced by its body. | 

Loops get the most attention, because programs spend most of their time inside them. Loop-invariant code motion pulls out a calculation that gives the same answer on every iteration and does it once before the loop starts, and unrolling repeats the body several times per iteration to cut down the number of jumps. Both changes make the source harder to read and the machine code faster, which is the trade the optimiser makes on your behalf.

::fig /diagrams/compilers-and-interpreters/licm.png | A calculation hoisted out of a loop. | 

::fig /diagrams/compilers-and-interpreters/unroll.png | A loop unrolled to fewer iterations. | 

Vectorisation turns a loop that adds numbers one at a time into one that uses the processor's wide instructions to add four, eight or sixteen at once. That single transformation is often worth more than everything else the optimiser does, and it is the reason a loop over an array can be several times faster than the same arithmetic written by hand. Here is a function that shows the effect clearly, because a compiler can recognise the pattern it contains.

::fig /diagrams/compilers-and-interpreters/simd.png | Scalar adds versus SIMD adds. | 

```
int sum_to(int n) {
    int total = 0;
    for (int i = 1; i <= n; i++) total += i;
    return total;
}
```

Clang at -O2 will notice that the loop computes the sum of the first n integers and replace the whole thing with n * (n + 1) / 2. A loop that took a thousand iterations becomes three instructions, and no amount of careful hand-tuning in the source would have done better. Undefined behaviour is the other side of that bargain, and it is where the as-if rule gets surprising. The C standard says that reading past the end of an array, or overflowing a signed integer, is undefined, which means the compiler is allowed to assume it never happens. An optimiser can therefore delete a null check that comes after a dereference, on the grounds that a program which got that far was already undefined.

::fig /diagrams/compilers-and-interpreters/sumloop.png | A summing loop replaced by a closed formula. | 

 which is that the compiled program must behave exactly as if it had done what the source said. The as-if rule lets the compiler reorder, merge and delete anything it likes, so long as no observer could tell the difference. It is also why an optimised build is hard to debug, because variables vanish and the code jumps around in ways the source never suggested.

::fig /diagrams/compilers-and-interpreters/asif.png | The as-if rule: same observable behaviour, free reordering. | 

The back end turns the optimised representation into instructions for one specific processor, and it has its own set of puzzles. Instruction selection is the business of finding a machine instruction that does several pieces of the representation at once, such as a multiply and an add that the hardware can fuse. Register allocation is the hard one. The representation pretends there are infinitely many variables, but x86-64 has sixteen general purpose registers and AArch64 has thirty-one, and a register access is far faster than a memory access. The compiler has to decide which values stay in registers at each point and which get spilled to the stack.

::fig /diagrams/compilers-and-interpreters/isel.png | Two IR instructions fused into one multiply-add. | 

Gregory Chaitin described the standard approach in 1981, and it works by analogy with colouring a map. Two values that are alive at the same moment cannot share a register, so you draw an edge between them, and then you try to colour the resulting graph with as many colours as there are registers. Values that will not fit get spilled to memory, and a well-allocated loop can run several times faster than the same loop compiled carelessly.

::fig /diagrams/compilers-and-interpreters/regalloc.png | A register allocation graph coloured with registers. | 

Instruction scheduling is the last rearrangement. It reorders instructions so the processor's pipeline stays full, starting a slow load early and putting something useful in the gap while the memory is being fetched. The order that reads best to a human is almost never the order that runs fastest. Linking comes in two flavours and the difference shows up in how a program fails. Static linking copies the library code into the executable, which makes a large file that runs anywhere, while dynamic linking leaves a reference that is resolved when the program starts. The second keeps the file small and lets a security fix reach every program at once, at the cost of a library that can go missing and a program that will not start without it.

::fig /diagrams/compilers-and-interpreters/sched.png | Instructions reordered so the processor does useful work while a load is pending. | 

Debug information is a separate output that travels alongside the machine code and is not machine code at all. It records which instruction came from which line and which variable lives where, in a format called DWARF on most Unix systems, and it is why a debugger can show you source lines for a binary. None of it is needed to run the program, which is why a release build leaves it out and why a stack trace from a release build has no line numbers.

 which holds machine code plus a list of the names it still needs from elsewhere. The linker joins your object files with the libraries they use, fixes up the addresses so every call points at the right place, and writes the executable. That final step is why a missing library shows up as a link error rather than a compile error.

::fig /diagrams/compilers-and-interpreters/linker.png | The linker joining object files and libraries into an executable. | 

All of that work happens before the first line of the program runs, which is why the compiled languages feel slow to develop in and fast to use. The compiler has no idea what your program will actually do, so it optimises for the average case in the source, and the average case is often not the one that matters.

Static analysis tools are the same passes used for a different purpose. A linter is a compiler that stops before the back end. A type checker for a language that does not enforce types at runtime is the semantic analysis pass run on its own, and a formatter is the lexer and the parser with a printer attached. Once you know the pipeline, those tools stop looking like separate programs.

## Interpreters

An interpreter takes the opposite approach. It produces no new program at all, and instead reads the source and carries out its instructions directly, every time you run it. Nothing is left behind, and nothing has to be built before the first line executes. The simplest kind is a tree-walking interpreter. It does the same lexing and parsing as a compiler, gets the same tree, and then walks that tree doing what each node says. To evaluate price * 3 + 2 it visits the addition node, which asks for its two children, one of which is a multiplication that asks for its children in turn.

::fig /diagrams/compilers-and-interpreters/treewalk.png | A tree-walking interpreter evaluating price times 3 plus 2 step by step. | 

```
function evaluate(node):
    if node is a number:     return node.value
    if node is a variable:   return lookup(node.name)
    if node is an addition:  return evaluate(node.left) + evaluate(node.right)
    if node is a multiply:   return evaluate(node.left) * evaluate(node.right)
```

That is genuinely all there is, and a working interpreter for a small language is an afternoon's work. The simplicity is the strength. There is no build step, so a change takes effect on the next run, and a read-eval-print loop lets you try one expression at a time and see the answer immediately. Errors are the other advantage, because the interpreter is holding the whole state of the program when something goes wrong. It can say which function called which, with which arguments, and what the local variables held at that moment, in terms the person reading already understands.

::fig /diagrams/compilers-and-interpreters/repl.png | The read, eval, print loop. | 

The price is speed, and it is a large price. Every time the interpreter runs a node it has to inspect what kind of node it is, follow pointers around the tree and look variables up by name, and none of that work was done in advance. A tree-walking interpreter is commonly fifty to a hundred times slower than the compiled equivalent. A common way to close some of that gap is to add a step in the middle. Rather than walk the tree, the interpreter first compiles the program into bytecode, a compact linear list of simple instructions for an imaginary machine, and then runs a loop over that list.

::fig /diagrams/compilers-and-interpreters/speed.png | Rough relative speed of tree-walking, bytecode, JIT and ahead-of-time execution. | 

```
LOAD  price
PUSH  3
MUL
PUSH  2
ADD
STORE total
```

This particular design is a stack machine, where each instruction takes its arguments from the top of a stack and pushes its result back. No registers have to be allocated, the encoding is compact, and the interpreter itself is a loop with a switch inside it reading one instruction at a time. Python works this way. CPython compiles your source into bytecode, which is what the files in a pycache folder are, and a virtual machine with a couple of hundred opcodes runs it. Java does the same with class files, and C# with its intermediate language, and both gain the property that the same bytecode runs on any machine with a virtual machine.

::fig /diagrams/compilers-and-interpreters/stackvm.png | A stack machine running the bytecode for price times 3 plus 2. | 

::fig /diagrams/compilers-and-interpreters/vmloop.png | The main loop of a bytecode virtual machine and examples of bytecode formats. | 

CPython's own design explains most of its speed, and the explanation is dictionaries. Every attribute access on an object is a lookup in a dictionary attached to that object, every global is a lookup in a module dictionary, and each lookup hashes a string and compares it. A language that can turn those into fixed offsets is faster for the same reason a compiled language is faster than an interpreted one, because the work moved to a moment that happens once.

That is a small blur in the line people draw between compiled and interpreted. Python is compiled to bytecode and the bytecode is interpreted, so it is both, and the same is true of almost every language implementation in use. Calling a language compiled or interpreted describes its usual implementation rather than the language itself, which is why C interpreters exist and Python compilers exist.

::fig /diagrams/compilers-and-interpreters/blur.png | Python is compiled to bytecode and the bytecode is interpreted. | 

Bytecode also has a property that source text does not, which is that it can be checked before it runs. A virtual machine can verify in one pass that every jump lands on an instruction boundary and that every operand is the right type, so a corrupt or hostile program is rejected before it can do anything. That check is why a Java class file or a WebAssembly module can be shipped to a machine you do not trust and run there.

The design of the bytecode matters more than it sounds. Lua moved from a stack machine to a register machine in version 5 and got faster for it, because reading an operand from a fixed register beats pushing and popping a stack. The trade is larger instructions and a more complicated compiler, which is the kind of trade a virtual machine makes once and keeps for a decade.

## Just-in-time compilation

If compiling gives fast code and interpreting gives flexibility, the obvious next step is to have both, and that is what a just-in-time compiler does. It starts by interpreting, watches the program run, and compiles the parts that are actually hot into machine code while the program is still going. Incremental builds are a cache in front of the pipeline. A build system records the hash of every source file and every header it included, and when one file changes it recompiles that file and re-links rather than starting again. That is why the first build of a large project takes an hour and the next one takes four seconds, and why a change to a widely included header throws the whole cache away.

 Most of the code in a program runs once or twice and is never worth compiling, while a small fraction of it accounts for nearly all of the running time. The loops and the functions called thousands of times are where the processor actually lives, and a JIT spends its effort only where the return is. Compiling everything up front is the safe answer, and it is also the answer that charges every program for work that only some programs need.

V8, the engine in Chrome and Node, does this in tiers. Ignition interprets the bytecode and collects type feedback, Sparkplug compiles a quick version with no optimisation, and TurboFan compiles the hot functions properly. Code climbs the tiers as it proves itself worth the cost, and the names of the tiers describe exactly that arrangement. The clever part is what a JIT can do that a compiler working from source cannot, which is watch the program and bet on its behaviour. A function like add(a, b) could be called with numbers, strings or anything else in a dynamic language, and a compiler reading only the source has to produce code that handles every case.

::fig /diagrams/compilers-and-interpreters/jit.png | JIT tiers from interpreter to optimising compiler. | 

If the JIT has seen a thousand calls and every one passed two integers, it compiles a version that assumes integers and emits a single machine instruction with none of the type checks. That is speculative optimisation, and it is where most of the speed of modern JavaScript comes from. What makes the bet safe is a guard. Before the fast path runs, the compiled code checks that the assumption still holds, and if someone passes a string the guard fails and the engine deoptimises. It throws away the compiled code, drops back to the interpreter and may try again later with better information, so the program is always correct and fast whenever the guesses hold.

::fig /diagrams/compilers-and-interpreters/guard.png | A guard checks the assumption before the fast path and deoptimises if it fails. | 

V8 calls the shape of an object its hidden class, and the hidden class records which properties exist and in what order they were added. Two objects built by the same constructor in the same order share a hidden class, and code compiled against one of them works for the other at full speed. Adding a property later, or building the same object in a different order, creates a second hidden class and forces the call site to become slower and more general.

The other trick a JIT uses is the inline cache, which remembers the shape of the objects a property access has seen before. Reading a property on an object is a hash lookup in the general case, and a JIT that has seen the same shape a thousand times can turn it into a fixed offset into memory. None of it is free. A JIT spends memory on compiled code and processor time on compiling, which is why a page can feel sluggish for its first second while the engine warms up. It also cannot help environments that forbid it, and iOS does not allow an app to create executable memory at runtime, which is part of why the same JavaScript can run at different speeds on a phone and a laptop.

This is also why benchmarks warm up before they measure, and why a timing taken on the first run of a function means nothing. The first thousand iterations may be interpreted, the next thousand compiled with assumptions that later prove wrong, and only after that does the code settle into the version that will run for the rest of the program. Any measurement that ignores the settling period is measuring the compiler rather than the program.

Ahead-of-time compilation, as with C, C++, Rust and Go, gives fast startup and predictable speed. All the work happens before the program ships, so there is no warm-up and nothing running alongside, and the compiler can spend minutes on optimisations that a JIT would never have time for. The cost of that arrangement is that the work has to be repeated for every target, and that the compiler cannot use anything it could only learn by running the program. A JIT sees the actual types and the actual branches taken, and an ahead-of-time compiler sees a source file and a set of guesses about the machine.

::fig /diagrams/compilers-and-interpreters/aotjit.png | A comparison table of ahead-of-time and JIT execution. | 

The industry has spent decades finding ways to borrow the JIT's advantage without its runtime cost. Profile-guided optimisation runs the program on a representative workload, records which branches went which way, and feeds that back into the next build, so the ahead-of-time compiler optimises for the case that actually happens. WebAssembly is the same idea applied to delivery. It is a compact low-level bytecode that a browser can validate and compile very quickly. Code written in C or Rust can therefore run on the web at close to native speed, with a baseline compiler for the first moment and an optimising tier for the parts that keep running.

WebAssembly gets its speed from the shape of its bytecode as much as from the compiler. It was designed so that validation is a single pass and compilation needs no guessing about types, because every local and every stack slot has a declared type in the instruction stream. A format designed for a browser cannot ask the machine to spend a second understanding the program before it runs. Android shows how the two can be mixed inside one system. Its runtime used to interpret, then compile apps at install time, and now compiles the hot parts from a profile it collects while you use them, which is a JIT's information applied to an ahead-of-time build.

A tracing JIT takes the idea further and compiles along the path the program actually takes. Instead of compiling function by function, it records the sequence of operations a loop performs on one iteration, compiles that straight line of code, and guards every assumption that made the recording valid. If the types change, the guard fails and the recording is thrown away, which is the same bargain as before applied to a whole loop rather than a single call.

## What this means for you

There is a loop at the bottom of all this that is worth knowing about. Compilers are programs, and programs have to be written in something, and the first compiler for a language cannot be written in that language because the language does not exist yet. The first version is written in something older, usually C, and once it works the language can be used to rewrite its own compiler. That is bootstrapping, and it is how most mature languages are built today. The Rust compiler is written in Rust, and GCC's C compiler is largely written in C and C++, with a small bootstrap path that starts from a C compiler that already exists.

::fig /diagrams/compilers-and-interpreters/bootstrap.png | A compiler bootstrapped from assembly to a self-compiling version. | 

In 1984 Ken Thompson gave a lecture called Reflections on Trusting Trust, which pushed the idea to its uncomfortable conclusion. Suppose a compiler were modified to recognise when it was compiling the login program and to insert a back door, and also to recognise when it was compiling itself and to insert both behaviours into the new compiler. You could then delete the offending code from the compiler's source, and every compiler built from that source would still carry the infection, with nothing in any file for anyone to find. The only defence is to trust the whole chain of tools back to the beginning, which is exactly what nobody wants to do.

::fig /diagrams/compilers-and-interpreters/trust.png | The trusting-trust attack: an infected compiler passes the back door to every compiler built from it. | 

Build times are the visible cost of all this machinery, and they are a design choice as much as a consequence. A compiler that runs two hundred optimisation passes on every function takes longer than one that runs twenty. That is why the gap between a debug build and a release build of the same project can be a factor of five in wall clock time, and a factor of ten in how fast the result runs.

The practical answer is reproducible builds, where anyone can rebuild a binary from source and get the same bytes, so a tampered build cannot hide. David Wheeler described a stronger check in 2005 called diverse double-compiling, which builds the compiler with two independent compilers and compares the results, and it is the closest thing the field has to a proof that a toolchain is clean.

Knowing all this changes what you see when you press build. The wait is a pipeline lexing, parsing, type checking, lowering to a representation, running a hundred optimisation passes, selecting instructions, allocating registers and linking, and the order of those stages is why some errors appear before others. When a Python script runs, you are running a bytecode virtual machine written in C, and the reason it is slower than the equivalent C is dispatch rather than arithmetic. When a web page feels fast, an engine behind it has watched your JavaScript, bet on what it will do next and rewritten it into machine code while you were not looking.

The most useful thing to do with the knowledge is look at what a compiler actually produced. Put a small function into Compiler Explorer, choose a compiler and an optimisation level, and read the assembly beside the source. Turn the optimisation off and on and watch the loop disappear and the call get inlined. That exercise teaches more about performance than any amount of theory, because it shows the gap between what you wrote and what runs. It also explains advice you have heard for years. The compiler is not stupid, it is working with the information your code gives it, which is why [what makes code fast](/chapters/what-makes-code-fast) is the chapter next door.

The two families of error you meet follow from the pipeline. A syntax error is the parser refusing to build a tree, and it can only report the first place where the text stopped matching the grammar. A type error is semantic analysis refusing to annotate a tree it already built. That is why it can report several at once, and why it can name the two types that disagree rather than only the character where they met.

Every system in this chapter exists because of one problem, which is that people want to write in a language that makes sense to them and machines only understand a language that makes sense to silicon. The compiler and the interpreter are two answers to that, and the remarkable thing is how much cleverness has gone into making the translation invisible.
