<!-- chunk 3629.9f6ab7f07212eaa8.js -->
::banner Unofficial. This chapter was written by Instinct for Jeff, not by Dan Hollick. It is a guess at what Dan might write, in his style.

::fig /ai-and-ml/generating-images/hero.png | Progressive denoising steps showing an image gradually emerging from Gaussian noise. | 2400x810

Compared to predicting the next text token, generating images seems like an impossibly difficult task and it still amazes me that we are able to do it at all, let alone with the fidelity current models can achieve.

The mind blowing thing is that they literally create images out of a bunch of Gaussian noise, like a sculptor slowly chiseling a figure out of rock.

---

## What are we even asking for?

Before we get into how it works, it's worth sitting with how strange the request actually is. When we ask a model to generate "a photo of an astronaut riding a horse", we are asking it to produce every single pixel of that image at once. Not a word at a time, like a language model does, but a whole grid of millions of values that all have to agree with each other.

And there is no single correct answer. There are billions of perfectly valid images of an astronaut on a horse, and roughly an infinity of invalid ones. The model has to navigate to *some* point in that space of valid images, guided only by a short sentence.

If that sounds hopelessly underspecified, that's because it is. And yet the trick that makes it work is almost insultingly simple: we teach the model to remove noise, and then we hand it pure noise.

## An image is just a point

::fig /diagrams/generating-images/asnumbers.png | A tiny image is a grid of numbers. A real photo is millions of them.

Remember from the chapter on [digital images](/chapters/digital-images) that an image is just a grid of numbers - one value (or three, for color) per pixel. A 1024x1024 color image is a list of about 3 million numbers.

Here's a fun way to think about that. Imagine a space with 3 million dimensions, where each dimension is the value of one pixel. Any image you can imagine corresponds to exactly one point in that space. Your childhood photos, the Mona Lisa, every frame of every film ever made - they all live somewhere in this space.

::fig /diagrams/generating-images/space.png | Almost every point in image space is static. The images that look real form a thin ribbon through it.

But - and this is the important part - the overwhelming majority of this space is garbage. If you pick a point at random, you get static. Pure, meaningless noise. The set of points that look like *real images* is an unimaginably thin sliver winding through the space, like a thread through a haystack the size of the universe.

So generating an image is really the problem of finding your way from a random point (noise) to the nearest point on that sliver (a plausible image). Everything else is details.

## Destroying an image is easy

::fig /diagrams/generating-images/forward.png | The forward process turns an image into static one small step at a time.
::fig /diagrams/generating-images/gaussian.png | Gaussian noise: mostly small nudges, occasionally big ones, equally likely to be positive or negative.

The breakthrough idea behind diffusion models is to not try to generate an image in one go. Instead, we define a process that *destroys* an image gradually, and then we teach a neural network to run that process backwards.

Destroying an image turns out to be trivial: just add a little bit of Gaussian noise to every pixel. Do it again. And again. After a few hundred small steps of this, the original image is completely gone and you're left with pure static.

```
  step 0        step 100       step 300       step 1000
┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
│          │   │          │   │          │   │░▒▓█▓▒░▓█░▒│
│  photo   │──▶│  photo   │──▶│  noisy   │──▶│▓░▒█░▓▒░█▓░│
│          │   │  + noise │   │  blob    │   │▒█▓░▒▓█░▒▓░│
│          │   │          │   │          │   │░▒▓█▓░▒█▓░▒│
└──────────┘   └──────────┘   └──────────┘   └──────────┘
               forward process: just keep adding noise
```

This is called the *forward process*, and it needs no learning at all. It's just arithmetic. Each step nudges every pixel a tiny bit towards randomness, along a carefully chosen schedule so that after the final step the result is indistinguishable from pure Gaussian noise.

::fig /diagrams/generating-images/schedule.png | The noise schedule controls how much of the image survives at each step.

The magic is in the other direction.

## Learning to un-destroy

Now for the clever part. We take a huge dataset of real images, and for each one we:

1. pick a random step in the forward process,
2. add that much noise to the image,
3. show the noisy result to a neural network and ask it: *what noise was added here?*

The network's job is to look at a noisy image and predict the noise. Since we know exactly what noise we added, we can score its answer precisely and train it with the same [gradient descent](/chapters/gradient-descent-and-backpropagation) machinery used everywhere else in deep learning.

::fig /diagrams/generating-images/training.png | One training example: take a clean image, add known noise, and ask the network to guess that noise.
::fig /diagrams/generating-images/inout.png | The network sees the noisy image, the step number and the text, and predicts the noise.

