<!-- chunk 1900.2948c68de8358ecc.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /3d-and-graphics/how-does-a-gpu-work/hero.png | A GPU printed circuit board. | 2400x1240

It must be strange for those who were around in the early days of the {{gpu|Graphics Processing Unit}} to look around and see how things have changed.

For decades, they were considered a specialist and esoteric piece of hardware. Today, they are at the center of the great artificial intelligence compute war and companies can hardly make enough of them.

Their design is an exercise in specialization - what something looks like when it's designed to do one thing: calculate the value of a pixel, as quickly as possible. It just so happens that the {{parallel-processing|parallelism}} used to do this is extremely useful for other tasks as well.

---

## How a CPU works

Essentially, the GPU exists because the {{cpu|CPU}} is bad at tasks that ended up becoming quite important, like updating all the pixels in a screen at once. In order to understand why CPUs are bad at those tasks, we are going to dig into how they work first.

I don't say this often throughout the course of this book but this is going to be an oversimplification. There's a ton of variation and nuance in CPU design that I'm purposefully going to avoid. Broadly a CPU consists of an ALU (Arithmetic Logic Unit), a control unit, a {{cache|cache}} and a set of registers.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-0.png | A CPU containing an ALU, control unit, cache and registers. | 2400x890

When a CPU runs a program we fetch the instructions and data associated with that program from memory. It is shuffled through the memory hierarchy from {{dram|DRAM}} through to the {{sram|SRAM}} L1 cache attached to the CPU. We go into more detail about SRAM in the chapter on [data storage](/chapters/how-is-data-stored) but the L1 cache is really small but also really fast.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-1.png | Data is moved through the memory hierarchy from DRAM through to the caches and registers attached to the CPU. | 2400x1108

The registers are even smaller and faster tables where the CPU stores data for upcoming or recently completed instructions. There are a few special registers though: the Current Instruction Register (CIR) stores, well, the current instruction to be executed, and the Program Counter which keeps track of the address of the next instruction to be executed.

So, the first thing that happens is the control unit reads the address in the program counter and loads the instruction at that address into the CIR where it decodes it. The first instruction in our cache will likely be a `LDR` which tells us to load some data into the registers.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-2.png | The control unit reads the Program Counter and loads the instruction into the CIR. | 2400x670

The `LDR` will include a pointer that points to a memory address in the cache and so the control unit will go to that address and copy the data into one of the registers and update the Program Counter.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-3.png | The load instruction is decoded and the data is copied into a register. | 2400x670

The next instruction is another `LDR` which tells us to load the next value into a different register and so we repeat the process, incrementing the Program Counter as we go.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-4.png | The next instruction is another load instruction and the process repeats. | 2400x670

The third instruction is an `ADD` with two operands, one from the first register and one from the second register. So the control unit reads the instruction and then sends the operands to the ALU to perform the operation.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-5.png | The add instruction is decoded and the operands are sent to the ALU. | 2400x670

*A quick aside: this language we are using is Assembly, a low-level language that gets translated into machine code, but to be honest I'm actually simplifying it a bit so we can focus on how things work.*

The ALU is the business end of the CPU, responsible for performing the actual operations on data (adding, comparing, bit-shifting, etc.). When the ALU performs the operation it stores the result in the accumulator, which in some cases is actually just a register that only the ALU can write to.

The next instruction is a `STR` which tells the control unit to store something into memory and includes a pointer to the memory address to store the result. So the control unit fetches the value from the accumulator and writes it to the memory address in the cache and essentially we've added two numbers together.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-6.png | The store instruction is decoded and the result is stored in memory. | 2400x670

This process of fetching, decoding and executing is the whole CPU life-cycle - this is all it does. Fetching involves the control unit reading the value of the Program Counter, fetching the instruction at the memory address, loading it into the Current Instruction Register (CIR), and updating the PC.

::fig /diagrams/how-does-a-gpu-work/fetchcycle.png | The fetch-decode-execute cycle |

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-7.png | Fetching the next instruction and updating the Program Counter. | 2400x920

Decoding involves reading the instruction in the CIR and feeding it into the Instruction Decoder, a part of the control unit that parses the instructions, working out which pieces of data need to be sent where. This is completely glossing over how this happens because it's quite complex.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-8.png | Decoding the instruction and working out which pieces of data need to be sent where. | 2400x740

