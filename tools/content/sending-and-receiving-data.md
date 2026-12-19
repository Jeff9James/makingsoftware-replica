<!-- chunk 923.c7f0f2383699bd69.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /networking-and-the-web/sending-and-receiving-data/hero.png | An ethernet cable. | 2400x884

Before we can talk about how the internet works, we need to understand how computers physically send and receive data to each other.

Yes, they send 1s and 0s over some sort of cable or radio wave, but there's a ton of super interesting things happening to prevent information being lost or sent to the wrong place.

---

### Signals to data

Imagine we have two computers connected together by a cable and we want them to communicate with each other. One way we can do this is using one computer to apply a voltage across two of the wires while the other computer reads that voltage. The transmitting computer can alternate the voltage between 0v and 5v, creating a saw tooth graph that the receiving computer can read.

The voltage values, 0 and 5, are called symbols that can be mapped to the {{binary|binary}} values 0 and 1. The transmitting computer modulates the voltage at a {{frequency|frequency}}, called the symbol rate, and the receiving computer reads the voltage at the same rate to construct the binary message. Simple right? All done.

::fig /networking-and-the-web/sending-and-receiving-data/voltage-to-symbol.png | A voltage to symbol graph. | 2400x600

Well, of course not. One big problem we have here is that for this to work reliably both computers need to have synchronised clocks so that the symbol rates match and the receiving computer can read the voltage at exactly the right moment. We can visualise the clock as another sawtooth graph, where the computers either measure or transmit the signal on the upstroke from 0 to 1.

::fig /networking-and-the-web/sending-and-receiving-data/clock-rate.png | The transmitting computer's clock rate. | 2400x600

If the receiving computer has a slightly slower clock than the transmitting computer, this clock graph slowly drifts out of phase with the signal and misses some bits, known as clock slip.

::fig /networking-and-the-web/sending-and-receiving-data/clock-slip.png | Clock slip happens when the receiving computer's clock differs from the transmitting computer's clock. | 2400x724

Now you could imagine that to fix this, we could send the transmitting computer's clock signal down another set of wires so the receiver could just use that to read the graph. This works, but at very fast transmission speeds the time it takes to read the clock signal is enough to slip out of phase with the data signal. Or maybe the second cable is slightly longer or degraded, and the clock phase slips again.

The actual solution to this is quite clever, instead of sending the clock as a separate signal, we can combine the clock and the data signal into one signal. So far, our data has comprised of two symbols, 0v and 5v, but what if the symbol for a 1 is a transition from 0v to 5v and the symbol for a 0 is the transition from 5v to 0v. So the upstrokes and downstrokes in our sawtooth graphs are the symbols, instead of the discrete voltages themselves.

::fig /networking-and-the-web/sending-and-receiving-data/manchester-coding.png | Manchester coding is a way to encode data by using transitions in the signal to represent bits. | 2400x744

This means the same piece of binary data would have to be encoded slightly differently. If we have two 1s in a row, for instance, we can't just keep the signal at 5v for 2 phases of the clock, we actually need go from 0v to 5v twice in that time. This is called Manchester coding.

::fig /diagrams/sending-and-receiving-data/manchester2.png | Manchester coding: two 1s in a row need two up-transitions |

How does this help us? Well it prevents slightly out phase clocks from producing clock slip. The receiving computer is still reading the symbols at the symbol rate but it only interprets a 0 or 1 if the new voltage value is different from the previous one. Because there is a transition in every single bit, the receiver can use these regular edges to continuously resynchronize its internal clock.

::fig /diagrams/sending-and-receiving-data/resync.png | The receiver re-locks its clock on every transition |

### Ethernet

The most common standard for wired communication between two computers is Ethernet, which we today associate with the Ethernet cable and port commonly called the RJ45.

To be pedantic, the cable we use for ethernet is not actually an RJ45, which is an old wired modem standard, but rather an 8 position 8 contact (8P8C) cable. To add more confusion, Ethernet is a standard for transmitting and receiving data that can technically happen through a number of different cable types, including fiber optics.

::fig /networking-and-the-web/sending-and-receiving-data/ethernet.png | An ethernet cable uses an 8P8C connector. | 2400x840

The Ethernet standard has three common variations, based on the speed of the link, but can support speeds up 400 Gbps:

- **10BaseT** – 10 million bits per second, 10Mbps

- **100BaseTX** – 100 million bits per second, 100Mbps

- **1000BaseT** – 1 billion bits per second, 1Gbps

