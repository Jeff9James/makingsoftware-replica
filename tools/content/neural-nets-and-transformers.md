<!-- chunk 4869.258f41ce70ad7970.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

::fig /ai-and-ml/neural-nets-and-transformers/hero.png | A multi-layer perceptron. | 2400x1193

At the core of how modern Large Language Models work is an idea that was first described all the way back in 1943, the perceptron. The idea is that we can teach computers *how to learn* by can mimicking how the human brain works, with artificial neurons connected together in a network.

But if this idea has been around since the Second World War, why has it taken until the last decade for AI to really take off?

*This is part one of a three part series explaining how LLMs actually work under the hood.*

This is part one of the series on how LLMs work. It starts with a single artificial neuron, because everything later in the series is that neuron repeated and connected. By the end of the chapter the same idea will be doing the work of a language model, and the only thing that will have changed is the number of connections.

## A neuron that learns

Warren McCulloch and Walter Pitts described the first artificial neuron in 1943, in a paper that was about logic rather than about learning. Their unit took several inputs, summed them, and fired if the total passed a threshold, which is enough to build AND and OR gates out of neurons and nothing more. The biological comparison is a metaphor rather than a description, and it is worth being honest about how loose it is. A real neuron is a cell with thousands of connections, a chemistry nobody has finished mapping and a timing behaviour the artificial version ignores entirely. The artificial unit keeps the shape of the idea and none of the mechanism.

::fig /diagrams/neural-nets-and-transformers/neuronbio.png | A biological neuron, and the cartoon version of it that the first artificial neurons copied.

The idea that made it a machine rather than a model was Frank Rosenblatt's perceptron, published in 1958. His unit had the same structure, and the difference was that the weights on its inputs could be changed by experience, which is the first time a computer was taught rather than programmed. The threshold is the only nonlinearity in the perceptron and it is a hard one. Everything before it is a weighted sum, which is a linear operation, so the unit is a line and the threshold decides which side of the line counts as a yes. Replace the threshold with a smooth curve and the same unit becomes a building block that can be trained by gradient descent.

::fig /diagrams/neural-nets-and-transformers/neuron.png | One artificial neuron: multiply each input by a weight, add them up, and compare with a threshold.

The arithmetic is small enough to do by hand. Take a few inputs, multiply each by its own weight, add the products and a bias, and pass the total through a step that decides yes or no. The weights say how much each input matters. The bias says how much evidence is needed before the unit fires. The whole unit is a line drawn through the space of inputs.

The bias is the part people forget and it does real work. Without it, a neuron with all its weights at zero produces zero for every input, and the line it draws has to pass through the origin. The bias moves the line, which is the difference between a classifier that separates two classes and one that can only separate classes arranged around zero.

::fig /diagrams/neural-nets-and-transformers/weights.png | The weights decide how much each input contributes. Learning is changing them.

Training is the part worth following closely, because it is the seed of everything later. Show the perceptron an example, compare its answer with the right one, and if they disagree, nudge each weight towards the input that was active. Repeat over many examples and the line moves until it separates the two classes. The learning rule has a geometric reading that makes it obvious. When the unit gets an example wrong, the weight vector is pointing away from the correct answer, and adding the input to it rotates the vector towards that example. Every correction is a small rotation, and the process stops when the vector points somewhere that separates the classes.

::fig /diagrams/neural-nets-and-transformers/step.png | A single step: the line moves towards the examples it got wrong.

The perceptron learning rule has a property worth knowing, which is that it is guaranteed to find a separating line if one exists, and to keep adjusting forever if one does not. That was proved by Novikoff in 1962, and it is the first convergence guarantee in the field. The catch is that it says nothing about which line you get.

::fig /diagrams/neural-nets-and-transformers/line.png | Two classes separated by a line. The perceptron finds one, and only one kind of one.

Rosenblatt built the thing in hardware as the Mark I Perceptron in 1958, with four hundred photocells wired to adjustable potentiometers, and the press treated it as a machine that could see. The New York Times reported that it would one day recognise people and call them by name, which was optimistic by about sixty years. The limitation is the one that nearly killed the field. A single neuron can only draw a straight line, so it can separate anything a straight line separates and nothing else. The classic counterexample is exclusive or, the function that is true when exactly one of its two inputs is true, which cannot be separated by any line at all.

