<!-- chunk 3629.9f6ab7f07212eaa8.js -->
::banner Unofficial completion. The opening of this chapter is Dan Hollick’s original text; the rest was written by Instinct for Jeff, as a guess at what Dan might have written.

Compared to predicting the next text token, generating images seems like an impossibly difficult task and it still amazes me that we are able to do it at all, let alone with the fidelity current models can achieve. The mind blowing thing is that they literally create images out of a bunch of Gaussian noise, like a sculptor slowly chiseling a figure out of rock.

## Images as points in a very large space

A 1024 by 1024 colour image is 3,145,728 numbers, three for every one of its million pixels. Those numbers are what a [digital image](/chapters/digital-images) actually is. Each of those numbers can take any value between 0 and 255. The picture is not really a picture at all, it is a very long list of small integers with a shape attached. Put one dimension in space for every number in the list and the whole image collapses to a single point in a space with three million dimensions.

::fig /diagrams/generating-images/asnumbers.png | A tiny image is a grid of numbers. A real photo is millions of them.

That space is larger than anyone can picture, and a computer has no trouble with it at all. Every photograph ever taken is a point somewhere inside it, and so is every image that has never existed and never could, including all the ones made of nothing but static. The photographs are not scattered evenly through it, because they sit on a thin surface winding through the space, and almost everything off that surface is meaningless noise.

A rough way to feel the scale is to compare it with something familiar. A 1024 by 1024 image has three million numbers, and if each of those numbers could only be black or white the image would still have more possible states than there are atoms in the observable universe. Only a vanishingly small fraction of those states are pictures of anything, which is why a model that sampled the space at random would never produce a recognisable image no matter how long it ran.

The thinness is worth putting a number on, because it is the whole reason the problem is tractable. If you took a random point in that three million dimensional space, the chance that it looked like anything at all is effectively zero. The chance that it looked like a photograph of a dog is smaller than the chance of picking the same grain of sand twice. All of the structure lives on a surface of vastly lower dimension, and the job of a generative model is to learn that surface rather than the space around it.

What a diffusion model learns is that surface, or enough of it to walk on. The surface is curved in ways nobody can write down, but it is continuous, and a continuous surface can be followed one small step at a time. That single property is what makes the problem solvable, and it is why the method works with a plain regression loss rather than anything cleverer.

::fig /diagrams/generating-images/space.png | Almost every point in image space is static. The images that look real form a thin ribbon through it.

There is a useful consequence of thinking in points rather than pictures, which is that interpolation becomes meaningful. Take two photographs, find their points, and walk along the surface between them, and every step of that walk is a plausible image that has never existed. That is what the sliders in image editing tools are doing. It is also why a model that learned the surface can invent a dog halfway between a corgi and a labrador, without ever being trained on that specific animal.

The same framing explains what a text prompt is doing. A caption is not a description the model follows step by step, it is a direction on that surface, and the guidance scale decides how far along that direction the walk is pushed. Everything else in this chapter is machinery for estimating that direction accurately, and for knowing when to stop pushing.

## Destroying an image, and learning to undo it

Going the other way turns out to be easy. Take a photograph and add a small amount of [Gaussian noise](/chapters/blurs-noise-and-other-effects) to every pixel, which nudges each value by a random amount that is usually tiny and occasionally large. Repeat that a thousand times with a schedule that decides how much noise each step adds, and nothing of the original survives.

::fig /diagrams/generating-images/forward.png | The forward process turns an image into static one small step at a time.

::fig /diagrams/generating-images/gaussian.png | Gaussian noise: mostly small nudges, occasionally big ones, equally likely to be positive or negative.

::fig /diagrams/generating-images/schedule.png | The noise schedule controls how much of the image survives at each step.

This is called the forward process, and there is nothing to learn in it. It is arithmetic plus a fixed schedule for how much noise to add at each step. It would run the same way on a photograph of a cat as on a photograph of a chair. The part that has to be learned is the reverse, and the trick that makes it learnable is to never ask a network to jump from static to a photograph in one move.

You can jump straight to any step of that process in one line of arithmetic, which is what makes it usable for training. Multiply the original image by the square root of the cumulative alpha at that step, multiply the noise by the square root of one minus the same number, and add the two together. The result is exactly what a thousand small steps would have produced, so a training loop can pick a random step instead of replaying the whole ladder.