The Manchester coding we just explained is only supported on 10BaseT because it's not {{bandwidth|bandwidth}} efficient enough for speeds above 10Mbps - those higher bandwidth standards use much more complicated encoding that sends multiple bits per symbol. To keep things understandable, I'm going to stick to 10BaseT to see how Ethernet works.

Something to note, when we spoke about symbols earlier we used 5v and 0v but in reality an ethernet signal is usually transmitted between -1v and 1v, sort of like a sine wave. The transition from 1v to -1v is a 0 and the transition in the other direction is a 1. At 10Mbps, we receive 10 million bits every second so the symbol rate is 100 nano seconds.

::fig /diagrams/sending-and-receiving-data/voltsymbols.png | Real Ethernet signals swing between +1v and -1v |

::fig /networking-and-the-web/sending-and-receiving-data/ethernet-signal.png | An ethernet signal is usually transmitted between -1v and 1v, sort of like a sine wave. | 2400x848

The Ethernet protocol wraps data in {{frame|frames}}, which have a specific structure and format. The data is arranged into {{byte|bytes}}, or groups of 8 bits, and confusingly the order of the bits in each byte is flipped so that the least important least significant bit is first, known as {{lsb|LSB}}.

::fig /networking-and-the-web/sending-and-receiving-data/least-significant-bit.png | The least significant bit is read first in serialization. | 2400x720

The reason for this is historical. Ethernet was first defined in the seventies, when processing power and memory were limited, and it is easier to serialise if the least significant bit is read first, because it lets the carries propagate to the higher bits without buffering the signal.

::fig /diagrams/sending-and-receiving-data/lsb.png | Bits go out least-significant-first |

The actual bytes are arranged in {{big-endian|Big Endian}} order, meaning that the most significant bytes are sent first. If we decode the following slice of ethernet signal by separating it into 8 bit chunks we can see that it we get the number 77 and 83, which are the ASCII codes for 'M' and 'S'.

::fig /networking-and-the-web/sending-and-receiving-data/ethernet-signal-bytes.png | The ethernet signal can be decoded into bytes by separating it into 8 bit chunks. | 2400x820

But if this data is coming in a stream over the wire, how do we know that we've read the correct set of 8 bits? Well this is where the ethernet spec design gets really clever. Bytes are collected into something called frames, which have a specific length of bytes. If we know where a frame begins we can read the bytes at the correct point by finding the byte boundaries.

If you've read the chapter on [barcodes](/chapters/qr-and-barcodes#how-does-a-barcode-work) you'll recognise how this might work, we need a specific pattern to signal that a frame is going to start. The way this works in ethernet is when the two computers start communicating, there's actually a period of silence where no signal is sent. Following this silence, the transmitting computer sends 56 bits, alternating between 0 and 1, known as the preamble.

::fig /networking-and-the-web/sending-and-receiving-data/ethernet-preamble.png | The ethernet preamble is a sequence of 56 bits that allows the receiver to synchronise its clock with the transmitter. | 2400x684

This period of 56 bits allows the receiver to synchronise its clock with the transmitter. After the preamble we get the frame delimiter, which is 8 bits in the pattern `01010111` and its really that last bit that tells the receiver that the preamble is over and the data is about to start. Everything after the frame delimiter should be read in 8 bit chunks.

::fig /diagrams/sending-and-receiving-data/framediagram.png | Anatomy of an Ethernet frame |

The length of a frame is actually variable, ranging anywhere from 64 bytes to 1500 bytes long. In ethernet, we don't tend to specify the frame length, rather the end of a frame is signaled by another period of silence that's usually about 96 bit-times long. The receiver will recognise this period of silence as the end of the frame but continue listening for the preamble of the next frame.

::fig /diagrams/sending-and-receiving-data/silence.png | On the wire: bursts bracketed by silence |

::fig /networking-and-the-web/sending-and-receiving-data/ethernet-frame.png | An ethernet frame has a specific length and structure that allows the receiver to read the data correctly. | 2400x1092

Ethernet is typically used in a multi-point network, where multiple computers are connected to some sort of switch, like a {{router|router}}, but not directly to each other in the way we've been describing. Each computer on this network has its own ethernet address, more commonly know as a {{mac-address|Media Access Control (MAC) address}}. These MAC addresses are unique to each computer and are built into the network hardware of the computer.

::fig /networking-and-the-web/sending-and-receiving-data/mac-address.png | The MAC address is a 48-bit unique identifier for a network interface card (NIC) on a computer. | 2400x542

