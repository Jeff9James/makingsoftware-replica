<!-- chunk 4869.258f41ce70ad7970.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/neural-nets-and-transformers/hero.png | A multi-layer perceptron. | 2400x1193

At the core of how modern Large Language Models work is an idea that was first described all the way back in 1943, the perceptron. The idea is that we can teach computers *how to learn* by can mimicking how the human brain works, with artificial neurons connected together in a network.

But if this idea has been around since the Second World War, why has it taken until the last decade for AI to really take off?

*This is part one of a three part series explaining how LLMs actually work under the hood.*

---

The short answer is that the idea was ahead of its time. Three things had to arrive together before it could work: enough data, enough computing power, and a few clever tricks to make training behave. We'll get to all three, but first we need to understand what a neural network actually *is*, because the idea is much simpler than the hype suggests.

## The problem with writing rules

Let's start with a problem. Say you want a program that looks at a small, grayscale picture of a handwritten digit and says which digit it is. It's a 28 by 28 grid of pixels, each one a brightness between 0 and 1, so 784 numbers in total. Your brain does this instantly and without effort. Now try to write the rules.

::fig /diagrams/neural-nets-and-transformers/digit.png | A handwritten digit as a grid of 784 brightness values. | 

A `1` is a vertical line. But some people add a flag at the top and a base at the bottom, and some write it slanted. A `7` has a horizontal bar and a diagonal, but so does some people's `1`. A `9` is a loop with a tail, but so is a sloppy `4`. Every rule you write has exceptions, each exception needs its own rule, and you quickly end up with a tangled pile of special cases that still gets a fifth of them wrong.

::fig /diagrams/neural-nets-and-transformers/rules.png | Hand-written rules for digits and the exceptions that break them. | 

The big shift in machine learning is to give up on writing the rules by hand. Instead, we show the computer many examples, each labelled with the right answer, and let *it* find the rules. The rules aren't written in code that a person could read, but are stored as a big collection of numbers, called **parameters** or weights, and the process of finding the right numbers is called **training**.

::fig /diagrams/neural-nets-and-transformers/learn.png | Labelled examples feed a learning procedure that produces a trained network. | 

## The artificial neuron

The building block is a very simple unit, loosely inspired by the neurons in a brain. A real neuron receives signals from many others, and if the total is strong enough, it fires, passing a signal on. The artificial version does something similar with numbers.

::fig /diagrams/neural-nets-and-transformers/neuronbio.png | A real neuron and an artificial one side by side. | 

A neuron takes a list of inputs, say `x1, x2, x3`. Each input has its own **weight**, `w1, w2, w3`, which says how much that input matters. The neuron multiplies each input by its weight, adds them up, adds one extra number called the **bias**, and then passes the total through an **activation function** that decides how strongly to fire.

```
output = activation( w1*x1 + w2*x2 + w3*x3 + b )
```

::fig /diagrams/neural-nets-and-transformers/neuron.png | The anatomy of an artificial neuron. | 

It's worth looking at what each piece does. A big positive weight means "this input pushes me to fire", and a negative weight means "this input holds me back". A weight close to zero means the neuron mostly ignores that input. The bias is a built-in tendency, a threshold: a large negative bias means the neuron needs lots of positive evidence before it will fire, and a positive bias means it's trigger-happy.

::fig /diagrams/neural-nets-and-transformers/weights.png | What large, negative and near zero weights mean. | 

The first version of this was the **perceptron**, described by Warren McCulloch and Walter Pitts in 1943 and built in hardware by Frank Rosenblatt in 1958. Its activation function was the simplest you can imagine, a step: output 1 if the sum is above zero, and 0 otherwise. Rosenblatt's machine, the Mark I Perceptron, filled a room and learned to tell simple shapes apart using a camera with a 20 by 20 grid of photocells. The *New York Times* reported that it was the embryo of an electronic computer that the Navy expected would be able to walk, talk, see, write, reproduce itself and be conscious of its existence. That was in 1958, and it was a little premature.

::fig /diagrams/neural-nets-and-transformers/step.png | The step activation function. | 

## What one neuron can do

A single neuron is a very limited thing. Geometrically, what it does is draw a straight line (or in more dimensions, a flat plane) through the space of its inputs, with everything on one side producing a high output and everything on the other a low one. Weights tilt the line, and the bias slides it.