The original schedule ran the noise variance from 0.0001 at the first step to 0.02 at the thousandth, growing steadily rather than evenly. Multiplied out, that schedule leaves a cumulative alpha of 0.08 by step five hundred, so more than ninety percent of the original image is gone halfway through. The last two hundred steps therefore carry almost nothing, which is the waste the cosine schedule removed by curving the corruption instead of ramping it linearly.
::fig /diagrams/generating-images/alphabar.png | The cumulative alpha over a linear schedule. Halfway through, the image is almost entirely noise.

Instead, take a real photograph, pick a step in the forward process at random, and add exactly that much noise to it. Show the result to a neural network and ask it one question, which is what noise did you just add. Because we generated the noise ourselves we know the correct answer exactly, so the network can be scored and trained with ordinary [gradient descent](/chapters/gradient-descent-and-backpropagation).

To answer that question about a slightly corrupted photograph, the network has to know what a photograph looks like. That is the whole reason this objective works, and it is why one regression task ends up teaching a model the entire distribution rather than a single average. The objective was published as denoising diffusion probabilistic models by Jonathan Ho, Ajay Jain and Pieter Abbeel in 2020.

::fig /diagrams/generating-images/training.png | One training example: take a clean image, add known noise, and ask the network to guess that noise.

::fig /diagrams/generating-images/inout.png | The network sees the noisy image, the step number and the text, and predicts the noise.

The loss is about as plain as a loss gets. The network outputs a noise prediction of the same shape as the image, the true noise is subtracted from it, and the mean squared error of the difference is what gets minimised. The step number is sampled uniformly from one to a thousand for every example. The same photograph therefore teaches the network a thousand slightly different lessons, one for each amount of corruption it might be handed.

The published run behind Stable Diffusion 1.5 used a batch size of 2048 across 256 A100 graphics cards, at a learning rate of 0.0001 with a warmup of ten thousand steps. Mixed precision ran throughout, which keeps the weights in 16 bit floats and the optimiser state in 32 bit, halving the memory the forward pass needs. The gradient is averaged over the batch, so a larger batch buys a smoother estimate and does not change the objective.

The data was filtered before any of that, and the filtering shaped the model as much as the objective did. Near duplicates were removed by comparing CLIP embeddings, so a stock photograph sold on fifty sites counted once rather than fifty times. Explicit images were dropped, a small model trained on human ratings scored each caption for aesthetic quality, and the top slice was kept. That last step is why the model has a house style nobody asked for.

The schedule that decides how much noise each step adds turns out to matter more than it looks. The linear schedule in the original paper destroys the image too quickly near the end, which wastes training on steps that carry almost no information. A cosine schedule published by Alexander Nichol and Prafulla Dhariwal in 2021 spreads the corruption more evenly and produces better samples for the same amount of training.

The data those pairs come from matters as much as the objective. Stable Diffusion was trained on a filtered subset of LAION-5B, a public dataset of five billion image and text pairs collected from the web. The captions were used as the conditioning signal, so the quality of a caption is part of the model. A picture with the caption image is teaching the model almost nothing, which is why later systems spent as much effort on recaptioning the data as on the architecture.

Training a model of that size takes tens of thousands of graphics card hours. The work is spread over hundreds of accelerators for weeks. The published figure for Stable Diffusion 1.5 is around 150,000 hours of A100 time for the base model. That cost is dominated by the same forward and backward pass repeated over the dataset, rather than by anything exotic. The result is a file of about four gigabytes, which is the entire learned surface compressed into weights.

A detail that surprises people is that the network never sees the image, it sees a noisy version of it and is asked about the noise. That is why the same architecture can be trained to predict the clean image instead, or a velocity that combines the two, and the three parametrisations are mathematically related. Predicting noise works well because the noise is independent of the image and has a known distribution, which keeps the loss scale stable across the thousand steps.

Generation runs the same process backwards. Start from pure static, ask the network to predict the noise in it, subtract a fraction of that prediction, and repeat. The original paper used a thousand steps to get from noise to image, and a better class of solver published by Jiaming Song and colleagues in 2021 gets a similar result in fifty or fewer. Each of those steps is a full forward pass of the network, which is why a single image takes seconds rather than milliseconds on a graphics card.

::fig /diagrams/generating-images/reverse.png | At generation time we walk the process backwards, starting from pure static.

::fig /diagrams/generating-images/loop.png | The sampling loop. Predict, subtract a small part, repeat.