A MAC address is 48 bits, usually written as six pairs of hex digits like `3C:22:FB:0A:91:4D`. The first half identifies the manufacturer, the second half is their serial number, and in theory no two network cards on Earth share one. In practice it's more of a strong suggestion - MAC addresses can be changed in software, and your phone deliberately randomizes its one when scanning for Wi-Fi networks so shops can't track you as you walk past. But within a single local network, the assumption holds: every device has a unique name.

::fig /diagrams/sending-and-receiving-data/macanatomy.png | A MAC address, taken apart |

And that name is what goes in the frame. Every ethernet frame carries a destination MAC and a source MAC right at the front, before the data. On the earliest networks - where every computer was literally wired into the same shared cable - this was all you needed. Every machine heard every frame, compared the destination with its own address, and ignored the ones that weren't for it. Simple, and about as private as shouting across an office.

::fig /diagrams/sending-and-receiving-data/sharedcable.png | The shared-cable days: everyone hears everything |

The shared-cable days are gone, but something smarter replaced them. The switch sitting between your computers keeps a little table of which MAC address lives on which port. When a frame arrives, it looks up the destination and forwards it down only the right wire. And it learns the table by watching: when a machine first sends a frame, the switch notes "ah, this MAC is on port 3". If it doesn't know where a destination lives yet, it floods the frame everywhere once and remembers who replies. No configuration, no central authority - the network literally teaches itself its own topology.

::fig /diagrams/sending-and-receiving-data/switchlearn.png | The switch teaches itself the map |

::fig /diagrams/sending-and-receiving-data/switchflood.png | Unknown destination? Flood once, then remember |

## Into the air

Everything we've said so far assumes a wire carrying voltage. But most of your traffic leaves your device as radio waves rather than as electrons in copper, so the next thing to look at is how bits get onto the air. The problems are the same ones, and the solutions are harder because the medium is shared with everyone else in range.

A radio wave is just a smooth oscillation, a carrier wave, and on its own it carries no information, like a blank piece of paper humming. To send data we have to modify it in some agreed way, a process called modulation. The simplest schemes do exactly what you would guess. Amplitude modulation changes the wave's height, so a loud hum is a one and a quiet hum is a zero. Frequency modulation changes its pitch, and phase modulation shifts the wave's timing forward or back.

::fig /diagrams/sending-and-receiving-data/carrier.png | A carrier wave: perfect, smooth, and saying nothing |

::fig /diagrams/sending-and-receiving-data/modulation.png | Three ways to modulate a carrier: AM, FM, PM |

Real wireless standards combine these to squeeze many bits into each wiggle. Modern Wi-Fi uses modulation schemes that encode ten or more bits per symbol, which is a big part of why your connection got faster without the radio spectrum changing. The other big trick is splitting the available frequencies into many narrow channels and sending data over all of them at once, so one noisy channel only dents your speed instead of killing it.

::fig /diagrams/sending-and-receiving-data/qam.png | Squeezing more bits into each wiggle |

::fig /diagrams/sending-and-receiving-data/channels.png | Many narrow channels at once |

Radio also has the opposite problem of a switch: it cannot direct a frame to one receiver, because it broadcasts in every direction through walls. So Wi-Fi embraces it, and everything is a shared medium again. Collisions between two devices transmitting at once are handled by the oldest trick in the book: listen first, and if someone is already talking, wait a random moment and try again. Politeness as a protocol.

::fig /diagrams/sending-and-receiving-data/csma.png | Politeness as a protocol: listen, wait, try again |

The fix for clock slip is to stop sending the clock separately and start embedding it in the data, which is the single most important idea in this chapter. A line code is a rule for turning bits into voltage changes, and a good one guarantees that the signal changes often enough for the receiver to recover a clock from it without a second wire.

The simplest line code is non-return-to-zero, where a one is a high voltage and a zero is a low one for the whole symbol period. It is easy to generate and terrible for clock recovery, because a long run of identical bits produces no transitions at all and the receiver's clock drifts while nothing happens. A gigabit link with a run of sixty-four zeros in it would lose sync before the next one arrived.

Manchester encoding solves that by making every bit contain a transition: a zero goes high then low within the symbol, and a one goes low then high. There is always an edge in the middle of the bit, so the receiver can lock to it, and the cost is that the signal needs twice the bandwidth for the same data rate. Early Ethernet at ten megabits used exactly this, and it is why a ten megabit link needed twenty megahertz of cable.

