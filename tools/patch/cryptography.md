@@ shifting every letter 
::dg caesar | The Caesar cipher: shift every letter by the key |

@@ only 25 possible keys, so you can break it by just trying them all
::dg bruteforce25 | Only 25 keys: try them all |

@@ Letters don't appear in text with anywhere near the same frequency
::dg freq | Frequency analysis: letters are not equally common |

@@ an input letter would never be substituted with itself
::dg enigma | Enigma's fatal flaw: a letter never becomes itself |

@@ known as {{kerckhoffs-principle|Kerckhoffs'
::dg kerckhoffs | Kerckhoffs' principle: the secret is the key, not the machine |

@@ If you XOR your plaintext with a key
::dg xor | XOR: the reversible mixer |

@@ generate a completely random key that's as long as your message
::dg otp | The one-time pad: perfect secrecy, impractical key |

@@ you use the same key on two different plaintexts
::dg reuse | Reuse the pad and the messages unzip themselves |

@@ chops your data into 16-byte blocks and scrambles each
::dg aesblock | AES: a block cipher working on 16 bytes at a time |

@@ each round does a few simple things - substitute
::dg aesrounds | Scrambling happens over rounds of simple steps |

@@ encrypt it with AES in ECB mode, and look at the result
::dg ecb | ECB mode: identical blocks get identical ciphertext |

@@ In **CBC** (cipher block chaining), each plaintex
::dg cbc | CBC: each block depends on the one before |

@@ **counter mode** (CTR), which turns the block cipher into something
::dg ctr | Counter mode: the cipher becomes a keystream |

@@ doesn't stop someone changing it
::dg tamper | Encryption hides a message - it doesn't protect it |

@@ what happens when you open your banking app
::dg keyproblem | The key problem: strangers on an open line |

@@ the mental model I find most helpful is a padlock
::dg padlock | The padlock model of public-key crypto |

@@ you can understand it with paint
::dg paint | Diffie-Hellman, with paint |

@@ getting `a` out of `g^a mod p` is the **discrete logarit
::dg discretelog | The one-way door: modular exponentiation |

@@ Multiplying two large primes together is t
::dg rsafactor | RSA's trapdoor: factoring is hard |

@@ RSA is much slower than AES, and it can only encrypt data shorter than the key
::dg hybrid | In practice: public keys carry the symmetric key |

@@ One letter changes, and the two hashes look nothing alike
::dg hashprops | The avalanche effect: one letter changes half the bits |

@@ To sign a document, you hash it, and then you encrypt the h
::dg signverify | Digital signatures: the padlock, reversed |

@@ A certificate is a small file that says
::dg cert | Certificates: a chain of vouching |

@@ This is **TLS**, Transport Layer Security
::dg tls | TLS: every tool in the chapter, in under a second |

@@ Because the Diffie-Hellman secrets are created fresh for every
::dg forward | Forward secrecy: yesterday's key is already gone |

@@ In 1994, Peter Shor showed that a large enough *quantum computer*
::dg quantum | The quantum question, and "harvest now, decrypt later" |
