<!-- chunk 7849.51b421c962115d80.js -->
::banner Unofficial completion. Parts of this chapter quote the publicly visible preview of Dan Hollick’s chapter. The rest was written by Instinct for Jeff, in his style.

::fig /data-and-compression/cryptography/hero.png | AES encryption process diagram. | 2400x1228

Cryptography is the practice of encoding information in such a way that it can only be decoded by an intended recipient, disguising the message to others. So much of what we do online these days just wouldn't be possible without it - allowing us to have at least a modicum of privacy and security when we're using the internet.

---

### What is cryptography?

To get some terminology out of the way, we refer to the message we want to protect as the {{plaintext|plaintext}} and the scrambled version as the {{ciphertext|ciphertext}}. The algorithm that converts between the two is a {{cipher|cipher}}, and the secret ingredient the cipher needs to do its job is the {{encryption-key|key}}.

The classic example is the Caesar cipher, supposedly used by Julius himself, where you encrypt a message by shifting every letter a fixed number of places down the alphabet. Shift by 3 and "HELLO" becomes "KHOOR" and to decrypt it, the recipient just shifts back by 3. The cipher here is "shift the alphabet" and the key is the number 3.

::fig /diagrams/cryptography/caesar.png | The Caesar cipher: shift every letter by the key |

::fig /data-and-compression/cryptography/intro-01.png | A Caesar cipher is a simple letter offset. | 2400x828

The obvious problem is that there are only 25 possible keys, so you can break it by just trying them all. We can do much better with a substitution cipher, where instead of shifting the alphabet we scramble it, mapping each letter to some other random letter. Now there are around 400 septillion possible alphabets and trying them all is out of the question, even for a computer.

::fig /diagrams/cryptography/bruteforce25.png | Only 25 keys: try them all |

::fig /data-and-compression/cryptography/intro-02.png | A random substitution cipher. | 2400x776

Unfortunately, there's a shortcut. Letters don't appear in text with anywhere near the same frequency - in English, E makes up about 13% of all letters while Z barely registers. So if you tally up the symbols in a long enough sample of ciphertext, the most common one is probably an E, the next is probably a T, and before long the message reveals itself.

::fig /diagrams/cryptography/freq.png | Frequency analysis: letters are not equally common |

::fig /data-and-compression/cryptography/intro-03.png | The frequency of letters, bigrams and trigrams in English. | 2400x1524

This technique is called {{frequency-analysis|frequency analysis}}, described by the Arab mathematician Al-Kindi in the 9th century, and it breaks every simple substitution cipher without needing to check any keys. The history of cryptography from that point on is basically an arms race between cipher makers and codebreakers. Ciphers got more elaborate - the Vigenère cipher used a keyword to shift each letter by a different amount, and held out for three centuries before someone noticed its patterns too.

::fig /data-and-compression/cryptography/intro-04.png | A reciprocal Vigenère cipher. | 2400x1256

The Enigma machine mechanized this idea with rotors that changed the substitution alphabet on every single keypress,
but the system contained a fatal flaw: an input letter would never be substituted with itself. This meant that eavesdroppers could look for repeated messages, like the word "weather-report" in German, and perform a type of frequency analysis to work out that day's rotor configuration.

::fig /diagrams/cryptography/enigma.png | Enigma's fatal flaw: a letter never becomes itself |

::fig /data-and-compression/cryptography/intro-05.png | Enigma machine wiring diagram. | 2400x1308

Polish mathematicians actually figured this out before the war (you could just buy them) but as the Germans made the machines more complex it became impractical to crack by hand. Eventually Alan Turing and a team at Bletchley Park could reliably break the changing codes every day using a giant electromechanical machine that would test thousands of settings per second, eliminating impossible combinations until the correct daily key was found.