The order of the steps matters more than the number of them. Early steps, where the image is mostly noise, decide the layout and the pose, and late steps, where only a little noise remains, decide the fine detail. A sampler that skips too much of the middle produces something with the right shape and the wrong texture, which is why step count shows up as a quality setting rather than a speed setting.

::fig /diagrams/generating-images/coarse.png | Early steps decide the layout. Late steps add the detail.

::fig /diagrams/generating-images/samplers.png | Better solvers take fewer, larger steps with little loss of quality.

Step count is a quality setting because of what the steps are doing rather than how many there are. Twenty steps resolve the layout and the large shapes, and going to fifty adds texture that twenty could not reach, which is why the same prompt at twenty and fifty looks like two different photographs of the same scene. Past about eighty the change per step is smaller than the variation the seed introduces, and more steps stop buying anything.

The practical consequence is that a sampler is a choice about how much error you will tolerate for how much time. Euler and its ancestral variants take the largest steps and are the fastest, DPM-Solver and its successors adapt the step size to the curvature of the trajectory and get a usable image in twenty steps. And the distillation methods published from 2023 onwards compress the whole trajectory into four steps by training a second model to imitate the first. A four step model is not better than a fifty step one, it is the same model with the walk rehearsed.

The solvers themselves are the least glamorous part of the field and the one that changed the economics. The original sampler was stochastic, taking a small random step at every stage, which meant the same seed gave a slightly different image on different runs. DDIM made the process deterministic given a seed, which is what makes results reproducible and what lets a fifty step schedule replace a thousand step one without much visible loss.

The starting noise comes from a random seed, and once that seed is fixed the whole process is deterministic. The same prompt with the same seed and the same sampler produces the same image every time, which is why seeds get shared along with prompts. Change the seed and you get a different photograph rather than a different style, because the surface the model learned is the same and only the starting point moved.

::fig /diagrams/generating-images/seed.png | The seed picks the starting noise. Everything after it is repeatable.

A practical detail that follows from the training loop is that the model is usually maintained as two copies of the same weights. One is the live network being trained, and the other is an exponential moving average of it, updated slowly so that it lags behind the noise of any single batch. The averaged copy is what gets sampled from, because it is smoother and produces noticeably better images, and it is the reason a released checkpoint is often half the size you would expect from a training run.

## How the prompt reaches the noise prediction

A prompt cannot be handed to the network as text. It is encoded first by a separate model into a sequence of vectors, one for each token. The encoder most image models use is CLIP, published by Alec Radford and colleagues at OpenAI in 2021. It was trained to put images and their captions into the same vector space, which is what makes a caption usable as a direction at all.

::fig /diagrams/generating-images/conditioning.png | The prompt is encoded into vectors, and the denoiser reads them through cross-attention at every step.

The training that produced CLIP is worth knowing about, because it explains why the vectors work as directions. Four hundred million image and caption pairs were shown to two encoders, one for images and one for text, and the objective was simply to make the matching pair score higher than every other pair in the batch. Nothing in that objective mentions objects or colours or styles, and yet the resulting space arranges itself so that the direction from dog to puppy is roughly the same as the direction from cat to kitten.

The text encoder has a hard limit of 77 tokens, which is roughly fifty words, and anything past that is dropped without a warning. The limit comes from the fixed number of positions in the encoder, and it is why long prompts in the early tools were split by hand and stitched back together. A prompt that runs to two hundred words is not being read in full, whatever the interface suggests.

Stable Diffusion 1.5 uses one text encoder, CLIP ViT-L/14, which turns each token into 768 numbers. SDXL uses two, CLIP ViT-L and OpenCLIP ViT-bigG, and concatenates their outputs, which is why its prompt following improved with no change to the denoiser. Stable Diffusion 3 added a third, T5-XXL, whose tokens the denoiser reads at full length rather than through a single pooled vector. More encoder capacity buys better binding between words and objects, which is the difference between a red cube on a table and a red table with a cube on it.

The attention in the denoiser is not one block but eight heads per layer, working in parallel at every resolution. Each head learns a different relation, one tracking colour, another tracking position, another tracking material, and no label tells any of them which job is theirs. The split that survives training is whichever one reduced the loss, which is why two runs of the same architecture end up with heads that do different things.

