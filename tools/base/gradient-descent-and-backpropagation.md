<!-- chunk 2313.3293c51d156f45ba.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/gradient-descent-and-backpropagation/hero.png | A 3D representation of gradient descent. | 2400x1049

How do neural networks actually learn? You'll often hear people say that we tweak the weights and biases based on some cost function, and intuitively this makes sense, but if you really interogate that thought it's pretty vague.

What is this cost function? How do we know which of the millions and billions of weights and biases to adjust, and in which direction?

*This is part two of a three part series explaining how LLMs actually work under the hood.*

This is part two of the series on how LLMs work. In the last part we met the neural network as a big pile of adjustable dials, and left a question hanging: how do we find the right setting for all of them? The answer takes a little calculus, so we'll go slowly, and build everything up from a single dial.

## Measuring how wrong we are

A network learns by being told how wrong it is, so the first piece of machinery is a number that says how wrong. That number is the loss, and the whole training process is a search for the settings that make it small. Everything else in this chapter is about how to move the dials once you know the number.

The loss is a function of every weight in the model, which for a large network means billions of inputs and one output. Writing that function down in full is hopeless, since a single line of it would fill a library. The useful question is not what the loss is but how it changes when you nudge one dial, and that question has a small and local answer.

The simplest loss for a regression problem is the squared difference between the prediction and the target. Square it so that being wrong in either direction costs the same, and average over every example in the batch so the number does not grow with the size of the dataset. The choice of loss is a statement about what you want the model to care about, and it is easy to get wrong. A loss that punishes large errors quadratically makes the model obsess over its worst examples, which is right when a big error is catastrophic and wrong when the data has outliers. A loss that punishes them linearly is more forgiving and converges more slowly.

::fig /diagrams/gradient-descent-and-backpropagation/sq.png | Squared error turns a difference into a cost that punishes large misses hardest.

Averaging matters more than it sounds. A sum over ten examples and a sum over ten thousand are different numbers, and a learning rate tuned for one will be wrong for the other. Dividing by the count makes the loss a property of the model rather than a property of how much data you happened to use. The loss is a single number standing in for a whole model's behaviour, which is a compression so violent that it is worth being suspicious of. A model can lower its loss by getting better at the examples it sees most and worse at the ones it sees rarely, and the number will fall while the model gets worse. That is why training is judged on data the model never saw.

The split between training and validation data is the only defence against that, and it is not a formality. A model that scores well on the data it was trained on has told you nothing except that it can memorise. A model that scores well on data it has never seen has told you something about the problem, and every claim about a model's quality is really a claim about the second number.

::fig /diagrams/gradient-descent-and-backpropagation/avg.png | Averaging the loss over the batch keeps the number comparable as the batch size changes.

A natural question is why we do not solve for the best weights directly. For a straight line fitted to data there is a formula, and it gives the answer in one step with no searching at all. For a network with a nonlinearity between every layer there is no such formula, because the loss cannot be inverted. The second natural question is why we do not search randomly, trying settings until one works. The number of settings is astronomical: a model with a billion weights, each of which could take a thousand useful values, has more combinations than there are atoms in the solar system. Random search would need longer than the age of the universe to do worse than a single gradient step.

::fig /diagrams/gradient-descent-and-backpropagation/cost1.png | A single weight against the loss. Training is looking for the bottom of this curve.

Classification problems use a different loss, because the output is a probability rather than a quantity. Cross entropy compares the predicted probability for the correct class with the ideal of one, and it punishes confident mistakes far more than uncertain ones. A model that says 0.9 for the wrong answer pays about 2.3, and one that says 0.99 pays about 4.6.

A third loss is worth knowing because it explains a lot of the field's habits. Mean absolute error punishes every mistake in proportion to its size, which sounds fairer and behaves worse near the minimum, because its slope is constant and does not shrink as you arrive. The squared loss has a slope that goes to zero at the bottom, which is what lets a fixed step size settle rather than bounce.

::fig /diagrams/gradient-descent-and-backpropagation/xent.png | Cross entropy grows without bound as the predicted probability for the right answer falls.

The reason cross entropy is paired with a softmax is a small piece of algebra worth knowing. The derivative of the combination collapses to the difference between the predicted probability and the target, which is exactly the error you would have guessed. That clean derivative is not an accident of notation, it is why the pair is used together everywhere. Whatever the loss, the requirement is the same: it has to be differentiable, so the machinery in the next section has something to work with. A loss that steps, or sorts, or makes a hard decision, has no slope to follow and cannot be trained by this method.

