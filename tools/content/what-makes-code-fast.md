<!-- chunk 2742.bad7e5b4b0bf4568.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /code-and-compilation/what-makes-code-fast/hero.png | The growth curves of common time complexity classes. | 2398x928

How do we think about the performance of code across thousands of different programming languages running on arbitrary hardware? Well, we have ways of thinking about the speed of code in a theoretical way but as we'll see there's a difference between code that's fast in theory and code that is fast in the real world.

---

## Time complexity

Before we can evaluate the performance of a piece of code we need to figure out a way to measure it in a uniform way. Measuring the time a program takes to execute might be directionally correct but it's actually fairly crude. The same program will run at completely different speeds on different hardware but it will also run at different speeds on the same hardware under different conditions, like thermal throttling. Even under ideal conditions on the same hardware we'll get slightly different durations every time it runs.

The duration of a program in seconds is a proxy for the thing we are actually interested in, which is the number of steps it takes. If a program loops over a list of 10 items and does one thing to each of them, that's 10 steps regardless of what machine it runs on. The underlying hardware dictates how quickly each step happens but the program dictates how many steps are required.

We also don't actually care how many steps a program requires on its own, rather we are interested in how the number of steps grows as the input size grows. If it takes a hundred steps to iterate through a list of a hundred items, that doesn't really matter because you have to do the work at some point. The interesting question is what happens to the number of steps if you suddenly double the input. Put differently we care about the relationship between the input size and the number of steps, not the actual numbers involved in either. This is a hardware-agnostic way of describing the performance of algorithms and programs known as {{time-complexity|time complexity}} and we use something called {{big-o-notation|Big O notation}} to describe it.

::fig /diagrams/what-makes-code-fast/growthchart.png | The whole zoo on one chart (log scale) |

::fig /code-and-compilation/what-makes-code-fast/hero.png | Graph showing the different classes of time complexity in Big O notation | 2398x928

The O here stands for Order (Ordnung in the original German) because the notation is designed to show the order of a function's growth rate. More specifically it describes the worst-case upper bound of an algorithm's time complexity relative to the input size `(n)`. The worst case matters because it is the case you cannot rule out, and the upper bound matters because a guarantee is worth more than an average when the input is chosen by someone else.

Because it's only concerned with the order, Big O is deliberately imprecise. If an algorithm takes exactly `2n + 3` steps, we just describe it as `O(n)`. We throw away any constants or smaller terms because they don't matter when `n` gets really big. By the time `n` is a million, the difference between `n` and `2n + 3` is a rounding error on the chart, but the difference between `n` and `n²` is the difference between a million steps and a trillion. In other words, Big O doesn't tell you how fast an algorithm is rather it tells you the shape of the curve as it scales and we typically classify these curves into the following:

::table [["Notation","Name","Meaning"],["`O(1)`","Constant","The time stays exactly the same, no matter how big the data gets."],["`O(log n)`","Logarithmic","The time grows very slowly, for example by cutting the problem in half at each step."],["`O(n)`","Linear","The time grows in direct proportion to the size of the data."],["`O(n log n)`","Linearithmic","Linear work repeated a logarithmic number of times, the cost of good sorting algorithms."],["`O(n²)`","Quadratic","The time grows with the square of the data size, common in nested loops."]]

::fig /code-and-compilation/what-makes-code-fast/constant.png | Constant time complexity | 2398x928

An `O(1)` algorithm takes the same number of steps no matter how big the input is. The classic example is looking up an item in an {{array|array}} by its index: because arrays store their items in one contiguous block of memory, the computer can calculate exactly where item 500 lives and jump straight to it. It doesn't matter if the array has ten items or ten million, the lookup time is constant.

::fig /diagrams/what-makes-code-fast/hashlookup.png | A hash table lookup |

::fig /code-and-compilation/what-makes-code-fast/log.png | Logarithmic time complexity | 2398x928

With logarithmic algorithms the time grows by a small additional amount as the input grows, which is a strange thing to get used to after linear algorithms. Doubling the input adds one step rather than doubling the work. The classic example of this is the {{binary-search|binary search}} algorithm, which halves the search space with every step. The logarithm is base two here, which is why the numbers below look the way they do.

::fig /diagrams/what-makes-code-fast/bsteps.png | Binary search, step by step |

::fig /code-and-compilation/what-makes-code-fast/binary-search-00.png | Binary search on a sorted list. | 2398x836

