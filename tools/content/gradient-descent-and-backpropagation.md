<!-- chunk 2313.3293c51d156f45ba.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/gradient-descent-and-backpropagation/hero.png | A 3D representation of gradient descent. | 2400x1049

How do neural networks actually learn? You'll often hear people say that we tweak the weights and biases based on some cost function, and intuitively this makes sense, but if you really interogate that thought it's pretty vague.

What is this cost function? How do we know which of the millions and billions of weights and biases to adjust, and in which direction?

*This is part two of a three part series explaining how LLMs actually work under the hood.*

---

This is part two of the series on how LLMs work. In the last part we met the neural network as a big pile of adjustable dials, and left a question hanging: how do we find the right setting for all of them? The answer takes just a little calculus, so we'll go slowly, and build everything up from a single dial.

## Measuring how wrong we are

Before a network can improve, it needs a way to tell how badly it's doing. For this, we need a single number that summarises its performance, and that gets smaller as the network gets better. This is the **cost function**, also known as the loss function.

Take our digit recogniser. We show it a picture of a `3`, and it produces ten output values, one per digit. The right answer would be 1 for the output labelled `3` and 0 for all the others. What it actually produces, from a randomly initialised network, might be a muddle of values near 0.1 each. The simplest way to measure the gap is to take the difference between each output and the target, square it, and add them all up:

::fig /diagrams/gradient-descent-and-backpropagation/cost1.png | Cost for one example: a picture of a 3 | 

```
cost = (y0 - 0)^2 + (y1 - 0)^2 + (y2 - 0)^2 + (y3 - 1)^2 + ... + (y9 - 0)^2
```

This is the **squared error**. The squaring does two things: it makes every difference positive, so errors in different directions can't cancel out, and it punishes large mistakes much more than small ones. If the network is confident and right, the cost is close to 0. If it's confident and wrong, the cost is large.

::fig /diagrams/gradient-descent-and-backpropagation/sq.png | Why square the error? | 

That cost is for a single example. To judge the whole network, we average over many examples, perhaps all 60,000 images in the training set. The result is one number which says how well this particular set of weights does on this data. Now training has a clear goal: **find the weights that make this number as small as possible**.

::fig /diagrams/gradient-descent-and-backpropagation/avg.png | From one example to the whole training set | 

For language models, the cost function is a little different, and rather than squared error it's usually **cross-entropy**, which, as we'll see from the chapter on compression, measures how many bits of surprise the model feels when it sees the actual next token. If the model assigned a probability of 0.9 to the true next word, the cost is small (about 0.15 bits). If it gave it 0.001, the cost is large (about 10 bits). Minimising it means pushing probability onto the words that actually appear. In a lovely connection with the earlier chapter, training a language model is exactly the same thing as training a compressor.

::fig /diagrams/gradient-descent-and-backpropagation/xent.png | Cross-entropy: bits of surprise | 

## The landscape

::fig /diagrams/gradient-descent-and-backpropagation/land1.png | The cost landscape with one weight | 

Here's a useful way to picture it. The cost is a function of all the weights. If a network had just two weights, we could draw this function as a landscape: the two weights are the east-west and north-south position, and the cost is the height. A good set of weights sits in a low valley, and a bad one sits high on a hillside. Training is a search for the bottom of the valley.

A real network has not two weights but millions or billions, so the landscape lives in a space with that many dimensions. We can't picture it, but the maths works exactly the same way, and it's helpful to keep the two-dimensional picture in your head as an analogy.

::fig /diagrams/gradient-descent-and-backpropagation/land2.png | Two weights: cost becomes height | 

How do you find the bottom of a valley when you can't see the whole landscape? Imagine you're standing on a hillside in thick fog. You can't see where the valley is, but you can feel the ground under your feet and tell which direction slopes downhill. So you take a step that way, then check again, and repeat. You'll eventually end up in a low spot.

::fig /diagrams/gradient-descent-and-backpropagation/fog.png | Downhill in the fog | 

That's the whole of **gradient descent**. We just need to work out how to measure the slope.

## Slope and derivatives

