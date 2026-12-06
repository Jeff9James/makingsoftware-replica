@@ so 784 numbers in total.
::dg digit | A handwritten digit as a grid of 784 brightness values. | 

@@ A `1` is a vertical line.
::dg rules | Hand-written rules for digits and the exceptions that break them. | 

@@ The big shift in machine learning is to give up on writing the rules by hand.
::dg learn | Labelled examples feed a learning procedure that produces a trained network. | 

@@ The building block is a very simple unit
::dg neuronbio | A real neuron and an artificial one side by side. | 

@@ output = activation( w1*x1 + w2*x2 + w3*x3 + b )
::dg neuron | The anatomy of an artificial neuron. | 

@@ It's worth looking at what each piece does.
::dg weights | What large, negative and near zero weights mean. | 

@@ The first version of this was the **perceptron**
::dg step | The step activation function. | 

@@ A single neuron is a very limited thing.
::dg line | One neuron splitting its input space with a line. | 

@@ That's enough to learn some simple things.
::dg and | A neuron acting as an AND gate. | 

@@ But there's a famous problem.
::dg xor | XOR cannot be separated by a single line. | 

@@ If a single neuron draws one line
::dg mlp | A multi-layer perceptron with four layers. | 

@@ It's hard to overstate how much this changes things.
::dg xor2 | Two layers solving XOR by combining two lines. | 

@@ "In principle" is doing a lot of work in that sentence
::dg universal | More neurons give a closer fit to a curve. | 

@@ There's a subtle but vital point about those activation functions.
::dg collapse | Stacked linear layers collapse into one. | 

@@ For large negative inputs it gives nearly 0
::dg acts | Step, sigmoid and ReLU plotted. | 

@@ But the sigmoid has its own flaw.
::dg vanish | Flat regions of the sigmoid give vanishing gradients. | 

@@ Imagine a network with 784 inputs
::dg digitnet | A 784, 16, 16, 10 network and its weight count. | 

@@ The tempting explanation is that the first layer
::dg story | The tidy edge to loop to digit story. | 

@@ Exponentiating makes every number positive
::dg softmax | Softmax worked through for three scores. | 

@@ Everything so far was about classifying images
::dg imglang | Images versus text as inputs. | 

@@ For years, the standard answer was the **recurrent neural network**
::dg rnn | A recurrent network reading one word at a time. | 

@@ In 2017, a team at Google published a paper
::dg transformer | A transformer attending to all words at once. | 

@@ For now, it's enough to know the overall shape.
::dg transsteps | The four stages of a transformer language model. | 
::dg tokens | A word split into tokens. | 

@@ That's it. A large language model is, at heart
::dg genloop | The predict, pick, append loop that writes a reply. | 

@@ So we can return to the question we started with.
::dg whynow | Data, compute and tricks arriving together. | 
::dg timeline | A timeline from 1943 to 2017. | 

@@ There's one gap in our story, and it's the biggest one.
::dg trainpreview | Random weights, a cost measurement and a nudge loop. | 
