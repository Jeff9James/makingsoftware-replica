<!-- chunk 2742.bad7e5b4b0bf4568.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /code-and-compilation/what-makes-code-fast/hero.png | The growth curves of common time complexity classes. | 2398x928

How do we think about the performance of code across thousands of different programming languages running on arbitrary hardware? Well, we have ways of thinking about the speed of code in a theoretical way but as we'll see there's a difference between code that's fast in theory and code that is fast in the real world.

---

## Time complexity

Before we can evaluate the performance of a piece of code we need to figure out a way to measure it in a uniform way. Measuring the time a program takes to execute might be directionally correct but it's actually fairly crude.

The same program will run at completely different speeds on different hardware but it will also run at different speeds on the same hardware under different conditions, like thermal throttling. Even under ideal conditions on the same hardware we'll get slightly different durations every time it runs.

The duration of a program in seconds is a proxy for the thing we are actually interested in, which is the number of steps it takes. If a program loops over a list of 10 items and does one thing to each of them, that's 10 steps regardless of what machine it runs on. The underlying hardware dictates how quickly each step happens but the program dictates how many steps are required.

We also don't actually care how many steps a program requires on its own, rather we are interested in how the number of steps grows as the input size grows. If it takes a hundred steps to iterate through a list of a hundred items, that doesn't really matter because you have to do the work at some point. But what happens to the number of steps if you suddenly double the input?

Put differently we care about the relationship between the input size and the number of steps, not the actual numbers involved in either. This is a hardware-agnostic way of describing the performance of algorithms and programs known as {{time-complexity|time complexity}} and we use something called {{big-o-notation|Big O notation}} to describe it.

::fig /diagrams/what-makes-code-fast/growthchart.png | The whole zoo on one chart (log scale) |

::fig /code-and-compilation/what-makes-code-fast/hero.png | Graph showing the different classes of time complexity in Big O notation | 2398x928

The O here stands for *Order* (Ordnung in the original German) because the notation is designed to show the order of a function's growth rate. More specifically it describes the worst-case upper bound of an algorithm's time complexity relative to the input size `(n)`.

Because it's only concerned with the order, Big O is deliberately imprecise. If an algorithm takes exactly `2n + 3` steps, we just describe it as `O(n)`. We throw away any constants or smaller terms because they don't matter when `n` gets really big. By the time `n` is a million, the difference between `n` and `2n + 3` is a rounding error on the chart, but the difference between `n` and `n²` is the difference between a million steps and a trillion.

In other words, Big O doesn't tell you how fast an algorithm is rather it tells you the shape of the curve as it scales and we typically classify these curves into the following:

::table [["Notation","Name","Meaning"],["`O(1)`","Constant","The time stays exactly the same, no matter how big the data gets."],["`O(log n)`","Logarithmic","The time grows very slowly, for example by cutting the problem in half at each step."],["`O(n)`","Linear","The time grows in direct proportion to the size of the data."],["`O(n log n)`","Linearithmic","Linear work repeated a logarithmic number of times, the cost of good sorting algorithms."],["`O(n²)`","Quadratic","The time grows with the square of the data size, common in nested loops."]]

### O(1) - constant time

::fig /code-and-compilation/what-makes-code-fast/constant.png | Constant time complexity | 2398x928

An `O(1)` algorithm takes the same number of steps no matter how big the input is. The classic example is looking up an item in an {{array|array}} by its index: because arrays store their items in one contiguous block of memory, the computer can calculate exactly where item 500 lives and jump straight to it. It doesn't matter if the array has ten items or ten million, the lookup time is constant.

::fig /diagrams/what-makes-code-fast/hashlookup.png | A hash table lookup |

### O(log n) - logarithmic time

::fig /code-and-compilation/what-makes-code-fast/log.png | Logarithmic time complexity | 2398x928

With logarithmic algorithms the time grows by a small additional amount as the input grows. The classic example of this is the {{binary-search|binary search}} algorithm which halves the search space with every step.

::fig /diagrams/what-makes-code-fast/bsteps.png | Binary search, step by step |

::fig /code-and-compilation/what-makes-code-fast/binary-search-00.png | Binary search on a sorted list. | 2398x836

Because the search space halves with every step, doubling the input only adds one extra step which makes this an incredible algorithm at scale. Searching a sorted list of a thousand items takes at most 10 steps. A million items takes 20. A billion items takes about 30.

::fig /diagrams/what-makes-code-fast/doubleinput.png | What happens when you double the input? |

::fig /code-and-compilation/what-makes-code-fast/binary-search-01.png | The number of divisions grows slowly as the size of the search space increases | 2398x642

This is what makes databases fast at scale. Their indexes are actually trees designed so every lookup is a walk from the root that halves the search space at each level.

::fig /diagrams/what-makes-code-fast/dbindex.png | Database indexes: binary search, grown into a tree |

