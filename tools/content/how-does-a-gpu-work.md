<!-- chunk 1900.2948c68de8358ecc.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /3d-and-graphics/how-does-a-gpu-work/hero.png | A GPU printed circuit board. | 2400x1240

It must be strange for those who were around in the early days of the {{gpu|Graphics Processing Unit}} to look around and see how things have changed. For decades, they were considered a specialist and esoteric piece of hardware. Today, they are at the center of the great artificial intelligence compute war and companies can hardly make enough of them. Their design is an exercise in specialization - what something looks like when it's designed to do one thing: calculate the value of a pixel, as quickly as possible. It just so happens that the {{parallel-processing|parallelism}} used to do this is extremely useful for other tasks as well.

---

## How a CPU works

Essentially, the GPU exists because the {{cpu|CPU}} is bad at tasks that ended up becoming quite important, like updating all the pixels in a screen at once. In order to understand why CPUs are bad at those tasks, we are going to dig into how they work first. I don't say this often throughout the course of this book but this is going to be an oversimplification. There's a ton of variation and nuance in CPU design that I'm purposefully going to avoid. Broadly a CPU consists of an ALU (Arithmetic Logic Unit), a control unit, a {{cache|cache}} and a set of registers.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-0.png | A CPU containing an ALU, control unit, cache and registers. | 2400x890

When a CPU runs a program we fetch the instructions and data associated with that program from memory. It is shuffled through the memory hierarchy from {{dram|DRAM}} through to the {{sram|SRAM}} L1 cache attached to the CPU. We go into more detail about SRAM in the chapter on [data storage](/chapters/how-is-data-stored) but the L1 cache is really small but also really fast.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-1.png | Data is moved through the memory hierarchy from DRAM through to the caches and registers attached to the CPU. | 2400x1108

The registers are even smaller and faster tables where the CPU stores data for upcoming or recently completed instructions. There are a few special registers though: the Current Instruction Register (CIR) stores, well, the current instruction to be executed, and the Program Counter which keeps track of the address of the next instruction to be executed. So, the first thing that happens is the control unit reads the address in the program counter and loads the instruction at that address into the CIR where it decodes it. The first instruction in our cache will likely be a `LDR` which tells us to load some data into the registers.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-2.png | The control unit reads the Program Counter and loads the instruction into the CIR. | 2400x670

The `LDR` will include a pointer that points to a memory address in the cache and so the control unit will go to that address and copy the data into one of the registers and update the Program Counter. That pointer is how a single instruction refers to data anywhere in the address space without carrying the data itself, which is the trick that lets a program be a few kilobytes while the data it works on is gigabytes.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-3.png | The load instruction is decoded and the data is copied into a register. | 2400x670

The next instruction is another `LDR` which tells us to load the next value into a different register and so we repeat the process, incrementing the Program Counter as we go. Two loads, one add, one store: that is the shape of almost every program a processor ever runs, once the loops and the function calls are stripped away. Everything else is bookkeeping around those four instructions.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-4.png | The next instruction is another load instruction and the process repeats. | 2400x670

The third instruction is an `ADD` with two operands, one from the first register and one from the second register. The control unit reads the instruction and then sends the operands to the ALU to perform the operation, and the result lands in the accumulator ready for the next step. That hand-off between the registers and the arithmetic unit is the moment the fetch-decode-execute cycle actually does something.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-5.png | The add instruction is decoded and the operands are sent to the ALU. | 2400x670

A quick aside: this language we are using is Assembly, a low-level language that gets translated into machine code, and I am simplifying it so we can focus on how things work. The ALU is the business end of the CPU, responsible for performing the actual operations on data (adding, comparing, bit-shifting, etc.). When the ALU performs the operation it stores the result in the accumulator, which in some cases is actually just a register that only the ALU can write to. The next instruction is a `STR` which tells the control unit to store something into memory and includes a pointer to the memory address to store the result. So the control unit fetches the value from the accumulator and writes it to the memory address in the cache and essentially we've added two numbers together.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-6.png | The store instruction is decoded and the result is stored in memory. | 2400x670

