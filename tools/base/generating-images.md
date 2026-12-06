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

Remember from the chapter on [digital images](/chapters/digital-images) that an image is just a grid of numbers - one value (or three, for color) per pixel. A 1024x1024 color image is a list of about 3 million numbers.

Here's a fun way to think about that. Imagine a space with 3 million dimensions, where each dimension is the value of one pixel. Any image you can imagine corresponds to exactly one point in that space. Your childhood photos, the Mona Lisa, every frame of every film ever made - they all live somewhere in this space.

But - and this is the important part - the overwhelming majority of this space is garbage. If you pick a point at random, you get static. Pure, meaningless noise. The set of points that look like *real images* is an unimaginably thin sliver winding through the space, like a thread through a haystack the size of the universe.

So generating an image is really the problem of finding your way from a random point (noise) to the nearest point on that sliver (a plausible image). Everything else is details.

## Destroying an image is easy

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

The magic is in the other direction.

## Learning to un-destroy

Now for the clever part. We take a huge dataset of real images, and for each one we:

1. pick a random step in the forward process,
2. add that much noise to the image,
3. show the noisy result to a neural network and ask it: *what noise was added here?*

The network's job is to look at a noisy image and predict the noise. Since we know exactly what noise we added, we can score its answer precisely and train it with the same [gradient descent](/chapters/gradient-descent-and-backpropagation) machinery used everywhere else in deep learning.

That's it. That's the whole training objective. A diffusion model is just a very good *noise predictor*.

At first this seems useless. Who cares if a network can predict noise? But think about what it means to be good at that task. To predict what noise was added to a slightly-noisy photo of a horse, the network has to know what a horse looks like. It has to know that this brownish smudge is probably a leg, and legs don't end in static. In learning to subtract noise, the network is forced to learn the structure of real images - that thin sliver of the space where photos live.

## Generating from nothing

Once we have a trained noise predictor, generation works like this:

1. Start with pure random noise - a point picked entirely at random.
2. Ask the network to predict the noise in it.
3. Subtract a small step in that direction.
4. Repeat a few dozen times.

Each step nudges the image slightly towards "whatever the network thinks real images look like". The first steps carve out the broad composition - a dark shape here, sky up there - and the later steps fill in texture and detail, until something sharp and coherent emerges.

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

There's one more hack that makes a huge difference: *classifier-free guidance*. During training, the caption is randomly dropped some of the time, so the network learns to denoise both with and without text. At generation time we then run it twice - once with the prompt, once without - and exaggerate the difference between the two answers. It's like asking "what does the prompt add?" and then pushing extra hard in exactly that direction. Turn the dial up and the image matches the prompt more aggressively; turn it down and the model freelances.

## Why generate in a compressed space?

There's a practical problem with everything I've described: pixels are expensive. Denoising a 1024x1024 image means running a giant network on 3 million values, dozens of times per image. The models that made this famous - DALL·E 2, Stable Diffusion, Midjourney - nearly all use the same workaround.

First, train a separate, much simpler network (a *variational autoencoder*) that compresses an image down into a small latent representation - say 64x64 - and can decode it back with almost no visible loss. This is the same spirit as [image compression](/chapters/image-compression): most of the information in a photo is perceptually redundant.

Then run the entire diffusion process in that small latent space. The model no longer denoises pixels; it denoises the compressed essence of the image. When it's done, we decode once, back to full resolution.

The result is the same quality at a fraction of the compute, which is why you can run Stable Diffusion on a gaming GPU at home.

## Why does any of this work?

I want to end on the thing I find genuinely profound about diffusion models. On the surface, "predict the noise" sounds like a party trick. But it works because of what it forces the model to learn.

To denoise images of everything - faces, landscapes, text, horses, astronauts - the network has to build an internal model of what the visual world looks like and how it fits together. Not a database of images, but the *rules* of images: how light falls, how fur clumps, how a leg connects to a body.

And because we can steer that model with language, we get to combine those rules in ways that have never existed. An astronaut on a horse was never in the training data. But "astronaut" and "horse" and "riding" were, and the model learned the rules well enough to compose them.

Which is a pretty good working definition of imagination, for a machine that only knows how to remove noise.