## Slope, and the chain rule

A derivative is the answer to a question about a tiny change. Nudge the input by a small amount and the derivative says how far the output moves. For a straight line that answer is the same everywhere, and for a curve it changes from point to point, which is why the derivative is itself a function. A derivative that never changes is the special case, not the rule.

::fig /diagrams/gradient-descent-and-backpropagation/worked.png | The derivative at a point is the slope of the tangent line there.

The numerical check is worth the two lines of code it costs, because the analytic gradient is where a hand-written implementation goes wrong. Write the backward pass for a new layer, run the check on a small input, and compare every entry with the estimate from a finite difference. A relative error of one part in a hundred million means the maths is right, and one in a hundred means it is not.

::fig /diagrams/gradient-descent-and-backpropagation/numeric.png | Estimating the slope by measuring the change over a small step.

You can estimate a derivative without any calculus at all, by measuring the loss at a point, measuring it again a tiny distance away, and dividing the difference by the distance. That is the numerical gradient, and it is how every serious implementation checks its own maths. A step of 0.0001 in each direction gives an estimate good to about six digits.

With a single dial the search is easy. Compute the slope and step in the opposite direction, because the slope points uphill and the loss is downhill. Repeat, and the dial walks towards the bottom of the curve. The shape of the curve near the minimum decides how large a step you can take, and that shape is not something you choose. In a narrow valley the step has to be small in one direction and could be large in another, and a single number cannot express both. That mismatch is why adaptive methods that keep a separate step size per weight became the default.

::fig /diagrams/gradient-descent-and-backpropagation/lr.png | The learning rate decides how far each step goes. Too small and it crawls, too large and it overshoots.

The size of the step is the learning rate, and it is the most consequential number in training. Too small and the model takes a week to learn what it could learn in an hour. Too large and each step jumps over the valley and lands higher on the other side, which produces a loss that grows rather than falls.

There is a simple test for a learning rate that is too large, which is to plot the loss for the first hundred steps. A healthy run falls quickly and then settles into a noisy decline. A run that spikes, or that oscillates between two values, is stepping too far, and patience will not fix it. In a network there is not one dial but millions, so the derivative becomes a vector with one entry per dial. That vector is the gradient. Each entry answers the same local question, which is how far the loss moves if this one weight is nudged and everything else is held still.

The vector has the same number of entries as the model has weights, which for a large model is more numbers than the training data contains tokens. That is not a problem, because the vector is computed and used in one step and never stored in full. What is stored is the weights themselves, and the gradient is a temporary the size of the model.

::fig /diagrams/gradient-descent-and-backpropagation/partials.png | Partial derivatives: one slope per dial, each measured with the others held still.

The magnitude is the part people ignore and it carries real information. A weight with a large gradient is one whose change would move the loss a lot, which usually means it is doing something important or something wrong. Watching the distribution of gradients across layers is how you find a layer that has stopped learning. A layer whose gradients have collapsed to zero is a layer that is no longer part of the model.

::fig /diagrams/gradient-descent-and-backpropagation/sign.png | The sign of the derivative says which way to move. The size says how much it matters.

The gradient points in the direction of steepest increase, which is a fact about vectors rather than about calculus. Move along it and the loss rises as fast as it can, so move against it and the loss falls as fast as it can. That single sentence is the whole of gradient descent. The size of the gradient is a signal about the surface rather than about the model. A gradient that has become tiny in every direction means the surface is flat there, which could be a good minimum or a plateau that goes on for miles. Distinguishing the two is a matter of looking at the loss rather than the gradient, which is why both are logged.

::fig /diagrams/gradient-descent-and-backpropagation/gradarrow.png | The gradient points uphill. Training steps the other way.

The order of the data is a variable too, and it interacts with everything else. Showing the model the easiest examples first lets it find a rough solution quickly and then refine it, which is a curriculum. Showing it a random order is the default because it is unbiased. Neither is right in general, and the difference shows up when the data has a strong internal structure, such as a set of tasks of very different difficulty.

::fig /diagrams/gradient-descent-and-backpropagation/update.png | One update: each weight moves a little against its own partial derivative.

