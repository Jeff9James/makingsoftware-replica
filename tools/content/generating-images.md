<!-- chunk 3629.9f6ab7f07212eaa8.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

Compared to predicting the next text token, generating images seems like an impossibly difficult task and it still amazes me that we are able to do it at all, let alone with the fidelity current models can achieve. The mind blowing thing is that they literally create images out of a bunch of Gaussian noise, like a sculptor slowly chiseling a figure out of rock.

## Images as points in a very large space

A 1024 by 1024 colour image is 3,145,728 numbers, three for every one of its million pixels. Each of those numbers can take any value between 0 and 255. The picture is not really a picture at all, it is a very long list of small integers with a shape attached. Put one dimension in space for every number in the list and the whole image collapses to a single point in a space with three million dimensions.

::fig /diagrams/generating-images/asnumbers.png | A tiny image is a grid of numbers. A real photo is millions of them.

That space is larger than anyone can picture, and a computer has no trouble with it at all. Every photograph ever taken is a point somewhere inside it, and so is every image that has never existed and never could, including all the ones made of nothing but static. The photographs are not scattered evenly through it, because they sit on a thin surface winding through the space, and almost everything off that surface is meaningless noise.

What a diffusion model learns is that surface, or enough of it to walk on. The surface is curved in ways nobody can write down, but it is continuous, and a continuous surface can be followed one small step at a time. That single property is what makes the problem solvable, and it is why the method works with a plain regression loss rather than anything cleverer.

::fig /diagrams/generating-images/space.png | Almost every point in image space is static. The images that look real form a thin ribbon through it.

## Destroying an image, and learning to undo it

Going the other way turns out to be easy. Take a photograph and add a small amount of Gaussian noise to every pixel, which nudges each value by a random amount that is usually tiny and occasionally large. Repeat that a thousand times with a schedule that decides how much noise each step adds, and nothing of the original survives.

::fig /diagrams/generating-images/forward.png | The forward process turns an image into static one small step at a time.

::fig /diagrams/generating-images/gaussian.png | Gaussian noise: mostly small nudges, occasionally big ones, equally likely to be positive or negative.

::fig /diagrams/generating-images/schedule.png | The noise schedule controls how much of the image survives at each step.

This is called the forward process, and there is nothing to learn in it. It is arithmetic plus a fixed schedule for how much noise to add at each step. It would run the same way on a photograph of a cat as on a photograph of a chair. The part that has to be learned is the reverse, and the trick that makes it learnable is to never ask a network to jump from static to a photograph in one move.

Instead, take a real photograph, pick a step in the forward process at random, and add exactly that much noise to it. Show the result to a neural network and ask it one question, which is what noise did you just add. Because we generated the noise ourselves we know the correct answer exactly, so the network can be scored and trained with ordinary [gradient descent](/chapters/gradient-descent-and-backpropagation).

To answer that question about a slightly corrupted photograph, the network has to know what a photograph looks like. That is the whole reason this objective works, and it is why one regression task ends up teaching a model the entire distribution rather than a single average. The objective was published as denoising diffusion probabilistic models by Jonathan Ho, Ajay Jain and Pieter Abbeel in 2020.

::fig /diagrams/generating-images/training.png | One training example: take a clean image, add known noise, and ask the network to guess that noise.

::fig /diagrams/generating-images/inout.png | The network sees the noisy image, the step number and the text, and predicts the noise.

The loss is about as plain as a loss gets. The network outputs a noise prediction of the same shape as the image, the true noise is subtracted from it, and the mean squared error of the difference is what gets minimised. The step number is sampled uniformly from one to a thousand for every example. The same photograph therefore teaches the network a thousand slightly different lessons, one for each amount of corruption it might be handed.

The schedule that decides how much noise each step adds turns out to matter more than it looks. The linear schedule in the original paper destroys the image too quickly near the end, which wastes training on steps that carry almost no information. A cosine schedule published by Alexander Nichol and Prafulla Dhariwal in 2021 spreads the corruption more evenly and produces better samples for the same amount of training.

Generation runs the same process backwards. Start from pure static, ask the network to predict the noise in it, subtract a fraction of that prediction, and repeat. The original paper used a thousand steps to get from noise to image, and a better class of solver published by Jiaming Song and colleagues in 2021 gets a similar result in fifty or fewer. Each of those steps is a full forward pass of the network, which is why a single image takes seconds rather than milliseconds on a graphics card.

::fig /diagrams/generating-images/reverse.png | At generation time we walk the process backwards, starting from pure static.

::fig /diagrams/generating-images/loop.png | The sampling loop. Predict, subtract a small part, repeat.

The order of the steps matters more than the number of them. Early steps, where the image is mostly noise, decide the layout and the pose, and late steps, where only a little noise remains, decide the fine detail. A sampler that skips too much of the middle produces something with the right shape and the wrong texture, which is why step count shows up as a quality setting rather than a speed setting.

::fig /diagrams/generating-images/coarse.png | Early steps decide the layout. Late steps add the detail.

::fig /diagrams/generating-images/samplers.png | Better solvers take fewer, larger steps with little loss of quality.

