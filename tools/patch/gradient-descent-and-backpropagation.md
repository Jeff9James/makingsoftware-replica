@@ What it actually produces, from a randomly initialised
::dg cost1 | Cost for one example: a picture of a 3 | 

@@ This is the **squared error**.
::dg sq | Why square the error? | 

@@ That cost is for a single example.
::dg avg | From one example to the whole training set | 

@@ For language models, the cost function is a little different
::dg xent | Cross-entropy: bits of surprise | 

@@ ## The landscape
::dg land1 | The cost landscape with one weight | 

@@ A real network has not two weights
::dg land2 | Two weights: cost becomes height | 

@@ How do you find the bottom of a valley
::dg fog | Downhill in the fog | 

@@ If the derivative is positive, increasing `w`
::dg sign | The sign of the slope tells you which way | 

@@ Each step gets us closer to 3
::dg worked | Rolling down c = (w - 3)^2, learning rate 0.1 | 

@@ The learning rate matters a lot.
::dg lr | The learning rate | 

@@ If you collect all of them into a single list
::dg partials | One partial derivative per weight | 

@@ The gradient is a vector with one number per weight
::dg gradarrow | The gradient points uphill. we go the other way. | 

@@ Notice how much information the gradient carries.
::dg update | The update rule | 

@@ A simple way to find a derivative is to try it.
::dg numeric | Why not just try every nudge? | 

@@ Imagine a chain of dependencies.
::dg chain | The chain rule | 

@@ Let's work an example with the tiniest network possible
::dg tiny | The tiniest network: two neurons in a row | 

@@ But look carefully at that.
::dg reuse | Earlier layers reuse later work | 

@@ The algorithm has two halves:
::dg fwdback | Forward pass, then backward pass | 

@@ It's helpful to think of the process as the network assigning *blame*.
::dg blame | Backprop as blame | 

@@ In practice, all of this is expressed as matrix operations.
::dg matrix | A layer is a matrix multiply | 

@@ Writing out the gradients by hand for a big network
::dg autodiff | Frameworks record a graph as you run | 

@@ A pass through the entire dataset is called an **epoch**
::dg loop | The training loop | 

@@ Why start with random numbers?
::dg sym | Why start random? | 

@@ Here's the first surprise of the whole approach.
::dg curve | What training looks like | 

@@ Instead, take a small random sample
::dg sgd | Full batch versus mini-batch | 

@@ - **Momentum** keeps a running average
::dg mom | Momentum smooths the zigzag | 

@@ - **Adaptive learning rates**
::dg adam | Adaptive step sizes (adam) | 

@@ - **Learning rate schedules**
::dg sched | A learning rate schedule | 

@@ **Local minima and saddle points.**
::dg local | Local minima and saddle points | 

@@ **Vanishing and exploding gradients.**
::dg vanishprod | Multiply many numbers, get an extreme | 

@@ **Overfitting.**
::dg overfit | Overfitting | 

@@ ## Scale
::dg scale | Scale | 
