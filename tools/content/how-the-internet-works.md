<!-- chunk 524.8cb109057b38b847.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /networking-and-the-web/how-the-internet-works/hero.png | The DNS lookup process | 2400x1136

It is easy to think of the internet as a big amorphous blob of computers connected together. Look at how information is transferred at the lowest level, though, and there is an insane amount of infrastructure required to make it happen. Not just the physical cables and relays, but all the ingenious {{protocol|protocols}} that make sure your data gets to the right place and in the right order. The internet literally couldn't work without a bunch of people making smart decisions decades ago.

---

If you have not read the chapter on [sending and receiving data](/chapters/sending-and-receiving-data) you might want to give it a once over. We are going to pick up where that chapter left off. From the voltage on a cable to the routing tables that decide which ocean a packet crosses, the rest of this chapter is about the protocols and systems that transmit the data around the world.

## The OSI model

In the previous [chapter](/chapters/sending-and-receiving-data) we learned about how the Ethernet and WiFi protocols send data around a network. The process of converting {{packet|packets}} of data into electric signals and vice versa is the lowest layer of something called the Open Systems Interconnection (OSI) model. The model describes how the internet works by splitting it into layers. The process of encoding and decoding electric signals into data with Manchester coding and {{qam|Quadrature Amplitude Modulation (QAM)}} are considered the physical layer. The Ethernet and 802.11 framing protocols that package that data for a multi-point network are one layer higher in the data link layer. That's how the OSI model works - there are seven layers and each technology builds, and depends, upon the layer below it. It's not a perfect conceptual model but it is a useful and ubiquitous one. 1. Physical layer - Encoding and decoding data packets into signals. 2. Data link layer - Communications protocols between devices on the same network. 3. Network layer - Routing of data between networks. 4. Transport layer - Data transfer between different hosts. 5. Session layer - Manages connection between devices. 6. Presentation layer - Preparing data for consumption. 7. Application layer - Communicating with an application.

::fig /networking-and-the-web/how-the-internet-works/osi-model.png | The OSI model is a conceptual model that describes how data is transferred between devices. | 2400x1344

You can think of this as a stack of nested protocols, where each layer wraps the data in a protocol that has the information it needs to do its job. An Ethernet frame wraps an IP packet, which wraps a TCP packet, which wraps an encrypted {{http|HTTP}} message, and so on down to the wire. Each wrapper adds a header that its own layer reads and the layers above never look at.

::fig /diagrams/how-the-internet-works/encap.png | Encapsulation |

### Internet protocol

The internet is literally that - an interconnected series of networks. We can imagine a simplified version where we have a series of local ethernet networks scattered around my home country of South Africa (this is also an opportunity for me to teach you about the geography of South Africa). Imagine we have two local ethernet networks in Cape Town and Joburg, with each computer on the network connected to a single switch.

::fig /networking-and-the-web/how-the-internet-works/sa-internet-1.png | A map of South Africa with two local ethernet networks in Cape Town and Joburg. | 2400x1344

We also have a bunch of computers in Port Elizabeth, Durban and Bloemfontein and all these computers are linked together in a point-to-point network. We could send a message from our network in Joburg to the computers in Durban and Bloemfontein quite easily, because they are directly connected. A message to Cape Town needs a route out of the network and across somebody else's.

::fig /networking-and-the-web/how-the-internet-works/sa-internet-2.png | A map of South Africa with two local ethernet networks in Cape Town and Joburg. | 2400x1344

When we send an ethernet frame, we specify the destination {{mac-address|MAC address}} of the computer we want to receive that message. If our computer in Joburg sends a frame to the MAC address of a computer in Cape Town, the frame will not leave the local network. That address does not match any machine on it, so nothing answers and nothing forwards.

::fig /networking-and-the-web/how-the-internet-works/routing-1.png | Because the MAC address of computer B doesn't match any of the local addresses it won't leave the network. | 2400x1524