::fig /diagrams/neural-nets-and-transformers/line.png | One neuron splitting its input space with a line. | 

That's enough to learn some simple things. With two inputs, you can build a neuron that behaves like an AND gate: it only fires when both inputs are 1. You can build an OR gate in the same way. It's a nice connection to the logic gates we looked at in the chapter on how data is stored.

::fig /diagrams/neural-nets-and-transformers/and.png | A neuron acting as an AND gate. | 

But there's a famous problem. Try to build an **XOR**, which should fire when exactly one of its inputs is on, but not both. Plot the four cases on a grid, and the two that should output 1 sit on opposite corners, the two that should output 0 sit on the other corners, and no single straight line can separate them. In 1969, Marvin Minsky and Seymour Papert published a book called *Perceptrons* that pointed out this and other limits, and it's widely credited with helping to kill off funding for neural network research for more than a decade, the first of the so-called AI winters.

::fig /diagrams/neural-nets-and-transformers/xor.png | XOR cannot be separated by a single line. | 

The way out was already known, even then: use more than one neuron.

## Layers

If a single neuron draws one line, then several neurons can draw several lines, and a second set of neurons can *combine* them. The outputs of the first group become the inputs for the next. This is a **multi-layer perceptron**, and it's the shape that most neural networks have, in one form or another.

::fig /diagrams/neural-nets-and-transformers/mlp.png | A multi-layer perceptron with four layers. | 

Every neuron in one layer is connected to every neuron in the next, and each connection has its own weight. The **input layer** simply holds the raw numbers, such as our 784 pixels. The **output layer** produces the answer, which for our digit problem is 10 neurons, one for each digit, where the one with the highest value is the network's guess. Everything between is called a **hidden layer**, since we never see its values directly.

It's hard to overstate how much this changes things. Two layers can solve XOR: the first layer draws two lines, and the second says "fire if I'm between them". And a remarkable result from the late 1980s, the **universal approximation theorem**, shows that a network with just one hidden layer, if it's wide enough, can approximate *any* continuous function to any accuracy. In principle, a neural network can learn any relationship between inputs and outputs.

::fig /diagrams/neural-nets-and-transformers/xor2.png | Two layers solving XOR by combining two lines. | 

"In principle" is doing a lot of work in that sentence, since the theorem doesn't say how many neurons you need, or how to find the weights. But it tells us the architecture isn't the limit.

::fig /diagrams/neural-nets-and-transformers/universal.png | More neurons give a closer fit to a curve. | 

## Why activation functions matter

There's a subtle but vital point about those activation functions. If every neuron just computed a weighted sum, with no activation function, then stacking layers would achieve nothing. A weighted sum of weighted sums is just another weighted sum: the whole network would collapse into one big linear function, no more powerful than a single neuron. It's the **non-linearity** of the activation function that lets each layer do something new.

::fig /diagrams/neural-nets-and-transformers/collapse.png | Stacked linear layers collapse into one. | 

The step function from the perceptron has a problem, though. It's either 0 or 1, with a sudden jump in between, and as we'll see in the next chapter, training needs to know how a small change in a weight affects the output. A step function has no useful slope: it's flat everywhere except at the jump. So for decades, networks used smooth, S-shaped functions like the **sigmoid**, which squashes any number into a value between 0 and 1:

```
sigmoid(x) = 1 / (1 + e^(-x))
```

For large negative inputs it gives nearly 0, for large positive inputs nearly 1, and it passes smoothly through 0.5 at zero. It's a soft version of the step, and it has a nice slope everywhere.

::fig /diagrams/neural-nets-and-transformers/acts.png | Step, sigmoid and ReLU plotted. | 

But the sigmoid has its own flaw. For very large or small inputs, the curve flattens out, and the slope becomes almost zero. In a deep network, that makes training painfully slow, a problem known as **vanishing gradients**. The fix, which came around 2010, is almost comically simple. It's called the **ReLU**, for rectified linear unit:

::fig /diagrams/neural-nets-and-transformers/vanish.png | Flat regions of the sigmoid give vanishing gradients. | 

```
relu(x) = max(0, x)
```

