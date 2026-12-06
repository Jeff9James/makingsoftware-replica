<!-- chunk 524.8cb109057b38b847.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /networking-and-the-web/how-the-internet-works/hero.png | The DNS lookup process | 2400x1136

It's easy to think of the internet as this big amorphous blob of computers connected together, but when you take a look at how information is transferred at the lowest level, there is an insane amount of infrastructure required to make it happen.

Not just the physical cables and relays, but all the ingenious {{protocol|protocols}} that make sure your data gets to the right place and in the right order. The internet literally couldn't work without a bunch of people making smart decisions decades ago.

---

If you haven't read the chapter on [sending and receiving data](/chapters/sending-and-receiving-data) you might want to give it a once over because we're going to pick up where we left off there and dig into the protocols and systems that transmit that data around the world.

### The OSI model

In the previous [chapter](/chapters/sending-and-receiving-data) we learned about how the Ethernet and WiFi protocols send data around a network. The process of converting {{packet|packets}} of data into electric signals and vice versa is the lowest layer of something called the Open Systems Interconnection (OSI) model, which is a way of describing how the internet works by splitting it up into different layers.

The process of encoding and decoding electric signals into data with Manchester coding and {{qam|Quadrature Amplitude Modulation (QAM)}} are considered the physical layer. The Ethernet and 802.11 framing protocols that package that data for a multi-point network are one layer higher in the data link layer.

That's how the OSI model works - there are seven layers and each technology builds, and depends, upon the layer below it. It's not a perfect conceptual model but it is a useful and ubiquitous one.

1. **Physical layer** - Encoding and decoding data packets into signals.

2. **Data link layer** - Communications protocols between devices on the same network.

3. **Network layer** - Routing of data between networks.

4. **Transport layer** - Data transfer between different hosts.

5. **Session layer** - Manages connection between devices.

6. **Presentation layer** - Preparing data for consumption.

7. **Application layer** - Communicating with an application.

::fig /networking-and-the-web/how-the-internet-works/osi-model.png | The OSI model is a conceptual model that describes how data is transferred between devices. | 2400x1344

You can sort of think of this as a stack of nested protocols - each layer wraps the data in a protocol that has information it needs to do its job. An Ethernet frame wraps an IP packet which wraps a TCP packet which wraps an encrypted {{http|HTTP}} message etc.

::fig /diagrams/how-the-internet-works/encap.png | Encapsulation |

### Internet protocol

The internet is literally that - an interconnected series of networks. Let's imagine a simplified version where we have a series of local ethernet networks scattered around my home country of South Africa (this is also an opportunity for me to teach you about the geography of South Africa). Imagine we have two local ethernet networks in Cape Town and Joburg, with each computer on the network connected to a single switch.

::fig /networking-and-the-web/how-the-internet-works/sa-internet-1.png | A map of South Africa with two local ethernet networks in Cape Town and Joburg. | 2400x1344

We also have a bunch of computers in Port Elizabeth, Durban and Bloemfontein and all these computers are linked together in a point-to-point network. We could send a message from our network in Joburg to the computers in Durban and Bloemfontein quite easily because they are directly connected, but what if we need to get a message to Cape Town?

::fig /networking-and-the-web/how-the-internet-works/sa-internet-2.png | A map of South Africa with two local ethernet networks in Cape Town and Joburg. | 2400x1344

When we send an ethernet frame, we specify the destination {{mac-address|MAC address}} of the computer we want to receive that message. If our computer in Joburg (A) sends a message to its local network with the MAC address of a computer in Cape Town (B), because it doesn't match any of the local addresses it won't leave the network.

::fig /networking-and-the-web/how-the-internet-works/routing-1.png | Because the MAC address of computer B doesn't match any of the local addresses it won't leave the network. | 2400x1524

So we need a way for the network node in Joburg to forward that frame using its point to point link to the other cities. The problem is that the Point-to-Point Protocol (PPP) doesn't use MAC addresses in the same way as Ethernet, so the frame would just get lost. We need a way of routing this message across this large point-to-point network to find computer B in Cape Town.

The solution is a different type of address that is unique to each computer on this large network. This address needs to encode some information about where this computer is and how this message should be routed. This is what an {{ip-address|Internet Protocol (IP) address}} is - a way to send messages between interconnected networks.

::fig /networking-and-the-web/how-the-internet-works/ip-addresses.png | An IP address is a unique identifier for a computer on a network, in this case the internet. | 2400x952

In simple terms, the {{router|router}} in Joburg receives an IP packet and figures out which direction, or interface, this packet needs to be routed. It then wraps the IP packet in a PPP frame and sends it to the next router in Bloemfontein, which in turn reads the IP packet and routes it on to Cape Town. The router in Cape Town recognizes the IP address as belonging to its local network and sends it along as an Ethernet frame with the MAC address.

::fig /networking-and-the-web/how-the-internet-works/routing-2.png | We encapsulate the IP packet in a PPP frame and send it to the next router. | 2400x774

For this to work, each router needs to somehow know how best to route the information through this network. For instance, the router in Joburg needs to know that it should send it to Bloemfontein and not Durban. It does this by building up something called a forwarding table which contains the information about which router to forward a packet to reach a certain address.