So we need a way for the network node in Joburg to forward that frame using its point to point link to the other cities. The problem is that the Point-to-Point Protocol (PPP) doesn't use MAC addresses in the same way as Ethernet, so the frame would just get lost. We need a way of routing this message across this large point-to-point network to find computer B in Cape Town. The solution is a different type of address that is unique to each computer on this large network. This address needs to encode some information about where this computer is and how this message should be routed. This is what an {{ip-address|Internet Protocol (IP) address}} is - a way to send messages between interconnected networks.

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

But we can dig into this routing process in a bit more detail. Remember our computer A is on a local Ethernet network, so when it sends out a message the Ethernet frame needs a destination MAC address. We can't use the MAC address of computer B because it's not on our local network and the router won't know where to route it locally.

What we really need is the MAC address of the router, so the frame can be addressed to something that will route it out. Check the network settings on your computer, though, and you will find that you only have the IP address of the router on your local network. To get the MAC address, we can send out a special type of message using the Address Resolution Protocol (ARP) which basically broadcasts out to the whole network to say "if you own this IP, send back your MAC".

::fig /networking-and-the-web/how-the-internet-works/arp-request.png | A computer sends an ARP request to the network to find the MAC address of a specific IP address. | 2400x978

Computer A sends out an ARP frame inside an Ethernet frame, which every computer on the network receives. Any computer with that IP address then answers with another ARP frame containing the MAC address it was asked for. The whole exchange is a broadcast, which is why it stays inside one network and never crosses a router. It is also why the first packet to a new machine on a local network is always slower than the second.

::fig /diagrams/how-the-internet-works/arpseq.png | ARP request and reply |

::fig /networking-and-the-web/how-the-internet-works/arp-response.png | A computer responds to the ARP request with an ARP response containing the MAC address of the computer. | 2400x978

Now we have the MAC address of the router we can send our IP packet as the payload of an Ethernet frame, to the router for forwarding. The Ether Type will be `0800` which indicates that the payload is an IP packet - in turn the IP header has a protocol field which indicates what type its payload is. You see, it's protocols all the way down and we call this {{encapsulation|encapsulation}}.

We have a bunch of critical information in the IP header. The first is the version, which in our case is IPv4, so that any computer reading this knows how many bits the address will have. Next, we have the length of the header which we need to specify because some of the options in the header are variable length, so we need to know when the payload will start. In practice, these options are seldom used so the header length is usually 5, which means 5 32-bit words.

::fig /diagrams/how-the-internet-works/ipheader.png | The IPv4 header |

::fig /networking-and-the-web/how-the-internet-works/ip-header-1.png | The first 4 fields in the IP header are the version, header length, Type of Service and Total Length. | 2400x824

Next up is the Type of Service field which is used by routers to prioritize packets. Again, this is not typically used except for routers communicating with each other to update their forwarding tables where that traffic is prioritized. The next few fields, Total Length, Identification, Flags, and Fragment Offset, are all used to deal with fragmented packets that have been split up and sent in a different order.

::fig /networking-and-the-web/how-the-internet-works/ip-header-2.png | The next three fields in the IP header are the Identification, Flags and Fragment Offset. | 2400x824

Fragmentation is worth a word, because it is born of a simple mismatch. Different links allow different maximum packet sizes, so a router that receives a packet too big for the next hop may chop it into pieces, which the destination reassembles from the identification and offset fields. It works, but everyone hates it - a lost fragment sinks the whole packet - so modern systems mostly negotiate a size that survives the whole path and avoid fragmenting at all.

::fig /diagrams/how-the-internet-works/frag.png | Fragmentation |

Then comes one of my favorite fields in all of networking: the Time To Live, or TTL. It's a counter, usually starting at 64 or 128, and every router that forwards the packet subtracts one. When it hits zero, the packet is destroyed. This exists for one reason: networks can contain loops, and without a TTL a misdirected packet would circle forever, multiplying until the network choked. The TTL is a fuse - every packet on the internet is born with a death sentence, just in case. (It's also how the `traceroute` tool works: send packets with TTL 1, 2, 3... and each router along the path tattles on itself by sending back the "your packet died here" notice.) The checksum comes next, which even IP packets use to {{error-correction|check their own integrity}}. After that we reach the two fields that started this whole adventure. Those are the source and destination {{ip-address|IP addresses}}, 32 bits each.

