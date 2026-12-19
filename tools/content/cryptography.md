<!-- chunk 7849.51b421c962115d80.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /data-and-compression/cryptography/hero.png | AES encryption process diagram. | 2400x1228

Cryptography is the practice of encoding information in such a way that it can only be decoded by an intended recipient, disguising the message to others. So much of what we do online these days just wouldn't be possible without it - allowing us to have at least a modicum of privacy and security when we're using the internet.

---

### What is cryptography?

To get some terminology out of the way, we refer to the message we want to protect as the {{plaintext|**plaintext**}} and the scrambled version as the {{ciphertext|**ciphertext**}}. The algorithm that converts between the two is a {{cipher|**cipher**}}, and the secret ingredient the cipher needs to do its job is the {{encryption-key|**key**}}.

The classic example is the Caesar cipher, supposedly used by Julius himself, where you encrypt a message by shifting every letter a fixed number of places down the alphabet. Shift by 3 and "HELLO" becomes "KHOOR" and to decrypt it, the recipient just shifts back by 3. The cipher here is "shift the alphabet" and the key is the number 3.

::fig /diagrams/cryptography/caesar.png | The Caesar cipher: shift every letter by the key |

::fig /data-and-compression/cryptography/intro-01.png | A Caesar cipher is a simple letter offset. | 2400x828

The obvious problem is that there are only 25 possible keys, so you can break it by just trying them all. We can do much better with a substitution cipher, where instead of shifting the alphabet we scramble it, mapping each letter to some other random letter. Now there are around 400 septillion possible alphabets and trying them all is out of the question, even for a computer.

::fig /diagrams/cryptography/bruteforce25.png | Only 25 keys: try them all |

::fig /data-and-compression/cryptography/intro-02.png | A random substitution cipher. | 2400x776

Unfortunately, there's a shortcut. Letters don't appear in text with anywhere near the same frequency - in English, E makes up about 13% of all letters while Z barely registers. So if you tally up the symbols in a long enough sample of ciphertext, the most common one is probably an E, the next is probably a T, and before long the message reveals itself.

::fig /diagrams/cryptography/freq.png | Frequency analysis: letters are not equally common |

::fig /data-and-compression/cryptography/intro-03.png | The frequency of letters, bigrams and trigrams in English. | 2400x1524

This technique is called {{frequency-analysis|frequency analysis}}, described by the Arab mathematician Al-Kindi in the 9th century, and it breaks every simple substitution cipher without needing to check any keys.

The history of cryptography from that point on is basically an arms race between cipher makers and codebreakers. Ciphers got more elaborate - the Vigenère cipher used a keyword to shift each letter by a different amount, and held out for three centuries before someone noticed its patterns too.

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

Claude Shannon, who you may remember from the chapter on [entropy and compression](/chapters/entropy-and-compression), proved this formally in 1949, calling it *perfect secrecy*. So why aren't we all using one-time pads? Because the requirements are impractical. The key has to be truly random, as long as the message itself, and can never be reused.

If you use the same key on two different plaintexts, the ciphertexts they produce will have a property that can be used to read the plaintexts. If an attacker takes the two ciphers and XORs them together, the key that was used for both of them will be canceled out (anything XORed with itself is zero) leaving the two plaintexts XORed together.

::fig /diagrams/cryptography/reuse.png | Reuse the pad and the messages unzip themselves |

::fig /data-and-compression/cryptography/xor-03.png | Ciphers XORed with the same pad can be XORed against each other to reveal partial plaintexts. | 2400x826

This then becomes a frequency-analysis-style problem, where the attacker can unzip the messages from each other. This actually happened. Soviet intelligence reused pad pages after the Second World War and American codebreakers spent decades happily reading their cables.

But the biggest issue is that both sides need the same pad, which means you need to deliver a key that's as long as the message over some secure channel. And if you have a secure channel for delivering something that big, there would be no need to obscure it anyway.

### Symmetric encryption

To solve part of the problem, we need something with a key of a sensible, fixed size that we can use to encrypt any amount of data. This is what modern {{symmetric-encryption|symmetric ciphers}} do, and the undisputed champion is {{aes|AES}} (Advanced Encryption Standard).