Start with the simplest case: a function of one variable. Say the cost `C` depends on a single weight `w`. The slope of the curve at any point tells us how much `C` changes if we nudge `w` a little. That slope is the **derivative**, written `dC/dw`.

If the derivative is positive, increasing `w` increases the cost, so we should decrease `w`. If it's negative, increasing `w` reduces the cost, so we should increase it. And the bigger the slope, the more sensitive the cost is, and the larger the change we might make. Put that together and you get a one-line rule:

::fig /diagrams/gradient-descent-and-backpropagation/sign.png | The sign of the slope tells you which way | 

```
w_new = w_old - learning_rate * dC/dw
```

The minus sign makes us go *downhill*, and the **learning rate** is a small number, like 0.01, that controls the size of each step. Repeat the rule many times and `w` rolls down the curve to the bottom.

Let's try it. Say `C = (w - 3)^2`, which has its minimum at `w = 3`. The derivative is `2(w - 3)`. Start at `w = 0` with a learning rate of 0.1:

```
step 0: w = 0.00   slope = -6.00   w -> 0.00 + 0.60 = 0.60
step 1: w = 0.60   slope = -4.80   w -> 0.60 + 0.48 = 1.08
step 2: w = 1.08   slope = -3.84   w -> 1.08 + 0.38 = 1.46
step 3: w = 1.46   slope = -3.07   w -> 1.46 + 0.31 = 1.77
...
```

Each step gets us closer to 3, and the steps naturally get smaller as we approach, since the slope flattens out near the bottom. Without any search, and just by following the slope, we've found the minimum.

::fig /diagrams/gradient-descent-and-backpropagation/worked.png | Rolling down c = (w - 3)^2, learning rate 0.1 | 

The learning rate matters a lot. If it's too small, we creep along and it takes forever. If it's too large, we overshoot the valley and bounce from one side to the other, and with a large enough value we fly off the edge entirely and the cost explodes. Picking a good learning rate is one of the most important practical decisions in training a network.

::fig /diagrams/gradient-descent-and-backpropagation/lr.png | The learning rate | 

## Many dimensions

Now suppose the cost depends on many weights, `w1, w2, w3, ...`. We can ask the same question about each one separately: if I nudge *just this weight*, holding all the others fixed, how does the cost change? That's a **partial derivative**, written `∂C/∂w1`.

If you collect all of them into a single list, you get the **gradient**, written `∇C`:

::fig /diagrams/gradient-descent-and-backpropagation/partials.png | One partial derivative per weight | 

```
∇C = [ ∂C/∂w1, ∂C/∂w2, ∂C/∂w3, ... ]
```

The gradient is a vector with one number per weight, and it has a lovely geometric meaning: it points in the direction of **steepest uphill**. So to go downhill as quickly as we can, we step in the opposite direction, minus the gradient. And that gives us the same update as before, applied to every weight at once:

::fig /diagrams/gradient-descent-and-backpropagation/gradarrow.png | The gradient points uphill. we go the other way. | 

```
weights_new = weights_old - learning_rate * ∇C
```

Notice how much information the gradient carries. It doesn't only say which way to go: each entry says how much each individual weight matters. A weight with a large partial derivative has a big effect on the cost and gets a large nudge. One with a derivative near zero barely matters at this point, and is left alone. We've answered the question from the start of this chapter: how do we know *which* of billions of weights to adjust, and in which direction? We compute the gradient.

::fig /diagrams/gradient-descent-and-backpropagation/update.png | The update rule | 

But that raises the real question: how do we actually compute it?

## Why it's hard

A simple way to find a derivative is to try it. Nudge a weight by a tiny amount, run the whole network again, and see how much the cost changes. That's the **numerical derivative**, and it works, but think of the cost. For a network with a billion weights, you'd need a billion extra runs of the network, to get the gradient for a single step. And training takes millions of steps. This is hopeless.

::fig /diagrams/gradient-descent-and-backpropagation/numeric.png | Why not just try every nudge? | 