::fig /code-and-compilation/what-makes-code-fast/binary-search-02.png | Database indexes are sorted keys that can be searched very quickly. | 2398x756

The word doing the heavy lifting here is *sorted*. Binary search only works if our entries are already in some sort of order and the process of sorting a list is far from free.

### O(n) - linear time

::fig /code-and-compilation/what-makes-code-fast/linear.png | Linear time complexity | 2398x928

Linear algorithms grow linearly with input typically because they need to process each item in the input once. Doubling the input doubles the number of steps required.

::fig /diagrams/what-makes-code-fast/millionvs.png | Why constants die but exponents kill |

Classic examples of this are things like summing numbers in an array or counting the occurrences of a word in a passage of text. Both things where the very nature of the problem requires visiting every item in a list and checking it.

::fig /code-and-compilation/what-makes-code-fast/data-structures-04.png | Summing the numbers in an array | 2398x408

But sometimes an `O(n)` is a consequence of the data being unsorted. Some tasks, like finding the biggest number in an array or counting the occurrences of a word can be done much faster if the list is sorted along those properties.

### O(n log n) - linearithmic time

::fig /code-and-compilation/what-makes-code-fast/linearithmic.png | Linearithmic time complexity | 2398x928

Speaking of sorting, linearithmic (which I honestly thought was just a made-up word) algorithms are those where linear work is repeated a logarithmic number of times. This is maybe a bit confusing but a great example of this is the {{merge-sort|merge sort}} algorithm, one of the better sorting algorithms in terms of time complexity.

To sort our list, we split it in half and then split those segments in half again. We do this recursively until we can't divide any further and we only have individual items.

::fig /diagrams/what-makes-code-fast/mergetree.png | Merge sort |

::fig /code-and-compilation/what-makes-code-fast/merge-sort-00.png | The merge sort algorithm | 2398x1212

Then we merge the halves back together, sorting them each time we perform a merge. This slowly builds the list back in sorted order.

The time complexity of this comes from the two parts of the algorithm. The first part is the number of times you can halve a list of size `(n)` before you get to single items, which is `log₂ n`. This means the number of divisions grows slowly as the list increases. A list of 8 items is 3 levels, a list of 1,000 items is about 10 levels, and a list of 1,000,000 is about 20 levels.

::fig /code-and-compilation/what-makes-code-fast/merge-sort-01.png | The number of times you can divide a list grows slowly as the list size scales. | 2398x972

The second part comes from merging the levels back together where we need to visit every item in the list at least once, which costs `O(n)`. If we multiply these two costs together, we get `O(n log n)`.

::fig /code-and-compilation/what-makes-code-fast/merge-sort-02.png | For each merge step we have to compare every item in the list. | 2398x680

So if sorting reliably costs `O(n log n)`, is it worth sorting a list just so you can binary search it? Well if you're searching once, the sort costs more than the scan it saves. If you're searching over and over again, you pay the sorting cost once and every search afterwards is nearly free.

::fig /diagrams/what-makes-code-fast/sortonce.png | Sort once, search forever |

### O(n²) - quadratic time

::fig /code-and-compilation/what-makes-code-fast/quadratic.png | Quadratic time complexity | 2398x928

Quadratic algorithms compare everything with everything else, and they're almost always a nested loop. Humans don't have a natural intuition for how these types of problems scale.

A good example is the birthday paradox where we consider how many people would need to be in a room for the odds of any two sharing a birthday to be above 50%. Intuitively, you'd think there would need to be around 180 `(365/2)` people but the answer is actually about 23.

::fig /code-and-compilation/what-makes-code-fast/birthday-00.png | We only need around 23 people for there to be a more than 50% chance of a collision. | 2398x792

Let's scale it down. If there are only 2 people in this room we can work out the probability of them sharing a birthday to be around 1 in 365 `(~0.27%)`. If we add another person, instead of making one comparison we need to make three - which makes the probability 3x higher `(~0.82%)`.

::fig /diagrams/what-makes-code-fast/birthday.png | Pairs grow quadratically |

::fig /code-and-compilation/what-makes-code-fast/birthday-00-1.png | The number of connections grows much faster than the number of people. | 2398x596

Each new person doesn't add one comparison, they add a comparison with everyone already in the room. The number of pairs grows with the square of the number of people - which is exactly why 23 people is enough. 23 people make 253 pairs, and 253 chances at a 1-in-365 shot tips the odds past 50%.

Once you see it, quadratic growth is everywhere in software. Compare every user with every other user, check every pixel against every pixel, nest a loop inside a loop - you're describing most slow programs ever written. And the dangerous thing is that it doesn't *feel* slow when you're testing with ten items. It feels fine with a hundred. Then production hits ten thousand and the page takes four seconds and nobody knows why.

## Trading space for time