There is an alternative to using the gradient, which is to move one dial at a time. Coordinate descent changes a single weight, measures whether the loss improved, and moves to the next. It works and it needs no calculus, but a network has too many weights for the approach to finish: a million coordinates and a thousand passes over each is a billion measurements for one step. The gradient's advantage is that it costs about the same as one evaluation of the loss, no matter how many weights there are. That is the fact that makes deep learning possible, and it comes from the chain rule rather than from any cleverness in the optimiser.

::fig /diagrams/gradient-descent-and-backpropagation/fog.png | You can only see the slope under your feet, so you take a step and look again.

The landscape picture is worth keeping even though it misleads. Imagine standing on a hillside in fog, able to feel only the slope under your feet, walking downhill one step at a time. You would reach the bottom of the valley you are in, which may not be the lowest valley on the mountain, and that is the limitation this method has.

The picture also explains why the starting point matters and why nobody worries about it. Two runs from different random starting points land in different places, and both are usually good enough. The exception is a model whose layers are badly scaled, where the starting point puts the model on a part of the surface with no slope at all, and the run never moves.

::fig /diagrams/gradient-descent-and-backpropagation/land1.png | A loss surface with one obvious valley. Real ones have far more structure than this.

The fog metaphor has one more consequence that people miss. A step that is a good size on a gentle slope is a bad size near a cliff, and the gradient says nothing about how far the cliff is. Practical training therefore watches the size of the gradient as well as the loss, and cuts the step when the gradient suddenly grows.

::fig /diagrams/gradient-descent-and-backpropagation/land2.png | Two valleys at different depths. Gradient descent finds the one it started above.

In a hundred dimensions the intuition gets worse, not better. The number of directions you could step in grows with the dimension, and the chance that a random direction points towards a better place stays about the same. That is why high dimensional optimisation is easier in practice than the two dimensional pictures suggest. The pictures are drawn for humans, and the objects they describe do not behave that way.

## Backpropagation

The gradient is easy to write down and hard to compute, because the loss depends on the weights through a chain of layers. Change one weight in the first layer and every layer after it sees a different input, so the effect on the loss is a product of many small effects rather than a single one. The chain rule is the tool for exactly that situation. If a change in x moves y by twice as much, and a change in y moves z by three times as much, then a change in x moves z by six times as much. Multiply the local slopes along the path, and you have the slope of the whole path.

::fig /diagrams/gradient-descent-and-backpropagation/chain.png | The chain rule multiplies local slopes along the path from a weight to the loss.

Residual connections are the structural answer to the vanishing gradient, published by Kaiming He and colleagues in 2015. Instead of a layer computing its output from its input, it computes a change to add to its input, so the gradient can flow backwards along the addition without passing through the layer at all. That change made networks with a hundred layers trainable, and it is now in almost every large model.

::fig /diagrams/gradient-descent-and-backpropagation/tiny.png | A tiny network, where the path from each weight to the loss can be followed by hand.

A network is a long chain of that kind, so the derivative of the loss with respect to a weight in the first layer is a product with one factor per layer between them. Computing each of those products separately for each weight would be wasteful, because almost all of the work is shared, and the algorithm that shares it is backpropagation.

Backpropagation runs the network forwards once, keeping every intermediate value, and then walks backwards from the loss. At each layer it takes the derivative arriving from the layer above and multiplies it by the local derivative of that layer, which gives the derivative for the layer below and the gradient for that layer's weights. The factor of three is worth putting in context, because it decides how training budgets are spent. If a forward pass costs one unit, a backward pass costs about two, since it does the same arithmetic in reverse plus the weight gradients. A training step is therefore three times the cost of answering a question, which is why serving a model is so much cheaper than building one.

::fig /diagrams/gradient-descent-and-backpropagation/fwdback.png | One pass forwards to get the loss, one pass backwards to get every gradient.

The memory cost is the part that surprises people. Backpropagation needs the intermediate values from the forward pass, because the local derivative of a layer depends on what went into it. Every activation is therefore kept alive until the backward pass reaches it, which for a deep model is why training needs several times the memory that inference does. A model that runs in eight gigabytes can need forty to train, and the gap is entirely activations.

::fig /diagrams/gradient-descent-and-backpropagation/reuse.png | Each layer's local derivative is computed once and reused by every weight that depends on it.

The saving is enormous and it is the reason deep learning is practical at all. A naive approach computes one gradient per weight by nudging that weight and re-running the network, which for a model with a billion weights costs a billion forward passes. Backpropagation costs one forward pass and one backward pass, which is a factor of about three over the forward pass alone.