AES has a pleasingly democratic origin story. In 1997, the US standards body NIST held an open competition for a new encryption standard. All the entrants spent years attacking each other's designs in public, and the winner was an algorithm called Rijndael by two Belgian cryptographers, Joan Daemen and Vincent Rijmen. It became AES in 2001 and now runs inside effectively every phone, laptop, and server on Earth.

AES is a {{block-cipher|block cipher}}, which means it chops your data into 16-byte blocks and scrambles each block using a key of 128, 192, or 256 bits.

::fig /diagrams/cryptography/aesblock.png | AES: a block cipher working on 16 bytes at a time |

::fig /data-and-compression/cryptography/aes-01.png | AES splits the data into 16-byte blocks arranged in a grid. | 2400x694

The scrambling happens over a series of rounds, and each round does a few simple things - substitute {{byte|bytes}} for other bytes using a lookup table, shuffle the positions of bytes around, mix the columns of the block together, and fold in material derived from the key. Any single round would be easy to unpick, but AES runs 10 to 14 of them, and the layers compound.

::fig /diagrams/cryptography/aesrounds.png | Scrambling happens over rounds of simple steps |

::fig /data-and-compression/cryptography/aes-02.png | A single AES round consists of four different operations. | 2400x1228

There's one more thing you need to know about AES, and it's the part that trips up everyone who writes their own code: AES on its own only scrambles a single 16-byte block. A real message is much longer than that, so we need a rule for how to chain the blocks together. That rule is called the **mode of operation**, and picking the wrong one can quietly wreck everything.

## Modes of operation

The most obvious approach is to chop the message into 16-byte blocks and encrypt each one separately with the same key. This is called ECB, for electronic codebook, and it's a terrible idea. Identical blocks of plaintext always turn into identical blocks of ciphertext, so the *patterns* in your data survive the encryption.

The classic demonstration is to take a picture, encrypt it with AES in ECB mode, and look at the result. Every pixel was scrambled perfectly well, but because large areas of the picture are a flat colour, those areas become large areas of the *same* scrambled blocks. You can still see the outline of the original image, plain as day, in the supposedly secret ciphertext. Nothing was broken about AES. The mode leaked the structure.

::fig /diagrams/cryptography/ecb.png | ECB mode: identical blocks get identical ciphertext |

The fix is to make each block depend on what came before it. In **CBC** (cipher block chaining), each plaintext block is XORed with the previous ciphertext block before it's encrypted, so identical blocks no longer produce identical output. The first block has nothing before it, so we make something up: a random **initialisation vector**, or IV, that's sent along in the clear. It doesn't need to be secret, but it must never be reused with the same key.

::fig /diagrams/cryptography/cbc.png | CBC: each block depends on the one before |

```
C1 = Encrypt(P1 XOR IV)
C2 = Encrypt(P2 XOR C1)
C3 = Encrypt(P3 XOR C2)
```

A more modern approach is **counter mode** (CTR), which turns the block cipher into something that behaves like a stream cipher. Instead of encrypting your data directly, you encrypt a counter - 0, 1, 2, 3 and so on, mixed with a unique number called a *nonce* - and XOR the result with the plaintext. Blocks can be encrypted in parallel, and there's no padding needed, because you can just throw away any leftover bytes of keystream.

::fig /diagrams/cryptography/ctr.png | Counter mode: the cipher becomes a keystream |

That brings us to the second subtle problem. Encryption hides a message, but it doesn't stop someone changing it. If an attacker flips a bit in the ciphertext of a counter-mode message, the same bit flips in the plaintext, and the receiver is none the wiser. So modern systems use **authenticated encryption**, such as AES-GCM or ChaCha20-Poly1305, which produces a short *tag* alongside the ciphertext. The receiver checks the tag before decrypting, and if even a single bit has been touched, they throw the whole message away.

::fig /diagrams/cryptography/tamper.png | Encryption hides a message - it doesn't protect it |

## The key problem

AES is fast, trustworthy and uncracked, so we're done, right? Not quite. There's a huge hole sitting at the centre of everything we've discussed so far. Both sides need the same secret key, and you somehow have to get it to them.

If you and I are in the same room, that's easy. But think about what happens when you open your banking app. You've never met the bank's servers. You can't hand over a key in person. Anything you send to agree on one travels across networks run by dozens of strangers, any of whom might be listening. It's the pad problem all over again: to send a secret safely, we need to already have shared a secret.