This process of fetching, decoding and executing is the whole CPU life-cycle - this is all it does. Fetching involves the control unit reading the value of the Program Counter, fetching the instruction at the memory address, loading it into the Current Instruction Register (CIR), and updating the PC. Everything a computer does, from a spreadsheet to a video call, is that loop running billions of times a second.

::fig /diagrams/how-does-a-gpu-work/fetchcycle.png | The fetch-decode-execute cycle |

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-7.png | Fetching the next instruction and updating the Program Counter. | 2400x920

Decoding involves reading the instruction in the CIR and feeding it into the Instruction Decoder, a part of the control unit that parses the instructions, working out which pieces of data need to be sent where. This is completely glossing over how this happens because it's quite complex, and because the details differ between one instruction set and another in ways that only matter to compiler writers.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-8.png | Decoding the instruction and working out which pieces of data need to be sent where. | 2400x740

Execution is the ALU performing the operation it was given by the Instruction Decoder on the values it was provided and storing the result in the accumulator. For an add that is a single tick of a clock, which is why the arithmetic itself is the cheapest part of the cycle and the moving of data is the expensive one.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-9.png | The ALU performing the operation and storing the result in the accumulator. | 2400x578

Depending on the instruction, there are two more stages: memory access and write back. Memory access is only needed if the instruction needs to read from or write to memory and write back is only needed if the instruction writes to a register. Early processors did this in the most straightforward way: read an instruction, execute it, write the result, then start on the next one. The problem was that each of these steps uses different parts of the hardware, so while the ALU was busy doing maths, the control unit was sitting idle waiting for it to finish.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-10.png | Processing each stage of a single instruction in sequence results in a lot of idle cycles. | 2400x900

The solution was {{instruction-pipeline|pipelining}}. Instead of waiting for one instruction to finish before starting the next, we overlap them. While instruction A is being executed, instruction B can be decoded, and instruction C can be fetched - all at the same time. It's the same idea as an assembly line: each station works on a different item simultaneously. A five-stage pipeline can therefore finish an instruction every cycle even though each instruction takes five cycles to get through.

::fig /diagrams/how-does-a-gpu-work/pipetime.png | Pipelined vs not |

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-11.png | Overlapping the stages of multiple instructions results in a more efficient use of hardware. | 2400x900

Pipelining gets a lot of mileage, but it runs into a wall. Instructions in a program depend on each other - instruction B often needs the result of instruction A before it can run - so a single stream of instructions can only be overlapped so much. CPUs fight this with increasingly heroic tricks: {{branch-prediction|branch prediction}} to guess which way an `if` will go before it knows, {{speculative-execution|speculative execution}} to run ahead on that guess, out-of-order execution to reshuffle instructions on the fly. Modern CPUs are less "fast calculators" and more "extremely anxious fortune tellers". All of that cleverness costs silicon. A huge portion of a CPU is dedicated to managing the flow of instructions rather than executing them. If your problem does not need fortune telling, that silicon could be spent on raw calculation instead, which is exactly the trade a GPU makes.

::fig /diagrams/how-does-a-gpu-work/depend.png | Dependency chains fill the pipeline with bubbles |

::fig /diagrams/how-does-a-gpu-work/fortune.png | Branch prediction: guess, run ahead, pray |

::fig /diagrams/how-does-a-gpu-work/siliconcpu.png | What a CPU's silicon is actually spent on |

## What makes graphics different

Graphics turns out to be the perfect counterexample. When you shade a pixel on a screen, the answer doesn't depend on the pixel next to it. Every pixel of a triangle is an independent little computation: same math, different inputs. Problems like this are called {{embarrassingly-parallel|embarrassingly parallel}}, and they're almost rude about how easy they are to split up. There is no coordination between pixels, no shared state to lock, and no order that matters, which is exactly what a CPU is worst at and what a GPU is built for.

