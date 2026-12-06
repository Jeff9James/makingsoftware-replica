@@ An image is just a point
::dg asnumbers | A tiny image is a grid of numbers. A real photo is millions of them.

@@ Here's a fun way to think about that
::dg space | Almost every point in image space is static. The images that look real form a thin ribbon through it.

@@ Destroying an image is easy
::dg forward | The forward process turns an image into static one small step at a time.
::dg gaussian | Gaussian noise: mostly small nudges, occasionally big ones, equally likely to be positive or negative.

@@ Each step nudges every pixel a tiny bit towards randomness
::dg schedule | The noise schedule controls how much of the image survives at each step.

@@ The network's job is to look at a noisy image and predict the noise
::dg training | One training example: take a clean image, add known noise, and ask the network to guess that noise.
::dg inout | The network sees the noisy image, the step number and the text, and predicts the noise.

@@ At first this seems useless
::dg reverse | At generation time we walk the process backwards, starting from pure static.

@@ Each step nudges the image slightly towards
::dg loop | The sampling loop. Predict, subtract a small part, repeat.
::dg coarse | Early steps decide the layout. Late steps add the detail.
::dg samplers | Better solvers take fewer, larger steps with little loss of quality.

### Fixing the starting point

The starting noise is not magic, it is just a list of random numbers, and you can choose it. Most tools expose it as a **seed**. Run the same seed, prompt and settings again and you get the same image, because every step after that is deterministic. Change only the seed and you land at a different point on the ribbon of real images.

::dg seed | The seed picks the starting noise. Everything after it is repeatable.

@@ In practice the text embedding is injected
::dg conditioning | The prompt is encoded into vectors, and the denoiser reads them through cross-attention at every step.
::dg unet | Many image models use a U-Net, which looks at the image at several scales and passes detail across with skip connections.
::dg crossattn | Cross-attention weights: each patch of the image decides which words matter to it.

@@ There's one more hack that makes a huge difference
::dg cfg | Guidance extrapolates from the unconditional prediction past the conditional one.
::dg guidancescale | Raising the guidance scale makes the model follow the prompt harder, at the cost of variety.

If you want the formula, it is one line. Run the network twice, once with the prompt and once with an empty prompt. Take the difference between the two predictions, which is the direction the prompt is pulling in, and exaggerate it by a factor `w`. The extra cost is a second network call at every step, which is why guided sampling takes about twice as long.

@@ First, train a separate, much simpler network
::dg latent | A latent diffusion model compresses the image first, runs every step in the small space, and decodes once at the end.

@@ The result is the same quality at a fraction of the compute
::dg cost | Where the compute goes. The denoising loop dominates.

## Editing instead of generating

Once you can denoise, you can do much more than start from scratch. Instead of starting with pure noise, start with an existing image, add noise up to some middle step, and denoise from there. The more noise you add, the further the result drifts from the original. This is **image to image**. A low strength keeps the image almost the same, and a high strength keeps only a rough layout.

::dg img2img | Add partial noise to an existing image, then denoise it with a new prompt.

**Inpainting** is the same idea applied to a region. Mask the area you want to change, replace only that area with noise, and run the denoiser, but after each step reset the unmasked pixels to what they were originally. The new content has to blend with its surroundings because the network sees them at every step.

::dg inpaint | Inpainting changes only the masked region and keeps the rest fixed at every step.

You can also steer generation with more than words. Extra networks can read a depth map, an edge drawing or a pose skeleton and feed it to the denoiser, so the structure of the result follows your sketch while the prompt decides the style.

::dg control | Extra control inputs let a sketch, depth map or pose steer the layout.

## How this compares with earlier approaches

Before diffusion, the main approach was the generative adversarial network, or GAN, in which one network makes images and another tries to spot the fakes. GANs are fast, but they are hard to train and they tend to cover only part of the data. Diffusion won because training is just predicting noise with a plain loss, it covers the whole dataset well, and conditioning on text slots in naturally.

::dg gan | GANs make an image in one pass. Diffusion takes many, but trains more reliably and steers more easily.

## What it still gets wrong

None of this means the model understands the world. It learns statistical regularities. That is why hands with the wrong number of fingers, garbled lettering and impossible reflections were common for years: those things have strict rules that are easy to violate and hard to notice in a loss function. Models improve at them as they grow, but the underlying fact remains. The model is very good at images that look right, and it only occasionally cares whether they *are* right.

It also inherits whatever is in its training data, including its biases. Ask for "a doctor" or "a CEO" and the results show what the data over-represented. And because the model is trained on huge numbers of human-made images, there are open legal and ethical questions about authorship that technology alone has not settled.