Guidance has a failure mode that took a while to name. Extrapolating past the conditional prediction multiplies the size of the result as well as its direction, so a high scale pushes pixel values outside the range the decoder was trained on and the colours clip. Classifier-free guidance rescaling divides the result back to its original magnitude, which lets a scale of 12 behave like a scale of 8 rather than burning the image.

Those vectors are read by the denoiser through [cross-attention](/chapters/embeddings-and-attention), which lets every patch of the image look at every token and decide which words matter to it. The word sky ends up influencing the top of the frame and the word shoes ends up influencing the bottom, without anyone having to tell the model where either of those things usually lives. The denoiser itself is usually a [U-Net](/chapters/neural-nets-and-transformers), an architecture published by Olaf Ronneberger and colleagues in 2015, which processes the image at several scales and passes detail between them.

::fig /diagrams/generating-images/unet.png | Many image models use a U-Net, which looks at the image at several scales and passes detail across with skip connections.

::fig /diagrams/generating-images/crossattn.png | Cross-attention weights: each patch of the image decides which words matter to it.

The size of the denoiser is where most of the parameters live. Stable Diffusion 1.5 is about 860 million parameters in the U-Net and 123 million in the text encoder. While SDXL is roughly 2.6 billion in the base model and 6.9 billion in the refiner, and the growth bought detail rather than new capabilities. Diffusion transformers, published by William Peebles and Saining Xie in 2023, replaced the U-Net with a plain transformer over image patches and scaled better, which is the architecture behind most of the systems released from 2024 onwards.

The cross-attention happens at every resolution, which is why a prompt can affect both the arrangement of a scene and the texture of a surface. At the coarse levels the attention decides that there should be a window on the left, and at the fine levels it decides what the glass in that window looks like. Removing the attention layers at the coarse levels gives images that follow the style of a prompt but ignore its content, which is a useful experiment to know about when a model seems to be ignoring what you asked for.

Left alone, a model follows a prompt timidly, because the training data contains plenty of ambiguous images and the safest prediction sits close to the average of everything that could match. Classifier-free guidance, published by Jonathan Ho and Tim Salimans in 2022, fixes that by dropping the caption out of some training examples, so the same network learns both a conditional and an unconditional prediction. At sampling time the two predictions are combined and extrapolated past the conditional one with a scale factor of about 7.5 in most published settings.

::fig /diagrams/generating-images/cfg.png | Guidance extrapolates from the unconditional prediction past the conditional one.

The arithmetic is one line, which is part of why it caught on. Take the prediction with the prompt, subtract the prediction without it, multiply the difference by the scale, and add it back to the unconditional prediction. A scale of one gives the plain conditional result, a scale of zero ignores the prompt entirely, and anything above one exaggerates the difference between the two.

Raising that scale makes the model follow the prompt harder, which sharpens the subject and flattens the composition. Past about 15 it starts to burn, with clipped colours and waxy faces that look overexposed in a way that has nothing to do with light. The model is not being asked for more of what you want at that point, it is being pushed away from its own distribution.

::fig /diagrams/generating-images/guidancescale.png | Raising the guidance scale makes the model follow the prompt harder, at the cost of variety.

The model also has no concept of not. A caption that says no elephant and a caption that says elephant produce vectors that are close together, because both contain the word and the training data never rewarded the difference. That is why negatives work better as a separate term than as a word inside the prompt, and why asking for an image without something is the least reliable instruction you can give.

The weighting syntax that appears in most interfaces is a direct edit to those vectors. Wrapping a word and a number in brackets multiplies its embedding by that number before the attention reads it, so a weight of 1.3 makes the token louder without changing anything else. It works because the encoder is roughly linear in its output, and it breaks in the same way, which is why a weight of 2 usually produces a mangled version of the thing rather than more of it.

Aspect ratio was a training problem rather than a sampling one. Early models were trained on square crops, so a wide image came out as a square composition with the edges invented afterwards. SDXL trained on buckets of common aspect ratios instead, resizing each image to the nearest bucket, so the model saw wide frames and tall frames during training and learned compositions that fit them.

Negative prompts use the same machinery from the other side. Instead of the unconditional prediction being empty, it is the encoding of a caption you do not want, so the extrapolation pushes away from that description as well as towards the one you asked for. It is not a separate feature of the model, it is the same subtraction with a different second term, which is why a negative prompt sometimes does something surprising and often does nothing at all.

## What it costs, and what it cannot do

