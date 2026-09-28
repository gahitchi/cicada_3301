# Reproducibility and provenance notes

This public repository is a sanitized summary, not the full private experiment archive.

## Canonical hashes used by the lab

- raw LP2 rune stream SHA-256: `79b14e630946b64cdca838f328e73904f506df576d15e21fcb46271d4b4c8040`
- structured canonical corpus SHA-256: `75772c127e85f73fa5b9838abdad2e6bcf80b352dd9b477d404d5cd29eb4a264`

## Historical repositories pinned during provenance work

- `krisyotam/cicada3301` pinned in the lab at commit `76d3ee8c762f60025822c8c05edbf31351636469`
- `micheloosterhof/aldegonde` pinned at `4a55a1d84ad996b785c8b2a5022f88de1df008ac`
- `micheloosterhof/cicada-2014` used for 2014 stage provenance

## Methodological rules used

Important experiments were preregistered before opening the target observable whenever feasible. A typical preregistration fixed:

- exact hypothesis and prediction,
- corpus and provenance,
- parameters,
- primary metric,
- null model,
- multiple-search correction,
- positive control,
- stop/reject criterion,
- explored degrees of freedom.

Null models were required to replay the complete search family rather than only the retained variant. Local English fragments, post-hoc parameter tuning, and manually selected alignments were not accepted as evidence.

## Why the full private archive is not public

The private lab contains operational correspondence metadata, intermediate custody work, local-machine paths, and large historical/source objects that are unnecessary for the scientific claims above. This public release deliberately exposes only the defensible research conclusions and the minimum provenance needed to evaluate them.