::fig /diagrams/how-the-internet-works/ttl.png | Time To Live: every router subtracts one |

::fig /diagrams/how-the-internet-works/loop.png | Without TTL: a misdirected packet circles forever |

::fig /diagrams/how-the-internet-works/traceroute.png | Traceroute: weaponized TTL |

The model that most people learn first is the seven-layer OSI model, and the model the internet actually uses is a four-layer one that grew up alongside it. The internet's version is worth knowing because it is the one that matches the packets, and the difference between the two explains why engineers talk about layer two and layer three without ever mentioning the other five.

At the bottom is the link layer, which is one hop: Ethernet on a cable, Wi-Fi on a radio, a fibre run between two routers. Above it is the internet layer, which is where IP lives and where an address means a machine rather than a port. Above that is the transport layer, which is where TCP and UDP live and where a port number decides which program on the machine gets the data. At the top is the application layer, which is HTTP, DNS, SMTP and everything else that a person would recognise as a thing the internet does.

The reason the layers matter is that each one has a contract with the one above it, and the contract hides a fact that would otherwise be fatal to the design. The internet layer promises to deliver a packet to an address, and it makes no promise about order or arrival. The transport layer promises an ordered stream of bytes, and it keeps that promise by retransmitting, reordering and acknowledging. The application layer gets a reliable stream and never has to know that the thing underneath is a network that loses packets.

An IP address is thirty-two bits in version four, written as four numbers between zero and two hundred and fifty-five, and it is really two things at once. The first part is the network and the second part is the host, and the split is decided by a subnet mask rather than by anything in the address itself. A mask of two hundred and fifty-five dot two hundred and fifty-five dot two hundred and fifty-five dot zero says the first twenty-four bits are the network. That is why the same address can mean a different machine depending on the mask beside it.

That split is what makes routing possible at all. A router does not need to know where every machine on the internet is. It needs to know which direction leads to a network, and there are far fewer networks than machines. A routing table is a list of networks and next hops, and a packet is forwarded to the most specific entry that matches its destination. The whole of the internet's scalability comes from that one idea, which is that addresses are hierarchical and routing decisions are made on prefixes.

Address exhaustion is the reason version six exists, and the reason it took twenty years to arrive is that version four was extended instead of replaced. Network address translation lets a whole household share one public address by rewriting the source address and port on the way out and remembering the mapping on the way back. It works, and it breaks the original end-to-end promise, which is why a peer-to-peer connection needs a hole punched through it and why a server behind a home router cannot be reached without help.

Dynamic addressing is the other extension, and it is why a laptop gets an address the moment it joins a network. A DHCP server hands out an address, a mask, a gateway and a DNS server, with a lease that expires, and the client renews it. That is why an address is not a property of a machine in practice, and why a service that binds to an address will break the first time the lease changes.

Domain names exist because people cannot remember addresses, and the resolution path is one of the most elegant pieces of the whole system. A resolver asks a root server, which knows nothing about any particular name and only knows who runs each top-level domain. The root refers the resolver to the server for that domain, which refers it again to the server that hosts the name, which returns the address. Every step is a delegation, and the whole tree is distributed because nobody could own it centrally.

Caching is what makes that path bearable. The answer comes with a time to live, and the resolver keeps it until the time is up, so the second lookup of a name is a local memory read rather than a network round trip. The cost is staleness, which is why moving a service to a new address is a matter of lowering the time to live a day in advance rather than changing the record and hoping.

Between networks sits the protocol that makes the internet one network rather than thousands. The border gateway protocol is how autonomous systems tell each other which addresses they can reach, and it is a routing protocol built on trust rather than on measurement. An autonomous system announces a prefix, its neighbours believe it, and the announcement propagates. That is why a misconfiguration can take a large part of the internet offline, and why a hijacked prefix is one of the few attacks that can be seen from space.