AND and OR are the two functions a single unit can do, and the weights for them are the weights of a decision. AND needs both inputs, so both weights are one and the bias is minus two. OR needs either, so the same weights with a bias of minus one. Nothing was learned in either case, and the arrangement is the whole of the logic.

::fig /diagrams/neural-nets-and-transformers/and.png | AND and OR are separable by a line. XOR is not.

The XOR result is often described as the moment the field learned that one layer was not enough, and the more useful reading is that it learned what a layer can represent. A single layer is a linear classifier, and no amount of training will make a linear classifier nonlinear. The architecture, not the optimiser, was the limit. The result is worth separating from the fuss that followed it. Minsky and Papert proved a limitation of the perceptron, not of neural networks, and they knew a multilayer network could escape it. The book's influence came from how it was read rather than from what it said, which matters every time a result is used to close a field.

::fig /diagrams/neural-nets-and-transformers/xor.png | XOR: the two true cases sit in opposite corners, so no single line separates them.

Marvin Minsky and Seymour Papert published that result in 1969, along with others about what a single layer could not do. The effect on funding was severe enough that the period is still called the first AI winter. The book was correct and the conclusion drawn from it was too strong. The fix was already known and it is embarrassingly simple. Stack the neurons in layers, so that the first layer draws several lines and the second layer combines them. A hidden layer of two neurons can compute XOR exactly, because one can fire for the first case and the other for the second.

A layer of neurons is a matrix multiply followed by a nonlinearity, which is worth stating plainly because it is the only operation in the whole chapter. Every input vector is multiplied by a matrix whose columns are the weights of each neuron, and the result is a new vector with one entry per neuron. Nothing else is happening, at any depth.

The number of weights in a layer is the number of inputs times the number of neurons, which grows quickly. A layer with a thousand inputs and a thousand neurons has a million weights, and a stack of ten of those has ten million before the embedding tables are counted. That count is why a network is measured in parameters rather than in lines of code.

::fig /diagrams/neural-nets-and-transformers/mlp.png | A hidden layer turns several lines into a region. Two hidden units are enough for XOR.

XOR is worth working through once because it is the smallest example of the thing that makes depth matter. Two hidden neurons each draw a line, and each fires in a half plane. The output fires when either hidden neuron fires but not both, which is a region defined by two lines rather than one. That is composition in a network.

::fig /diagrams/neural-nets-and-transformers/xor2.png | Two hidden neurons carve the space into regions, and the output combines them.

That structure is the multi-layer perceptron, and almost every model in this series is one. The layers between the input and the output are called hidden because nobody sets their values by hand, and the number of them is what people mean by deep when they say deep learning. The reason a hidden layer is more than a convenience is a theorem rather than an intuition. A network with a single hidden layer of enough neurons can approximate any continuous function to any accuracy, which George Cybenko proved in 1989 and Kurt Hornik generalised a year later. The width needed can be absurd, which is why depth turned out to matter, but the guarantee is what made the field believe the approach could work.

The theorem is often quoted as if it settled the matter, and it did not. It says a wide enough single layer can approximate any continuous function, and it says nothing about whether gradient descent will find the weights or how many neurons the approximation needs. In practice a deep network with a few neurons per layer beats a shallow one with millions.

::fig /diagrams/neural-nets-and-transformers/universal.png | One hidden layer can approximate any continuous function. The theorem says nothing about how many neurons it takes.

## Making it learn

A step function is the natural output for a perceptron and a disaster for training, because its slope is zero everywhere it is defined and undefined where it matters. If the slope is zero, nudging a weight gives no information about which way to nudge it, and the method stops. The three activations in that figure are the history of the field in one picture. The step is the perceptron and it cannot learn. The sigmoid is the 1986 answer and it learns but not deeply. The rectified linear unit is the 2010 answer and it learns deeply, which is why almost every large model today uses something of that shape.

::fig /diagrams/neural-nets-and-transformers/acts.png | A step, a sigmoid and a ReLU. The step is what the perceptron used and what training cannot use.

The fix is to replace the step with a curve that has a slope everywhere. A sigmoid squashes any number into the range between zero and one, with a smooth transition in the middle. A small change in a weight then produces a small change in the output, and the direction of that change is available. Saturation is the failure the sigmoid is named for. Feed it a large positive number and it returns almost exactly one, and the slope there is almost exactly zero, so a weight that produced that input learns nothing. A network whose units are all saturated has no gradient anywhere, and the run looks like training and is not.