If the input is negative, output zero. Otherwise, pass it straight through. That's it: two straight lines with a kink at zero. It's nearly free to compute, its slope is exactly 1 for any positive input so the signal doesn't die away, and the single bend is enough non-linearity to make the networks work. ReLU and its relatives are the default in most networks today.

## Reading a digit

Let's return to our digit recogniser and see what a trained network might do, with the caveat that real networks are messier than the stories we tell about them.

Imagine a network with 784 inputs, a hidden layer of 16 neurons, a second hidden layer of 16 neurons, and 10 outputs. Count the weights: 784 × 16 for the first layer, 16 × 16 for the second, and 16 × 10 for the last, plus the biases. That comes to about 13,000 numbers, and each of them is a dial that can be turned.

::fig /diagrams/neural-nets-and-transformers/digitnet.png | A 784, 16, 16, 10 network and its weight count. | 

The tempting explanation is that the first layer learns to spot little edges and strokes, the second layer combines those into loops and lines, and the output layer combines those into digits. That's a lovely story, and in networks designed for images, it seems to be roughly right: the early layers do learn to respond to edges and textures, while the later ones respond to parts of objects. But in a plain network like this one, when people have looked at the weights, they're a lot less tidy than the story suggests, mostly fuzzy and hard to interpret blobs. The network works, but it hasn't necessarily learned anything that resembles the way we would explain a digit.

::fig /diagrams/neural-nets-and-transformers/story.png | The tidy edge to loop to digit story. | 

What it has is a huge function from 784 numbers to 10 numbers, with 13,000 adjustable dials, that is correct, to within a percent or two, on pictures it has never seen. And all the dials started out as random noise.

## Making outputs into probabilities

The output of the network is 10 raw numbers, which could be anything: positive, negative, large, small. It would be nice to read these as the network's confidence in each digit. To do this we use the **softmax** function, which turns a list of numbers into a list of probabilities that are all positive and add up to 1.

```
softmax(z_i) = e^(z_i) / sum of e^(z_j) over all j
```

Exponentiating makes every number positive, and exaggerates the differences: a score of 5 isn't just a bit more than 3, it's about seven times as much weight. Dividing by the total then normalises everything to add up to 1. If the raw outputs are `[2.0, 1.0, 0.1]`, softmax gives roughly `[0.66, 0.24, 0.10]`. We'll see this function again, because it appears all through the transformer.

::fig /diagrams/neural-nets-and-transformers/softmax.png | Softmax worked through for three scores. | 

## From digits to language

Everything so far was about classifying images, but the networks behind systems like ChatGPT work with language. The same building blocks are there, but they're arranged differently, because language has features that images don't.

::fig /diagrams/neural-nets-and-transformers/imglang.png | Images versus text as inputs. | 

The first is that text is a **sequence**, and the order matters: "the dog bit the man" is not "the man bit the dog". The second is that sequences can be of any length, whereas our network had exactly 784 inputs. And the third is that to understand a word you often need to know about other words that are a long way away, such as the noun that a pronoun refers to, from several sentences earlier.

For years, the standard answer was the **recurrent neural network**, or RNN. The idea was to process the words one at a time, and keep a running summary, a hidden state, that's passed from one step to the next, like a memory. Each step reads the next word, combines it with the memory, and updates the memory.

::fig /diagrams/neural-nets-and-transformers/rnn.png | A recurrent network reading one word at a time. | 

That worked, up to a point, and the cleverer variants, the **LSTM** invented in 1997 and the GRU, were the state of the art for machine translation and speech recognition through the 2010s. But the approach has two deep problems. First, it's inherently *sequential*: you can't work out step 50 until you've finished step 49, so it can't take advantage of the thousands of parallel cores in a GPU. And second, the memory is a bottleneck. All the information about everything that came before has to be squeezed into one fixed-size vector, so by the time you get to the end of a long paragraph, the details of the beginning are blurred or gone.

## The transformer

In 2017, a team at Google published a paper with the confident title *Attention Is All You Need*. It proposed a new design called the **transformer**, which threw out the recurrence entirely. Instead of reading the words one by one and carrying a memory along, a transformer looks at *all* the words at once, and lets every word directly look at every other word to work out what's relevant. The mechanism that does this is called **attention**, and it's so important that we'll devote the whole of the third part of this series to it.