Physical interconnection is where the money is. Networks meet at internet exchange points, where a hundred carriers put a switch in one building and agree to exchange traffic without charge, and they buy transit from larger networks where no such agreement exists. The path a packet takes is therefore a commercial path as much as a technical one, and a routing change that looks arbitrary is usually a settlement that changed.

Transmission control protocol is the layer that turns an unreliable network into a reliable stream, and its congestion control is the part that keeps the internet from collapsing. The sender starts with a small window, doubles it every round trip until a packet is lost, then halves it and grows again. That sawtooth is what shares the bandwidth between everyone, and it is why a download speeds up when another finishes.

The handshake is three messages, which is one round trip before any data moves, and the encryption handshake adds another. That is why a cold connection takes two round trips before the first byte of a page arrives, and why keeping a connection alive is worth so much. It is also why the newest protocols spend their design effort on removing round trips rather than on raw speed, since latency rather than bandwidth is what a person feels.

The transport protocol that carries most video now is the one that does not do any of that. UDP sends a datagram and forgets it, which is the right choice for a live call where a late packet is worse than a missing one. QUIC rebuilds reliability and encryption on top of UDP in user space, so it can be improved without changing the operating system, and it is what HTTP/3 runs on.

An internet protocol packet has a maximum size, and the limit comes from the link layer rather than from the design. Ethernet carries fifteen hundred bytes of payload, so a packet larger than that has to be fragmented or refused, and the refusal is signalled by an ICMP message that says the packet was too big. A path that includes one link with a smaller limit is why path MTU discovery exists. It is also why a tunnel that hides that message produces the classic symptom of a connection that works for small requests and hangs on large ones.

Latency is not one number. There is the time for a signal to travel the fibre, which is about five microseconds per kilometre, and there is the time spent queued in routers, which is where the variance comes from. A packet crossing an ocean spends about fifty milliseconds in flight and the rest of its journey in queues. That is why a satellite link feels different from a fibre link even at the same bandwidth, and why bufferbloat, a router with a large queue, can make a fast connection feel slow.

Content delivery is the industry's answer to distance. A large site puts copies of its content in hundreds of locations and uses anycast or DNS to send each user to the nearest one, so the packet travels a few hundred kilometres rather than a few thousand. The internet did not get faster for the user; the content moved closer. That is also why a site can be fast in one country and slow in another for reasons that have nothing to do with its servers.

The routing table on a real router is the clearest evidence that the internet is a set of agreements rather than a machine. A core router carries close to a million prefixes, each one a network and a next hop, and the table is not computed from a map of the world. It is assembled from what neighbouring networks have said, filtered by policy, and ranked by how specific the prefix is. A default route catches everything else and sends it to whoever sold you transit.

Peering is the part of that system that decides how far a packet travels. Two networks that exchange a lot of traffic will connect directly, because it is cheaper for both of them than paying a third party to carry it. Two networks that do not will pay one that does. The result is a topology that nobody designed, that changes daily, and that is close to optimal for the traffic that actually exists rather than for the traffic someone imagined.

Measurement is the other half of understanding a path. Traceroute works by sending packets with a small time to live and waiting for the router that drops them to complain, which reveals one hop at a time. That is a clever abuse of the error message in the protocol, and it is also why traceroute output can be misleading, since a router is free to rate limit the complaints or to route them differently from the data.

Congestion control deserves one more paragraph because it is the part of the internet that most people have never heard of and that keeps it working. Every sender is guessing how much capacity is available, and the guess is corrected by loss. When everyone does that, the network shares itself roughly fairly, and a single aggressive sender is punished by the same mechanism. The whole thing is a control system with a feedback loop measured in round trips, and it is why a video call degrades when a large download starts rather than simply stopping.

The last thing to say is that the internet is not a cloud. It is a set of physical buildings, cables and agreements, and every one of them can fail. A cut cable off the coast of Egypt slows traffic between Europe and Asia. A fire in a building in Virginia takes a large slice of the web offline. Understanding that is the difference between treating the network as magic and treating it as infrastructure, which is the first step to designing software that behaves sensibly when part of it is missing.