Modern high-speed links use block codes instead, because doubling the bandwidth is too expensive. Gigabit Ethernet uses 8b/10b, which maps every eight bits of data to a ten-bit symbol chosen so that the running count of ones and zeros stays balanced and so that no more than five identical bits appear in a row. The balance matters because a long imbalance would drift the DC level of the signal, and the transition guarantee matters because it keeps the clock recoverable.

Ten gigabit and faster links moved to 64b/66b, which adds only two bits per sixty-four and relies on scrambling rather than a lookup table to guarantee transitions. A scrambler is a linear feedback shift register that XORs the data with a pseudo-random sequence, so a long run of zeros becomes a pseudo-random pattern with plenty of edges. The receiver runs the same register and undoes the XOR, which costs almost nothing and works at any rate.

The circuit that recovers the clock is called a clock data recovery loop, and it works by sampling the incoming signal with several phases of a local clock and choosing the phase that lands in the middle of each bit. It then tracks slow drift by adjusting the phase continuously, which is why a link can tolerate a small frequency difference between the two ends without a shared reference. The eye diagram is the tool engineers use to see how well this is working. It is an overlay of every bit period on top of each other, and the opening in the middle shows the margin the receiver has left.

Above the line code sits framing, which is how the receiver knows where a message starts. A frame begins with a preamble, a fixed pattern that the receiver's clock recovery can lock to before the real data arrives, followed by a start marker and then the payload. Ethernet uses seven bytes of alternating ones and zeros and a final byte that ends in two ones, which is a pattern the hardware can recognise without knowing anything about the content that follows.

Error detection is the next layer of insurance, and it is worth being precise about what it can and cannot do. A parity bit catches any odd number of flipped bits and misses every even number, which is enough for a byte in memory and nowhere near enough for a frame on a cable. A checksum adds the bytes and compares the total, which is cheap and catches most accidents but not a reordering. A cyclic redundancy check treats the message as a polynomial and divides it by a fixed generator, and the remainder is the check value. That catches every single-bit error, every burst shorter than the polynomial and a known fraction of everything else.

Ethernet uses a thirty-two bit CRC, called the frame check sequence, computed over the whole frame and appended to the end. The receiver recomputes it and drops the frame silently if it does not match, which is why a corrupted packet disappears rather than arriving damaged. The upper layers then deal with the disappearance by timing out and retransmitting, and that division of labour is the reason the design scales from a cable in a room to a link across an ocean.

A frame also carries two addresses, each six bytes, called the destination and source MAC addresses. They are flat rather than hierarchical, assigned to a network card at manufacture, and a switch learns them by watching the source address of every frame that arrives. The switch builds a table of which address lives on which port, and from then on it forwards a frame only out of the port that leads to its destination rather than flooding it everywhere.

That learning is the entire intelligence of a layer two switch, and it explains the shape of a local network. The first frame to an unknown address is flooded to every port, the reply teaches the switch where the destination lives, and every later frame goes straight there. A loop between two switches breaks the model, because a flooded frame circulates forever, which is why the spanning tree protocol exists to disable one of the links and keep the topology a tree.

Early Ethernet shared one cable between every machine, and the sharing needed a rule for who could talk. Carrier sense multiple access with collision detection was that rule: listen before sending, keep listening while sending, and if two machines start at once, both detect the collision, back off for a random interval and try again. It worked, and it is why Ethernet's minimum frame size is sixty-four bytes, since a shorter frame could be sent before a collision was detected.

Nobody shares a cable any more. A modern link is point to point between a machine and a switch, with a dedicated pair for each direction. There is no collision to detect, so the protocol's collision machinery is vestigial. The frame format survived unchanged, which is why a packet captured in 1995 and one captured today look the same in a tool like Wireshark. Only the speeds printed on the switch changed.

Speeds climbed by four orders of magnitude over the same period, and the way they climbed is instructive. Ten megabit Ethernet used one pair in each direction and Manchester encoding. A hundred megabit used two pairs and a three-level code. A gigabit used all four pairs, with each pair carrying two hundred and fifty megabits. Ten gigabit over copper uses a much more complex modulation with echo cancellation, and the step after that moved to fibre because copper ran out of bandwidth.

Fibre works on a different principle and solves a different problem. A laser or an LED pulses light down a glass core, and the receiver detects the light with a photodiode. The bandwidth of a single fibre is enormous compared with copper, and the loss over distance is tiny, which is why fibre runs between cities while copper runs inside a building. Wave division multiplexing pushes that further by sending several wavelengths down the same fibre at once, so a single strand carries many independent channels.