A worked example makes the sharing concrete. Take a two layer network with one input, one hidden unit and one output. The forward pass computes the hidden value, then the output, then the loss. The backward pass starts with the derivative of the loss with respect to the output, multiplies by the derivative of the output with respect to the hidden value, and arrives at the derivative for the first layer's weight. Each of those factors was already computed during the forward pass, which is the whole trick. The derivative of the nonlinearity at a point is a number you could have stored when you passed through it, and backpropagation stores it. Nothing is recomputed and nothing is approximated, which is why the result is exact to within floating point.

::fig /diagrams/gradient-descent-and-backpropagation/blame.png | Backpropagation assigns blame: how much each weight contributed to the final error.

David Rumelhart, Geoffrey Hinton and Ronald Williams published the version that made it famous in 1986, though the idea had been discovered several times before and the chain rule itself is older than computing. What changed in 1986 was the demonstration that it worked on networks with hidden layers, which had been the open problem for a decade. When that memory does not fit, the standard trick is gradient checkpointing. Instead of keeping every activation, the forward pass keeps a few and recomputes the rest when the backward pass needs them, which trades arithmetic for memory at a ratio of about one extra forward pass. It is the same bargain a cache makes, and it is why a model can be trained on a card that could not hold its activations.

::fig /diagrams/gradient-descent-and-backpropagation/matrix.png | The same gradient computed for a whole layer at once, as matrix multiplications.

The arithmetic in a layer is a matrix multiply followed by a nonlinearity, so the backward pass is a matrix multiply by the transpose followed by the derivative of the nonlinearity. That is why the operation is fast on a graphics card, and why the hardware and the algorithm grew up together. A modern accelerator does almost nothing but multiply matrices, and backpropagation is almost nothing but matrix multiplies.

The graph a framework records is not the model you wrote, it is the operations the model performed on the data you gave it. A loop becomes a chain of nodes, a branch becomes a choice of path, and the shape of the data is baked into every node. That is why a model built for one input size cannot usually be run at another without rebuilding it.

Frameworks differ in when they build that graph. The eager style records operations as they happen, which makes the code look like ordinary Python and the graph disappear as soon as the backward pass finishes. The graph style builds the whole thing first and runs it later, which is faster and harder to debug. The trade is the one every compiler makes.

::fig /diagrams/gradient-descent-and-backpropagation/autodiff.png | Automatic differentiation records the operations and replays them backwards.

The general form of the idea is automatic differentiation, and it is why nobody writes gradients by hand any more. A framework records every operation as the network runs, building a graph of what depended on what, and then walks that graph backwards applying the chain rule at each node. The programmer writes the forward pass, and the backward pass comes out of it.

The derivative of a rectified linear unit is the simplest function in the chapter: one where the input was positive, zero where it was negative, and undefined exactly at zero. In practice the implementation picks zero and nobody notices. The interesting consequence is that a ReLU network is a piecewise linear function, so its loss surface is made of flat facets joined at creases rather than a smooth bowl.

::fig /diagrams/gradient-descent-and-backpropagation/sym.png | The same expression as a graph. Differentiation is a walk over the graph, not a separate program.

There are two ways to organise that walk, and the difference is which direction you go. Forward mode pushes derivatives from inputs to outputs and costs one pass per input, which is hopeless when there are a billion inputs. Reverse mode pushes from the output back to the inputs and costs one pass for the whole gradient, which is exactly the shape of the problem here.

## What can go wrong

Training a network is an optimisation problem with billions of dimensions, and it fails in ways that are worth knowing before you meet them. The failures are consistent enough that most of the practical craft of training is a response to one of them. The first is the learning rate, which is the number that decides how far each step goes. A rate that is too high produces a loss that bounces or grows, and a rate that is too low produces a loss that falls so slowly that you give up before the model does. Finding it is usually a short experiment: try a few values, plot the first hundred steps, and keep the largest one that still falls smoothly.

Warmup is the counterintuitive part of a schedule, and it exists for a practical reason. At the start the weights are random, so the gradient is large and the direction is meaningless, and a full size step in a meaningless direction can put the model somewhere it never recovers from. Starting with a tiny step and growing it over a few thousand batches lets the model find its footing first.

The schedule most models use now is a warmup followed by a cosine decay. The rate climbs over the first few thousand steps, holds near its maximum, and then follows a cosine curve down to almost zero by the last step. The shape is arbitrary and the behaviour is not: the end of training is when the model is close enough to a minimum that small steps matter.