::fig /diagrams/neural-nets-and-transformers/collapse.png | The sigmoid's slope is largest in the middle and nearly zero at the edges, which is where training stalls.

The sigmoid has a cost that shows up in deep networks. Its slope is at most 0.25, so a chain of them multiplies the gradient by a quarter at every layer. After a few dozen layers the signal arriving at the first layer is smaller than the precision of the numbers holding it. That is the vanishing gradient, and it is why deep networks were considered untrainable for years.

The rectified linear unit is the answer that won, and its shape is almost insultingly simple. It passes positive values through unchanged and returns zero for negative ones, so its slope is either one or zero, and a chain of them does not shrink the gradient. The unit appeared in Kunihiko Fukushima's work in 1975 and became standard for deep networks around 2010.

The fix has a second half that matters as much as the activation. If every layer multiplies the signal by a matrix, the scale of the signal drifts with depth, so the initial weights are chosen to preserve variance and normalisation layers keep it there. A network that trains is a network whose numbers stay in a usable range from the first layer to the last.

The arithmetic of the shrink is worth doing. A sigmoid's derivative peaks at 0.25, so twenty layers multiply the gradient by 0.25 twenty times, which is about one part in a thousand billion. In a 32-bit float the smallest normal number is about ten to the minus thirty-eight, so a hundred layers does not merely slow the gradient down, it erases it.

::fig /diagrams/neural-nets-and-transformers/vanish.png | A chain of sigmoids shrinks the gradient. A chain of ReLUs passes it through.

With a smooth activation in place, training is the procedure from the last chapter applied to every weight at once. Run the network forwards to get a prediction, compute the loss, run backwards to get the gradient of the loss with respect to every weight, and take a small step against it. An epoch is one pass over the training set, and the number of them is a hyperparameter rather than a law. A small dataset might be seen for a hundred epochs and a large one for a single pass, because what matters is the number of updates rather than the number of times each example was used. Modern language models train for less than one epoch on their data.

The first few epochs of a real training run do something recognisable. The loss falls steeply, then flattens, then keeps falling slowly for a long time, and the difference between the first hour and the tenth is smaller than the difference between not training and training for an hour. Most of the value is in the first part, and the rest is polish.

::fig /diagrams/neural-nets-and-transformers/story.png | The whole training story: forward, loss, backward, update, repeat.

The result of that loop is a network that has arranged its own weights, and the arrangement is not something a person could have written. A trained network of a few hundred thousand weights is a program nobody authored, and the fact that it works is the empirical finding the whole field rests on. The first convincing demonstration was handwritten digit recognition on a dataset called MNIST, which contains 70,000 images of digits at 28 by 28 pixels. Yann LeCun's convolutional network reached an error rate under one percent in 1998, which was good enough for banks to use on cheques, and the same dataset is still the first thing anybody trains.

The convolutional network that won on digits was a different arrangement, and it was invented for a reason. A dense layer on a 28 by 28 image treats every pixel as unrelated to its neighbours, so it has to learn that a shape is the same shape when it moves. A convolution slides a small filter across the image instead, which builds that assumption into the architecture.

The saving is enormous and it is worth a number. A dense layer from a 256 by 256 image to a thousand units has 65 million weights, and a convolutional layer with 64 filters of 3 by 3 has 1,792. The second is not an approximation of the first, it is a better hypothesis about what images are, and the field learned that the hypothesis matters more than the size. The output layer is ten numbers, one per digit, and the softmax turns them into ten probabilities. The loss is the negative log of the probability assigned to the correct digit, which is the cross entropy from the previous chapter. Everything about a classifier that seems mysterious is that one line of arithmetic.

::fig /diagrams/neural-nets-and-transformers/digitnet.png | A small network for digits: 784 inputs, a few hundred hidden units, ten outputs.

The breakthrough that made the field impossible to ignore was ImageNet in 2012. Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton entered a network called AlexNet, which cut the top five error rate from 26 percent to 15 percent in a single year, and it did it with graphics cards rather than processors. The scale of that jump is worth a number. AlexNet had 60 million parameters and trained on 1.2 million images, and the best network before it had a few hundred thousand parameters and a dataset a fraction of the size. The result was not a marginal improvement on a benchmark. It changed what the benchmark meant.