Radio is the same problem without the cable, and it is harder because the medium is shared and hostile. Wi-Fi sends data by modulating a carrier in the two point four or five gigahertz bands, using a scheme called orthogonal frequency division multiplexing that splits the channel into many narrow subcarriers and sends a little data on each. That split is what makes Wi-Fi resilient to multipath interference, since a reflection that cancels one subcarrier leaves the others intact.

Because the medium is shared, Wi-Fi needs a rule for who talks, and it uses carrier sense multiple access with collision avoidance. A station listens, waits a random interval if the channel is busy, and then sends, and the access point acknowledges every frame. If the acknowledgement does not come, the station assumes a collision and retries with a longer backoff. That is why a congested Wi-Fi network degrades gracefully rather than collapsing, and why latency on Wi-Fi is so much less predictable than on a cable.

The modulation carries more bits per symbol as the signal improves. A modern Wi-Fi link uses quadrature amplitude modulation, where each symbol is a combination of amplitude and phase, and the number of points in the constellation decides how many bits a symbol carries. Sixteen points carry four bits, sixty-four carry six, and the higher orders need a cleaner signal because the points are closer together. The link rate therefore depends on the signal to noise ratio, and a laptop at the edge of the coverage area falls back to a slower and more robust scheme without anyone noticing.

That trade is fundamental and it has a name, the Shannon limit, which says the capacity of a channel grows with its bandwidth and with the logarithm of its signal to noise ratio. No amount of cleverness beats it, and every wireless standard since has been an exercise in getting closer to it. It is also why a phone shows fewer bars and gets slower, rather than showing fewer bars and staying the same.

Cellular networks add the complication of movement. A phone hands off between towers as it travels, and the network has to keep the connection alive across the switch, which means the layers above the radio see a continuous link even though the physical path changed. That is a routing problem dressed as a radio problem, and it is where the line between layer one and layer three gets blurry in practice.

A link that only ever sends in one direction is called simplex, and it is rare outside a broadcast. A link that sends both ways but not at once is half duplex, which is what a shared cable was. A link that sends both ways at once is full duplex, and that is what a modern cable or a fibre pair gives you, which is why the collision machinery of early Ethernet had to be retired rather than tuned.

Duplex matters more than it looks. On a half duplex link, a machine cannot hear a collision while it is transmitting if the collision arrives after the frame has already been sent, which is why the minimum frame size exists. On a full duplex link there is no shared medium, so both ends can transmit at the same time and the throughput doubles without any change to the frame format. A modern switch does not arbitrate between its ports at all; it just forwards.

Cable quality decides how far a signal survives. A twisted pair is twisted for a reason, which is that the two wires pick up the same interference and the difference between them cancels it out at the receiver. That is why Ethernet is differential rather than single-ended, and why the twist rate matters, since an untwisted pair acts as an antenna and a tightly twisted one acts as a filter. The category of a cable is a statement about how much bandwidth it can carry before the signal at the far end is too small to read.

Distance is a budget rather than a limit. Every metre of copper attenuates the signal, and every connector adds a little reflection, so the maximum length of a copper link is the length at which the receiver can still recover the clock. A hundred metres for copper Ethernet is not a law of physics. It is the point at which the standard's transceivers stop being able to close the link, and a shorter cable always has more margin.

That margin is what a network engineer means by a link that works. A link at the edge of its budget will pass traffic on a cold day and drop frames when the temperature rises, and the symptom is not a clean failure but an intermittent one that is very hard to debug. The reason to care about the physical layer, even when you work entirely in software, is that most of the mysterious intermittent problems live there.

There is one more piece of the physical layer worth knowing, and it is the one that decides how a receiver finds the start of a frame among a stream of bits that never stops. The answer is that it does not look for a gap. It looks for a pattern that cannot occur by accident, and everything else is counted from there.

That is why the preamble is a fixed pattern rather than a marker. The receiver watches the incoming bits until it sees the pattern, then counts a fixed number of bits to the start of the frame. If it loses count, it waits for the next pattern and starts again. The design is simple, and it is the same design used by almost every serial link ever built.

A modern link adds a small amount of forward error correction on top. Instead of detecting a bad frame and asking for it again, the receiver carries enough redundancy to correct a few errors itself. That costs bandwidth, and it buys latency. A link with correction can keep going through a burst of noise that would otherwise force a retransmission, which matters enormously on a radio link and hardly at all on a short cable.