::fig /diagrams/how-does-a-gpu-work/pixelindep.png | Every pixel: same math, different inputs, zero dependencies |

So the GPU makes a very different trade than the CPU. Instead of a few powerful cores wrapped in prediction machinery, it has thousands of deliberately simple cores, each one stripped of the clever stuff, all running the same instruction on different data at the same time. A CPU is a few genius chefs who can cook anything; a GPU is a stadium full of people who can each make exactly one sandwich, but all at once.

::fig /diagrams/how-does-a-gpu-work/stadium.png | Two philosophies: a few genius chefs vs a stadium of sandwich makers |

::fig /diagrams/how-does-a-gpu-work/corescmp.png | CPU cores vs GPU cores |

The model is called SIMT - Single Instruction, Multiple Threads. The cores are grouped into bundles (NVIDIA calls a bundle of 32 a warp), and every core in the bundle executes the same instruction each {{clock-cycle|clock cycle}}, just on its own data. One instruction decoder drives 32 ALUs at a time. All that silicon the CPU spends on control gets spent on arithmetic instead.

::fig /diagrams/how-does-a-gpu-work/simt.png | SIMT: one instruction, 32 lanes of data |

::fig /diagrams/how-does-a-gpu-work/samemath.png | The same instruction, a stadium of data |

::fig /diagrams/how-does-a-gpu-work/warp.png | A warp |

The catch is that this only works if all 32 threads actually want to do the same thing. When they hit an `if` where half the threads take one branch and half take the other, the hardware has to run both branches - once with half the cores masked off, once with the other half. This is {{warp-divergence|warp divergence}}, and it's why GPU programmers write code that looks allergic to `if` statements. The hardware is fast precisely when the work is uniform. Raw maths is only half the battle. A GPU shading pixels needs to be fed - vertex data, textures, frame buffers - and the numbers involved are silly. A 4K frame is 8 million pixels; at 60 frames per second that's half a billion pixels a second, each needing reads and writes to memory.

::fig /diagrams/how-does-a-gpu-work/divergence.png | Warp divergence: both branches run, one after the other |

::fig /diagrams/how-does-a-gpu-work/maskoff.png | Masking: the lanes that sit out |

::fig /diagrams/how-does-a-gpu-work/uniform.png | Fast precisely when the work is uniform |

::fig /diagrams/how-does-a-gpu-work/feed.png | Feeding the beast: half a billion pixels a second |

This is why graphics cards make such a big deal of memory bandwidth - a modern card moves around a terabyte per second, an order of magnitude more than a CPU gets. It's also why GPUs sit on their own board with their own dedicated memory soldered as close as physically possible. The maths was never the hard part; keeping the beast fed is.

::fig /diagrams/how-does-a-gpu-work/bandwidth.png | Memory bandwidth: an order of magnitude apart |

::fig /diagrams/how-does-a-gpu-work/gddr.png | Why graphics cards are their own board |

## Shaders: the GPU's program

The next thing to look at is what actually runs on all those cores. Small programs called shaders, which you met in the [shaders chapter](/chapters/shaders). A {{vertex-shader|vertex shader}} runs once per vertex and decides where it lands on screen; a {{fragment-shader|fragment shader}} runs once per pixel and decides its color. Each is written as if it were processing a single item - one vertex, one pixel - and the hardware runs it across millions of them simultaneously. This is the inversion that makes GPUs so conceptually neat: you don't write the loop. You write the body of the loop, and the hardware is the loop. For a long time this machinery was a graphics-only affair. Then people noticed that the kind of maths graphics needs is the maths at the heart of scientific computing, cryptography, and, fatefully, neural networks. Multiplying huge lists of numbers by huge grids of numbers, as fast as possible, turns out to be most of the job in all four. Training a neural network is, at its core, an endless stream of {{matrix-multiplication|matrix multiplications}}, and a matrix multiplication is embarrassingly parallel in exactly the way GPUs love: every entry of the result is an independent {{dot-product|dot product}}. A GPU can do thousands at once while a CPU is still warming up its fortune-telling machinery.

