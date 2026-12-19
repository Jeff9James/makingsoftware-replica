@@ Real compilers are not one program but a pipeline of stages
::dg routes | Source code reaching a running program by compiling once or by interpreting every time. | 

@@ a front end that understands the text, a middle that rewrites it
::dg pipeline | The stages of a compiler: lexer, parser, semantic analysis, IR, optimiser, back end, linker. | 

@@ Most of the errors you meet in a statically typed language come from this pass
::dg errors | A syntax error caught by the parser versus a semantic error caught later. | 

@@ a map from names to what they mean in the current scope
::dg symtab | The table of names that semantic analysis checks every use against. | 

@@ It looks like assembly, but it names no particular processor
::dg ir | A line of source turned into three-address code. | 

@@ is nine pieces of work instead of twenty
::dg llvm | Five languages and four processors joined through one shared IR. | 

@@ it is still the form every optimiser wants
::dg ssa | The same code before and after static single assignment. | 

@@ becomes 86400 in the output
::dg fold | Constant folding turns 60 * 60 * 24 into 86400. | 

@@ Dead code elimination removes computations whose results nobody reads
::dg dead | Unused computations and impossible branches are deleted. | 

@@ Common subexpression elimination finds the same calculation written twice
::dg cse | A repeated sum computed once and reused. | 

@@ see across the boundary that used to be there
::dg inline | A function call replaced by its body. | 

@@ Loop-invariant code motion pulls out a calculation
::dg licm | A calculation hoisted out of a loop. | 

@@ unrolling repeats the body several times per iteration
::dg unroll | A loop unrolled to fewer iterations. | 

@@ add four, eight or sixteen at once
::dg simd | Scalar adds versus SIMD adds. | 

@@ A loop that took a thousand iterations becomes three instructions
::dg sumloop | A summing loop replaced by a closed formula. | 

@@ the code jumps around in ways the source never suggested
::dg asif | The as-if rule: same observable behaviour, free reordering. | 

@@ such as a multiply and an add that the hardware can fuse
::dg isel | Two IR instructions fused into one multiply-add. | 

@@ colour the resulting graph with as many colours as there are registers
::dg regalloc | A register allocation graph coloured with registers. | 

@@ while the memory is being fetched
::dg sched | Instructions reordered so the processor does useful work while a load is pending. | 

@@ and writes the executable
::dg linker | The linker joining object files and libraries into an executable. | 

@@ one of which is a multiplication that asks for its children in turn
::dg treewalk | A tree-walking interpreter evaluating price times 3 plus 2 step by step. | 

@@ and see the answer immediately
::dg repl | The read, eval, print loop. | 

@@ A tree-walking interpreter is commonly fifty to a hundred times slower
::dg speed | Rough relative speed of tree-walking, bytecode, JIT and ahead-of-time execution. | 

@@ No registers have to be allocated, the encoding is compact
::dg stackvm | A stack machine running the bytecode for price times 3 plus 2. | 

@@ a loop with a switch inside it reading one instruction at a time
::dg vmloop | The main loop of a bytecode virtual machine and examples of bytecode formats. | 

@@ which is why C interpreters exist and Python compilers exist
::dg blur | Python is compiled to bytecode and the bytecode is interpreted. | 

@@ Code climbs the tiers as it proves itself worth the cost
::dg jit | JIT tiers from interpreter to optimising compiler. | 

@@ fast whenever the guesses hold
::dg guard | A guard checks the assumption before the fast path and deoptimises if it fails. | 

@@ a source file and a set of guesses about the machine
::dg aotjit | A comparison table of ahead-of-time and JIT execution. | 

@@ The Rust compiler is written in Rust
::dg bootstrap | A compiler bootstrapped from assembly to a self-compiling version. | 

@@ with nothing in any file for anyone to find
::dg trust | The trusting-trust attack: an infected compiler passes the back door to every compiler built from it. | 
