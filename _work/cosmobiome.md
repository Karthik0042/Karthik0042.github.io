---
title: "Designing medicine from Martian soil"
kicker: "COSMOBIOME, iGEM 2024, gold medal"
lead: "A bacterium frees silicon from Martian regolith, a diatom builds its glass shell from it, and both are engineered to make drugs."
description: "COSMOBIOME, the iGEM 2024 project from IIT Madras: a bacterium and a diatom in co-culture on Martian soil simulant, with the metabolic and dynamic models behind it."
key: cosmobiome
image: "renders/cosmobiome.jpg"
image_alt: "Render of glassy, spindle-shaped diatoms and rod-shaped bacteria on rust-red Martian ground"
facts:
  - label: "When"
    value: "March to October 2024"
  - label: "My role"
    value: "Dry Lab Modelling Head"
  - label: "Result"
    value: "Gold medal"
  - label: "Tools"
    value: "COBRApy, MICOM, MATLAB SimBiology"
links:
  - label: "Team wiki"
    url: "https://2024.igem.wiki/iit-madras/"
---

## The question: what do you take, and what do you make there?

Everything sent to Mars has to be launched from Earth, medicine included. The alternative is to make it on site from what is already there. Martian regolith is rich in silicates, and silicon is exactly what a diatom needs to build its cell wall.

So the team paired two organisms. *Pseudomonas fluorescens* dissolves silicate minerals into silicic acid by acidifying its surroundings. *Phaeodactylum tricornutum*, a diatom that is already a workable engineering chassis and that photosynthesises using carbon dioxide, takes that silicic acid up. Dead diatoms return silica and organic matter to the bacteria, closing the loop. Both partners were then designed to make something useful: acetaminophen in the diatom, routed off its chorismate pathway, and limonene in the bacterium, from its native geranyl diphosphate.

## My part: the models

I led the dry lab modelling. For the products, I worked with genome-scale metabolic models. We added the new reactions to a published diatom model and to the bacterium, then used flux balance analysis and its variants along with flux scanning to find which existing reactions, if pushed harder, would raise output. The useful findings were specific and slightly awkward: in the diatom, biomass rises with nitrate only up to a point and then plateaus, and the reactions that matter most for growth are mostly not the ones that matter for acetaminophen.

The second model was dynamic rather than steady-state. Silicon solubilisation is a chemistry problem: the bacterium secretes gluconic and ketogluconic acid, the pH outside falls, and silicate dissolves. I built that in SimBiology, in a version with one compartment and a version with separate inside and outside, so the acid export step could be seen. Both reproduce the same inverse relationship between pH and silicon released, with the external pH dipping sharply before settling as silicic acid saturates.

## What this does not show

The rate constants for those acid reactions were not available in the literature, so the dynamic model is tuned to reproduce the shape of the process, not to predict concentrations. The community model used a related *Pseudomonas* species because no genome-scale model existed for the one in the lab. The wet lab work and the rest of the project belong to the whole team, and their results are on the wiki.