That's it. That's the whole training objective. A diffusion model is just a very good *noise predictor*.

At first this seems useless. Who cares if a network can predict noise? But think about what it means to be good at that task. To predict what noise was added to a slightly-noisy photo of a horse, the network has to know what a horse looks like. It has to know that this brownish smudge is probably a leg, and legs don't end in static. In learning to subtract noise, the network is forced to learn the structure of real images - that thin sliver of the space where photos live.

::fig /diagrams/generating-images/reverse.png | At generation time we walk the process backwards, starting from pure static.

## Generating from nothing

Once we have a trained noise predictor, generation works like this:

1. Start with pure random noise - a point picked entirely at random.
2. Ask the network to predict the noise in it.
3. Subtract a small step in that direction.
4. Repeat a few dozen times.

Each step nudges the image slightly towards "whatever the network thinks real images look like". The first steps carve out the broad composition - a dark shape here, sky up there - and the later steps fill in texture and detail, until something sharp and coherent emerges.

::fig /diagrams/generating-images/loop.png | The sampling loop. Predict, subtract a small part, repeat.
::fig /diagrams/generating-images/coarse.png | Early steps decide the layout. Late steps add the detail.
::fig /diagrams/generating-images/samplers.png | Better solvers take fewer, larger steps with little loss of quality.

### Fixing the starting point

The starting noise is not magic, it is just a list of random numbers, and you can choose it. Most tools expose it as a **seed**. Run the same seed, prompt and settings again and you get the same image, because every step after that is deterministic. Change only the seed and you land at a different point on the ribbon of real images.

::fig /diagrams/generating-images/seed.png | The seed picks the starting noise. Everything after it is repeatable.

```
  pure noise    after 5 steps   after 20 steps   final image
┌──────────┐   ┌──────────┐    ┌──────────┐    ┌──────────┐
│░▒▓█▓▒░▓█░▒│   │░░▒▒░░▒░░░│    │  __/‾‾\  │    │  /‾‾‾‾\  │
│▓░▒█░▓▒░█▓░│──▶│▒░░▓▓▓▓░░▒│───▶│ ( blob  )│───▶│ ( horse )│
│▒█▓░▒▓█░▒▓░│   │░▒▓▓▓▓▓▓▒░│    │  \__    │    │  ||  ||   │
└──────────┘   └──────────┘    └──────────┘    └──────────┘
        reverse process: predict noise, subtract, repeat
```

This is why the sculptor analogy is so apt. The model never draws anything. It just keeps chiseling away whatever doesn't look like an image, and the image is what's left.

## Where the words come in

So far we can generate *an* image, but we have no control over *which* image. For that, the model needs to know what we asked for.

The trick is to feed the network two things instead of one: the noisy image, and an embedding of the text prompt - the same kind of {{matrix-multiplication|vector-of-meaning}} encoding used in [language models](/chapters/embeddings-and-attention). During training, every image comes with a caption, so the network learns to predict the noise *given* the caption.

"Given the caption" is doing all the work here. To predict the noise well for a captioned image, the network has to use the caption. If the caption says astronaut and the image clearly contains a horse, the only way to explain the remaining noise is to know where the horse is. So the network learns to ground words in pixels.

In practice the text embedding is injected into the middle of the network through [attention](/chapters/embeddings-and-attention), letting every part of the emerging image "look at" every word of the prompt. It's how the model keeps track of which concepts it has already placed and which it hasn't.

::fig /diagrams/generating-images/conditioning.png | The prompt is encoded into vectors, and the denoiser reads them through cross-attention at every step.
::fig /diagrams/generating-images/unet.png | Many image models use a U-Net, which looks at the image at several scales and passes detail across with skip connections.
::fig /diagrams/generating-images/crossattn.png | Cross-attention weights: each patch of the image decides which words matter to it.

There's one more hack that makes a huge difference: *classifier-free guidance*. During training, the caption is randomly dropped some of the time, so the network learns to denoise both with and without text. At generation time we then run it twice - once with the prompt, once without - and exaggerate the difference between the two answers. It's like asking "what does the prompt add?" and then pushing extra hard in exactly that direction. Turn the dial up and the image matches the prompt more aggressively; turn it down and the model freelances.

::fig /diagrams/generating-images/cfg.png | Guidance extrapolates from the unconditional prediction past the conditional one.
::fig /diagrams/generating-images/guidancescale.png | Raising the guidance scale makes the model follow the prompt harder, at the cost of variety.