::fig /diagrams/how-does-a-gpu-work/shadertypes.png | The two shaders you actually write |

::fig /diagrams/how-does-a-gpu-work/noloop.png | You don't write the loop; the hardware is the loop |

::fig /diagrams/how-does-a-gpu-work/matmul.png | Matrix multiply: every output cell is an independent dot product |

::fig /diagrams/how-does-a-gpu-work/dotproduct.png | One dot product, up close |

::fig /diagrams/how-does-a-gpu-work/aitrain.png | Training a neural network is matrix math on repeat |

That is why the current AI boom is built on graphics cards. Not because anyone designed GPUs for AI, but because a chip built to shade pixels turned out to be, accidentally, the best machine we've ever made for the specific arithmetic that learning requires. The entire AI industry is, in a sense, a clever reuse of hardware designed to make video games prettier.

The reason a GPU exists is not that it is faster than a CPU at arithmetic. It is that a screen asks for the same arithmetic to be done a few million times with slightly different inputs. A CPU is built to do a few things very well in sequence, rather than one thing a few million times at once.

Take a 4K display at sixty frames a second. That is 8.3 million pixels, sixty times a second, which is 500 million pixel updates in a second before anything has been shaded twice. Each of those pixels needs a colour computed from a normal, a light direction and a texture coordinate, and none of those computations depends on any other pixel's result. The independence is the whole opportunity, and it is what a CPU's design throws away.

A modern CPU spends most of its transistors on making a single thread fast. Out-of-order execution, branch prediction, register renaming and speculative execution all exist to keep one instruction stream flowing, and they are worth their cost because most software is a sequence of decisions. A GPU spends its transistors on the opposite bet: it has hundreds or thousands of small arithmetic units and very little machinery for deciding what to do next.

The accounting is stark when you look at a die. On a CPU, the arithmetic logic unit and its registers are a small fraction of the area, and the caches and control logic take the rest. On a GPU, the arithmetic units dominate and the control logic is a thin layer that hands out work. That is why a GPU is bad at a program with a long chain of dependent branches and brilliant at a program with a million independent ones.

The programming model that makes this manageable is called SIMT, for single instruction, multiple threads, and the important detail is that the threads are not independent in the way a programmer imagines. They are grouped into warps of thirty-two on Nvidia hardware and waves of sixty-four on AMD, and every thread in a group executes the same instruction at the same time. A group of thirty-two lanes sharing one program counter is how a GPU gets thirty-two results for the price of one instruction fetch.

The consequence is divergence. If one lane in a warp takes the if branch and the other thirty-one take the else, the hardware runs both branches with the inactive lanes masked off, and the warp takes as long as the two paths added together. A shader with a branch that splits a warp evenly is running at half speed before it has done any useful work, which is why GPU code is full of tricks that avoid branches rather than optimising them.

Above the warps sits the streaming multiprocessor, or SM, which is the unit a GPU is actually made of. An SM has a batch of cores, a warp scheduler, a register file large enough for every resident thread, a small L1 cache and a patch of shared memory. That shared memory is what lets the threads in a block talk to each other without going back out to main memory. A large GPU has something like a hundred of these, and the numbers scale with price in a way that a CPU's core count never has.

The way an SM hides latency is the part that surprises people who come from CPU work. A CPU hides the four hundred cycles of a memory access with a cache and with speculation. A GPU hides it by having sixty-four warps resident and switching to another one whenever the current warp stalls. There is no speculation and very little cache, because a scheduler with sixty warps to choose from does not need to guess what will happen next.

That design choice explains the shape of GPU memory. A GPU needs enormous bandwidth rather than low latency, because it is always streaming data through rather than waiting on one value. A high-end graphics card moves one to three terabytes a second from its own memory, against roughly eighty gigabytes a second for a desktop CPU's system memory, and the gap is two orders of magnitude rather than a percentage.