Execution is the ALU performing the operation it was given by the Instruction Decoder on the values it was provided and storing the result in the accumulator.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-9.png | The ALU performing the operation and storing the result in the accumulator. | 2400x578

Depending on the instruction, there are two more stages: memory access and write back. Memory access is only needed if the instruction needs to read from or write to memory and write back is only needed if the instruction writes to a register.

### The instruction pipeline

Early processors did this in the most straightforward way: read an instruction, execute it, write the result, then start on the next one. The problem was that each of these steps uses different parts of the hardware, so while the ALU was busy doing maths, the control unit was sitting idle waiting for it to finish.

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-10.png | Processing each stage of a single instruction in sequence results in a lot of idle cycles. | 2400x900

The solution was **{{instruction-pipeline|pipelining}}**. Instead of waiting for one instruction to finish before starting the next, we overlap them. While instruction A is being executed, instruction B can be decoded, and instruction C can be fetched - all at the same time. It's the same idea as an assembly line: each station works on a different item simultaneously.

::fig /diagrams/how-does-a-gpu-work/pipetime.png | Pipelined vs not |

::fig /3d-and-graphics/how-does-a-gpu-work/cpu-11.png | Overlapping the stages of multiple instructions results in a more efficient use of hardware. | 2400x900

Pipelining gets a lot of mileage, but it runs into a wall. Instructions in a program depend on each other - instruction B often needs the result of instruction A before it can run - so a single stream of instructions can only be overlapped so much. CPUs fight this with increasingly heroic tricks: {{branch-prediction|branch prediction}} to guess which way an `if` will go before it knows, {{speculative-execution|speculative execution}} to run ahead on that guess, out-of-order execution to reshuffle instructions on the fly. Modern CPUs are less "fast calculators" and more "extremely anxious fortune tellers".

::fig /diagrams/how-does-a-gpu-work/depend.png | Dependency chains fill the pipeline with bubbles |

::fig /diagrams/how-does-a-gpu-work/fortune.png | Branch prediction: guess, run ahead, pray |

All of that cleverness costs silicon. A huge portion of a CPU is dedicated to managing the *flow* of instructions rather than executing them. Which raises a question: if your problem doesn't need fortune telling, could you spend that silicon on raw calculation instead?

::fig /diagrams/how-does-a-gpu-work/siliconcpu.png | What a CPU's silicon is actually spent on |

## What makes graphics different

Graphics turns out to be the perfect counterexample. When you shade a pixel on a screen, the answer doesn't depend on the pixel next to it. Every pixel of a triangle is an independent little computation: same math, different inputs. Problems like this are called {{embarrassingly-parallel|embarrassingly parallel}}, and they're almost rude about how easy they are to split up.

::fig /diagrams/how-does-a-gpu-work/pixelindep.png | Every pixel: same math, different inputs, zero dependencies |

So the GPU makes a very different trade than the CPU. Instead of a few powerful cores wrapped in prediction machinery, it has *thousands* of deliberately simple cores, each one stripped of the clever stuff, all running the same instruction on different data at the same time. A CPU is a few genius chefs who can cook anything; a GPU is a stadium full of people who can each make exactly one sandwich, but all at once.

::fig /diagrams/how-does-a-gpu-work/stadium.png | Two philosophies: a few genius chefs vs a stadium of sandwich makers |

::fig /diagrams/how-does-a-gpu-work/corescmp.png | CPU cores vs GPU cores |

The model is called SIMT - Single Instruction, Multiple Threads. The cores are grouped into bundles (NVIDIA calls a bundle of 32 a *warp*), and every core in the bundle executes the same instruction each {{clock-cycle|clock cycle}}, just on its own data. One instruction decoder drives 32 ALUs at a time. All that silicon the CPU spends on control gets spent on arithmetic instead.

::fig /diagrams/how-does-a-gpu-work/simt.png | SIMT: one instruction, 32 lanes of data |

::fig /diagrams/how-does-a-gpu-work/samemath.png | The same instruction, a stadium of data |

::fig /diagrams/how-does-a-gpu-work/warp.png | A warp |