If you want the formula, it is one line. Run the network twice, once with the prompt and once with an empty prompt. Take the difference between the two predictions, which is the direction the prompt is pulling in, and exaggerate it by a factor `w`. The extra cost is a second network call at every step, which is why guided sampling takes about twice as long.

## Why generate in a compressed space?

There's a practical problem with everything I've described: pixels are expensive. Denoising a 1024x1024 image means running a giant network on 3 million values, dozens of times per image. The models that made this famous - DALL·E 2, Stable Diffusion, Midjourney - nearly all use the same workaround.

First, train a separate, much simpler network (a *variational autoencoder*) that compresses an image down into a small latent representation - say 64x64 - and can decode it back with almost no visible loss. This is the same spirit as [image compression](/chapters/image-compression): most of the information in a photo is perceptually redundant.

::fig /diagrams/generating-images/latent.png | A latent diffusion model compresses the image first, runs every step in the small space, and decodes once at the end.

Then run the entire diffusion process in that small latent space. The model no longer denoises pixels; it denoises the compressed essence of the image. When it's done, we decode once, back to full resolution.

The result is the same quality at a fraction of the compute, which is why you can run Stable Diffusion on a gaming GPU at home.

::fig /diagrams/generating-images/cost.png | Where the compute goes. The denoising loop dominates.

## Editing instead of generating

Once you can denoise, you can do much more than start from scratch. Instead of starting with pure noise, start with an existing image, add noise up to some middle step, and denoise from there. The more noise you add, the further the result drifts from the original. This is **image to image**. A low strength keeps the image almost the same, and a high strength keeps only a rough layout.

::fig /diagrams/generating-images/img2img.png | Add partial noise to an existing image, then denoise it with a new prompt.

**Inpainting** is the same idea applied to a region. Mask the area you want to change, replace only that area with noise, and run the denoiser, but after each step reset the unmasked pixels to what they were originally. The new content has to blend with its surroundings because the network sees them at every step.

::fig /diagrams/generating-images/inpaint.png | Inpainting changes only the masked region and keeps the rest fixed at every step.

You can also steer generation with more than words. Extra networks can read a depth map, an edge drawing or a pose skeleton and feed it to the denoiser, so the structure of the result follows your sketch while the prompt decides the style.

::fig /diagrams/generating-images/control.png | Extra control inputs let a sketch, depth map or pose steer the layout.

## How this compares with earlier approaches

Before diffusion, the main approach was the generative adversarial network, or GAN, in which one network makes images and another tries to spot the fakes. GANs are fast, but they are hard to train and they tend to cover only part of the data. Diffusion won because training is just predicting noise with a plain loss, it covers the whole dataset well, and conditioning on text slots in naturally.

::fig /diagrams/generating-images/gan.png | GANs make an image in one pass. Diffusion takes many, but trains more reliably and steers more easily.

## What it still gets wrong

None of this means the model understands the world. It learns statistical regularities. That is why hands with the wrong number of fingers, garbled lettering and impossible reflections were common for years: those things have strict rules that are easy to violate and hard to notice in a loss function. Models improve at them as they grow, but the underlying fact remains. The model is very good at images that look right, and it only occasionally cares whether they *are* right.

It also inherits whatever is in its training data, including its biases. Ask for "a doctor" or "a CEO" and the results show what the data over-represented. And because the model is trained on huge numbers of human-made images, there are open legal and ethical questions about authorship that technology alone has not settled.

## Why does any of this work?

I want to end on the thing I find genuinely profound about diffusion models. On the surface, "predict the noise" sounds like a party trick. But it works because of what it forces the model to learn.

To denoise images of everything - faces, landscapes, text, horses, astronauts - the network has to build an internal model of what the visual world looks like and how it fits together. Not a database of images, but the *rules* of images: how light falls, how fur clumps, how a leg connects to a body.

And because we can steer that model with language, we get to combine those rules in ways that have never existed. An astronaut on a horse was never in the training data. But "astronaut" and "horse" and "riding" were, and the model learned the rules well enough to compose them.

Which is a pretty good working definition of imagination, for a machine that only knows how to remove noise.

---

## The training objective, in one sentence

Dan's chapter explains the trick well: you take an image, add noise to it in small steps until it is pure static, and train a network to undo one step. Do that a few hundred thousand times and the network learns the shape of the whole distribution of images, because the only way to reliably remove noise from a cat is to know what cats look like.