The bandwidth number is the one that decides whether a GPU program is fast. A blur reads nine pixels to produce one, so it moves thirty-six bytes to do a handful of multiplies, and it is bound by memory rather than arithmetic. A matrix multiply of large matrices does many multiplies per value it loads, so it is bound by arithmetic instead. The ratio of arithmetic to bytes is called arithmetic intensity, and every optimisation conversation about a GPU is really a conversation about which of the two limits you are sitting against.

The history is worth a paragraph because it explains why the hardware looks so strange. The term GPU was coined around 1999 for a chip that did the fixed steps of a graphics pipeline in hardware: transform vertices, rasterise triangles, sample textures, blend pixels. Those steps were not programmable, and a programmer who wanted a new effect had to express it as a sequence of texture blends, which is why early shader code looks like a puzzle.

Programmable shaders arrived in 2001 and turned the pipeline into a program per vertex and a program per pixel. Then in 2006 Nvidia shipped a chip that unified the two, so the same arithmetic units ran vertex, pixel and geometry work, and CUDA let people write general programs against them. That is the moment the GPU stopped being a graphics device and became a parallel computer that happened to have a display output.

The fixed-function hardware never went away, and it is still the reason a GPU is cheap at the thing it was built for. Rasterisation is done by dedicated units that turn a triangle into a set of covered pixels. Texture sampling is done by units that filter and clamp in hardware. The output merger blends and writes. A modern GPU is a programmable core surrounded by specialised silicon, and the specialised parts are why a game can draw a hundred million triangles a second while a general-purpose chip of the same size could not.

Mobile GPUs take a different approach for a physical reason, which is that a phone cannot afford the power of a discrete card. They are tile-based: the screen is split into small tiles, and all the geometry that touches a tile is processed while the tile is held in a fast on-chip buffer. The frame is written to main memory once at the end rather than repeatedly, which saves the bandwidth that dominates power on a mobile device. That is why a phone can render a complex interface smoothly on a battery.

Memory architecture is also where the newest change is happening. A discrete GPU has its own memory and the CPU reaches it across a bus, so every texture upload is a copy over PCIe and every readback is another. Apple's unified memory removes that copy by putting the CPU and GPU on one package with one pool of memory. It is the main reason a laptop with a modest GPU can run a language model that a desktop card of similar arithmetic power struggles with.

The reason artificial intelligence landed on this hardware is not mysterious once you have seen the arithmetic. Training a network is a long sequence of matrix multiplies, and a matrix multiply is the most parallel operation in common use: every output element is an independent dot product. The same SIMT model that shades pixels applies without change, and the low precision that graphics tolerated for years turns out to be enough for a neural network as well.

That precision point is the second reason. A GPU has been doing arithmetic on sixteen-bit numbers for decades because a colour channel does not need more, and a neural network turns out not to need much more either. Tensor cores, added in 2017, go further and multiply small matrices in a single instruction, which is a fixed-function unit for the one operation that dominates the workload. The wheel turned: specialised silicon built for graphics became specialised silicon for machine learning.

There is a cost to all of this that does not show up in a spec sheet, and it is the cost of moving data between the two processors. A computation that runs for a microsecond and then copies its result across a bus for a millisecond is a computation that should have stayed on the CPU. Knowing where that boundary sits is the difference between a program that uses a GPU well and one that would have been faster without it.

The last piece is how you talk to the hardware. For years the only way to run a general program on a GPU was to disguise it as a rendering pass, which is why early GPGPU papers talk about drawing a quad. Compute shaders, added to the graphics APIs in the 2010s, made the general case explicit, and WebGPU brings the same model to a browser. A blur, a physics step and a matrix multiply are now all the same kind of dispatch, and the graphics pipeline is one client of the machine rather than the only one.

What the GPU is not is a faster CPU, and the mistake that follows from that is expecting a program to speed up because it was moved onto one. A program with a long dependency chain, a lot of branching or a small amount of data will run slower on a GPU, because the setup cost is large and the parallelism is absent. The rule of thumb is that the work has to be big, independent and regular before the hardware pays for itself.