A graphics card is a poor processor and an excellent matrix multiplier, and the reason is the ratio of arithmetic to memory traffic. A processor spends most of its time waiting for data, and a card hides that wait by running thousands of independent operations on data that is already in a register. Neural networks are almost entirely matrix multiplies, which is the workload the card was designed for.

::fig /diagrams/neural-nets-and-transformers/digit.png | The same idea at scale: more layers, more data, and a graphics card doing the arithmetic.

The comparison that made the argument is worth spelling out. Before 2012 the best image classifiers were hand-built pipelines: edge detectors, then shape descriptors, then a classifier on top, each stage tuned by a researcher who knew what mattered. AlexNet replaced all of it with learned filters and beat it, and the filters it learned were edge detectors at the bottom and object parts at the top. That result generalised past images. Every field that had a hand-built pipeline and a large dataset replaced the pipeline with a network, and the ones that did it first are the ones that look modern today. Speech recognition, machine translation and then language modelling all followed the same path within a decade.

::fig /diagrams/neural-nets-and-transformers/rules.png | Hand-written rules against a learned network. The second one is what won.

## From numbers to words

A network that recognises digits takes an image in and gives a number out, and a language model has to do something harder. It takes a sequence of words in and gives a distribution over the next word out, and the machinery that makes those two compatible is the softmax. The exponential in the softmax is doing something specific, which is exaggerating differences. A score that is one higher than another becomes about 2.7 times more likely, and a score that is five higher becomes about 150 times more likely. That is why the top few candidates dominate and why the long tail of the vocabulary is almost never sampled.

The output layer of a language model is the largest single matrix in the model, because it has to produce a score for every token in the vocabulary. A model with a width of 12,288 and a vocabulary of 50,257 has 617 million parameters in that layer alone. That is why the unembedding is often tied to the embedding table, and why the last layer is a place where memory is saved.

A language model's output layer is enormous in a way that surprises people. It has to produce one score per token in the vocabulary, so a model with a width of 12,288 has 617 million parameters in the last matrix alone. That layer is often tied to the embedding table to avoid paying for it twice.

::fig /diagrams/neural-nets-and-transformers/softmax.png | The softmax turns a row of scores into a probability distribution over every possible next token.

The softmax is the same operation as the attention weights from the last chapter, applied to the output layer instead. Every possible token gets a score, the scores are exponentiated so they are all positive, and the results are divided by their sum so they add to one. The largest score becomes the most likely token and never the only one.

That output is why a language model can be sampled from rather than queried. Ask a digit classifier what a picture is and it gives one answer, and ask a language model what comes next and it gives a distribution over fifty thousand answers. The text you see is one draw from that distribution, and a different seed gives a different sentence.

The vocabulary is the model's entire world, and it is fixed before training starts. A token that is not in the vocabulary cannot be predicted, and a word that tokenises into unusual pieces will be handled worse than a common one. That is why a model can be fluent about a subject and clumsy about a name it has never seen.

::fig /diagrams/neural-nets-and-transformers/tokens.png | Text becomes tokens, tokens become vectors, and the vectors go through the network.

The input side has the same shape of problem in reverse. Words become tokens, tokens become rows of numbers, and those rows are the first layer of the network rather than a separate step. A model does not know what a word is, it knows which row of numbers was useful in which position. The unification is the quiet achievement of the last decade. An image, a sentence and a piece of audio all become sequences of numbers, and the same network with the same objective handles all three. The differences that used to require different architectures are now differences in how the input is tokenised.

The unification is the quiet achievement of the last decade. An image, a sentence and a piece of audio all become sequences of numbers, and the same network with the same objective handles all three. The differences that used to require different architectures are now differences in how the input is tokenised, and a model trained on enough of one can be adapted to another with a small amount of extra training.

::fig /diagrams/neural-nets-and-transformers/imglang.png | Images and language through the same machinery: numbers in, numbers out, and a loss to steer by.