What we need is a way to get all the partial derivatives in about the same time it takes to run the network once. In 1986, David Rumelhart, Geoffrey Hinton and Ronald Williams published a paper that showed how, and made neural networks practical. The idea, **backpropagation**, had been discovered several times before in other fields, but their paper brought it to prominence. And it's a very elegant application of one of the first rules you learn in calculus: the chain rule.

## The chain rule

Imagine a chain of dependencies. `w` affects `a`, `a` affects `z`, and `z` affects the cost `C`. If a small nudge in `w` causes `a` to change by a certain amount, which causes `z` to change by some other amount, then the total effect on `C` is those effects multiplied together:

::fig /diagrams/gradient-descent-and-backpropagation/chain.png | The chain rule | 

```
dC/dw = (dC/dz) * (dz/da) * (da/dw)
```

This is the **chain rule**. In words: how sensitive is the cost to a weight? It's how sensitive the cost is to the next thing downstream, times how sensitive *that* is to the thing after it, and so on back to the weight. A neural network is, at heart, a long chain of simple steps, so the chain rule applies naturally.

Let's work an example with the tiniest network possible: one input, one neuron in each of two layers, no extras.

::fig /diagrams/gradient-descent-and-backpropagation/tiny.png | The tiniest network: two neurons in a row | 

```
a1 = sigmoid(w1 * x + b1)       first neuron
a2 = sigmoid(w2 * a1 + b2)      second neuron (the output)
C  = (a2 - target)^2            the cost
```

To work out how the cost changes when we adjust the last weight `w2`, we trace the chain. `w2` affects the weighted sum `z2 = w2 * a1 + b2`, which affects `a2 = sigmoid(z2)`, which affects `C`.

```
∂C/∂w2 = ∂C/∂a2 * ∂a2/∂z2 * ∂z2/∂w2
       = 2(a2 - target) * sigmoid'(z2) * a1
```

Each of the three pieces is easy. The first is the derivative of the squared error. The second is the slope of the activation function at the point where it was working, and the third is simply the input to that weight, `a1`. Multiply them together and we have the exact gradient for `w2`.

You can read the result sensibly. The nudge for `w2` is large if the output was wrong by a lot, if the neuron wasn't saturated (the slope of the activation was meaningful), and if the input `a1` was large. A weight attached to an input that was zero gets no blame, since it made no difference.

Now the weight in the first layer, `w1`. Its effect on the cost has to travel through more steps, `w1 → z1 → a1 → z2 → a2 → C`, so the chain is longer:

```
∂C/∂w1 = ∂C/∂a2 * ∂a2/∂z2 * ∂z2/∂a1 * ∂a1/∂z1 * ∂z1/∂w1
```

But look carefully at that. The first two terms, `∂C/∂a2 * ∂a2/∂z2`, are exactly the same as the first two terms we already computed for `w2`. We don't need to compute them again. And that's the heart of the algorithm.

::fig /diagrams/gradient-descent-and-backpropagation/reuse.png | Earlier layers reuse later work | 

## Backpropagation

The key observation is that the gradients for the earlier layers *reuse* the work from the later layers. So instead of computing each derivative from scratch, we compute them in a clever order, starting from the end of the network and working backwards, passing along a running total.

The algorithm has two halves:

::fig /diagrams/gradient-descent-and-backpropagation/fwdback.png | Forward pass, then backward pass | 

1. **The forward pass.** Run the network on an example, from input to output, and keep every intermediate value: each weighted sum and each activation. We need them later. At the end, compute the cost.

2. **The backward pass.** Start at the cost and work backwards, layer by layer. At each layer, use the stored values to work out two things: how the cost depends on that layer's weights (which is the gradient we want), and how the cost depends on the layer's *inputs*, which is passed back to the layer before to continue the chain.

The quantity that gets passed backwards is often called the **error signal**, or the delta for a layer. It says "here's how much the cost would change if this neuron's output changed a little." Each layer takes the error signal coming from the layer ahead, multiplies it by the local slopes, and passes it to the previous layer through the same weights that the forward pass used, only in reverse.