Address allocation is worth one more paragraph because it explains a lot of what looks arbitrary. The original split gave large blocks to institutions that asked early, which is why a university can own more addresses than a country. The current system hands out blocks of decreasing size from regional registries, and a network that can justify a block gets it. The consequence is that the address space is not a map of the world and never was, which is why a company's address says nothing about where its servers are.

Encryption sits between the transport layer and the application, and it is the reason a public network can carry private traffic. The handshake proves the server's identity with a certificate signed by someone the client already trusts, agrees a shared secret, and derives keys for the conversation. Everything after that is encrypted, including the request line and the host name, which is why an observer on the path can see that you connected to an address but not what you asked for.

The certificate system is the part of that design that gets the most criticism, and it deserves a paragraph of its own. Trust is delegated to a few hundred organisations, and any one of them can issue a certificate for any name if it is careless. That is a single point of failure by design, chosen because the alternative is a trust model where every client keeps its own list. The web has been trying to narrow that hole for a decade, and the effort has produced transparency logs rather than a replacement.

Domain name security is the same story in a different layer. A lookup is unauthenticated by default, which means an attacker on the path can answer before the real server does. DNSSEC signs the answers, and it is deployed unevenly because it makes every zone operator responsible for key management. The result is a system that is secure where it is convenient and insecure where it is not, which is a fair description of a lot of the internet.

The practical lesson for anyone writing software is that the network is not reliable at any layer, and every layer has its own way of hiding that. A request can fail because a cable is cut, because a router dropped it, because a server refused it or because a name resolved to the wrong address. Knowing which layer to blame is most of the debugging, and the tools that show you the path are worth learning before you need them.

The last mile deserves a mention because it is where most of the frustration lives. A fibre backbone moves a terabit a second between cities, and the connection into a house is often the slowest and least reliable part of the path. Copper telephone lines, coaxial cable and mobile radio all share a medium with other users. That is why a connection slows at eight in the evening when the neighbourhood is streaming, and why the number a provider advertises is a peak rather than a promise.

Wireless adds the complication that the medium is shared by everything in range. A microwave, a baby monitor and a neighbour's router all occupy the same spectrum, and the protocol spends much of its effort on deciding who talks when rather than on moving data. That is why a connection can show full bars and still be slow, and why the advice to move closer to the router is real advice rather than a support script.

The overall shape is a hierarchy of networks that each solve one problem and hand the rest upward. The cable moves symbols, the link moves frames, the network moves packets between networks, the transport makes a stream reliable, and the application decides what the stream means. Each layer can be replaced without the others noticing, which is why the internet has absorbed fibre, mobile radio and satellite without changing what a web page is.

That is the honest answer to how the internet works. It is not one system but a set of agreements, each one small enough that a person can hold it in their head, and the whole is held together by the fact that everyone benefits from speaking the same protocol. The cables are impressive and the protocols are clever, and the thing that actually makes it work is that a few thousand organisations have agreed to keep talking to each other.

## The journey of a packet

Now the packet is complete, and the router has it. The router's job is the next thing to understand, and it is far smaller than the job of building the packet. A router does one thing, and it does it millions of times a second, which is why the hardware inside one is a very fast memory and very little else.

Conceptually, almost nothing. It looks at the destination IP, consults its forwarding table, which is a list of rules saying that addresses in a given range go out a given port, and sends the packet to the next router. That router then does exactly the same thing. And again. A packet crossing the internet might hop through fifteen or twenty routers, each one knowing nothing about your message, your application, or even where the packet started - just "which way is roughly towards this address?"

::fig /diagrams/how-the-internet-works/hops.png | Fifteen to twenty routers, each knowing almost nothing |

::fig /diagrams/how-the-internet-works/fwdtable.png | A forwarding table |

