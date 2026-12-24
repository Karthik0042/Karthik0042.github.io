---
title: "Digital creatures that learn to find food"
kicker: "Artificial life, arXiv preprint 2026"
lead: "I gave the cells of a flowing cellular automaton a tiny neural network, then evolved it until the blob moved further and ate more."
description: "How a small per-cell neural network, tuned by evolution strategies, makes a Flow Lenia creature travel 3.1 times further and absorb about 60 percent of the food around it."
key: neuro-fluid
image: "projects/neuro-fluid.jpg"
image_alt: "Still from the simulation showing a soft-bodied digital creature in a dark fluid"
facts:
  - label: "When"
    value: "Preprint posted 8 December 2026"
  - label: "Team"
    value: "Single author"
  - label: "Tools"
    value: "Python, JAX, Flow Lenia, evolution strategies"
  - label: "Hardware"
    value: "Google Colab, A100 and T4 GPUs"
links:
  - label: "Read the preprint"
    url: "https://arxiv.org/abs/2612.09488"
  - label: "Code on GitHub"
    url: "https://github.com/Karthik0042/Neuro-Fluid-Morphogenesis"
---

## The question: can a Flow Lenia pattern sense anything?

Flow Lenia is a cellular automaton where mass flows rather than blinks on and off. Patterns in it hold together like soft bodies, and the total mass never changes. What those patterns do is fixed by a handful of global rule parameters, so a creature drifts wherever its own rules send it. Nothing in the system senses the world.

I wanted to know what happens if each cell gets a say. So I attached a very small neural network, which I call a protobrain, to every cell of the grid. It reads local slopes of the body and, in the foraging runs, slopes of the food field as well. It outputs a small nudge to that cell's growth parameters for the current step only, clipped so the nudge stays inside the valid range. The base rules still travel with the mass, as in ordinary Flow Lenia.

## What I built

The code sits on top of the published Flow Lenia model: a 256 by 256 grid, two channels, five kernels, mass moved by reintegration tracking. On top of that I added a streaming pipeline that renders frames as it goes instead of holding the whole run in memory, a tracker that finds separate organisms by thresholding and labelling the mass field, wrap-around boundaries so a creature leaving one edge comes back on the other, a food field that the organism digests when its local mass passes a threshold, and the protobrain itself.

The brain weights are tuned by evolution strategies, not by gradient descent. Backpropagating through hundreds of simulation steps needs memory proportional to the rollout, which was out of reach, so each generation instead runs whole simulations for a batch of mutated weight sets and keeps what scores better.

## What happened: it travels further

For locomotion, fitness is simply how far the centre of mass gets from where it started. Over 20 generations only four mutations were accepted, at generations 4, 5, 9 and 15, and the curve is a staircase that flattens after that. Scored over a longer 750-step run, the evolved brain moved the pattern 116.6 pixels from its origin against 37.1 pixels with no brain, a 3.1 times increase.

{% include stat-row.html stats="3.1x|further from its starting point in 750 steps;4|accepted mutations in 20 generations;~60%|of nearby food absorbed in 300 steps" %}

{% include clip-pair.html left="neuro-gen-0" left_label="No brain" left_alt="A small round creature drifting slowly and keeping its ring shape" right="neuro-gen-20" right_label="After 20 generations" right_alt="The same creature elongated into a curved body that travels to the left and starts to pinch in two" caption="The same starting pattern without a protobrain and with the generation 20 brain. The evolved one stretches into a curved body, keeps moving in one direction and starts to pinch in two near the end." %}

{% include figure.html src="work/neuro-locomotion-fitness.jpg" alt="Step plot of distance travelled against generation, rising from 6 to about 17.6 in four jumps" caption="Fitness during the locomotion search. The horizontal axis is the generation number, the vertical axis is how far the creature's centre of mass travelled in the short 120-step evaluation. Progress comes in four jumps and then stops." width=989 height=490 %}

## What happened: it eats

The foraging runs add 12 patches of food and a four-input brain that also sees the food gradient. Fitness is the organism's mass at the end of 300 steps. The organism starts at 1595.4 units of mass with 2070.0 units of food on the grid. Over eight generations the best individual went from 1917.2 to 2834.4, and the population mean from 1616.9 to 2695.0. The best brain absorbed 1239.1 units of the food, close to 60 percent, inside those 300 steps. The run stopped early because the mass sat near the capacity the configuration allows.

{% include clip-pair.html left="neuro-forage-before" left_label="Before optimisation" left_alt="A round creature sitting still among scattered green food dots" right="neuro-forage-after" right_label="After optimisation" right_alt="A larger creature sprawling across the food dots and breaking into fragments" caption="With food (green) on the grid, before and after the foraging search. The optimised creature spreads over the patches, grows, and later breaks into pieces." %}

In the longer ecology runs on a 128 by 128 grid, bodies sometimes split in two on their own, and sometimes pushed a lobe out towards a food patch. The split pieces then live separately, which is how the multi-organism runs started at all.

{% include figure.html src="work/neuro-splitting.jpg" alt="Simulation frame showing one body pinched into two lobes joined by a thin bridge, among square food patches" caption="A body in the middle of dividing. The thin bridge between the two lobes breaks a few steps later and the tracker then counts two organisms." width=832 height=832 %}

## What this does not show

The resemblance to mitosis and to pseudopodia is a resemblance in shape, nothing more. There is no chromosome, no cytoskeleton and no mechanism in common with a cell. I call them amoeboid division and pseudopod-like protrusions for that reason.

Every experiment ran from one random seed and one starting pattern, so I cannot say how much of this would survive a different seed. Starting several organisms by hand usually destabilised the simulation, so the multi-organism runs came from spontaneous splitting instead. The spatial brain weights are updated in a Python loop every 100 steps rather than continuously, and they do not flow with the fluid, so a fast fragment can move out from under its own brain and lose it. Fixing that advection is the first thing I want to do next.