::fig /diagrams/gradient-descent-and-backpropagation/sched.png | A learning rate schedule starts large to move fast and shrinks later to settle.

The second is the shape of the landscape. A saddle point is flat in some directions and curved in others, and a network with millions of parameters has an enormous number of them. The old fear was local minima, a valley with no way out, and the modern understanding is that in high dimensions the saddles are the problem and the minima are usually good enough.

Mixed precision is a hardware answer to the cost of all this. Storing the weights and activations in sixteen bits halves the memory and doubles the throughput, at the price of a range too small for some of the arithmetic. The standard arrangement keeps a master copy of the weights in 32 bits, computes in 16, and scales the loss up so small gradients do not underflow to zero.

::fig /diagrams/gradient-descent-and-backpropagation/local.png | A local minimum, a global minimum and a saddle point on the same surface.

The third is the vanishing gradient, and it is the one that kept deep networks from working for twenty years. Each layer multiplies the derivative by its own local slope, and a sigmoid's slope is at most 0.25. A hundred layers therefore multiply the gradient by 0.25 a hundred times, which is a number with sixty digits after the decimal point.

The opposite failure exists too, and it is just as fatal. If the local slopes multiply to something above one, the gradient grows with depth until it overflows to infinity, and the loss becomes not a number. The standard defence is gradient clipping, which rescales the whole gradient vector when its length passes a threshold, so one bad batch cannot destroy a week of training.

The arithmetic of the collapse is worth doing once. A sigmoid's derivative is at most 0.25, and a chain of a hundred of them multiplies to 0.25 to the power of a hundred, which is about ten to the minus sixty. A gradient that small is not merely slow, it is smaller than the precision of a 32-bit float, so it arrives at the first layer as zero.

::fig /diagrams/gradient-descent-and-backpropagation/vanishprod.png | Each sigmoid layer shrinks the gradient. Stack enough of them and nothing arrives at the first layer.

The fix was to change the nonlinearity. A rectified linear unit passes the gradient through unchanged whenever its input is positive, so the product along a deep chain stays near one instead of collapsing. That change, popularised around 2011, is a large part of why networks with dozens of layers became trainable. Normalisation layers are the other structural fix, and they work on the scale of the activations rather than the gradient. Batch normalisation, published by Sergey Ioffe and Christian Szegedy in 2015, rescales each feature to have zero mean and unit variance across the batch before passing it on. Layer normalisation does the same across the features of a single example, which is what a transformer uses because its batches are sequences of different lengths.

What normalisation buys is a loss surface that is easier to walk on. Without it, a change in one layer's weights alters the scale of everything downstream, so the gradient points in a direction that is right for the current scale and wrong for the next step. With it, the scale is pinned and the same learning rate means the same thing at every depth.

::fig /diagrams/gradient-descent-and-backpropagation/curve.png | Sigmoid squashes the gradient. ReLU passes it through.

The fourth is overfitting, where the model learns the training set rather than the pattern behind it. The symptom is a training loss that keeps falling while the validation loss turns upwards, and the cures are all versions of making the model work harder for the same answer. Dropping units at random, penalising large weights and stopping early are the three that survived.

Weight decay is the oldest of the cures and the easiest to explain. Add a small penalty proportional to the size of the weights to the loss, and the model pays for being confident in a way the data does not support. The effect is to pull every weight gently towards zero at every step, which is why the technique is also called regularisation by shrinkage.

Dropout is the strangest of the three cures, published by Nitish Srivastava and colleagues in 2014. At every training step a random fraction of the units are switched off, so the model cannot rely on any single one of them and has to spread the work. At test time nothing is switched off and the whole model is used, which is why dropout looks like a bug until you see the result.

::fig /diagrams/gradient-descent-and-backpropagation/overfit.png | Training loss keeps falling while validation loss turns up. That gap is overfitting.

The fifth is scale, which is a problem of a different kind. A model with a hundred billion parameters does not fit on one machine, so the work has to be split across thousands of accelerators that must agree on the gradient at every step. That is an engineering problem rather than a mathematical one, and it is where most of the effort in training a large model actually goes.

The communication is the bottleneck in that arrangement, not the arithmetic. Every accelerator computes a gradient for its own slice, and the update needs the average, so the gradients have to be exchanged at every step. That exchange is why the interconnect between the chips matters more than their individual speed once a model is large enough to need more than one.

