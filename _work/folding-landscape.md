---
title: "What protein language models make of 4,674 mutations"
kicker: "BT5340 course project, team of three"
lead: "We mutated three small proteins every way we could and asked whether a language model's internal space behaves like a folding funnel."
description: "All 4,674 single-point mutants of ubiquitin, barnase and GB1 run through ESM-2 and ESM-1v, testing whether embedding displacement tracks predicted and measured stability."
key: folding-landscape
image: "renders/folding-landscape.jpg"
image_alt: "Render of a funnel-shaped energy surface, gold at the rim and crimson in the well"
facts:
  - label: "When"
    value: "Report submitted 17 May 2026"
  - label: "Team"
    value: "Three of us, for BT5340 Protein Folding and Stability"
  - label: "Scope"
    value: "4,674 single-point mutants of three proteins"
  - label: "Tools"
    value: "Python, PyTorch, Transformers, ESM-2 650M, ESM-1v"
links:
  - label: "Code on GitHub"
    url: "https://github.com/Karthik0042/BT5340_Protein_Folding"
---

## The question we could actually afford to ask

Folding is usually drawn as a funnel: the native structure sits at the bottom of a free-energy well and everything else rolls towards it. The dynamical-systems version of the same picture calls the native state an attractor and the funnel its basin. We wanted to test that picture, but mapping real folding trajectories is far beyond a course project.

So we swapped the landscape for a proxy. Protein language models are trained on millions of natural sequences, and natural sequences are mostly ones that fold. If the model has learned anything biophysical, the wild type should sit near the centre of its representation space and mutants should sit further out the more they destabilise the protein. That is a testable claim about geometry.

## What we built

We took ubiquitin (76 residues), barnase (110) and GB1 (56) and generated every single-amino-acid substitution at every position: 1,444, 2,166 and 1,064 mutants, 4,674 in all. Each sequence went through ESM-2 650M, and we mean-pooled the per-residue hidden states into one 1,280-dimensional vector. The displacement vector is the mutant's vector minus the wild type's, and we recorded its length.

For stability we used ESM-1v masked-marginal scoring, a zero-shot proxy for the change in folding free energy. We then checked that proxy against 176 mutations with measured values in the S2648 benchmark. On top of the displacements we ran PCA, t-SNE and UMAP, a permutation test for whether displacements point in shared directions, and a funnel score comparing the observed landscape with 1,000 shuffled controls.

## What happened

{% include stat-row.html stats="4,674|mutants, every single substitution;0.17 to 0.57|Spearman r, distance against destabilisation;0.790|GB1 proxy against measured stability" %}

Across all three proteins, mutants that the model expects to be more destabilising do sit further from the wild type. The relationship is monotonic but it saturates: destabilisation climbs steeply over short distances and then flattens, so the linear fits are weak (R-squared 0.03 to 0.22) even where the rank correlation is strong. GB1 is the clearest case, which fits its small, tightly packed fold.

{% include figure.html src="work/fold-distance-vs-score.jpg" alt="Three scatter plots, one per protein, of predicted destabilisation against embedding distance, each with a rising curve that flattens" caption="Each dot is one mutant. The horizontal axis is how far the mutant's embedding moved away from the wild type, the vertical axis is the predicted destabilisation. The black line is a smoothed trend: it rises, then levels off." width=1600 height=417 %}

The funnel scores land far outside their shuffled nulls: 75.8 standard deviations for ubiquitin, 541.2 for barnase and 1,444.5 for GB1. Displacement directions are not random either. Strongly destabilising mutations push the embedding along shared directions, while stabilising ones scatter. Separately, contact maps read out of ESM-2's attention recover real structure with no structural training, including the beta-hairpin contacts of GB1 between residues 18 to 25 and 45 to 55, and the positions that form those contacts are also where mutations move the embedding most.

## Where it broke, and what that taught us

The comparison with measured stabilities split three ways. GB1 agreed well, with a rank correlation of 0.790 over 12 mutations. Ubiquitin trended the right way but had only 11 points. Barnase came out significantly backwards, at -0.258 over 153 mutations.

{% include figure.html src="work/fold-lab-check.jpg" alt="Three scatter plots of the model's proxy score against measured stability change for ubiquitin, barnase and GB1" caption="The proxy against laboratory measurements from the S2648 set. The horizontal axis is the measured change in stability, where negative means more stable; the vertical axis is the model's score. GB1 lines up, barnase runs the wrong way." width=1600 height=435 %}

Chasing that down turned into the most interesting part of the project. Almost 89 percent of the barnase entries in that benchmark are stabilising mutations, averaging -1.36 kcal/mol, and the anti-correlation survives inside the stabilising subset alone. The model is not simply misranking them. It scores engineered, more-stable-than-natural variants as implausible, because what it learned is which sequences evolution tolerates, not which ones a calorimeter likes. Those two things agree across the natural range and part company outside it.

{% include figure.html src="work/fold-barnase.jpg" alt="Histogram of measured stability changes for barnase, almost all negative, beside a scatter plot of the same points coloured by direction" caption="Why barnase fails. Left: the measured stability changes in the benchmark, nearly all of them stabilising, mean -1.36 kcal/mol. Right: the same mutations, stabilising in blue and destabilising in red, against the model's score." width=1189 height=390 %}

## What this does not show

We tested geometry in a representation space, not in conformational space. Nothing here traces a folding pathway, and the attractor language is a conceptual framing supported by the measurements, not a dynamical model of a protein. The stability scores are a model's prediction, not a measurement, and the measured set we could check them against was small and skewed. We looked only at single substitutions in three small proteins. A second benchmark, S669, had to be dropped because its identifiers could not be matched to ours without external mapping.