A concrete comparison makes the memory point clearer than any bandwidth figure. A shader that blurs an image reads nine texels and writes one. The arithmetic is a handful of multiplies and adds, which a modern GPU finishes in a few nanoseconds. The nine reads are thirty-six bytes, and at a terabyte a second those thirty-six bytes take about thirty-six picoseconds if they come from cache and far longer if they come from memory. The blur is a memory program with a little arithmetic attached, and every optimisation that matters for it is about reading less.

A matrix multiply is the mirror image. A large multiply of two thousand by two thousand matrices does eight billion multiply-adds and reads sixteen megabytes, so it does five hundred arithmetic operations for every byte it touches. That ratio is what makes it a compute program, and it is why tensor cores exist: if you are bound by arithmetic, the only way to go faster is to do more arithmetic per instruction.

Overdraw is the graphics-specific version of the same problem. A scene with a hundred triangles covering the same pixel shades that pixel a hundred times unless the hardware can reject the hidden ones early. A depth test does that rejection, which is why drawing opaque geometry front to back is a real optimisation and not a superstition. A scene of transparent glass has no such luck, and it pays the full cost of every layer.

Texture sampling is the other place where fixed-function silicon earns its keep. When a surface is far away, its texture is minified, and reading one texel from the full-resolution image produces shimmer as the surface moves. The hardware instead reads from a precomputed chain of smaller copies, choosing a level based on how much the surface covers, and blends between two levels to avoid a visible jump. That whole mechanism is a handful of transistors doing a job that would otherwise be a shader with a loop in it.

Compute shaders made the general case first class, and the difference from a graphics pass is mostly about what the hardware guarantees. A graphics pass is told about triangles and interpolates values across them, which is exactly what a renderer wants and exactly what a physics simulation does not. A compute pass is told about a grid of threads and nothing else, so a particle update, a prefix sum or a sort can run without pretending to be a triangle. The blur in the last paragraph is the same arithmetic either way, and a modern engine writes it as a compute pass because the triangle machinery was never doing anything for it.

The limits of the model show up when the work stops being regular. A graph traversal, a sparse matrix with an irregular structure, or a parser all have data-dependent control flow, and a warp that splits costs both paths. You can still run those on a GPU, and people do, but the speedup is a fraction of the peak rather than the factor of fifty a dense multiply gets. The hardware is not slower; the work simply does not have the shape the machine is built for.

Power is the constraint that has quietly become the main one. A GPU that does a hundred teraflops has to move the data to feed those units and dissipate the heat they produce, and the ratio of performance to watts has improved far more slowly than the peak numbers suggest. That is why the industry moved to lower precision rather than higher clocks, and why a chip's memory bandwidth now matters more to its price than its core count.

The comparison that finally makes the two chips make sense is what each does when the work is small. Hand a CPU a task with a thousand items and it starts immediately and finishes in microseconds. Hand the same task to a GPU and the setup, the dispatch and the copy to and from its memory can take longer than the work itself. That is why a hundred-element sort belongs on the CPU and a hundred-million-element one belongs on the GPU.

That crossover point has moved over the years, and it is worth knowing roughly where it sits. For a simple elementwise operation, a modern discrete GPU starts to win at around ten thousand elements and wins by a factor of ten at a million. For a task with a lot of branching the crossover moves up by an order of magnitude. For a task that needs the result back on the CPU immediately it moves up again, because the readback is a synchronisation point that stalls the pipeline.

The practical consequence is that the interesting engineering is usually not the kernel itself but the plumbing around it. Keeping data resident on the GPU between steps, batching small operations into one dispatch, and avoiding a readback until the end are worth more than a clever inner loop. A pipeline that copies in, computes and copies out for every stage will lose to a plain CPU implementation no matter how good the compute is.