Because the search space halves with every step, doubling the input only adds one extra step, which makes this an incredible algorithm at scale. The growth is so slow that the numbers stop feeling like they belong to the same table. Searching a sorted list of a thousand items takes at most 10 steps. A million items takes 20. A billion items takes about 30.

::fig /diagrams/what-makes-code-fast/doubleinput.png | What happens when you double the input? |

::fig /code-and-compilation/what-makes-code-fast/binary-search-01.png | The number of divisions grows slowly as the size of the search space increases | 2398x642

This is what makes databases fast at scale, and it is why an index is worth the write cost it adds to every insert. The tree is the reason a query planner cares so much about whether a column has one. Their indexes are actually trees designed so every lookup is a walk from the root that halves the search space at each level. That is why a table of a billion rows is a handful of page reads rather than a scan.

::fig /diagrams/what-makes-code-fast/dbindex.png | Database indexes: binary search, grown into a tree |

::fig /code-and-compilation/what-makes-code-fast/binary-search-02.png | Database indexes are sorted keys that can be searched very quickly. | 2398x756

The word doing the heavy lifting here is sorted, and it is doing more work than the algorithm itself. Everything that makes binary search fast was paid for before the first lookup happened. Binary search only works if our entries are already in some sort of order, and sorting a list is far from free. The sort is therefore part of the cost of the search whether or not you wrote it.

::fig /code-and-compilation/what-makes-code-fast/linear.png | Linear time complexity | 2398x928

Linear algorithms grow linearly with input typically because they need to process each item in the input once. Doubling the input doubles the number of steps required. Classic examples of this are things like summing numbers in an array or counting the occurrences of a word in a passage of text. Both things where the very nature of the problem requires visiting every item in a list and checking it.

::fig /diagrams/what-makes-code-fast/millionvs.png | Why constants die but exponents kill |

::fig /code-and-compilation/what-makes-code-fast/data-structures-04.png | Summing the numbers in an array | 2398x408

But sometimes an O(n) is a consequence of the data being unsorted, and the same scan becomes much cheaper once the order exists. This is the trade that runs through the rest of the chapter. Some tasks, like finding the biggest number in an array or counting the occurrences of a word can be done much faster if the list is sorted along those properties.

::fig /code-and-compilation/what-makes-code-fast/linearithmic.png | Linearithmic time complexity | 2398x928

Speaking of sorting, linearithmic (which I honestly thought was just a made-up word) algorithms are those where linear work is repeated a logarithmic number of times. This is maybe a bit confusing but a great example of this is the {{merge-sort|merge sort}} algorithm, one of the better sorting algorithms in terms of time complexity. To sort our list, we split it in half and then split those segments in half again. We do this recursively until we can't divide any further and we only have individual items.

::fig /diagrams/what-makes-code-fast/mergetree.png | Merge sort |

::fig /code-and-compilation/what-makes-code-fast/merge-sort-00.png | The merge sort algorithm | 2398x1212

Then we merge the halves back together, sorting them each time we perform a merge. This slowly builds the list back in sorted order, and the merging is where the algorithm's cost actually lives. The time complexity of this comes from the two parts of the algorithm. The first part is the number of times you can halve a list of size `(n)` before you get to single items, which is `log₂ n`. This means the number of divisions grows slowly as the list increases. A list of 8 items is 3 levels, a list of 1,000 items is about 10 levels, and a list of 1,000,000 is about 20 levels.

::fig /code-and-compilation/what-makes-code-fast/merge-sort-01.png | The number of times you can divide a list grows slowly as the list size scales. | 2398x972

The second part comes from merging the levels back together, where we need to visit every item in the list at least once, which costs O(n) per level. The number of levels is the logarithm, which is where the other factor comes from. If we multiply these two costs together, we get O(n log n), and that product is the whole reason the sort is fast enough to be worth doing.

::fig /code-and-compilation/what-makes-code-fast/merge-sort-02.png | For each merge step we have to compare every item in the list. | 2398x680

If sorting reliably costs O(n log n), the question is whether it is worth sorting a list just so you can binary search it. The answer depends on how many searches follow, which is a question about your program rather than about the algorithm. Well if you're searching once, the sort costs more than the scan it saves. If you're searching over and over again, you pay the sorting cost once and every search afterwards is nearly free.

::fig /diagrams/what-makes-code-fast/sortonce.png | Sort once, search forever |