The starting noise comes from a random seed, and once that seed is fixed the whole process is deterministic. The same prompt with the same seed and the same sampler produces the same image every time, which is why seeds get shared along with prompts. Change the seed and you get a different photograph rather than a different style, because the surface the model learned is the same and only the starting point moved.

::fig /diagrams/generating-images/seed.png | The seed picks the starting noise. Everything after it is repeatable.

## How the prompt reaches the noise prediction

A prompt cannot be handed to the network as text. It is encoded first by a separate model into a sequence of vectors, one for each token. The encoder most image models use is CLIP, published by Alec Radford and colleagues at OpenAI in 2021, which was trained to put images and their captions into the same vector space.

::fig /diagrams/generating-images/conditioning.png | The prompt is encoded into vectors, and the denoiser reads them through cross-attention at every step.

Those vectors are read by the denoiser through [cross-attention](/chapters/embeddings-and-attention), which lets every patch of the image look at every token and decide which words matter to it. The word sky ends up influencing the top of the frame and the word shoes ends up influencing the bottom, without anyone having to tell the model where either of those things usually lives. The denoiser itself is usually a [U-Net](/chapters/neural-nets-and-transformers), an architecture published by Olaf Ronneberger and colleagues in 2015, which processes the image at several scales and passes detail between them.

::fig /diagrams/generating-images/unet.png | Many image models use a U-Net, which looks at the image at several scales and passes detail across with skip connections.

::fig /diagrams/generating-images/crossattn.png | Cross-attention weights: each patch of the image decides which words matter to it.

Left alone, a model follows a prompt timidly, because the training data contains plenty of ambiguous images and the safest prediction sits close to the average of everything that could match. Classifier-free guidance, published by Jonathan Ho and Tim Salimans in 2022, fixes that by dropping the caption out of some training examples, so the same network learns both a conditional and an unconditional prediction. At sampling time the two predictions are combined and extrapolated past the conditional one with a scale factor of about 7.5 in most published settings.

::fig /diagrams/generating-images/cfg.png | Guidance extrapolates from the unconditional prediction past the conditional one.

Raising that scale makes the model follow the prompt harder, which sharpens the subject and flattens the composition. Past about 15 it starts to burn, with clipped colours and waxy faces that look overexposed in a way that has nothing to do with light. The model is not being asked for more of what you want at that point, it is being pushed away from its own distribution.

::fig /diagrams/generating-images/guidancescale.png | Raising the guidance scale makes the model follow the prompt harder, at the cost of variety.

## What it costs, and what it cannot do

Running every step at full resolution is expensive, because a 512 by 512 image is 786,432 values and each of fifty steps has to process all of them. Latent diffusion, published by Robin Rombach and colleagues in 2022, compresses the image first with a variational autoencoder. The whole loop then runs in a latent of 64 by 64 by 4, which is about one forty-eighth of the data. The result is decoded once at the end, and that single change is what made these models cheap enough to run on a consumer [graphics card](/chapters/how-does-a-gpu-work).

::fig /diagrams/generating-images/latent.png | A latent diffusion model compresses the image first, runs every step in the small space, and decodes once at the end.

::fig /diagrams/generating-images/cost.png | Where the compute goes. The denoising loop dominates.

The compression has a visible cost. Anything the autoencoder cannot represent, the diffusion model can never produce, which is why small text, fine repeating patterns and thin structures come out mangled while the rest of the image is convincing. It is the same trade [image compression](/chapters/image-compression) makes when it throws away detail the eye will not miss. The same model that draws a photorealistic face will ruin a shop sign, and no amount of prompt engineering fixes it.

::fig /diagrams/generating-images/img2img.png | Add partial noise to an existing image, then denoise it with a new prompt.

The same loop handles more than text to image. Adding partial noise to an existing picture and denoising it with a new prompt gives image to image. Masking part of the latent and denoising only the rest gives inpainting. Feeding an extra control image into the network as well gives ControlNet, published by Lvmin Zhang and Maneesh Agrawala in 2023, and that is how a rough sketch can pin the layout of a generated photograph.

::fig /diagrams/generating-images/inpaint.png | Inpainting changes only the masked region and keeps the rest fixed at every step.

::fig /diagrams/generating-images/control.png | Extra control inputs let a sketch, depth map or pose steer the layout.

The comparison worth keeping is with generative adversarial networks, which train two models against each other and produce an image in a single pass, and which for several years produced the sharpest results available. Diffusion won the argument on two things that matter in practice. The training objective is a stable regression rather than a competition that can collapse, and guidance gives a direct dial on how literally a prompt is followed.

::fig /diagrams/generating-images/gan.png | GANs make an image in one pass. Diffusion takes many, but trains more reliably and steers more easily.

::interactive denoise

Everything in this chapter is one idea repeated. A network that can say what noise was added to an image knows what images look like, and a loop that subtracts that prediction one step at a time can walk from static to something that has never existed. The prompt, the guidance scale, the sampler and the seed are all dials on that single loop, which is why they compose so predictably once you know what each one is doing.