::fig /diagrams/cryptography/keyproblem.png | The key problem: strangers on an open line |

For thousands of years, this seemed like a law of nature. Then, in the 1970s, a handful of people discovered that it isn't.

## Public keys

The breakthrough was a new kind of cipher where the key you use to *lock* a message is different from the key you use to *unlock* it. You keep one, the **private key**, to yourself. The other, the **public key**, you can print on a billboard. Anyone can use your public key to lock a message for you, but only you, holding the private key, can open it.

This is called **asymmetric cryptography**, and the mental model I find most helpful is a padlock. Imagine I send you a hundred open padlocks, with no keys. Anyone who wants to send me a private message can snap one shut on a box, and from that moment, nobody - not even the person who locked it - can open it again. Only I have the key.

::fig /diagrams/cryptography/padlock.png | The padlock model of public-key crypto |

The idea was published in 1976 by Whitfield Diffie and Martin Hellman, who worked out how two strangers could agree on a shared secret in full view of an eavesdropper. (It later emerged that British intelligence cryptographers at GCHQ, James Ellis, Clifford Cocks and Malcolm Williamson, had got there a few years earlier. They were sworn to secrecy and didn't get the credit until 1997.)

## Diffie-Hellman

The Diffie-Hellman trick is lovely, and you can understand it with paint. Imagine Alice and Bob each have a secret colour, and they both agree on a public colour to start with, say yellow.

::fig /diagrams/cryptography/paint.png | Diffie-Hellman, with paint |

Alice mixes her secret colour with the yellow and sends the result to Bob. Bob does the same with his secret colour and sends his mix to Alice. An eavesdropper sees both mixes and the yellow. Now Alice takes Bob's mix and adds her own secret colour to it, and Bob takes Alice's mix and adds *his* secret. Both end up with exactly the same colour: yellow plus Alice's secret plus Bob's secret. The eavesdropper, who never knew either secret, can't get there, because *un-mixing* paint is practically impossible.

In the real thing, the paint is replaced by modular arithmetic. We pick a big prime number `p` and a base `g`. Alice picks a secret number `a` and sends `g^a mod p`. Bob picks `b` and sends `g^b mod p`. Each can then compute `g^(ab) mod p`: Alice raises Bob's number to her `a`, and Bob raises Alice's number to his `b`. It's the same value either way, because `(g^b)^a = (g^a)^b`.

```
Alice: secret a      sends  A = g^a mod p   ->
Bob:   secret b      sends  B = g^b mod p   <-

Alice computes  B^a mod p  =  g^(ab) mod p
Bob   computes  A^b mod p  =  g^(ab) mod p     (same number!)
```

The eavesdropper knows `g`, `p`, `g^a` and `g^b`, but getting `a` out of `g^a mod p` is the **discrete logarithm problem**, and no one knows how to do it quickly. Multiplying is easy; going backwards is hopeless at a large enough size. That lopsidedness, easy one way and brutal the other, is the heart of nearly all public-key cryptography. It's called a **one-way function**, or really a *trapdoor* function when there's a secret that makes the reverse easy.

::fig /diagrams/cryptography/discretelog.png | The one-way door: modular exponentiation |

Today the same idea is more commonly run on elliptic curves, which give the same security with much smaller numbers. A 256-bit elliptic curve key offers roughly the strength of a 3,072-bit classic Diffie-Hellman one, which is why it's what your phone uses.

## RSA

Diffie-Hellman lets two people agree on a key, but it doesn't let anyone send a message directly to someone with a public key. That came in 1977, when three MIT researchers, Ron Rivest, Adi Shamir and Leonard Adleman, devised **RSA**, named after their initials.

RSA's trapdoor is built on a different hard problem: **factoring**. Multiplying two large primes together is trivial. Given the *product*, working out which two primes made it is brutally slow. Take 61 and 53. Multiplying them is easy and gives 3,233. But if I'd handed you just 3,233, you'd have had to hunt for the factors. With primes of a few hundred digits each, there's no known way to do it before the sun burns out.

::fig /diagrams/cryptography/rsafactor.png | RSA's trapdoor: factoring is hard |

The recipe, in outline:

1. Pick two big secret primes, `p` and `q`, and multiply them to get `n`. This `n` is part of the public key.

2. Choose a public exponent `e` (conventionally 65537).

3. Work out a private exponent `d` that undoes `e`, using a number that can only be computed if you know `p` and `q`.

4. To encrypt a message `m`, compute `c = m^e mod n`. To decrypt, compute `m = c^d mod n`.

Why does this work? Without going into the proof, `d` is chosen so that raising something to the power `e` and then `d` brings you back to where you started, in modular arithmetic. Anyone can do the first half using the public numbers `n` and `e`. Only the person who knows the secret factors can find `d` to do the second.

In practice, RSA is much slower than AES, and it can only encrypt data shorter than the key. So nobody uses it to encrypt files. Instead the two are combined: public-key cryptography is used just to agree on a short random key, and then AES, which is thousands of times faster, does the real work. This hybrid approach is behind nearly everything on the internet.

::fig /diagrams/cryptography/hybrid.png | In practice: public keys carry the symmetric key |

## Hashes

There's one more building block we need, and it's a strange one because it doesn't hide anything at all. A **cryptographic hash function** takes any amount of data and boils it down to a short, fixed-size fingerprint, for example 256 bits for SHA-256.

A good hash function has a few properties that sound simple and are very hard to achieve:

- **Deterministic.** The same input always gives the same fingerprint.

- **Fast.** Computing the hash of a file is cheap.

- **One-way.** Given a fingerprint, you can't find an input that produces it, except by guessing.

- **Avalanche effect.** Change a single bit of the input and about half the bits of the output flip, with no pattern.

- **Collision resistant.** You can't find two different inputs with the same fingerprint.

```
SHA-256("hello")  = 2cf24dba5fb0a30e26e83b2ac5b9e29e...
SHA-256("hellp")  = 6ad7ee5b0e5d8d0b5e7a5a7c9b7a3b33...
```

One letter changes, and the two hashes look nothing alike.

::fig /diagrams/cryptography/hashprops.png | The avalanche effect: one letter changes half the bits |

Hashes are everywhere. Download a Linux ISO and you'll be given its SHA-256 so you can check the file wasn't corrupted or tampered with. Git names every commit and file by its hash. Passwords should never be stored directly, but as a hash, so that a stolen database doesn't reveal them. (A properly built password system adds a random *salt* to each one and uses a deliberately slow hash like bcrypt or Argon2, so that guessing billions of passwords per second isn't possible.)