It's helpful to think of the process as the network assigning *blame*. The output is wrong, so the cost is high. Blame flows backwards along the connections: neurons that contributed strongly to the error get a lot of it, and those that didn't get little. The weights in the final layer are adjusted according to the blame they've received, and the remaining blame is split up among the previous layer's neurons in proportion to how much each fed into the guilty ones. Then it's passed back again, to the layer before.

::fig /diagrams/gradient-descent-and-backpropagation/blame.png | Backprop as blame | 

The wonderful thing is the cost. A forward pass costs about one multiplication per weight. The backward pass costs about two per weight. So, computing the gradient for all billion weights takes about three times as long as running the network once, instead of a billion times as long. That efficiency is why deep learning is possible at all.

## Matrices make it fast

In practice, all of this is expressed as matrix operations. The weights between two layers form a matrix, and the activations of a layer are a vector, so the forward step for a whole layer is a matrix multiplication followed by an activation function. The backward step is a matrix multiplication by the *transpose* of the same weight matrix, which is the neat mathematical form of "pass the blame back along the same connections".

::fig /diagrams/gradient-descent-and-backpropagation/matrix.png | A layer is a matrix multiply | 

And as we saw in the chapter on GPUs, matrix multiplication is the operation that graphics hardware does best. Better still, we can process many examples at the same time, by stacking them into a matrix, so a single multiplication handles a whole **batch** of images or sentences at once. That's one reason GPUs are so good at training networks.

Writing out the gradients by hand for a big network would be tedious and easy to get wrong, so frameworks like PyTorch and JAX do it automatically. As your code runs the forward pass, the framework quietly records every operation in a graph, and when you ask for the gradients, it walks the graph backwards applying the chain rule at each node. This is called **automatic differentiation**, and it means you can design a new network, made of any differentiable operations, without ever writing a derivative yourself.

::fig /diagrams/gradient-descent-and-backpropagation/autodiff.png | Frameworks record a graph as you run | 

## Putting it together: training

We now have all the pieces. Training a network goes like this:

1. **Initialise** all the weights to small random numbers.

2. **Pick** an example (or a batch of examples) from the training data.

3. **Forward pass:** run the network and compute the cost.

4. **Backward pass:** compute the gradient of the cost with respect to every weight.

5. **Update:** nudge every weight a small step against its gradient.

6. **Repeat** from step 2, until the cost stops improving.

A pass through the entire dataset is called an **epoch**, and training a network might take from a few to hundreds of them.

::fig /diagrams/gradient-descent-and-backpropagation/loop.png | The training loop | 

Why start with random numbers? If every weight started at the same value, every neuron in a layer would compute the same thing and receive the same gradient, so they'd stay identical forever. Randomness breaks the symmetry and lets different neurons take on different roles. The scale of the randomness matters too: too large and the signals explode as they pass through the layers, too small and they fade away, so there are carefully derived recipes for choosing it.

::fig /diagrams/gradient-descent-and-backpropagation/sym.png | Why start random? | 

Here's the first surprise of the whole approach. At the start, the network is complete gibberish, and every weight is meaningless noise. After the first few updates, the network barely changes. But as it goes on, the cost trends down, and after thousands of steps, structure begins to emerge. Nobody tells the network to look for edges, or loops, or the grammar of a sentence. It finds them because they reduce the cost.

::fig /diagrams/gradient-descent-and-backpropagation/curve.png | What training looks like | 

## Stochastic gradient descent

There's one practical problem. To get the true gradient, you'd have to run every example in the training set, and with a dataset of millions of images or trillions of tokens, a single step would take forever. The fix is rather charming: don't bother.

Instead, take a small random sample, a **mini-batch** of perhaps 32 or 1,024 examples, and compute the gradient on just those. It's a noisy estimate of the true gradient, but it's roughly pointing the right way, and it's thousands of times cheaper. This is **stochastic gradient descent**, or SGD. Instead of marching steadily downhill, the network stumbles in a rough zigzag towards the valley, but because we can take so many more steps in the same time, it gets there much faster. And the noise turns out to be useful, as it helps the network jiggle out of poor spots.

::fig /diagrams/gradient-descent-and-backpropagation/sgd.png | Full batch versus mini-batch | 