Scaling laws are the empirical finding that makes the expense worth it. The loss of a language model falls as a power law in the number of parameters, the amount of data and the amount of compute, and the exponents are stable enough to predict the next model from the last one. The paper that made this concrete, by Jared Kaplan and colleagues in 2020, is why the field stopped guessing about size and started budgeting for it.

The exponents also say what to spend on. If the loss falls faster with data than with parameters, a model that is too large for its dataset is wasting compute, and a model that is too small is wasting data. Training for far more tokens than the early models used is a direct consequence of measuring which exponent was steeper.

::fig /diagrams/gradient-descent-and-backpropagation/scale.png | Splitting one update across many machines, and the communication that costs more than the arithmetic.

The optimisers that people reach for are answers to the first and second problems. Momentum, published by Boris Polyak in 1964, keeps a running average of past gradients so that a consistent direction builds speed and a noisy one cancels out. Adam, published by Diederik Kingma and Jimmy Ba in 2015, does the same for each weight separately and scales the step by how much that weight has been moving.

Initialisation is the third piece of the same puzzle and the least visible. If every weight starts at the same value, every unit in a layer computes the same thing and receives the same gradient, and the layer never breaks its symmetry. If the weights start too large the activations explode, and too small and they vanish. Xavier Glorot's rule from 2010 and Kaiming He's from 2015 set the starting scale from the number of inputs and outputs, and they are the reason a deep network can be trained without a careful hand. The rule is a variance argument rather than a guess: pick the scale so that the variance of the activations is the same going in as coming out.

::fig /diagrams/gradient-descent-and-backpropagation/mom.png | Momentum accumulates past gradients, so a consistent slope builds speed.

Adam's two averages are a mean and a variance, and dividing by the square root of the second is what makes it work. A weight whose gradient has been consistently large gets a smaller effective step than one whose gradient has been small and noisy, so every weight moves at a comparable rate regardless of its scale. That is a strong assumption about what you want, which is why some problems still prefer plain momentum.

The optimiser is also where most of the tuning happens in practice, and the defaults are good enough that people rarely change them. A learning rate of 0.001, two decay rates of 0.9 and 0.999, and a small constant to avoid dividing by zero is the configuration that trains most models. The interesting choices are elsewhere, which is a sign that the optimiser problem was solved before the architecture problem was.

::fig /diagrams/gradient-descent-and-backpropagation/adam.png | Adam keeps two running averages per weight and divides one by the other.

The training loop that comes out of all this is short enough to describe in a sentence. Take a batch of examples, run them forwards, compute the loss, run backwards to get the gradient, and nudge every weight a little against it. Repeat a few hundred thousand times, and the numbers in the model end up arranged so that the loss is small. Nothing in that description says what the model is for, and nothing needs to.

Batch size is the other number people tune, and it trades noise against throughput. A batch of thirty-two gives a noisy gradient and a fast step, while a batch of a thousand gives a smooth gradient and a slow one. The useful fact is that the noise scales as the inverse square root of the batch, so doubling the batch buys about forty percent less noise and rarely more.

::fig /diagrams/gradient-descent-and-backpropagation/loop.png | The training loop: forward, loss, backward, update, repeat.

There is a second effect of small batches that matters more than the noise, which is the number of updates. Ten thousand examples seen in batches of ten give a thousand updates, and the same examples in batches of a thousand give ten. Training progress tracks the number of updates more closely than the number of examples, which is why small batches often reach a good model in fewer passes over the data.

The last thing worth knowing is that none of this guarantees a good model. Gradient descent finds a place where the gradient is small, and whether that place is useful depends on the architecture, the data and the loss, none of which the optimiser knows about. The optimiser gets you to the bottom of whatever landscape you built, and the building is the part that takes judgement rather than arithmetic.

::fig /diagrams/gradient-descent-and-backpropagation/sgd.png | Stochastic gradient descent: each batch gives a noisy estimate of the true gradient, and the noise is useful.

The word stochastic in stochastic gradient descent is doing real work. Each batch is a sample, so each gradient is an estimate with noise in it, and the noise is not a nuisance. It shakes the model out of shallow valleys, it makes the order of the data matter, and it is why shuffling the dataset between epochs is a real technique rather than a formality.

The last thing worth knowing is that none of this guarantees a good model. Gradient descent will find a place where the gradient is small, and whether that place is useful depends on the architecture, the data and the loss, none of which the optimiser knows anything about. The optimiser is a way of getting to the bottom of whatever landscape you gave it, and building the right landscape is the rest of the field.