So far we've only talked about time, but algorithms have a second cost: memory. And the deepest trick in performance work is that you can often trade one for the other.

The simplest version is the lookup table. Suppose you need to know the sine of a million angles. You could compute each one - expensive - or you could compute every value you'll ever need once, store them, and just look them up. You spend memory to save time. Early games did this constantly: the original Doom's famously fast maths leaned heavily on precomputed tables, because the CPUs of 1993 couldn't afford the real thing.

::fig /diagrams/what-makes-code-fast/lookup.png | The lookup table: compute once, read forever |

Caching is the same idea wearing a suit. Your browser downloads this site's fonts once and keeps them; your CPU keeps recently-used data in a small, fast stash instead of asking main memory every time. Every cache is a bet that something used recently will be needed again soon, and the bet pays off because of {{locality-of-reference|locality of reference}} - programs, like people, are creatures of habit.

::fig /diagrams/what-makes-code-fast/cachebet.png | Every cache is the same bet |

::fig /diagrams/what-makes-code-fast/locality.png | Locality of reference: programs pace the same patch of memory |

The general principle is worth stating plainly: when an algorithm is too slow, don't ask "how do I make this faster" - ask "what do I already know that I'm recomputing?" Memorising the answer is usually cheaper than finding it again.

::fig /diagrams/what-makes-code-fast/recompute.png | The real question: what am I recomputing? |

## The catch with big O

Big O notation is how we compare all this, and it's a great tool, but it lies to you in two specific ways.

First, it deliberately ignores constant factors. An O(n) algorithm that does fifty operations per item is slower than an O(n²) algorithm that does one, until n gets large enough. And "large enough" might be bigger than your actual data will ever be. This is why, in the real world, a "worse" algorithm sometimes wins: for small inputs, the simple quadratic scan beats the clever O(n log n) sort, which is why real sorting libraries switch strategies depending on the size of the list.

::fig /diagrams/what-makes-code-fast/constants.png | Big O ignores constants - so "worse" can win for ages |

::fig /diagrams/what-makes-code-fast/switchsort.png | Real sorting libraries switch strategies by size |

Second, big O pretends all operations cost the same, and modern hardware makes a mockery of that. Reading from the CPU cache is maybe a hundred times faster than reading from main memory, which is maybe a hundred thousand times faster than reading from disk. The {{memory-hierarchy|memory hierarchy}} means that *where* your data lives often matters more than how many steps your algorithm takes. An O(n) scan of a million scattered objects can lose badly to an O(n log n) algorithm over data packed tightly together, because one of them plays nicely with the cache and the other is a memory-access pinball machine.

::fig /diagrams/what-makes-code-fast/memhierarchy.png | The memory hierarchy: where your data lives is the real speed limit |

::fig /diagrams/what-makes-code-fast/pinball.png | Memory-access pinball vs a clean scan |

This is the uncomfortable truth of performance work: the model says one thing, and the silicon does another. The only way to know is to measure.

::fig /diagrams/what-makes-code-fast/measure.png | Where you think the time goes vs where it goes |

## Amdahl's Law, the party pooper

One last idea, because it bounds everything else. Suppose you profile your program and find that 90% of the time is spent in one function, and you heroically make that function infinitely fast. Instantaneous. Free. How much faster is the program?

Ten times. Because the remaining 10% of the runtime was never going to get any faster, and it now constitutes the whole thing. This is {{amdahls-law|Amdahl's Law}}: the speedup you can get from improving any part is capped by the share of time that part actually takes. Make the 50% portion infinitely fast and you've only doubled the program.

::fig /diagrams/what-makes-code-fast/amdahl.png | Amdahl's Law: make 90% instant, and you get... 10x |

It sounds obvious written down, but it catches out experienced engineers constantly. It's why optimising the thing that's fun to optimise, instead of the thing that's actually slow, is such a reliable way to waste a week. And it's why throwing more cores at a problem has diminishing returns - the serial part of your program, the part that can't be parallelised, eventually becomes the whole story.

::fig /diagrams/what-makes-code-fast/amdahlcurve.png | Throwing more cores at it: diminishing returns |

::fig /diagrams/what-makes-code-fast/serialpart.png | As cores multiply, the serial part is all that's left |

::fig /diagrams/what-makes-code-fast/optwrong.png | Optimising the fun thing instead of the slow thing |

## So what makes code fast?

If there's a single thread running through all of this, it's that fast code is mostly about *doing less work*, and only secondarily about doing work faster.

::fig /diagrams/what-makes-code-fast/recap.png | So what makes code fast? |

Pick the algorithm that does fewer things. Don't recompute what you already know. Keep the data the hardware can reach quickly. Measure before you optimise, because your intuition about where the time goes is wrong more often than you'd like to admit.

None of this is as glamorous as the clever trick. But the clever trick is usually just one of these, found by someone patient enough to look.