Not every hash has aged well. MD5 and SHA-1 were once standard, but researchers found ways to build collisions, and in 2017 a team at Google and CWI Amsterdam produced two different PDF files with the same SHA-1 hash. Both are now considered broken for security work. The lesson, which keeps repeating in cryptography, is that every algorithm is *eventually* broken or weakened, and the sensible thing is to plan for replacing it.

## Signatures

Now we can put these pieces together to solve a problem which is almost as important as secrecy: knowing who something came from.

A **digital signature** reverses the padlock idea. To sign a document, you hash it, and then you encrypt the hash with your *private* key. Anyone can then take your public key, decrypt the signature, and compare the result with their own hash of the document. If they match, two things are proven: the document hasn't changed by a single bit, and whoever signed it must have held your private key.

::fig /diagrams/cryptography/signverify.png | Digital signatures: the padlock, reversed |

Notice that this is the exact opposite of the padlock from before. With encryption, anyone can lock and only the owner can unlock. With signatures, only the owner can lock, and anyone can check.

Signatures are what stop someone slipping a fake update into your phone. Every app and operating system update is signed by the maker, and your device refuses to install anything where the signature doesn't check out.

## Trusting a public key

There's still a gap. How do you know a public key actually belongs to who it claims? If an attacker can swap their key for the bank's while it's in transit, then you'd cheerfully encrypt your password to the attacker. This is the **man-in-the-middle attack**, and no amount of strong mathematics prevents it.

The answer the web uses is the **certificate**. A certificate is a small file that says "this public key belongs to `example.com`", digitally signed by a **certificate authority** (CA) that your device already trusts. Your operating system and browser ship with a list of a hundred or so trusted root authorities. When a site presents a certificate, your browser checks that it was signed by a CA it trusts, either directly or through a chain of intermediates, that the name matches the site, and that it hasn't expired or been revoked.