::fig /networking-and-the-web/how-the-internet-works/routing-3.png | A forwarding table is a lookup table that contains the information about which router to forward a packet to reach a certain address. | 2400x952

There are two standards for IP addresses commonly in use, IPv4 and IPv6. Most of the internet still uses IPv4 which is a 32-bit address - this means there are only about 4 billion possible addresses. This sounds like a lot but when you consider the size of the modern internet, you can quickly run out of unique addresses hence the need for IPv6 which is 128-bit.

::fig /diagrams/how-the-internet-works/v4v6.png | IPv4 and IPv6 address space |

::fig /networking-and-the-web/how-the-internet-works/ipv4-vs-ipv6.png | An IP address is a 32-bit or 128-bit unique identifier for a computer on a network. | 2400x842

IP addresses consist of four 8-bit portions that can each have a value between 0 and 255 but the router doesn't need all of those portions to perform the routing. If the IP of computer B is `172.16.254.2` the router might store an entry in its forwarding table of `172.16/16` with the interface it should be routed out of, in this case interface 1.

::fig /networking-and-the-web/how-the-internet-works/routing-table.png | We can have competing entries in the forwarding table for the same address, the router will take the longest match. | 2400x740

That `/16` is a network prefix which tells the router you only need to match the first 16-bits of the address, or `172.16`. So when the packet arrives with a destination IP of `172.16.254.2` it looks to match the first 16-bits and sends it out that interface. In cases where multiple entries could be a match, it takes the longest match, so `172.16.254/24` would win out.

::fig /diagrams/how-the-internet-works/ipbits.png | An IPv4 address and its prefix |

But let's dig into this routing process in a bit more detail. Remember our computer A is on a local Ethernet network, so when it sends out a message the Ethernet frame needs a destination MAC address. We can't use the MAC address of computer B because it's not on our local network and the router won't know where to route it locally.

What we really need is the MAC address of the router so it can route the message out, but if you check the network setting on your computer you'll see that you only have the IP address of the router on your local network. To get the MAC address, we can send out a special type of message using the Address Resolution Protocol (ARP) which basically broadcasts out to the whole network to say "if you own this IP, send back your MAC".

::fig /networking-and-the-web/how-the-internet-works/arp-request.png | A computer sends an ARP request to the network to find the MAC address of a specific IP address. | 2400x978

Computer A sends out an ARP frame, inside an Ethernet frame, which will be received by every computer connected to the network and then any computer with that IP address will respond with another ARP frame containing the MAC address it was asked for.

::fig /diagrams/how-the-internet-works/arpseq.png | ARP request and reply |

::fig /networking-and-the-web/how-the-internet-works/arp-response.png | A computer responds to the ARP request with an ARP response containing the MAC address of the computer. | 2400x978

Now we have the MAC address of the router we can send our IP packet as the payload of an Ethernet frame, to the router for forwarding. The Ether Type will be `0800` which indicates that the payload is an IP packet - in turn the IP header has a protocol field which indicates what type its payload is. You see, it's protocols all the way down and we call this {{encapsulation|encapsulation}}.

We have a bunch of critical information in the IP header. The first is the version, which in our case is IPv4, so that any computer reading this knows how many bits the address will have. Next, we have the length of the header which we need to specify because some of the options in the header are variable length, so we need to know when the payload will start. In practice, these options are seldom used so the header length is usually 5, which means 5 32-bit words.

::fig /diagrams/how-the-internet-works/ipheader.png | The IPv4 header |

::fig /networking-and-the-web/how-the-internet-works/ip-header-1.png | The first 4 fields in the IP header are the version, header length, Type of Service and Total Length. | 2400x824

Next up is the Type of Service field which is used by routers to prioritize packets. Again, this is not typically used except for routers communicating with each other to update their forwarding tables where that traffic is prioritized. The next few fields, Total Length, Identification, Flags, and Fragment Offset, are all used to deal with fragmented packets that have been split up and sent in a different order.

::fig /networking-and-the-web/how-the-internet-works/ip-header-2.png | The next three fields in the IP header are the Identification, Flags and Fragment Offset. | 2400x824

Fragmentation is worth a word, because it's born of a simple mismatch: different links allow different maximum packet sizes, so a router that receives a packet too big for the next hop may chop it into pieces, which the destination then reassembles from the identification and offset fields. It works, but everyone hates it - a lost fragment sinks the whole packet - so modern systems mostly negotiate a size that survives the whole path and avoid fragmenting at all.

::fig /diagrams/how-the-internet-works/frag.png | Fragmentation |

Then comes one of my favorite fields in all of networking: the *Time To Live*, or TTL. It's a counter, usually starting at 64 or 128, and every router that forwards the packet subtracts one. When it hits zero, the packet is destroyed. This exists for one reason: networks can contain loops, and without a TTL a misdirected packet would circle forever, multiplying until the network choked. The TTL is a fuse - every packet on the internet is born with a death sentence, just in case. (It's also how the `traceroute` tool works: send packets with TTL 1, 2, 3... and each router along the path tattles on itself by sending back the "your packet died here" notice.)

