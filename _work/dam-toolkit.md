---
title: "A switch for bacterial genes"
kicker: "EPIC, iGEM 2025, silver medal"
lead: "Bacteria have methylation but no way to aim it, so we tried to give them one by tethering the enzyme to a chosen site with dCas9."
description: "EPIC, the iGEM 2025 project from IIT Madras: a dCas9-Dam fusion meant to methylate one chosen locus in E. coli, what the team built, and what was still unfinished at the wiki freeze."
key: dam-toolkit
image: "renders/dam-toolkit.jpg"
image_alt: "Render of a pale protein clamped around a DNA double helix, with one glowing crimson methyl mark"
facts:
  - label: "When"
    value: "December 2024 to October 2025"
  - label: "My role"
    value: "Team Leader"
  - label: "Result"
    value: "Silver medal"
  - label: "Tools"
    value: "dCas9, Dam methyltransferase, In-Fusion and Golden Gate cloning, AlphaFold 3"
links:
  - label: "Team wiki"
    url: "https://2025.igem.wiki/iit-madras/"
---

## The question: why can't you turn a bacterial gene down and leave it down?

Engineering bacteria usually means changing the DNA itself: a different promoter, a different ribosome binding site, more copies of a plasmid. Those changes work, but they cannot hold a state. Bacteria do have methylation, carried out mostly by Dam, which marks the adenine in every GATC site in the genome. It is a blunt instrument. There is no obvious way to use it at one locus and nowhere else.

EPIC is an attempt to aim it. Join Dam to dCas9, the CRISPR protein that binds DNA where a guide RNA tells it to without cutting, and the methyltransferase should spend its time near that one site. Retargeting then needs a new guide RNA, not a new protein. The fusion is put under a doxycycline-inducible promoter so the amount of it can be dialled.

## What we built

The proof of concept targets dnaAP2, a promoter that carries several GATC sites and is known to respond to their methylation, with GFP as the readout. Controls were planned for dCas9 alone, Dam alone and a catalytically dead Dam.

We assembled the fusion by In-Fusion cloning into a dCas9 vector and confirmed by Sanger sequencing that the linker and Dam sat in frame downstream of dCas9. The reporter construct was synthesised and checked on a gel. Co-transforming both plasmids gave far fewer colonies than either alone, which fits the size of the dCas9-Dam plasmid and competition between the two.

On the dry lab side we compared our longer, more flexible linker against an existing registry fusion by predicting both structures bound to the target DNA and counting the contacts at the protein-DNA interface. Our design came out with more hydrogen bonds, more contacts and a larger buried interface. We also built two software projects around methylation and gene expression, documented on the wiki.

## What happened, including what did not

Measured within a narrow density range to avoid quenching artefacts, cells carrying Dam and cells without it differed about five-fold in GFP, in agreement with how green the pellets looked.

The guide RNA cloning was the hard part, with thirteen iterations documented on the wiki. The problems were ordinary ones: an old, weak restriction enzyme, primer dimers mistaken for product, incomplete digestion, antibiotic added too early, plasmid yields too low to ligate. Sequencing eventually showed the guide in the plain dCas9 plasmid but not in the dCas9-Dam one, for reasons we never pinned down. The last attempt produced a band of roughly the right size and was sent for sequencing, with the result still pending when the wiki froze.

## What this does not show

Without a confirmed guide RNA in the fusion plasmid, the central claim of the project, that methylation can be directed to one chosen locus, was not demonstrated. The five-fold GFP difference shows the reporter responds to Dam, not that anything was targeted. The co-transformation plates were contaminated, so those colony counts should be read as indicative. The structural comparison is entirely in silico, no binding was measured, and the model's own confidence in the interface was low for both designs, slightly lower for ours. Off-target methylation elsewhere in the genome was a planned measurement rather than a completed one.