::fig /diagrams/cryptography/cert.png | Certificates: a chain of vouching |

It's a system that depends on trust in a small number of organisations, which is a real weakness, and a few CAs have been caught issuing bad certificates. The web has bolted on defences like Certificate Transparency, a public log of every certificate issued, so that mistakes and misbehaviour can be spotted. But it works well enough that padlock icons in the address bar have become a thing nobody has to think about.

## Putting it together: HTTPS

Let's trace what actually happens when you load a secure website. This is **TLS**, Transport Layer Security, the protocol behind the `https` in a URL.

::fig /diagrams/cryptography/tls.png | TLS: every tool in the chapter, in under a second |

1. Your browser says hello, and lists the encryption methods it supports, along with a random number.

2. The server replies with its choice, its own random number, and its certificate.

3. Your browser checks the certificate against its list of trusted authorities.

4. The two sides run an elliptic-curve Diffie-Hellman exchange to agree on a shared secret that nobody listening in can work out.

5. Both sides derive symmetric session keys from the shared secret and the random numbers.

6. From here on, everything is encrypted with fast AES-GCM or ChaCha20-Poly1305, with each record authenticated.

All of that happens in a fraction of a second, before the first byte of the web page is sent. Every cryptographic idea in this chapter takes part: certificates and signatures to prove who the server is, key exchange to agree on a secret, symmetric encryption for the bulk of the work, and hashes to hold it all together.

Modern TLS also gives you **forward secrecy**. Because the Diffie-Hellman secrets are created fresh for every connection and then thrown away, an attacker who records all your traffic today and steals the server's private key next year *still* can't read it. The long-term key only proves identity; it never protects the session itself.

::fig /diagrams/cryptography/forward.png | Forward secrecy: yesterday's key is already gone |

## What can go wrong

The mathematics of modern cryptography is in remarkably good shape. AES has been attacked by the world's best for over twenty years without a practical break. When cryptography fails in the real world, it almost always fails somewhere else:

- **Implementation bugs.** The Heartbleed bug in 2014 let attackers read the memory of servers running OpenSSL, including private keys. Nothing was wrong with the algorithms; one missing bounds check did all the damage.

- **Bad randomness.** Keys are only as secret as the random numbers they're made from. A predictable generator makes everything built on it worthless, and several real systems have shipped with exactly that flaw.

- **Side channels.** An attacker may not need to break the maths if they can time how long a decryption takes, or measure the power the chip draws. Careful code is written to take the same time whatever the secret is.

- **People.** Weak passwords, phishing, reused keys and stolen laptops account for far more break-ins than any clever attack on a cipher.

This is why the standard advice is never to roll your own cryptography. It's not that you aren't clever enough to invent a cipher. It's that the *surrounding* details are where it all goes wrong, and the people who get them right have spent careers learning what to be afraid of.

## The quantum question

There's one cloud on the horizon. In 1994, Peter Shor showed that a large enough *quantum computer* could factor numbers and compute discrete logarithms efficiently. That would break RSA, Diffie-Hellman and elliptic curves, everything that today holds the public-key part of the internet together.

::fig /diagrams/cryptography/quantum.png | The quantum question, and "harvest now, decrypt later" |

Such a machine doesn't exist yet, and it's unclear when one will. Symmetric ciphers like AES are in much better shape; a quantum computer can only roughly halve their effective key size, so AES-256 stays comfortable.

But there's a catch that's already a problem. An attacker can record encrypted traffic *now* and store it, waiting for a quantum computer to arrive to unlock it later, a "harvest now, decrypt later" attack. For secrets that need to stay secret for decades, the clock is already running.

So researchers have spent years working on **post-quantum cryptography**: new public-key schemes based on different hard problems, like finding short vectors in high-dimensional lattices, that quantum computers don't seem to be any better at. In 2024, NIST published its first standards, with lattice-based algorithms called ML-KEM for key exchange and ML-DSA for signatures, and browsers have started mixing them into TLS handshakes alongside the old methods, just in case.

The story of cryptography has always been an arms race, from Caesar's shift to Enigma to AES. But for the first time in history, the defenders are comfortably ahead for the algorithms we use every day. The remaining worry is getting the secrets to the right place, keeping the code honest, and staying ready to swap an ingredient when someone finds a crack.