All of this proves the single most important idea in cryptography, known as {{kerckhoffs-principle|Kerckhoffs' principle}}: a cryptographic system should remain secure even if everything about it, except the key, is public knowledge. If your security depends on the enemy not knowing how your cipher works, you basically have no security. Methods can leak, machines can get captured, people can defect, and so all of the secrecy has to live in the key because it's the only part you can easily change.

::fig /diagrams/cryptography/kerckhoffs.png | Kerckhoffs' principle: the secret is the key, not the machine |

This is why modern encryption algorithms are published openly and picked apart by researchers for years before anyone trusts them. An algorithm that has survived decades of the world's best cryptographers trying to break it is a much safer bet than something proprietary and secret.

### XOR and the one-time pad

Modern cryptography doesn't work on letters, it works on [bits](/chapters/bits-bytes-and-binary), and its favorite tool is the humble {{xor|XOR}} operation which you might remember from the chapter on [boolean operations](/chapters/boolean-operations). XOR compares two {{bit|bits}} and outputs 1 if they are different and 0 if they are the same.

::fig /data-and-compression/cryptography/xor-01.png | An XOR operation. | 2400x826

XOR has a property that makes it perfect for encryption, it's reversible. If you XOR your plaintext with a key, you get scrambled ciphertext. XOR that ciphertext with the same key again and the key cancels itself out, handing you back the original plaintext. Encryption and decryption are the exact same operation.

::fig /diagrams/cryptography/xor.png | XOR: the reversible mixer |

::fig /data-and-compression/cryptography/xor-02.png | An XOR can be used as a simple encryption and decryption method. | 2400x826

This gives us the simplest cipher imaginable - generate a completely random key that's as long as your message and XOR them together. This is called a {{one-time-pad|one-time pad}}, and it's mathematically impossible to break because every bit of the key is random and so the ciphertext is also completely random noise. A given ciphertext could decrypt to literally any message of the same length depending on the key and nothing about the ciphertext tells you which.

::fig /diagrams/cryptography/otp.png | The one-time pad: perfect secrecy, impractical key |

Claude Shannon, who you may remember from the chapter on [entropy and compression](/chapters/entropy-and-compression), proved this formally in 1949, calling it perfect secrecy. So why aren't we all using one-time pads? Because the requirements are impractical. The key has to be truly random, as long as the message itself, and can never be reused.

If you use the same key on two different plaintexts, the ciphertexts they produce will have a property that can be used to read the plaintexts. If an attacker takes the two ciphers and XORs them together, the key that was used for both of them will be canceled out (anything XORed with itself is zero) leaving the two plaintexts XORed together.

::fig /diagrams/cryptography/reuse.png | Reuse the pad and the messages unzip themselves |

::fig /data-and-compression/cryptography/xor-03.png | Ciphers XORed with the same pad can be XORed against each other to reveal partial plaintexts. | 2400x826

This then becomes a frequency-analysis-style problem, where the attacker can unzip the messages from each other. This actually happened. Soviet intelligence reused pad pages after the Second World War and American codebreakers spent decades happily reading their cables. But the biggest issue is that both sides need the same pad, which means you need to deliver a key that's as long as the message over some secure channel. And if you have a secure channel for delivering something that big, there would be no need to obscure it anyway.

### Symmetric encryption

To solve part of the problem, we need something with a key of a sensible, fixed size that we can use to encrypt any amount of data. This is what modern {{symmetric-encryption|symmetric ciphers}} do, and the undisputed champion is {{aes|AES}} (Advanced Encryption Standard).

AES has a pleasingly democratic origin story. In 1997, the US standards body NIST held an open competition for a new encryption standard. All the entrants spent years attacking each other's designs in public, and the winner was an algorithm called Rijndael by two Belgian cryptographers, Joan Daemen and Vincent Rijmen. It became AES in 2001 and now runs inside effectively every phone, laptop, and server on Earth.

AES is a {{block-cipher|block cipher}}, which means it chops your data into 16-byte blocks and scrambles each block using a key of 128, 192, or 256 bits.

::fig /data-and-compression/cryptography/aes-01.png | AES splits the data into 16-byte blocks arranged in a grid. | 2400x694

The scrambling happens over a series of rounds, and each round does a few simple things. It substitutes {{byte|bytes}} for other bytes using a lookup table, shuffle the positions of bytes around, mix the columns of the block together, and fold in material derived from the key. Any single round would be easy to unpick, but AES runs 10 to 14 of them, and the layers compound.

::fig /data-and-compression/cryptography/aes-02.png | A single AES round consists of four different operations. | 2400x1228

There's one more thing you need to know about AES, and it's the part that trips up everyone who writes their own code: AES on its own only scrambles a single 16-byte block. A real message is much longer than that, so we need a rule for how to chain the blocks together. That rule is called the mode of operation, and picking the wrong one can quietly wreck everything.

## Modes of operation

A block cipher on its own is a machine for turning sixteen bytes into sixteen different bytes, given a key. That is not yet encryption, because real messages are longer than sixteen bytes and the way you chain the blocks together decides whether the scheme is secure or broken. The chaining rule is called a mode of operation, and the history of cryptography is littered with modes that looked reasonable and turned out to leak.

The naive answer is to encrypt each block independently, which is called electronic codebook mode. It fails immediately, because identical plaintext blocks produce identical ciphertext blocks. An image encrypted this way still shows the shape of the image, and a message with a repeated header shows the repetition. The mode leaks the structure of the plaintext without revealing a single byte of it, and that is enough for an attacker to learn something they should not.

::fig /diagrams/cryptography/ecb.png | ECB mode: identical blocks get identical ciphertext |

Cipher block chaining fixes that by mixing each ciphertext block into the next plaintext block before encrypting it. Every block then depends on all the blocks before it, so two identical plaintexts produce different ciphertexts, and changing one block scrambles everything after it. The cost is that the mode is sequential, because you cannot encrypt block fifty until block forty-nine is done, which makes it slow on hardware that would rather process everything in parallel.

::fig /diagrams/cryptography/cbc.png | CBC: each block depends on the one before |

Counter mode takes the opposite approach and turns the block cipher into a stream cipher. Instead of encrypting the plaintext, it encrypts a counter, producing a keystream that is XORed with the plaintext. The counter values are independent, so every block can be encrypted in parallel, and the mode needs no padding because the keystream can be truncated to any length. It also has a catastrophic failure mode, which is that reusing a counter value with the same key reuses the keystream, and two messages encrypted with the same keystream can be combined to cancel it out entirely.

::fig /diagrams/cryptography/ctr.png | Counter mode: the cipher becomes a keystream |

That failure is not theoretical. It is why nonce management is one of the most dangerous parts of any system that uses a stream cipher or a counter mode. It is also why modern libraries push you towards an authenticated mode with a nonce that is generated for you. A nonce is a number used once, and the security of the whole scheme rests on that promise being kept across every device, every restart and every key.

Padding is the other trap in the classical modes. Because a block cipher works on fixed-size blocks, the last block has to be filled out to a full block, and the standard way of doing that is a padding scheme that encodes how many bytes were added. A padding oracle attack does not break the cipher at all. It exploits the fact that a server behaves differently when the padding is wrong, and it uses that difference as a one-bit signal to decrypt the message one byte at a time.

::fig /diagrams/cryptography/tamper.png | Encryption hides a message, it does not protect it |

The modern answer to all of this is authenticated encryption, usually written as AEAD, which combines encryption with a message authentication code in one construction. AES-GCM and ChaCha20-Poly1305 are the two you will meet, and both produce a tag that the receiver checks before decrypting anything. If a single bit of the ciphertext, the nonce or the associated data has changed, the tag fails and the message is rejected. That property is what stops an attacker from flipping bits in transit, and it is why a modern protocol will not accept an unauthenticated cipher at all.

## Public keys

Symmetric encryption has one problem that no amount of cleverness fixes, which is that both sides need the same key before they can talk. If two people have never met, they have no safe way to agree on a key over a network that somebody else can read. That is the key problem, and solving it is what public key cryptography is for.

::fig /diagrams/cryptography/keyproblem.png | The key problem: strangers on an open line |

The idea is a pair of keys with a strange relationship. One is public and can be handed to anybody. The other is private and never leaves its owner. Anything encrypted with the public key can only be decrypted with the private key, and anything signed with the private key can be verified by anyone holding the public key. The pair is generated together, and the mathematics guarantees that knowing one does not give you the other.

::fig /diagrams/cryptography/padlock.png | The padlock model of public-key crypto |

Diffie-Hellman key exchange was the first practical answer, published in 1976, and it works by having both sides do a calculation that is easy in one direction and hard in the other. Each side picks a secret number, raises a public base to that power modulo a large prime, and sends the result. Each side then raises what it received to its own secret, and both arrive at the same shared value without either secret ever crossing the network.

::fig /diagrams/cryptography/paint.png | Diffie-Hellman, with paint |

The security rests on the discrete logarithm problem, which is the assumption that recovering the exponent from the result is computationally infeasible when the numbers are large enough. Modular exponentiation is cheap, because a computer can raise a number to a power modulo a 2048-bit prime in a fraction of a second. Going backwards is believed to require work that grows exponentially with the size of the prime, which is why the same problem that makes the exchange possible is also what makes it safe.

::fig /diagrams/cryptography/discretelog.png | The one-way door: modular exponentiation |

RSA, published a year later, takes a different route to the same destination. It builds a public and private pair from two large primes, and its security rests on the assumption that factoring the product of two large primes is hard. The public key is the product, the private key is derived from the factors, and anyone who could factor the public modulus could reconstruct the private key and read everything.

::fig /diagrams/cryptography/rsafactor.png | RSA's trapdoor: factoring is hard |

Both schemes are only as strong as their key sizes, and the sizes have moved a long way since the seventies. A 1024-bit RSA key is no longer acceptable, 2048 bits is the current floor, and 3072 is what people choose when they expect the data to matter for a decade. Elliptic curve cryptography reaches the same security level with far smaller keys, which is why a 256-bit curve key is roughly equivalent to a 3072-bit RSA key and why phones prefer curves for the battery cost alone.

Elliptic curves also changed the shape of the protocols. X25519 is a Diffie-Hellman replacement that fits in a few hundred lines of code and avoids most of the pitfalls that made earlier curve implementations fragile. Ed25519 is the matching signature scheme, and both are what you find underneath modern TLS when nobody has to interoperate with something older. The mathematics is harder to explain than RSA and the implementation is easier to get right, which is the trade that made them popular.

AES is the block cipher underneath almost all of it, and it has been the standard since 2001. It takes a 128-bit block and a key of 128, 192 or 256 bits, and it scrambles the block over ten, twelve or fourteen rounds depending on the key size. Each round is a small set of operations that are individually reversible and collectively produce confusion and diffusion. Changing one input bit changes many output bits, and the relationship between key and ciphertext is not visible in the structure.

::fig /diagrams/cryptography/aesblock.png | AES: a block cipher working on 16 bytes at a time |

::fig /diagrams/cryptography/aesrounds.png | Scrambling happens over rounds of simple steps |

The reason AES has survived twenty-five years of attack is not that the rounds are complicated. It is that the design was chosen through an open competition, and every serious attempt to break it since has failed in a way that increased confidence rather than reducing it. The best known attacks on the full cipher are theoretical and require more computation than exists, which is the honest definition of a cipher nobody can break today.

In practice, nobody encrypts a message directly with a public key. Public key operations are slow, they are limited in how much data they can carry, and their security proofs assume things about padding that are easy to get wrong. The standard pattern is hybrid encryption, where the public key is used to agree on or wrap a symmetric key, and the message itself is encrypted with AES or ChaCha20 at a speed the hardware can sustain.

::fig /diagrams/cryptography/hybrid.png | In practice: public keys carry the symmetric key |

## Hashes and signatures

A hash function takes any amount of data and produces a fixed-size digest, and the useful ones have three properties. They are one-way, so you cannot recover the input from the digest. They are collision resistant, so it is infeasible to find two inputs with the same digest. And they avalanche, so changing one character in the input changes roughly half the bits of the output.

::fig /diagrams/cryptography/hashprops.png | The avalanche effect: one letter changes half the bits |

SHA-256 is the workhorse, and SHA-3 is the alternative built on a different construction so that a break in one family does not take the other with it. MD5 and SHA-1 are broken in the sense that collisions have been produced in public, which is why a certificate signed with either is treated as unsigned by anything current. The break did not happen overnight, and the pattern is worth knowing: a hash is deprecated years before it becomes dangerous, because the attacks get better gradually and the migration takes longer than the warning.

Signatures are the mirror image of encryption, and they solve a different problem. A signature proves that a message came from the holder of a private key and that it has not been altered. That is what you need for software updates, certificates and anything a third party has to verify without sharing a secret. The usual construction is to hash the message and sign the hash, because signing is expensive and the hash is small and fixed-size.

::fig /diagrams/cryptography/signverify.png | Digital signatures: the padlock, reversed |

A certificate is a signature on a public key, made by somebody a third party already trusts. Your browser ships with a set of root certificates, each one a public key belonging to a certificate authority, and a site presents a chain that leads back to one of those roots. Verifying a site means checking the chain of signatures, checking that the names match, and checking that none of the certificates has expired or been revoked.

::fig /diagrams/cryptography/cert.png | Certificates: a chain of vouching |

That model has an obvious weakness, which is that any one of the hundreds of authorities can vouch for any domain, and a single compromised authority breaks the chain of trust for everyone. Certificate Transparency was the answer: every certificate issued is published to append-only logs that anyone can audit, so a misissued certificate is visible rather than invisible. Browsers now refuse certificates that are not in a log, which turns a silent failure into a public one.

TLS is where all of it comes together, and a modern handshake does the whole thing in one round trip. The client says hello and offers cipher suites and a key share. The server replies with its own key share, its certificate and a signature over the transcript. Both sides derive the same symmetric keys from the exchange, and everything after that is encrypted with AES or ChaCha20 and authenticated.

::fig /diagrams/cryptography/tls.png | TLS: every tool in the chapter, in under a second |

Forward secrecy is the property that makes a stolen private key less catastrophic than it used to be. Each connection generates an ephemeral key pair that is thrown away when the connection ends, so a recording of yesterday's traffic cannot be decrypted with today's stolen key. That is why the RSA key exchange, which encrypted the session key with the server's long-term key, was removed from TLS 1.3 entirely.

::fig /diagrams/cryptography/forward.png | Forward secrecy: yesterday's key is already gone |

## What can go wrong

Almost nothing in this chapter fails because the mathematics was broken. It fails because a key was reused, a random number was predictable, an error message leaked a bit, or a protocol let an attacker choose which version to use. The list of real incidents is a list of implementation mistakes, and the mistakes cluster in the same few places every time.

Randomness is the first. A key is only as good as the randomness that produced it, and the history of broken randomness is long and embarrassing. The Debian OpenSSL bug in 2008 removed most of the entropy from key generation for two years. It reduced the set of possible keys to about thirty-two thousand, which meant every key generated on a Debian system in that window had to be replaced. The PlayStation 3 shipped with a fixed nonce in its signing code, which was enough to recover its private signing key from two signatures.

Reused nonces are the second. Every stream cipher and every counter mode depends on a value never being reused with the same key, and the failure is silent until somebody combines two ciphertexts and the plaintext falls out. The same class of bug broke WEP, which reused its initialization vector so often that a passive attacker could recover the key from a few minutes of traffic.

Error handling is the third, and it is the one that surprises people. A server that takes slightly longer to reject a bad padding than a bad tag, or that returns a different error for each, hands an attacker an oracle. Bleichenbacher's attack against RSA padding from 1998 was still producing new variants twenty years later, and the fix is not a better cipher but a constant-time response that reveals nothing.

Passwords are the fourth, and they are where cryptography meets human behaviour. A password is not a key, because it does not have enough entropy, so the standard answer is to stretch it with a deliberately slow function. Argon2, bcrypt and scrypt are the three that are still recommended, and the parameter that matters is the cost, because the purpose is to make each guess expensive for an attacker who has stolen the database.

Then there is the quantum question, which is worth understanding without panicking. Shor's algorithm, given a large enough quantum computer, breaks both RSA and elliptic curve cryptography, because it solves the factoring and discrete logarithm problems efficiently. Grover's algorithm only halves the effective key length of a symmetric cipher, so AES-256 stays safe. No such computer exists today at the size required, and the estimates for when one might range from a decade to never.

::fig /diagrams/cryptography/quantum.png | The quantum question, and harvest now, decrypt later |

The reason people are already migrating is not that the machine exists. It is that an adversary can record encrypted traffic today and decrypt it later, so a secret that has to stay secret for twenty years is already at risk. The replacements are ML-KEM, formerly Kyber, for key exchange, and ML-DSA, formerly Dilithium, for signatures, both standardised by NIST in 2024. Hybrid schemes that run a classical and a post-quantum exchange together are the current recommendation, because they stay safe if either one turns out to be broken.

Key management is the part that nobody enjoys and everybody gets wrong. A key has a lifetime, an owner, a storage location and a destruction procedure, and each of those is a place where a system fails. Rotating a key means re-encrypting whatever it protected, which is why so many systems never rotate anything and why a single leaked key can expose a decade of data. Envelope encryption exists to make rotation possible: the data is encrypted with a key that is itself encrypted by a long-lived master key, so rotating the master key is a small operation rather than a rewrite of the archive.

Key derivation is the machinery that turns one secret into several. A password, a shared secret or a master key is fed through a function like HKDF to produce separate keys for separate purposes, so that the key encrypting a message is never the same key authenticating it. Deriving two keys from one by hashing with different labels is enough to keep them independent, and it is the reason a well built protocol has half a dozen keys derived from one handshake secret.

Side channels are the failure mode that no amount of mathematical proof protects you from. A program that compares two secrets byte by byte and returns early on the first difference leaks, through timing, how many bytes it matched. A program that looks up a table by secret index leaks through the cache. A program that branches on a secret leaks through the branch predictor. The defence is constant-time code, which is code that takes the same path and the same time regardless of the values it handles, and it is much harder to write than it sounds.

Constant-time code is also why the good libraries are the ones you should use. Nobody writing application code should implement AES, and nobody should implement RSA padding, because the difference between a correct implementation and a broken one is invisible in testing and only shows up under an attacker with a stopwatch. The primitives are a solved problem, and the value a library adds is in the parts that are easy to get wrong: nonce generation, padding, constant-time comparison and refusing to do anything clever.

There is a parallel lesson in how protocols fail. Almost every serious protocol flaw came from an attacker being allowed to influence a decision the designer thought was internal. Which cipher to use, whether to fall back to an older version, how long a padding check takes, whether to resend a message. Each of those decisions was made by code that trusted an input it should not have, and each produced an attack with a name. The rule that came out of it is that an attacker controls every input, including the ones that look like metadata.

Finally, there is the question of what cryptography cannot do. It cannot make a broken authorisation system secure, because a valid signature says nothing about whether the signer was allowed to sign. It cannot hide the fact that two parties are talking, and it cannot hide the size and timing of the messages they exchange. It cannot protect data on a device that is already compromised, because the key has to be somewhere. Knowing the edge of the tool is as important as knowing how it works, and most of the failures in the news are failures at the edge rather than in the middle.

Signing and encryption are often confused because both use the same key pair, and the confusion causes real bugs. Encrypting with a private key does not authenticate a message, because anybody can decrypt it with the public key, so it proves nothing about who sent it. Signing a message does not hide it, because the message still travels in the clear. A protocol that uses the wrong one of the two gets a system that looks encrypted and is not authenticated, which is the worst of both worlds.

Non-repudiation is the property signatures add that symmetric authentication cannot. A message authentication code proves to the two parties holding the shared key that the message is authentic, and nothing more, because either of them could have produced it. A signature proves it to a third party, which is what a contract, a certificate or a software release needs, and it is the reason a signature scheme is worth its extra cost.

Cipher suites are the vocabulary a protocol uses to describe one complete combination of primitives, and the history of that vocabulary is a history of removing options. An older TLS suite might read as a list of five separate choices: key exchange, authentication, bulk cipher, mode and hash. TLS 1.3 collapsed the list to a handful of complete combinations, because every optional piece was a chance for a downgrade attack and every combination had to be tested. Fewer choices means fewer ways to be wrong, and that principle has done more for transport security than any single algorithm.

Certificate pinning is the other end of the same trade. If a client knows in advance which certificate or public key it expects, an attacker with a misissued certificate from a trusted authority still fails. Apps used it heavily for a decade, and then discovered the operational cost, which is that rotating a certificate without shipping a new app version breaks every installed copy. The current advice is to pin to a public key and to keep a backup pin, or to skip pinning entirely and rely on Certificate Transparency plus a short certificate lifetime.

Formal verification is where the field has quietly made the most progress. Protocols like TLS 1.3 and the Signal double ratchet have machine-checked proofs of their security properties, produced by tools that model an attacker and search for a sequence of messages that breaks the guarantee. A proof does not cover the implementation, and the implementation is where the bugs live, but a proof does catch the class of flaw where the design itself was wrong. The gap between the proof and the code is closed by testing the code against the model, and the projects that do both are the ones nobody finds a hole in.

What all of this adds up to is a field where the primitives have been stable for decades and the engineering around them changes constantly. AES and SHA-256 are not going anywhere, the curves and the padding schemes get replaced every few years, and the failures keep happening in the layer where a human decided to save a byte by reusing a nonce. That is worth holding onto when you read about a new attack, because the headline usually names the algorithm and the cause is usually a person.

There is one more primitive worth naming, because it appears in every messaging app you use. A key derivation function with a salt and a work factor turns a shared secret into a session key, and a ratchet replaces that key with a new one after every message. The double ratchet in Signal combines a Diffie-Hellman ratchet, which gives forward secrecy, with a hash ratchet, which gives the property that a stolen key cannot decrypt earlier messages. The result is a conversation where every message has its own key, and where a compromised phone leaks only the messages sent after the compromise rather than the whole history.

There is one more piece of the puzzle worth naming, because it is where most people meet cryptography without knowing it. Every time you open a page over HTTPS, your browser and the server agree on a symmetric key that exists for the length of that connection and then disappears. The public key machinery did its work in the first few milliseconds, and everything you actually did afterwards was protected by a symmetric cipher that nobody had to agree on in advance.

The honest summary of the whole field is that the mathematics is the easy part. Every primitive in this chapter has survived decades of attack, and every serious breach has come from a key that leaked, a nonce that repeated, an error that talked, or a password that was guessable. Cryptography is not a thing you add to a system. It is a set of assumptions about randomness, timing and human behaviour, and the system is only as strong as the weakest of them.
