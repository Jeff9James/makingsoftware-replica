<!-- chunk 923.c7f0f2383699bd69.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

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

Now you could imagine that to fix this, we could send the transmitting computer's clock signal down another set of wires so the receiver could just use that to read the graph. This works, but at very fast transmission speeds, the time it takes for the receiving computer to read the clock signal would be enough to slip out of phase with the data signal. Or maybe the second cable is slightly longer or degraded and the clock phase slips again.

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

The reason for this is historical - Ethernet was first defined in the 70s when processing power and memory was limited and it's easier for serialization if the least significant bit is read first because it allows the carries to propagate to the higher bits without the need to buffer the signal.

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

Everything we've said so far assumes a wire carrying voltage. But most of your traffic leaves your device as radio waves, so let's talk about how you put bits onto air.

A radio wave is just a smooth oscillation - a carrier wave - and on its own it carries no information, like a blank piece of paper humming. To send data we have to modify it in some agreed way, a process called *modulation*. The simplest schemes do exactly what you'd guess: amplitude modulation changes the wave's height (loud hum is a 1, quiet hum is a 0), frequency modulation changes its pitch, and phase modulation shifts the wave's timing forward or back.

::fig /diagrams/sending-and-receiving-data/carrier.png | A carrier wave: perfect, smooth, and saying nothing |

::fig /diagrams/sending-and-receiving-data/modulation.png | Three ways to modulate a carrier: AM, FM, PM |

Real wireless standards combine these to squeeze many bits into each wiggle - modern Wi-Fi uses modulation schemes that encode 10 or more bits per symbol, which is a big part of why your connection got faster without the radio spectrum changing. The other big trick is splitting the available frequencies into many narrow channels and sending data over all of them at once, so one noisy channel only dents your speed instead of killing it.

::fig /diagrams/sending-and-receiving-data/qam.png | Squeezing more bits into each wiggle |

::fig /diagrams/sending-and-receiving-data/channels.png | Many narrow channels at once |

Radio also has the opposite problem of a switch: it *can't* direct a frame to one receiver, because it broadcasts in every direction through walls. So Wi-Fi embraces it - everything is a shared medium again, and collisions between two devices transmitting at once are handled by the oldest trick in the book: listen first, and if someone's already talking, wait a random moment and try again. Politeness as a protocol.

::fig /diagrams/sending-and-receiving-data/csma.png | Politeness as a protocol: listen, wait, try again |

## The thread that ties it together

Look back at what we built. Bits become voltages on a wire or wiggles in the air. To keep receivers in sync we announce our frames with a preamble, and we bracket them with silence. To reach the right computer we stamp every frame with source and destination addresses, and we let switches learn the map themselves. When the medium is shared, we take turns.

None of this was designed in one go, and none of it is managed by anyone. It's a pile of small, local agreements, each one simple enough to explain in a paragraph. But stacked together they're sufficient to move a message between any two computers in a building without a single human getting involved.

::fig /diagrams/sending-and-receiving-data/recap.png | A pile of small, local agreements |

Of course, your building is not the internet. Getting a frame from your laptop to a server on another continent needs a whole new layer of agreements - addresses that work globally, and a way to find a path through thousands of independently-owned networks that don't know or trust each other. That's the story of the [next chapter](/chapters/how-the-internet-works), and honestly it's a wonder it works at all.
