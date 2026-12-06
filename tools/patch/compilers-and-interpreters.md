@@ Most of them have the same overall shape.
::dg routes | Source code reaching a running program by compiling once or by interpreting every time. | 
::dg pipeline | The stages of a compiler: lexer, parser, semantic analysis, IR, optimiser, back end, linker. | 

@@ Most of the errors you meet in a statically typed language come from this stage.
::dg errors | A syntax error caught by the parser versus a semantic error caught later. | 
::dg symtab | The table of names that semantic analysis checks every use against. | 

@@ with an unlimited supply of temporary variables.
::dg ir | A line of source turned into three-address code. | 

@@ you only need 9 pieces.
::dg llvm | Five languages and four processors joined through one shared IR. | 

@@ which turns out to be exactly the information the optimiser wants.
::dg ssa | The same code before and after static single assignment. | 

@@ so the program never does the multiplication when it runs.
::dg fold | Constant folding turns 60 * 60 * 24 into 86400. | 

@@ the compiler deletes it.
::dg dead | Unused computations and impossible branches are deleted. | 
::dg cse | A repeated sum computed once and reused. | 

@@ all the other optimisations can see across the boundary and fold the pieces together.
::dg inline | A function call replaced by its body. | 

@@ *vectorisation* turns a loop
::dg licm | A calculation hoisted out of a loop. | 
::dg unroll | A loop unrolled to fewer iterations. | 
::dg simd | Scalar adds versus SIMD adds. | 

@@ A loop that took thousands of steps becomes three instructions.
::dg sumloop | A summing loop replaced by a closed formula. | 

@@ the machine code no longer resembles the source very closely.
::dg asif | The as-if rule: same observable behaviour, free reordering. | 

@@ and the compiler has to spot the pattern.
::dg isel | Two IR instructions fused into one multiply-add. | 

@@ and try to colour it with as many colours as you have registers.
::dg regalloc | A register allocation graph coloured with registers. | 

@@ while it waits for the answer.
::dg sched | Instructions reordered so the processor does useful work while a load is pending. | 

@@ and produces the final executable.
::dg linker | The linker joining object files and libraries into an executable. | 

@@ and returns the result up to the `+`, which then adds 2.
::dg treewalk | A tree-walking interpreter evaluating price times 3 plus 2 step by step. | 

@@ and see each result as you go.
::dg repl | The read, eval, print loop. | 

@@ A tree-walking interpreter is commonly 50 to 100 times slower than the compiled equivalent.
::dg speed | Rough relative speed of tree-walking, bytecode, JIT and ahead-of-time execution. | 

@@ and it produces compact code.
::dg stackvm | A stack machine running the bytecode for price times 3 plus 2. | 

@@ doing what it says, and moving on to the next.
::dg vmloop | The main loop of a bytecode virtual machine and examples of bytecode formats. | 

@@ You can find a C interpreter, and a compiler for Python.
::dg blur | Python is compiled to bytecode and the bytecode is interpreted. | 

@@ and from then on the processor runs that directly.
::dg jit | JIT tiers from interpreter to optimising compiler. | 

@@ The program is always correct, and it's fast whenever the guesses are right, which they nearly always are.
::dg guard | A guard checks the assumption before the fast path and deoptimises if it fails. | 

@@ and optimisations tailored to how the code actually behaves.
::dg aotjit | A comparison table of ahead-of-time and JIT execution. | 

@@ and the C compiler in GCC is mostly written in C and C++.
::dg bootstrap | A compiler bootstrapped from assembly to a self-compiling version. | 

@@ and diverse double-compiling to check.
::dg trust | The trusting-trust attack: an infected compiler passes the back door to every compiler built from it. | 