This is also why the modern graphics APIs spend so much of their design on describing work ahead of time rather than submitting it one call at a time. A command buffer is a list of work that the driver can inspect, reorder and hand to the hardware in one go. The driver's ability to do that is the difference between a frame that fits in sixteen milliseconds and one that does not.

The GPU, in the end, is a bet that most of the interesting computation in graphics is the same operation applied to a great many independent pieces of data. That bet has paid off for four decades and it is now paying off for a workload nobody had in mind when the bet was made. The chip has not changed its nature to run a neural network; the neural network turned out to be the kind of problem the chip was always built for.

The clearest way to see the difference in one number is to compare what each processor does with a single instruction. A CPU core retires a handful of instructions per cycle and keeps a window of a few hundred in flight to find work to overlap. A GPU issues one instruction to a warp and gets thirty-two results, and it keeps sixty-four warps resident so that when one stalls there are sixty-three others to run. The unit of work on a CPU is the instruction and the unit on a GPU is the warp, and almost every performance rule follows from that.

That is also why a GPU's clocks are lower than a CPU's and its cores are simpler. Each core does less, and there are thousands of them, so the chip trades depth for breadth. A CPU at five gigahertz with sixteen cores and a GPU at two gigahertz with ten thousand cores are not competing on the same axis. Quoting one against the other in teraflops or gigahertz tells you almost nothing about which will be faster for a particular program.

The other thing worth knowing is that a GPU's peak numbers assume every lane is doing useful work on every cycle, and that assumption is where most of the disappointment comes from. A kernel that leaves half its lanes idle is running at half the peak before anything else has gone wrong. Real kernels get a fraction of peak, and the fraction is dominated by memory access patterns rather than by arithmetic. A kernel that reads its data in a straight line gets most of the bandwidth, and a kernel that reads it in a scattered pattern gets a small part of it. That is why data layout is a performance decision and not a tidiness one.

None of this makes the GPU a better computer than the CPU. It makes it a different one, built for a shape of problem that turned out to be extremely common. The reason to understand the shape is that it tells you which of the two your own problem belongs to, before you spend a week porting code that will never be faster.

The question people ask next is why a CPU cannot simply have more cores and do the same job. The answer is that cores on a CPU are expensive in a way that cores on a GPU are not. Each one needs its own speculation machinery, its own caches and its own slice of the memory system to stay fed. Sixteen of those fit on a desktop die and a hundred do not, and the hundred would spend most of their time waiting on memory anyway, since the bandwidth to feed them does not scale with the core count.

A GPU solves the feeding problem differently. Its cores are grouped so that a whole warp shares one instruction fetch, one scheduler slot and one set of registers per lane, and the memory system is designed for streaming rather than for reuse. The result is that a GPU can put ten thousand arithmetic units on a die and keep a useful fraction of them busy. A CPU with the same transistor budget would have a few dozen cores and a lot of cache instead.

The cost of that design is the copy. Data has to arrive in the GPU's memory before the work starts and leave afterwards, and the bus in between is narrow compared with the memory on either side. Every practical GPU program is organised around keeping that copy rare, which is why a good pipeline runs for a whole frame on data that was uploaded once.

## The bargain

So the CPU and GPU are two answers to the same question of how to make computation faster, and they are built on opposite bets. The CPU bets that work is unpredictable: branches, dependencies, surprises everywhere. It spends its silicon on handling that, and does a few things brilliantly. The GPU bets that work is uniform: the same operation, a million times, on different data. It spends its silicon on arithmetic, and does simple things at an absurd scale. And the reason your computer has both is that real software needs each at different moments. The trick, as ever in computing, is knowing which bet your problem matches - before you accidentally run a stadium's worth of sandwich makers on a recipe for one.

::fig /diagrams/how-does-a-gpu-work/bargain.png | Two answers to the same question |

::fig /diagrams/how-does-a-gpu-work/bothchips.png | Why your computer has both |

::fig /diagrams/how-does-a-gpu-work/whichone.png | Knowing which bet your problem matches |