The plain update rule can be improved with a few ideas, which together make up the **optimisers** that are used in practice:

- **Momentum** keeps a running average of recent gradients, like a ball rolling down a hill. It smooths out the zigzags and builds up speed in a consistent direction.

::fig /diagrams/gradient-descent-and-backpropagation/mom.png | Momentum smooths the zigzag | 

- **Adaptive learning rates**, as in the **Adam** optimiser, keep track of how large the gradients have been for each weight, and give each its own step size: smaller for weights with huge, noisy gradients, larger for those with small, consistent ones.

::fig /diagrams/gradient-descent-and-backpropagation/adam.png | Adaptive step sizes (adam) | 

- **Learning rate schedules** start with a short warm-up, so the early, chaotic steps are gentle, and then gradually shrink the learning rate over the course of training to settle neatly into the valley.

::fig /diagrams/gradient-descent-and-backpropagation/sched.png | A learning rate schedule | 

Adam, and its variant AdamW, is what almost every large language model is trained with today.

## What can go wrong

Gradient descent is simple, but as with most simple things, it's a good deal more subtle in practice.

**Local minima and saddle points.** Our hillside picture suggests we might get stuck in a small dip that isn't the lowest point of the landscape. In low dimensions that's a real danger. But in a space of millions of dimensions, a true local minimum, where the ground rises in *every* direction at once, is exceptionally rare. Far more common are **saddle points**, which curve up in some directions and down in others, and there's nearly always a direction in which to escape. In practice, the dips that SGD does find tend to be roughly as good as one another.

::fig /diagrams/gradient-descent-and-backpropagation/local.png | Local minima and saddle points | 

**Vanishing and exploding gradients.** Because the chain rule multiplies together many numbers, one for each layer, the result can shrink towards zero or blow up. If each of fifty factors is 0.5, the product is vanishingly small and the early layers barely learn. If each is 2, it explodes. Much of the progress in deep learning has been about taming this: ReLU activations, careful initialisation, *residual connections* that give the gradient a shortcut straight through the layers, and *normalisation* layers that keep the values in a sensible range. We'll see the last two in the transformer.

::fig /diagrams/gradient-descent-and-backpropagation/vanishprod.png | Multiply many numbers, get an extreme | 

**Overfitting.** A big network can simply memorise the training data, getting a very low cost on the examples it has seen while failing on new ones, like a student who has memorised the answers to last year's exam. The standard defence is to hold back some data, never used in training, and watch how the network does on that. If the training cost keeps falling while the held-out cost starts to rise, the network is memorising and we should stop. Techniques like *dropout*, which randomly switches off neurons during training, and *weight decay*, which gently pulls the weights towards zero, make it harder to memorise.

::fig /diagrams/gradient-descent-and-backpropagation/overfit.png | Overfitting | 

Interestingly, the largest language models are trained on so much data that they mostly see each piece of text only once, and so memorisation is less of a worry than getting the network big enough to absorb it all.

## Scale

::fig /diagrams/gradient-descent-and-backpropagation/scale.png | Scale | 

It would be wrong to give the impression that all this is neat and tidy. The theory of why gradient descent works so well on such huge, complicated landscapes is still incomplete, and a lot of what's known came from experiment. Researchers have found that the performance of language models improves smoothly and predictably as you increase the number of parameters, the amount of data and the amount of computing used: the so-called **scaling laws**. A bigger network trained for longer on more text gets reliably better, and this has been the driving force behind the race to build larger and larger models.

The numbers are enormous. Training a frontier language model takes something on the order of 10^25 floating point operations: every one of the billions of weights updated hundreds of thousands of times, over trillions of tokens of text, on tens of thousands of GPUs running for months. Yet the algorithm that drives it is the one we've just worked through, in a tiny network of two neurons. Run the forward pass, work out the cost, push the blame backwards with the chain rule, nudge every weight a hair downhill, and do it again.

That's the whole secret. Nobody programs a neural network to understand anything. We build a structure with an enormous number of dials, define what it means to be wrong, and let calculus roll it downhill. In the final part of the series, we'll look at the architecture that makes this most effective for language, and the idea at its centre: attention.