The catch is that this only works if all 32 threads actually want to do the same thing. When they hit an `if` where half the threads take one branch and half take the other, the hardware has to run both branches - once with half the cores masked off, once with the other half. This is {{warp-divergence|warp divergence}}, and it's why GPU programmers write code that looks allergic to `if` statements. The hardware is fast precisely when the work is uniform.

::fig /diagrams/how-does-a-gpu-work/divergence.png | Warp divergence: both branches run, one after the other |

::fig /diagrams/how-does-a-gpu-work/maskoff.png | Masking: the lanes that sit out |

::fig /diagrams/how-does-a-gpu-work/uniform.png | Fast precisely when the work is uniform |

## The other half of the problem: memory

Raw maths is only half the battle. A GPU shading pixels needs to be *fed* - vertex data, textures, frame buffers - and the numbers involved are silly. A 4K frame is 8 million pixels; at 60 frames per second that's half a billion pixels a second, each needing reads and writes to memory.

::fig /diagrams/how-does-a-gpu-work/feed.png | Feeding the beast: half a billion pixels a second |

This is why graphics cards make such a big deal of memory bandwidth - a modern card moves around a terabyte per second, an order of magnitude more than a CPU gets. It's also why GPUs sit on their own board with their own dedicated memory soldered as close as physically possible. The maths was never the hard part; keeping the beast fed is.

::fig /diagrams/how-does-a-gpu-work/bandwidth.png | Memory bandwidth: an order of magnitude apart |

::fig /diagrams/how-does-a-gpu-work/gddr.png | Why graphics cards are their own board |

## Shaders: the GPU's program

So what actually runs on all those cores? Small programs called shaders, which you met in the [shaders chapter](/chapters/shaders). A {{vertex-shader|vertex shader}} runs once per vertex and decides where it lands on screen; a {{fragment-shader|fragment shader}} runs once per pixel and decides its color. Each is written as if it were processing a single item - one vertex, one pixel - and the hardware runs it across millions of them simultaneously.

::fig /diagrams/how-does-a-gpu-work/shadertypes.png | The two shaders you actually write |

This is the inversion that makes GPUs so conceptually neat: you don't write the loop. You write the body of the loop, and the hardware is the loop.

::fig /diagrams/how-does-a-gpu-work/noloop.png | You don't write the loop; the hardware is the loop |

## From pixels to everything else

For a long time this machinery was a graphics-only affair. Then people noticed that the kind of maths graphics needs - multiply huge lists of numbers by huge grids of numbers, as fast as possible - is *also* the maths at the heart of scientific computing, cryptography, and, fatefully, neural networks.

Training a neural network is, at its core, an endless stream of {{matrix-multiplication|matrix multiplications}}, and a matrix multiplication is embarrassingly parallel in exactly the way GPUs love: every entry of the result is an independent {{dot-product|dot product}}. A GPU can do thousands at once while a CPU is still warming up its fortune-telling machinery.

::fig /diagrams/how-does-a-gpu-work/matmul.png | Matrix multiply: every output cell is an independent dot product |

::fig /diagrams/how-does-a-gpu-work/dotproduct.png | One dot product, up close |

::fig /diagrams/how-does-a-gpu-work/aitrain.png | Training a neural network is matrix math on repeat |

This is why the current AI boom is built on graphics cards. Not because anyone designed GPUs for AI, but because a chip built to shade pixels turned out to be, accidentally, the best machine we've ever made for the specific arithmetic that learning requires. The entire AI industry is, in a sense, a clever reuse of hardware designed to make video games prettier.

## The bargain

So the CPU and GPU are two answers to the same question - how do we make computation faster? - built on opposite bets.

The CPU bets that work is unpredictable: branches, dependencies, surprises everywhere. It spends its silicon on handling that, and does a few things brilliantly. The GPU bets that work is uniform: the same operation, a million times, on different data. It spends its silicon on arithmetic, and does simple things at an absurd scale.

::fig /diagrams/how-does-a-gpu-work/bargain.png | Two answers to the same question |

::fig /diagrams/how-does-a-gpu-work/bothchips.png | Why your computer has both |

And the reason your computer has both is that real software needs each at different moments. The trick, as ever in computing, is knowing which bet your problem matches - before you accidentally run a stadium's worth of sandwich makers on a recipe for one.

::fig /diagrams/how-does-a-gpu-work/whichone.png | Knowing which bet your problem matches |