::fig /diagrams/how-the-internet-works/ttl.png | Time To Live: every router subtracts one |

::fig /diagrams/how-the-internet-works/loop.png | Without TTL: a misdirected packet circles forever |

::fig /diagrams/how-the-internet-works/traceroute.png | Traceroute: weaponized TTL |

After the checksum - yes, even IP packets {{error-correction|check their own integrity}} - we finally reach the two fields that started this whole adventure: the source and destination {{ip-address|IP addresses}}, 32 bits each.

## The journey of a packet

Now the packet is complete, and the router has it. What does the router actually *do*?

Conceptually, almost nothing: it looks at the destination IP, consults its *forwarding table* - a list of "addresses in this range go out that port" - and sends the packet on its way to the next router, which does the same thing again. And again. A packet crossing the internet might hop through fifteen or twenty routers, each one knowing nothing about your message, your application, or even where the packet started - just "which way is roughly towards this address?"

::fig /diagrams/how-the-internet-works/hops.png | Fifteen to twenty routers, each knowing almost nothing |

::fig /diagrams/how-the-internet-works/fwdtable.png | A forwarding table |

This is the deepest design decision in the internet, and it's easy to miss how weird it is. There is no connection, no reserved path, no circuit. Your request to a server is broken into independent packets, each one routed on its own merits, possibly along different paths, possibly arriving out of order or not at all. The routers in the middle store *no state* about your conversation. The intelligence - retransmitting what's lost, reordering what arrived scrambled - lives entirely at the endpoints, in TCP on your machine and the server's.

::fig /diagrams/how-the-internet-works/packetswitch.png | No connection, no reserved path, just packets |

::fig /diagrams/how-the-internet-works/outoforder.png | Scrambled arrival, fixed at the edge |

::fig /diagrams/how-the-internet-works/stateless.png | The middle is dumb, fast, and stateless |

The internet's architects called this the end-to-end principle, and it's why the network scales: the middle is dumb, fast, and stateless, so anyone can join it and anyone can build on it. It's the postal service, not the telephone network. Nobody in the sorting office knows or cares what your letters say.

::fig /diagrams/how-the-internet-works/endtoend.png | The end-to-end principle |

## Where the addresses come from

Two questions remain. How does your computer know the destination's IP address? And how does the whole world agree on these ranges in the forwarding tables?

The first is DNS - the Domain Name System. When you type `makingsoftware.com`, your computer asks a DNS resolver to translate the name into an IP address, and the resolver walks a global hierarchy: ask a root server who handles `.com`, ask that server who handles `makingsoftware.com`, ask *that* server for the address. It's one of the largest distributed databases on Earth, and it works mostly because everybody caches aggressively - your laptop, your router, your ISP all remember recent answers, so the root servers aren't pounded into dust.

::fig /diagrams/how-the-internet-works/dnstree.png | DNS: walking the hierarchy |

::fig /diagrams/how-the-internet-works/dnsresolve.png | The resolver's conversation |

::fig /diagrams/how-the-internet-works/dnscache.png | Why the root servers survive: everybody caches |

The second is BGP, the Border Gateway Protocol, which is how the internet's thousands of independently-owned networks - ISPs, universities, cloud providers, each an "autonomous system" - tell each other which address ranges they can reach. BGP is, charitably, held together with trust and string: networks simply *announce* "I can reach these addresses", and everyone believes them. When someone announces the wrong thing - by accident, or on purpose - large chunks of the internet's traffic cheerfully routes itself into a hole. This happens several times a year. We simply live like this.

::fig /diagrams/how-the-internet-works/bgp.png | BGP: networks shouting what they can reach |

::fig /diagrams/how-the-internet-works/bgphijack.png | When someone announces the wrong thing |

## The physical truth

It's easy to talk about "the cloud" as if packets float through the ether, so let's end with the gloriously physical reality. When your packet leaves your router, it travels over copper or fiber to your ISP, through their network to an exchange point where networks meet, and then - if it's crossing an ocean - into an undersea fiber-optic cable thinner than a garden hose, pulsing with laser light, lying on the seabed with sharks occasionally biting it. There are about six hundred of these cables, and they carry essentially all intercontinental internet traffic. The "cloud" is a shed full of computers at the end of a wet rope.

::fig /diagrams/how-the-internet-works/cables.png | About 600 submarine cables carry intercontinental traffic |

::fig /diagrams/how-the-internet-works/cableanatomy.png | Thinner than a garden hose, pulsing with laser light |

And the whole thing - preamble to packet to hop to cable to reply - completes in a few tens of milliseconds. Your request to a server on another continent returns before you've noticed you were waiting.

::fig /diagrams/how-the-internet-works/latency.png | The whole round trip, before you notice waiting |

People sometimes ask why the internet was built this way: packet-switched, decentralized, no one in charge. The honest answer is that those weren't features added for robustness - they're the reason it survived at all. A network with no center has no center to break, no center to own, and no center to stop you from building something nobody planned for. Like the web. But that's a story for [another chapter](/chapters/what-is-a-browser).

::fig /diagrams/how-the-internet-works/nocenter.png | A network with no center has no center to break |