The last idea in the chapter is the one that makes all of this manageable, which is layering. Each layer has a job and a contract with the layer above and below it, and it does not care how the other layers do their jobs. The physical layer moves symbols. The link layer moves frames and detects errors. The network layer moves packets between networks. The transport layer makes sure the bytes arrive in order.

Layering is why a web page written in 1995 still loads over a fibre link built last year. Nothing above the physical layer knows that the cable became glass, or that the speed went up by four orders of magnitude, or that the encoding changed from Manchester to a block code. The contract stayed the same, so everything above it stayed the same too.

It is also why debugging a network is a matter of finding which layer is lying. A link that is down is a physical problem. A link that works but drops large frames is often a maximum transmission unit problem. A link that works but is slow is often a congestion problem above layer two. The layers give you an order to check things in, and an experienced engineer uses that order rather than guessing.

The reason a switch is faster than the hub it replaced is worth stating plainly, because it is the clearest example of what a link layer does. A hub repeats every bit it receives out of every other port, so every machine shares one collision domain and one bandwidth. A switch reads the frame, looks at the destination address and sends it out of one port. The wire is not shared, the bandwidth is not shared, and the collision domain is now a single link.

That change moved the interesting problems upward. Once a network is a mesh of switches, the question stops being who may talk and becomes where a frame should go, which is a routing question dressed as a switching one. A local network answers it with the learned address table, and the network above it answers with a protocol that knows about paths between networks.

VLANs are the trick that let one physical switch act as several. A tag in the frame says which logical network it belongs to, and the switch keeps a separate address table and a separate broadcast domain for each tag. That is how a company puts phones and laptops on one cable plant without letting them see each other, and it is a link layer answer to a problem that would otherwise need separate hardware.

Link aggregation is the opposite trick, and it lets several cables act as one. The frames are spread across the links by a hash of the addresses, so a single conversation stays on one cable and keeps its order while many conversations share the total bandwidth. It is a good example of a general rule in networking, which is that spreading work by a hash is easy and preserving order is the part that constrains the design.

All of it, from the voltage on the wire to the address in the frame, exists to make one promise to the layer above. That promise is that a frame handed down will either arrive intact or not arrive at all, and that the layer above will never see a half frame or a corrupted one. Everything else in this chapter is machinery in service of that promise.

The frames themselves are worth one more look, because the header is where most of the practical constraints live. A frame carries a destination, a source, a type field and then up to fifteen hundred bytes of payload. That fifteen hundred is the number that trips people up more often than any other in networking.

That limit is called the maximum transmission unit, and it exists because early Ethernet was a shared medium and a longer frame would have monopolised it for too long. Every layer above inherits the limit, which is why a large file is chopped into segments that fit. It is also why a misconfigured link that drops large frames produces a symptom that looks like a broken application rather than a broken network.

Some networks raise the limit to nine thousand bytes and call it a jumbo frame. That reduces the per-packet overhead and the number of interrupts a machine has to handle, and it only works if every device on the path agrees. One switch with the default setting in the middle of a path will silently drop the large frames, which is exactly the intermittent failure that takes a day to find.

The type field is the other part of the header that matters to anyone writing software. It says what is inside the payload, and it is how a machine knows whether to hand the frame to the internet protocol code, to an address resolution routine or to something else entirely. Without it, a frame would be an opaque bag of bytes and the layers could not be separated at all.

## The thread that ties it together

Look back at what we built. Bits become voltages on a wire or wiggles in the air. To keep receivers in sync we announce our frames with a preamble, and we bracket them with silence. To reach the right computer we stamp every frame with source and destination addresses, and we let switches learn the map themselves. When the medium is shared, we take turns.

None of this was designed in one go, and none of it is managed by anyone. It is a pile of small, local agreements, each one simple enough to implement in a chip and each one tested by decades of traffic. That is the real achievement of the physical and link layers, and it is why they outlive every application built on top of them. explain in a paragraph. But stacked together they're sufficient to move a message between any two computers in a building without a single human getting involved.

::fig /diagrams/sending-and-receiving-data/recap.png | A pile of small, local agreements |

Of course, your building is not the internet. Getting a frame from your laptop to a server on another continent needs a whole new layer of agreements. It needs addresses that work globally, and a way to find a path through thousands of independently owned networks that do not know or trust each other. That's the story of the [next chapter](/chapters/how-the-internet-works), and honestly it's a wonder it works at all.