Running every step at full resolution is expensive, because a 512 by 512 image is 786,432 values and each of fifty steps has to process all of them. Latent diffusion, published by Robin Rombach and colleagues in 2022, compresses the image first with a variational autoencoder. The whole loop then runs in a latent of 64 by 64 by 4, which is about one forty-eighth of the data, and the same [compression](/chapters/entropy-and-compression) argument applies at every step of it. The result is decoded once at the end, and that single change is what made these models cheap enough to run on a consumer [graphics card](/chapters/how-does-a-gpu-work).

The autoencoder is trained on images alone, long before the diffusion model sees them. Its own loss is a reconstruction term plus a penalty on how far the encoded distribution drifts from a unit Gaussian, and that penalty is what makes the latent smooth enough to interpolate inside. It is also what costs the fine detail, because a smoother latent is a blurrier decode, which is the trade the 4 channel, 8 times downsampled latent settles at.

Sampling is solving a differential equation, which is why the solvers are named after numerical methods and not after anything to do with pictures. The network reports the direction the image should move at the current step, and a first order solver like Euler takes the whole step in that direction. A higher order solver like DPM-Solver looks at the curvature and steps toward where the direction is heading, which is how twenty steps land close to what a thousand once took.

The cost of a step grows with the square of the latent token count, because every token attends to every other one. At 512 by 512 the latent is 64 by 64, which is 4,096 tokens, and at 1024 by 1024 it is 16,384, so four times the pixels is sixteen times the attention work. That is the real reason high resolution needs so much more memory than the pixel count suggests.
::fig /diagrams/generating-images/tokens.png | Four times the pixels is sixteen times the attention work.

Image to image is the same loop started partway up the noise ladder, and the strength setting decides how far up it starts. A strength of 0.75 noises the picture most of the way to static before the loop begins, so the prompt decides the layout and the original decides the colour. A strength of 0.3 keeps almost everything, which is what you want for changing a texture without moving a shape.

::fig /diagrams/generating-images/latent.png | A latent diffusion model compresses the image first, runs every step in the small space, and decodes once at the end.

::fig /diagrams/generating-images/cost.png | Where the compute goes. The denoising loop dominates.

The compression has a visible cost. Anything the autoencoder cannot represent, the diffusion model can never produce, which is why small text, fine repeating patterns and thin structures come out mangled while the rest of the image is convincing. It is the same trade [image compression](/chapters/image-compression) makes when it throws away detail the eye will not miss, with one important difference, which is that here the loss happens before generation rather than after it.

The compression ratio is also why resolution is such a blunt control. Doubling the width and height of an image quadruples the number of latent values. A model trained at 512 by 512 therefore does not simply scale to 1024 by 1024, it produces repeated objects and broken anatomy, because the composition it learned no longer fits the frame. Systems that work at high resolution usually train a second model to refine, or train on a mixture of aspect ratios and sizes, which is what SDXL did in 2023 with a base model and a refiner.

::fig /diagrams/generating-images/img2img.png | Add partial noise to an existing image, then denoise it with a new prompt.

The same loop handles more than text to image. Adding partial noise to an existing picture and denoising it with a new prompt gives image to image. Masking part of the latent and denoising only the rest gives inpainting. None of those is a different model, they are the same network started from a different place, which is why one checkpoint trained for text to image does all three.

Inpainting is usually a separate model rather than a mask laid over the ordinary one, because the ordinary model has no way to know what surrounds the hole. The released inpainting model takes nine channels instead of four, adding the masked image and the mask itself, so the denoiser can see the border it has to match. The mask edge is also softened by a few pixels, because a hard edge leaves a seam that survives every step of the loop.
::fig /diagrams/generating-images/seam.png | A hard mask edge leaves a seam. Softening the border gives every step something to match.

ControlNet copies the encoder half of the U-Net, freezes the copy, and learns a connection back into the original at each level. That connection starts at zero, so the model behaves exactly as it did before training and only learns what the new input adds. Zero initialisation is why the thing trains at all on a modest dataset without destroying what the base model already knew, and it is the reason a ControlNet file is small.

Fine tuning on a handful of images is usually done with a low rank adapter, published by Edward Hu and colleagues at Microsoft in 2021. Instead of changing the weights, the adapter adds a pair of thin matrices beside each attention projection, whose product is a small update to that weight. A rank between 4 and 64 is enough for a style, the file is a few megabytes rather than gigabytes, and the base model is left untouched.
::fig /diagrams/generating-images/lora.png | A low rank adapter changes the update rather than the weight.