The sentence worth adding is why the noise schedule matters. Each step adds a *small* amount of noise, and the network only ever has to predict the noise that was added at that step. If the steps were large, the network would be asked to jump from static to a face in one move, which is a much harder problem and one it cannot learn from a single example. Small steps mean the training signal is local, and local signals are what gradient descent is good at.

That is also why sampling takes many steps: at generation time you start from pure noise and apply the reverse process one step at a time, using the same network you trained. Twenty to fifty steps is the usual range for a modern sampler, and each step is a full forward pass of the model, which is why image generation costs seconds rather than milliseconds.

## Guidance, and why the prompt has a dial

A text-to-image model is trained on pairs: an image and a caption. The network learns to predict noise conditioned on the caption, which means at sampling time you can hand it any caption you like and it will steer the denoising towards images that match.

It works, but it is timid. If you ask for "a photo of a corgi in a spacesuit", the model will produce something that is plausibly a dog and plausibly in space, because the training data contains plenty of ambiguous cases and the model hedges towards the average of everything that could match.

**Classifier-free guidance** is the fix, and it is one of the most consequential tricks in the field. During training, the caption is randomly dropped for some fraction of examples, so the same network learns both "denoise conditioned on this text" and "denoise with no text at all". At sampling time you run both predictions and extrapolate away from the unconditional one:

```
prediction = uncond + scale * (cond - uncond)
```

With a scale of 1 you get the plain conditional prediction. Above 1 you amplify the difference, which pushes the result further in the direction the prompt points. That is the "guidance scale" or "CFG" slider in every interface, and it is why a low value gives soft, average images and a high value gives saturated, over-literal ones. Push it past about 15 and the model starts to burn: colours clip, faces go waxy, and the composition collapses. You are not asking for more of what you want, you are asking for the model to leave its own distribution.

## Latent space, and why it got cheap

The first diffusion models worked directly on pixels, at 512 by 512, which means the network's input was three quarters of a million numbers and every sampling step processed all of them. It worked, and it was slow enough that only well-funded labs could run it.

**Latent diffusion** moved the whole process into a smaller space. A separate network, a variational autoencoder, is trained to compress an image into a much smaller grid of numbers, a latent, and to decompress it back. At 512 by 512 the latent is typically 64 by 64 by 4, which is about a two-hundredth of the data. The diffusion model then runs entirely in that compressed space, and only the final result is decompressed to pixels.

That is the change that made image generation something you can run on a laptop. It is also the source of a specific kind of artefact: if the autoencoder cannot represent something, the diffusion model can never produce it, no matter how good the prompt. Small text, fine repeating patterns and thin structures are all things a compressed latent struggles with, which is why the same model that draws a photorealistic face will mangle a shop sign.

## What the sampler is actually doing

The network predicts noise. Turning that into an image is a numerical integration, and there are several ways to do it.

The original approach, DDPM, is stochastic: it takes a small random step at every stage, which is why the same prompt and seed give a slightly different image on a different run. **DDIM** and the samplers that followed are deterministic given a seed, which is why a seed reproduces an image exactly, and why the community can share "this prompt, this seed, this sampler, this step count" and get the same picture.

The step count is a real trade. Fewer steps means a faster image and a coarser integration, which shows up as mushiness and lost detail. More steps means a better approximation and diminishing returns. Modern samplers get a usable image in four to eight steps, which is what makes real-time generation possible at all.

::interactive denoise

The widget above is the process, without a model: a target pattern buried in fixed noise, revealed as the "sampling" slider moves. The real thing replaces the interpolation with a network prediction at every step, but the shape of the process is the same, and it makes the two failure modes obvious. Stop early and you have static with a hint of structure. Push the guidance too hard and you get the visual equivalent of shouting.

## What is actually being learned

It is tempting to read the process as "the model draws". It does not. It predicts noise, and the image falls out of the prediction being right.

That distinction explains a lot of the behaviour people find strange. It explains why negative prompts work: they are the unconditional branch being replaced with a specific unwanted caption, so the model is steered away from it. It explains why the model is bad at counting and at spatial relations, because "three cats" and "cats" produce very similar noise predictions. And it explains why the same prompt at the same seed with a different sampler gives a different picture: the model's knowledge is fixed, but the path through it is not.

If you want the part underneath, [neural nets and transformers](/chapters/neural-nets-and-transformers) is the architecture, [gradient descent and backpropagation](/chapters/gradient-descent-and-backpropagation) is how it learns, and [embeddings and attention](/chapters/embeddings-and-attention) is how the text gets into the noise prediction at all.