Generation is a loop rather than a single pass. Feed the model a sequence, take the most likely next token or sample one, append it, and feed the longer sequence back in. Each step produces one token, which is why the speed of a model is quoted in tokens per second. The loop has one property that shapes everything about how these systems feel to use. An error made at step ten becomes part of the input at step eleven, and the model will build on it rather than correct it. A language model cannot go back and revise, which is why a wrong premise produces a paragraph of confident nonsense.

The loop also explains why a model cannot think before it speaks. There is no separate planning step, so the first token is chosen before the rest of the sentence exists. Systems that appear to plan are producing a plan as their first tokens and then following it, which is a behaviour that emerges from training rather than a stage in the architecture.

The loop is also why the same model can be fast for a short answer and slow for a long one, and why the cost of a conversation grows with its length. Every token re-reads everything before it, so the tenth paragraph costs more than the first, and a system that slows down as a chat goes on is doing what it was built to do.

::fig /diagrams/neural-nets-and-transformers/genloop.png | The generation loop: predict, sample, append, repeat.

Nothing in that loop is specific to language. The same arrangement predicts the next pixel in an image, the next note in a piece of music and the next frame of a video. All of those are sequences of symbols, and the objective only asks for the next one. That generality is the reason one architecture took over the field.

The training objective is equally plain. Take a document, hide the next token at every position, and ask the model to predict it. The loss is the cross entropy between the prediction and the truth, averaged over every position in every document, and it is the same loss from the last chapter with a different meaning attached. The objective has a consequence people find surprising, which is that the model is trained to be plausible rather than to be right. A sentence that sounds like something a person would write and a sentence that is true are both likely continuations, and the loss cannot tell them apart because the training data contains both. That is the origin of the fluent wrong answer.

The data for that objective is almost free by the standards of machine learning, which is the other reason language models got large. A labelled image needs a person, and a document needs only to exist. The entire text of the web, of books and of code is a training set that was produced for other reasons, and that asymmetry is why language was the field that scaled first.

::fig /diagrams/neural-nets-and-transformers/trainpreview.png | Training on a document: every position is a prediction task, and the loss averages over all of them.

What comes out of that objective is not a database and not a search index. The model is a function that maps a sequence to a distribution, and its parameters are arranged so that the distributions match the text it was trained on. Everything the model appears to know is compressed into those parameters, and the compression is lossy in ways nobody has catalogued.

## Why now

The neuron is from 1943, the perceptron from 1958, backpropagation from 1986 and the convolutional network from 1998. The question at the start of the chapter was why the last decade is when it worked, and the answer has three parts. The timeline is worth reading as a warning as much as a history. The field has twice concluded that an idea was exhausted, once after the perceptron and once after the second winter in the 1990s, and both times the idea was sound and the resources were not. The lesson is that a negative result about a method is often a statement about the decade. The date that matters most is not on that timeline, and it is 2012. Everything before it was an argument about whether the approach could work, and everything after it was a question of how large it could get. The ideas were not new, and the demonstration that they scaled was.

::fig /diagrams/neural-nets-and-transformers/timeline.png | The ideas arrived decades before the results. What changed was the size of the computation.

The first part is data. A network with a million weights needs more than a million examples to learn anything useful, and the datasets that could support that did not exist until the internet produced them. ImageNet was 14 million labelled images in 2009, and a language model is trained on hundreds of billions of tokens of text. None of the three factors would have been enough alone, and that is why the timing looks sudden. Data without compute gives a model that cannot finish training, compute without data gives a model that memorises a small set, and both without a parallel architecture gives a training run that cannot use the hardware. The three arrived within five years of each other. The numbers behind the third factor are the easiest to check and the hardest to believe. AlexNet had 60 million parameters in 2012, GPT-2 had 1.5 billion in 2019, and GPT-3 had 175 billion in 2020, which is a factor of a hundred every few years. No other engineering discipline has sustained that curve for a decade.

::fig /diagrams/neural-nets-and-transformers/whynow.png | Data, compute and a better architecture, arriving at the same time.

The second part is compute, and specifically the graphics card. A processor has a handful of cores and a card has thousands, and the arithmetic in a neural network is thousands of independent multiplications that can all happen at once. AlexNet trained on two cards in a week, and the same network on a processor would have taken months. The third part is the architecture, and it is the one that matters for language. Before 2017 the best sequence models were recurrent networks, which read a sentence one word at a time and carried a hidden state forward. That design has two problems no amount of scale could fix.