::fig /code-and-compilation/what-makes-code-fast/quadratic.png | Quadratic time complexity | 2398x928

Quadratic algorithms compare everything with everything else, and they're almost always a nested loop. Humans don't have a natural intuition for how these types of problems scale. A good example is the birthday paradox where we consider how many people would need to be in a room for the odds of any two sharing a birthday to be above 50%. Intuitively, you'd think there would need to be around 180 `(365/2)` people but the answer is actually about 23.

::fig /code-and-compilation/what-makes-code-fast/birthday-00.png | We only need around 23 people for there to be a more than 50% chance of a collision. | 2398x792

We can scale it down. If there are only two people in this room we can work out the probability of them sharing a birthday to be around 1 in 365, which is about 0.27 percent. If we add another person, instead of making one comparison we need to make three, which makes the probability three times higher at about 0.82 percent.

::fig /diagrams/what-makes-code-fast/birthday.png | Pairs grow quadratically |

::fig /code-and-compilation/what-makes-code-fast/birthday-00-1.png | The number of connections grows much faster than the number of people. | 2398x596

Each new person doesn't add one comparison, they add a comparison with everyone already in the room. The number of pairs grows with the square of the number of people - which is exactly why 23 people is enough. 23 people make 253 pairs, and 253 chances at a 1-in-365 shot tips the odds past 50%. Once you see it, quadratic growth is everywhere in software. Compare every user with every other user, check every pixel against every pixel, nest a loop inside a loop - you're describing most slow programs ever written. And the dangerous thing is that it doesn't feel slow when you're testing with ten items. It feels fine with a hundred. Then production hits ten thousand and the page takes four seconds and nobody knows why.

## Trading space for time

So far we have only talked about time, but algorithms have a second cost, which is memory. The deepest trick in performance work is that you can often trade one for the other, and the trade is usually worth making when memory is cheap and latency is not. The simplest version is the lookup table. Suppose you need to know the sine of a million angles. You could compute each one - expensive - or you could compute every value you'll ever need once, store them, and just look them up. You spend memory to save time. Early games did this constantly: the original Doom's famously fast maths leaned heavily on precomputed tables, because the CPUs of 1993 couldn't afford the real thing.

::fig /diagrams/what-makes-code-fast/lookup.png | The lookup table: compute once, read forever |

Caching is the same idea wearing a suit. Your browser downloads this site's fonts once and keeps them; your CPU keeps recently-used data in a small, fast stash instead of asking main memory every time. Every cache is a bet that something used recently will be needed again soon, and the bet pays off because of {{locality-of-reference|locality of reference}} - programs, like people, are creatures of habit. The general principle is worth stating plainly. When an algorithm is too slow, do not ask how to make it faster, ask what you already know that you are recomputing. Memorising the answer is usually cheaper than finding it again, and the memo table is usually smaller than the work it saves.

::fig /diagrams/what-makes-code-fast/cachebet.png | Every cache is the same bet |

::fig /diagrams/what-makes-code-fast/locality.png | Locality of reference: programs pace the same patch of memory |

::fig /diagrams/what-makes-code-fast/recompute.png | The real question: what am I recomputing? |

## The catch with big O

Big O notation is how we compare all this, and it is a great tool, but it lies to you in two specific ways. Both of them come from the same place, which is that the notation describes growth and says nothing about the size of the constant. First, it deliberately ignores constant factors. An O(n) algorithm that does fifty operations per item is slower than an O(n²) algorithm that does one, until n gets large enough. And "large enough" might be bigger than your actual data will ever be. This is why, in the real world, a worse algorithm sometimes wins. For small inputs the simple quadratic scan beats the clever O(n log n) sort, which is why real sorting libraries switch strategies depending on the size of the list.

::fig /diagrams/what-makes-code-fast/constants.png | Big O ignores constants - so "worse" can win for ages |

::fig /diagrams/what-makes-code-fast/switchsort.png | Real sorting libraries switch strategies by size |

