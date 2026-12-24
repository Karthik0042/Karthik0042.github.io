---
title: "A grid world where predators and prey evolve"
kicker: "BT5240 course project, two of us"
lead: "Herbivores forage, carnivores hunt, every trait mutates at birth, and nobody is told to form a herd."
description: "An agent-based ecosystem on a 50 by 50 grid where speed, memory, fear, energy efficiency and lifespan evolve, producing predator-prey cycles, herding and a landscape of fear."
key: grid-ecosystem
image: "renders/grid-ecosystem.jpg"
image_alt: "Render of a dark tiled board with small gold herbivores, crimson predators and green food dots"
facts:
  - label: "When"
    value: "February to May 2025"
  - label: "Team"
    value: "Two of us, for BT5240 Computational Systems Biology with Prof. Karthik Raman"
  - label: "World"
    value: "50 by 50 grid, 100 food sites, runs of 2,000 steps"
  - label: "Tools"
    value: "Python, NumPy, Matplotlib, NetworkX"
links:
  - label: "Code on GitHub"
    url: "https://github.com/Karthik0042/BT5240_Trait-Driven-Grid-Model"
---

## The question: how little do you have to write down?

Classical cellular automata are frozen. A cell follows a fixed transition table, so nothing in the world can get better at living in it. We wanted a grid world where the rules an agent follows are themselves inherited and mutable, and then to see which familiar ecological patterns fall out without being programmed.

The patterns we were after are ones nobody would code directly: predator-prey oscillations, grouping, and prey avoiding dangerous ground even when there is food on it.

## What we built

Every organism is an agent on the grid carrying a vector of continuous traits. Herbivores have lifespan, speed, a food gene that sets how reliably they move towards food, carnivore detection, memory and energy efficiency. Carnivores have lifespan, speed, stealth, energy efficiency and their own food gene, plus an ambush-or-pursuit hunting strategy picked in proportion to stealth and speed.

The traits interact rather than sitting side by side. Fear rises with a sigmoid as a predator gets closer, and fear then boosts escape speed, cuts energy efficiency, shortens lifespan and suppresses foraging. Herbivores keep a short list of remembered food locations whose strength decays as a power law, and recall is weighted by how similar the current situation feels to the one when the memory was made. A frightened herbivore passes the identity of the predator's lineage to its neighbours inside a communication radius that itself widens with fear, and the alarm propagates outward. At reproduction each trait is perturbed with Gaussian noise and clamped, with trade-off constraints that keep allocations on a budget. Carnivores are not placed at the start; they arise when a herbivore's offspring mutates into one. The environment interferes too: droughts and gluts of food fire at random and change how fast food respawns.

## What happened

{% include stat-row.html stats="5|herbivores at the start, no predators;11.4|mean herd size by step 527" %}

Populations cycle. Herbivores expand while food is plentiful, carnivores follow them up with a lag, and herbivore crashes pull the predators down after them. Droughts push both lines down at once, which is a bottom-up disturbance travelling up the food chain.

{% include figure.html src="work/grid-populations.jpg" alt="Line chart of herbivore and carnivore counts over time, herbivores peaking above 400 with carnivores trailing below 100" caption="Population counts against simulation step. Blue is herbivores, red is carnivores. The predator line rises after the prey line and falls after it crashes." width=1362 height=1176 %}

The clearest evolutionary result is a life-history trade-off we did not impose directly. In both herbivores and carnivores, mean speed climbs over the run while mean lifespan falls and settles low. Faster individuals catch more and escape more, and pay for it in longevity through the mutation and feedback rules.

{% include figure.html src="work/grid-herbivore-traits.jpg" alt="Two lines over time for herbivores: speed rising from about 0.3 to 0.8 while lifespan falls from about 900 to under 200" caption="Herbivore traits over the run. The left axis is mean speed, the right axis is mean lifespan in steps. They move in opposite directions throughout." width=720 height=524 %}

Herding appears with no rule telling anyone to group. We cluster herbivores by proximity each frame and watch the clusters grow: by step 527 there were 239 herbivores in clusters averaging 11.4 members, with one group of 59. Mapped alongside it, a danger memory of recent predator activity shows herbivores staying out of the hot zones even where food sits there, which is the landscape of fear that field ecologists describe.

{% include figure.html src="work/grid-herds.jpg" alt="Bubble chart of herbivore clusters on the grid, each bubble labelled with its member count, the largest holding 59" caption="Herbivore clusters at step 527. Each bubble sits where a cluster is and its area and label give the number of members. Grouping emerges from local alarm calls and shared food targets, not from a herding rule." width=1074 height=1122 %}

## What this does not show

This is a toy world, not a calibrated one. Trait budgets and trade-off rules limit what an organism can combine, but nothing enforces a real energy cost, so biologically odd combinations can survive unless a feedback catches them. Mutation strengths, detection radii and respawn delays are chosen to be plausible, not fitted to any real species, and there are enough of them that a sensitivity analysis is its own project. The figures come from single runs, so the numbers above describe those runs rather than an average over seeds. What the model supports is a qualitative claim: these patterns appear from local rules alone.