Distillation compresses the trajectory rather than the network. A second model learns to take one much larger step and land where several small ones would have, with the slow model as the teacher, and four steps then produce something close to what fifty produced. Latent consistency models did this in 2023, and the four step checkpoint is the same size as the slow one, because the network did not shrink, only the walk did.

The seed does not carry meaning between models. It picks a starting point in a space whose axes were learned from data, and two models trained on different data have different axes, so the same seed gives unrelated images. What does carry across is the sampler, the step count and the guidance scale, which is why a prompt copied between systems needs its settings copied with it. Feeding an extra control image into the network as well gives ControlNet, published by Lvmin Zhang and Maneesh Agrawala in 2023, and that is how a rough sketch can pin the layout of a generated photograph.

::fig /diagrams/generating-images/inpaint.png | Inpainting changes only the masked region and keeps the rest fixed at every step.

::fig /diagrams/generating-images/control.png | Extra control inputs let a sketch, depth map or pose steer the layout.

The same property explains why generated images can be convincing at a glance and wrong on inspection. The model is producing the most likely point on the surface given the noise it sees, and the most likely point is an average of everything similar in the training data. A hand with six fingers is a locally plausible average, and text that looks like writing without being writing is exactly what an average of many signs looks like when the resolution cannot carry the letters.

The failures that remain are mostly failures of the objective rather than of the model size. Nothing in the loss says that a hand has five fingers, and nothing says that a sign should carry letters rather than the shape of letters, so the model has no reason to prefer either.

Provenance metadata is the current answer to the question of where a picture came from. The C2PA is a coalition founded in 2019 by Adobe, Arm, Intel, Microsoft and Truepic, and its first specification shipped in 2022 with a signed manifest recording which tool made an image and what was done to it afterwards. The signature proves the manifest came from that tool, and it proves nothing about whether the pixels are true.

The released checkpoint also ships with a second model that is not part of the generator. A classifier looks at each finished image and compares it with the explicit subset of the training data, and the pipeline blanks the output if the score crosses a threshold. It is a filter on the result rather than a constraint on the model, which is why it can be removed in a few lines and why it sometimes blanks a photograph of a swimmer. Hands are hard because they are small, articulated and rarely photographed in the same pose twice, so the surface has no tight cluster for them to land on. Text is hard because glyphs are high frequency detail that the latent compresses away, and counting is hard because three cats and four cats produce almost the same noise prediction, so the loss barely distinguishes them.

The comparison worth keeping is with generative adversarial networks, which train two models against each other and produce an image in a single pass, and which for several years produced the sharpest results available. Diffusion won the argument on two things that matter in practice. The training objective is a stable regression rather than a competition that can collapse, and guidance gives a direct dial on how literally a prompt is followed.

::fig /diagrams/generating-images/gan.png | GANs make an image in one pass. Diffusion takes many, but trains more reliably and steers more easily.

The history is short enough to hold in your head. Generative adversarial networks arrived in 2014, and for five years they were the only thing that produced convincing images. Denoising diffusion arrived in 2020 and was slow and expensive, and latent diffusion in 2022 made it cheap. By the end of 2022 a model that ran on a single consumer card was producing images that most people could not distinguish from photographs. The mathematics did not change in that period, the compression did.

Extending the same idea to video is mostly a matter of adding a dimension. A video is a sequence of images, so the latent becomes a sequence of latents, and the denoiser gains attention across time as well as across space, which is what keeps a face consistent from one frame to the next. The cost goes up with the frame count, which is why video generation arrived later and why the models are larger. But the training objective is unchanged, because the network is still being asked what noise was added to a slightly corrupted clip.

The compute cost of a single image is worth putting in perspective. Fifty steps of a U-Net at 512 by 512 is a few seconds on a modern graphics card and a few hundred milliseconds on a tensor accelerator, and the training behind it is tens of thousands of graphics card hours. The asymmetry is the point of the whole design, because the expensive part happens once and the cheap part happens every time somebody types a sentence.

::interactive denoise

Everything in this chapter is one idea repeated. A network that can say what noise was added to an image knows what images look like, and a loop that subtracts that prediction one step at a time can walk from static to something that has never existed. The prompt, the guidance scale, the sampler and the seed are all dials on that single loop, which is why they compose so predictably once you know what each one is doing.