This is the deepest design decision in the internet, and it's easy to miss how weird it is. There is no connection, no reserved path, no circuit. Your request to a server is broken into independent packets, each one routed on its own merits, possibly along different paths, possibly arriving out of order or not at all. The routers in the middle store no state about your conversation. The intelligence - retransmitting what's lost, reordering what arrived scrambled - lives entirely at the endpoints, in TCP on your machine and the server's. The internet's architects called this the end-to-end principle, and it's why the network scales: the middle is dumb, fast, and stateless, so anyone can join it and anyone can build on it. It's the postal service, not the telephone network. Nobody in the sorting office knows or cares what your letters say.

::fig /diagrams/how-the-internet-works/packetswitch.png | No connection, no reserved path, just packets |

::fig /diagrams/how-the-internet-works/outoforder.png | Scrambled arrival, fixed at the edge |

::fig /diagrams/how-the-internet-works/stateless.png | The middle is dumb, fast, and stateless |

::fig /diagrams/how-the-internet-works/endtoend.png | The end-to-end principle |

## Where the addresses come from

Two things remain to explain. The first is how your computer knows the destination's IP address in the first place. The second is how the whole world agrees on the ranges in those forwarding tables, given that nobody is in charge of it. Both answers are older than the web and neither has been replaced.

The first is DNS - the Domain Name System. When you type `makingsoftware.com`, your computer asks a DNS resolver to translate the name into an IP address. The resolver walks a global hierarchy: it asks a root server who handles `.com`, asks that server who handles `makingsoftware.com`, and asks that server for the address. It's one of the largest distributed databases on Earth, and it works mostly because everybody caches aggressively - your laptop, your router, your ISP all remember recent answers, so the root servers aren't pounded into dust.

::fig /diagrams/how-the-internet-works/dnstree.png | DNS: walking the hierarchy |

::fig /diagrams/how-the-internet-works/dnsresolve.png | The resolver's conversation |

::fig /diagrams/how-the-internet-works/dnscache.png | Why the root servers survive: everybody caches |

The second is BGP, the Border Gateway Protocol, which is how the internet's thousands of independently-owned networks - ISPs, universities, cloud providers, each an "autonomous system" - tell each other which address ranges they can reach. BGP is, charitably, held together with trust and string: networks simply announce "I can reach these addresses", and everyone believes them. When someone announces the wrong thing - by accident, or on purpose - large chunks of the internet's traffic cheerfully routes itself into a hole. This happens several times a year. We simply live like this.

::fig /diagrams/how-the-internet-works/bgp.png | BGP: networks shouting what they can reach |

::fig /diagrams/how-the-internet-works/bgphijack.png | When someone announces the wrong thing |

It's easy to talk about "the cloud" as if packets float through the ether, so we can end with the gloriously physical reality. When your packet leaves your router, it travels over copper or fiber to your ISP, and through their network to an exchange point where networks meet. Then, if it is crossing an ocean, it goes into an undersea fiber-optic cable thinner than a garden hose, pulsing with laser light, lying on the seabed with sharks occasionally biting it. There are about six hundred of these cables, and they carry essentially all intercontinental internet traffic. The "cloud" is a shed full of computers at the end of a wet rope. And the whole thing - preamble to packet to hop to cable to reply - completes in a few tens of milliseconds. Your request to a server on another continent returns before you've noticed you were waiting.

::fig /diagrams/how-the-internet-works/cables.png | About 600 submarine cables carry intercontinental traffic |

::fig /diagrams/how-the-internet-works/cableanatomy.png | Thinner than a garden hose, pulsing with laser light |

::fig /diagrams/how-the-internet-works/latency.png | The whole round trip, before you notice waiting |

People sometimes ask why the internet was built this way: packet-switched, decentralized, no one in charge. The honest answer is that those weren't features added for robustness - they're the reason it survived at all. A network with no center has no center to break, no center to own, and no center to stop you from building something nobody planned for. Like the web. But that's a story for [another chapter](/chapters/what-is-a-browser).

::fig /diagrams/how-the-internet-works/nocenter.png | A network with no center has no center to break |
