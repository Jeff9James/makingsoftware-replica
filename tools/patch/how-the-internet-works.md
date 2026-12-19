@@ every packet on the internet is born with a death sentence, just in case
::dg ttl | Time To Live: every router subtracts one |

::dg loop | Without TTL: a misdirected packet circles forever |

@@ each router along the path tattles on itself by sending back the "your packet died here" notice
::dg traceroute | Traceroute: weaponized TTL |

@@ just "which way is roughly towards this address?"
::dg hops | Fifteen to twenty routers, each knowing almost nothing |

@@ possibly arriving out of order or not at all
::dg packetswitch | No connection, no reserved path, just packets |

::dg outoforder | Scrambled arrival, fixed at the edge |

@@ The routers in the middle store no state about your conversation
::dg stateless | The middle is dumb, fast, and stateless |

@@ Nobody in the sorting office knows or cares what your letters say
::dg endtoend | The end-to-end principle |

@@ so the root servers aren't pounded into dust
::dg dnstree | DNS: walking the hierarchy |

::dg dnsresolve | The resolver's conversation |

::dg dnscache | Why the root servers survive: everybody caches |

@@ large chunks of the internet's traffic cheerfully routes itself into a hole
::dg bgp | BGP: networks shouting what they can reach |

::dg bgphijack | When someone announces the wrong thing |

@@ lying on the seabed with sharks occasionally biting it
::dg cables | About 600 submarine cables carry intercontinental traffic |

::dg cableanatomy | Thinner than a garden hose, pulsing with laser light |

@@ before you've noticed you were waiting
::dg latency | The whole round trip, before you notice waiting |

@@ no center to stop you from building something nobody planned for
::dg nocenter | A network with no center has no center to break |

@@ You can think of this as a stack of nested protocols, where each layer wraps
::dg encap | Encapsulation |
@@ There are two standards for IP addresses
::dg v4v6 | IPv4 and IPv6 address space |
@@ That `/16` is a network prefix
::dg ipbits | An IPv4 address and its prefix |
@@ Computer A sends out an ARP frame
::dg arpseq | ARP request and reply |
@@ We have a bunch of critical information in the IP header.
::dg ipheader | The IPv4 header |
@@ Fragmentation is worth a word
::dg frag | Fragmentation |
@@ Conceptually, almost nothing
::dg fwdtable | A forwarding table |