Second, big O pretends all operations cost the same, and modern hardware makes a mockery of that. Reading from the CPU cache is maybe a hundred times faster than reading from main memory, which is maybe a hundred thousand times faster than reading from disk. The {{memory-hierarchy|memory hierarchy}} means that where your data lives often matters more than how many steps your algorithm takes. An O(n) scan of a million scattered objects can lose badly to an O(n log n) algorithm over data packed tightly together, because one of them plays nicely with the cache and the other is a memory-access pinball machine. This is the uncomfortable truth of performance work: the model says one thing, and the silicon does another. The only way to know is to measure. One last idea, because it bounds everything else. Suppose you profile your program and find that 90% of the time is spent in one function, and you heroically make that function infinitely fast. Instantaneous. Free. The size of the win is what decides whether the change was worth making. Ten times. Because the remaining 10% of the runtime was never going to get any faster, and it now constitutes the whole thing. This is {{amdahls-law|Amdahl's Law}}: the speedup you can get from improving any part is capped by the share of time that part actually takes. Make the 50% portion infinitely fast and you've only doubled the program.

::fig /diagrams/what-makes-code-fast/memhierarchy.png | The memory hierarchy: where your data lives is the real speed limit |

::fig /diagrams/what-makes-code-fast/pinball.png | Memory-access pinball vs a clean scan |

::fig /diagrams/what-makes-code-fast/measure.png | Where you think the time goes vs where it goes |

::fig /diagrams/what-makes-code-fast/amdahl.png | Amdahl's Law: make 90% instant, and you get... 10x |

It sounds obvious written down, but it catches out experienced engineers constantly. It's why optimising the thing that's fun to optimise, instead of the thing that's actually slow, is such a reliable way to waste a week. And it's why throwing more cores at a problem has diminishing returns - the serial part of your program, the part that can't be parallelised, eventually becomes the whole story.

::fig /diagrams/what-makes-code-fast/amdahlcurve.png | Throwing more cores at it: diminishing returns |

::fig /diagrams/what-makes-code-fast/serialpart.png | As cores multiply, the serial part is all that's left |

::fig /diagrams/what-makes-code-fast/optwrong.png | Optimising the fun thing instead of the slow thing |

The constant factor that big O hides is usually the memory system, and it is worth putting numbers on it because the numbers are brutal. A modern processor can add two numbers in a fraction of a nanosecond when both of them are already in registers. The same add takes about a hundred times longer if one of the numbers is in main memory. Fetching one from the L1 cache takes about a nanosecond, from L2 about four, from L3 about fifteen, and from main memory about a hundred. A cache miss therefore costs as much as a hundred arithmetic operations. That is why a program that walks memory in a straight line is often several times faster than one that jumps around, even when both do the same number of operations.

That is also why the same algorithm can be fast in one language and slow in another without either being wrong. A linked list is O(1) to insert at the head, and a dynamic array is O(n) to insert at the head. Iterating a linked list touches a new cache line at every node, though, while iterating an array streams through contiguous memory. For lists that fit in cache the array wins anyway, and for lists that do not the gap gets larger rather than smaller.

Branch prediction is the second hidden constant. A modern CPU guesses which way a branch will go and starts executing the likely path before it knows. A loop with a predictable exit is nearly free. A branch that is taken half the time at random costs a pipeline flush every second iteration, which can be twenty cycles each. Sorting an array before a branchy loop can make the loop several times faster, not because the sorting helps the arithmetic but because it makes the branches predictable.

Vector instructions are the third. A modern CPU can add eight or sixteen numbers in one instruction if they are laid out next to each other, and a compiler will use those instructions automatically when a loop is simple and the data is contiguous. That is why data layout is a performance decision even in a language with no manual memory management. An array of structs forces the compiler to gather fields that are far apart, and a struct of arrays lets it load a whole vector at once.

Allocation is the fourth. Allocating and freeing memory is cheap in itself, and it is expensive because of what it does to the cache and to the allocator's own data structures. A program that allocates in a hot loop spends much of its time in the allocator and much of the rest missing cache. Reusing a buffer or working in a pool is often the single largest win available, and it is invisible in a complexity analysis because the number of operations did not change.

The fifth is the boundary between the program and everything outside it. A system call costs hundreds of nanoseconds, a network round trip inside a datacentre costs half a millisecond, and a disk read costs a millisecond at best. A program that does a million tiny writes is a thousand times slower than one that batches them into a single write, and no amount of algorithmic cleverness inside the loop will fix it. This is where the biggest real-world wins usually are, and it is the part of performance that a complexity table never shows.

The sixth is the compiler, and it is the one people underestimate most. A just-in-time compiler can specialise a function for the types it actually sees and inline across module boundaries, which is why a well-warmed JavaScript or Java program can approach the speed of compiled code. An ahead-of-time compiler can spend more time on optimisation but has to guess what the program will do. Neither can rescue code that confuses it, which is why a hot loop with a megamorphic call site or an aliasing pointer can run ten times slower than the same logic written plainly.

There is a deeper point underneath all six, which is that the complexity analysis describes how work grows and the constants describe how long each unit of work takes. Both matter, and which one dominates depends on the size of the input. At small n the constants win, which is why an insertion sort beats a quicksort on ten elements. At large n the growth wins, which is why nobody sorts a million records with insertion sort. A good engineer knows roughly where the crossover is for the problem in front of them.

Sorting is the classic example of that crossover. A comparison sort cannot do better than n log n comparisons, and a radix sort can beat that by not comparing at all, because it sorts integers by their digits. The radix sort is O(nk) for k digits, which looks worse until you notice that k is a constant like four or eight. For a million thirty-two bit integers the radix sort wins comfortably, and for a thousand it loses because of the extra passes and the extra memory.

Hash tables are the other place where theory and practice part company. A hash table lookup is O(1) on average, and the average assumes a good hash function and a reasonable load factor. A hash function that collides badly turns the table into a linked list and the lookup into O(n), which is a real vulnerability and not a theoretical one. The average also hides the cost of the probe itself, which is a random memory access and therefore a likely cache miss.

Databases make the same trade at a larger scale, and their indexes are the clearest example of complexity in practice. An index turns a table scan into a tree lookup, which is the difference between reading a million rows and reading four pages. The cost is that every insert has to update the index, so a table with many indexes is slow to write and fast to read. Choosing indexes is choosing which queries matter, and no query planner can save a schema that indexes the wrong things.

Parallelism is the last big lever, and it has its own arithmetic. Amdahl's law says that the speedup from parallelising a program is limited by the part that cannot be parallelised. If ten percent of the work is serial, the maximum speedup is ten times no matter how many cores you add. That is why a program with a lock around its hot path gets slower as you add threads rather than faster, and why the useful engineering is usually in removing the lock rather than in adding cores.

The practical corollary is that you should measure before you optimise, and measure the right thing. Wall clock time on a warm program, with a realistic input, is the only number that matters to a user. A profiler tells you where the time goes, and it is usually not where you expected. The single most valuable habit in performance work is to look at the profile before forming an opinion, because the intuition of even experienced engineers is wrong often enough that guessing is not worth the risk.

The second most valuable habit is to keep the measurement honest. A benchmark that runs once includes the cost of starting the process. A benchmark that runs on a tiny input measures the overhead rather than the work. A benchmark that runs on a machine with a thermal limit measures the cooling. The standard answers are warmup iterations, a realistic input size, a median rather than a mean, and a comparison against a baseline that does the same work with the change reverted.

There is one more thing worth saying about what makes code fast, and it is that the fastest code is usually the code that does less. An algorithm that avoids a copy, a query that avoids a join, a render that avoids a repaint and a page that avoids a network request are all faster than the same feature optimised afterwards. The biggest performance wins in most systems come from deleting work rather than from making work faster, and deleting work is a design decision rather than an optimisation.

The measurement problem deserves its own paragraph, because most arguments about performance are really arguments about what was measured. A benchmark that measures a function in isolation misses the cache pressure the function will experience in a real program. A benchmark that measures a whole program misses which part of it is slow. The two are useful for different questions, and confusing them produces confident conclusions that do not survive contact with production.

Profiling has its own trap, which is that the act of observing changes the thing observed. A sampling profiler interrupts the program thousands of times a second and records where it was, which is cheap enough to be honest. An instrumenting profiler records every function entry and exit, which can slow a program by a factor of ten and can change which parts are hot. The first tells you where the time goes and the second tells you how often a function was called, and a good engineer uses both for their own question.

The languages people argue about are a smaller factor than the arguments suggest, and the reason is that the constants that dominate are the same in every language. A cache miss costs the same in Rust as in Python. A network round trip costs the same in Java as in Go. What changes is how much control the language gives you over the layout of memory and how much work the runtime does on your behalf, and those differences matter most in code that is already close to the hardware.

That is why the biggest wins in a slow program are so often not in the code at all. A page that makes forty requests instead of four is fast because of the requests it does not make. A report that runs one query instead of a thousand is fast because of the queries it does not run. A build that recompiles one file instead of the project is fast because of the files it does not touch. In each case the algorithm inside the loop was fine, and the win came from deleting the loop.

The last thing worth saying is that performance is a feature with a cost, and the cost is usually clarity. A hand-rolled cache, a pool of reusable buffers and a data structure tuned for one access pattern all make the code harder to read and harder to change. The engineering judgment is in deciding which of those costs is worth paying, and the answer depends on whether the code is on a hot path that a user waits for or a cold path that runs once at startup.

The list of hidden constants is long enough that a reader could conclude theory does not matter, and that conclusion is wrong in a way that costs people real money. Big O tells you which programs cannot scale, and no amount of cache tuning saves an algorithm that is quadratic on a million items. The constants tell you which of the scalable programs is fastest today, and no amount of theoretical elegance saves a program that misses cache on every iteration. A good engineer uses the first to rule out designs and the second to choose between the survivors.

There is also a category of performance problem that neither analysis catches, which is the one caused by the shape of the system rather than the shape of the code. A function that is fast in isolation can be slow because it is called a million times, or because it is called once and blocks for a second. A query that is fast alone can be slow because forty of them run in a loop, each paying the cost of a round trip. Those problems show up in a profile as a flat distribution with no obvious hot spot, and the fix is to change the number of calls rather than the cost of each one.

The most useful mental model for all of this is a hierarchy of costs, from a register access to a network round trip, with about six orders of magnitude between the two ends. Once you have that ladder in your head, most performance questions become a matter of asking which rung a piece of work is on and whether it needs to be there. Moving work up the ladder is the whole game, and it is a design activity rather than a tuning one.

That is also why the answer to what makes code fast is not a language, a framework or a compiler flag. It is a set of habits: knowing the complexity of what you wrote, knowing where the data lives, measuring before changing anything, and being willing to delete work rather than optimise it. Those habits transfer between every language a career will span, and they are worth more than any single tool.

A worked example makes the ladder concrete. Suppose a page needs the names of twenty users, and the database is on another machine. One query for twenty users costs one round trip of about half a millisecond. Twenty queries cost twenty round trips, which is ten milliseconds, and that difference is invisible in a complexity analysis because both are O(n) in the number of users. The fix is not a faster query, it is a batched one, and the win is a factor of twenty that no amount of indexing would have produced.

The same pattern appears inside a single machine. Reading a field from a struct that is already in cache costs a fraction of a nanosecond. Reading the same field after a pointer chase that misses cache costs a hundred nanoseconds. A data structure that looks free in a diagram can be a hundred times slower than the flat array it replaced, and the diagram will not show it because the diagram does not have a cache in it.

That is why the advice to write clear code first is not in conflict with performance work. Clear code is easier to measure, and measurement is what tells you which of the six constants is the one that matters for this program. The failure mode is not writing clear code, it is never measuring, and then optimising the part that was already fast.

None of this requires a specialist's knowledge to apply. A working sense of the ladder, a profiler, and the discipline to change one thing at a time will find most of the wins in most programs. The specialist knowledge buys the last few percent, and it is worth paying for only when the program is on a path where a few percent is the difference between working and not.

The last thing to say about measurement is that a user's perception of speed is not the same as a stopwatch. A program that responds in fifty milliseconds feels instant, one that responds in two hundred feels sluggish, and one that takes a second feels broken. Those thresholds are about latency rather than throughput, and they explain why a system that processes a million requests a second can still feel slow if each one waits its turn. Optimising throughput when the complaint is about latency is one of the most common ways to spend a month and change nothing that anyone notices.

That is the thread that ties the whole chapter together. Complexity tells you how work grows, constants tell you what each unit of work costs, and perception tells you which of those two a person will actually feel. A program that is fast in all three senses is the goal, and the only way to know whether you have one is to measure the thing the person is waiting for.

A final word on the tools, because the tools shape what people find. A profiler that samples the stack tells you where the time went and says nothing about why. A trace that follows a request across services tells you where the latency accumulated and says nothing about the algorithm. A complexity argument tells you what will happen at ten times the data and says nothing about today. Each answers a different question, and the mistake is to treat one of them as the whole answer.

## So what makes code fast?

If there's a single thread running through all of this, it's that fast code is mostly about doing less work, and only secondarily about doing work faster. Pick the algorithm that does fewer things. Don't recompute what you already know. Keep the data the hardware can reach quickly. Measure before you optimise, because your intuition about where the time goes is wrong more often than you'd like to admit. None of this is as glamorous as the clever trick. But the clever trick is usually just one of these, found by someone patient enough to look.

::fig /diagrams/what-makes-code-fast/recap.png | So what makes code fast? |