Recurrent networks were not a dead end, and the long short term memory cell from 1997 was the best sequence model for almost twenty years. Its gates let the state carry information across many steps without being overwritten, which fixed part of the bottleneck. It did not fix the sequential computation, and that is the part that mattered. The state in a recurrent network is a fixed vector, and the whole history has to fit inside it. A sentence of a thousand words is compressed into a few hundred numbers, and the compression is learned rather than chosen. It works well enough for a sentence and badly for a document, which is why the context window was so small for so long.

::fig /diagrams/neural-nets-and-transformers/rnn.png | A recurrent network reads one token at a time and passes a state forward.

The first problem is the bottleneck. Everything the model knows about the first word has to survive inside a single fixed-size state until it reaches the last word, and information that is not useful at every step gets overwritten. Long range dependencies, which are the interesting part of language, are exactly what a fixed state loses first. The second problem is that the design cannot be parallelised. Word five cannot be processed until word four is done, so a graphics card with thousands of cores has nothing to do with the rest of the sentence. Training on a billion documents is a matter of throughput, and a sequential model has none.

Attention solved both at once, and the chapter before this one is the detail. Every token can look at every other token directly, so nothing has to survive a bottleneck, and the whole comparison is one matrix multiply, so the work parallelises across the sequence. The trade the transformer makes is memory for parallelism. A recurrent network needs memory proportional to the sequence and runs on one core, and a transformer needs a matrix of scores for every pair of tokens and wants thousands of cores. Once the hardware existed the second arrangement was obviously better, and before it existed the first was the only option.

The cost of that arrangement is the quadratic attention, which is why a context window is a budget rather than a limit. Doubling the context quadruples the attention work and doubles the key value cache, so a model trained on four thousand tokens is expensive at thirty-two thousand and ruinous at a million. Every long context method is a way of avoiding the full comparison.

::fig /diagrams/neural-nets-and-transformers/transformer.png | The transformer: every token attends to every other, and the whole sequence is processed at once.

The depth is what turns a mixing operation into reasoning, in the sense the field uses the word. One block can relate a pronoun to a noun, and a stack of ninety-six can relate a conclusion to a premise several paragraphs earlier. Nothing in a single block does anything a stack cannot do better, and that is the argument for scale in one sentence. The stack is also where the model's behaviour stops being explainable one component at a time. A single attention head can be described, and a single feed forward layer can be described, and ninety-six of each produce something nobody can fully account for. That gap between the parts and the whole is the open problem.

::fig /diagrams/neural-nets-and-transformers/transsteps.png | One block, then another: attention mixes, the feed forward layer transforms, and the stack builds depth.

The transformer was published in 2017 and the results arrived quickly. GPT-2 in 2019 had 1.5 billion parameters and could write a paragraph that held together, and GPT-3 in 2020 had 175 billion and could follow an instruction it had never been trained on. ChatGPT in 2022 put that behind a chat box. The thing worth being clear about is that the transformer is not a different idea from the perceptron. It is layers of neurons with learned weights, trained by gradient descent on a loss, exactly as in 1958. What changed is the arrangement of the connections and the computation available to fit them.

That is also why the scaling held. If the architecture had been the limit, more data and more cards would have stopped helping, and instead the loss kept falling in a predictable curve as all three grew together. The last chapter of this series is about what happens when you keep going. The last thing worth saying about the modern systems is how little of their behaviour was designed. Nobody wrote a rule for grammar, arithmetic or tone, and nobody could have. What was designed is the architecture and the objective, and everything else is a consequence of fitting a very large function to a very large amount of text. That is why the failures are as strange as the successes, and why both are hard to predict in advance.

The scale of the nudge is worth one number. GPT-3 has 175 billion weights, and one training step touches every one of them with a number computed by a backward pass over the batch. That is 175 billion small adjustments per step, repeated for hundreds of thousands of steps, and the model that results is the accumulated sum of all of them.

::fig /diagrams/neural-nets-and-transformers/learn.png | Learning is still what it was in 1958: nudge every weight against its own gradient.

The chapter has come a long way from a single unit that could only draw a line. The line became a region, the region became a function, the function became a sequence model, and the sequence model became something that writes. Every step was the same arithmetic in a different arrangement, and none of it needed a new kind of computer.