::fig /diagrams/neural-nets-and-transformers/transformer.png | A transformer attending to all words at once. | 

For now, it's enough to know the overall shape. A transformer-based language model works like this:

::fig /diagrams/neural-nets-and-transformers/transsteps.png | The four stages of a transformer language model. | 
::fig /diagrams/neural-nets-and-transformers/tokens.png | A word split into tokens. | 

1. **Tokenise.** The text is chopped into pieces called tokens, which are roughly words or parts of words. `unbelievable` might become `un`, `believ`, `able`.

2. **Embed.** Each token is turned into a long list of numbers, a vector that captures something about its meaning.

3. **Transform.** The vectors pass through dozens of identical layers, each with an attention step that lets the words share information with each other, followed by a small neural network that processes each one separately.

4. **Predict.** At the end, a final layer turns the last vector into a score for every token in the vocabulary, and softmax turns those into probabilities for what word comes next.

That's it. A large language model is, at heart, a machine that reads some text and outputs a probability for every possible next token. To write a sentence, you pick a token, add it to the text, and run the whole thing again. A chat reply is produced by running this loop a few hundred times.

::fig /diagrams/neural-nets-and-transformers/genloop.png | The predict, pick, append loop that writes a reply. | 

It sounds almost too simple to produce anything useful. But to guess the next word of a sentence well, a model has to learn grammar, facts about the world, how arguments are structured, how code works, and something about how people think and talk. Predicting the next token is a surprisingly demanding task, and it turns out that a very large network trained on a very large amount of text, to do nothing but this, ends up with astonishing abilities.

## Why now?

So we can return to the question we started with. The perceptron is from 1943, and backpropagation, the training method we'll look at in the next part, was popularised in 1986. Why did it take until the 2010s for any of this to take off?

::fig /diagrams/neural-nets-and-transformers/whynow.png | Data, compute and tricks arriving together. | 
::fig /diagrams/neural-nets-and-transformers/timeline.png | A timeline from 1943 to 2017. | 

**Data.** Neural networks are hungry. A network with millions of parameters needs millions of examples to avoid just memorising them, and for most of the 20th century such datasets didn't exist. Then the internet happened. ImageNet, a dataset of over a million labelled photographs assembled by Fei-Fei Li's team and released in 2009, gave researchers something big enough to train on. And for language, the entire web is a training set, billions of pages of text that people wrote for other reasons.

**Compute.** Training a network takes an astronomical number of multiplications, and a CPU does them one after another. But as we saw in the chapter on how a GPU works, a GPU is built to do thousands of simple calculations at once, and a neural network is made almost entirely of matrix multiplication, which suits it perfectly. In 2012, Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton trained a neural network called AlexNet on two gaming graphics cards, and it won the ImageNet competition by such a margin that the field changed overnight. Since then the computing used for the largest training runs has grown by a factor of billions.

**Tricks.** Meanwhile a bunch of practical improvements made deep networks easier to train: ReLU activations, smarter ways of picking the starting weights, techniques like *dropout* and *normalisation* that make training more stable, better optimisers, and ultimately the transformer's architecture, which suits parallel hardware far better than recurrence did.

None of these was the sole key; it was the combination. The big idea was ready decades before the data and the hardware were, and when they arrived, things happened fast.

## The catch: where do the weights come from?

There's one gap in our story, and it's the biggest one. We said the network has a big pile of weights, and that training finds good values for them. But we haven't said how. A modern language model has hundreds of billions of weights, each of which starts as a random number. A network with random weights outputs rubbish, so we need a way to turn that rubbish into something sensible.

::fig /diagrams/neural-nets-and-transformers/trainpreview.png | Random weights, a cost measurement and a nudge loop. | 

The answer is a surprisingly simple and elegant piece of calculus, and it's the subject of the next part of this series. In short: we measure how wrong the network is, with a single number called the **cost**. Then, for every single weight, we work out whether nudging it up or down would make the cost smaller, and we nudge it a tiny amount in that direction. Then we repeat this, billions of times, on billions of examples.

That process is called **gradient descent**, and working out the nudge for every weight in one efficient sweep is called **backpropagation**. Together they're what make a neural network a *learning* machine, rather than just a large pile of arithmetic. Let's take a look at how they work.
