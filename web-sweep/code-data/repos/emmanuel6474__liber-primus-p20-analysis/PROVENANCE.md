# Provenance

## Bundled inputs

`analysis/evidence/` contains the numeric inputs and archived solver outputs used by the included analyses. `data/` contains normalized structural extracts. `MANIFEST_SHA256.tsv` records the SHA-256 digest of every distributed file other than the manifest itself.

Important bundled inputs include:

- `analysis/evidence/boundary_numeric_evidence.json`
- `analysis/evidence/core_references.json`
- `analysis/evidence/raw_decode_272_fresh.out`
- `analysis/evidence/09_272_crossvalidate_family.out`
- `analysis/evidence/14_272_direct_differential_decode.out`
- `analysis/evidence/15_272_rotation_lexicon_audit.out`
- `analysis/evidence/24_decode_131_joint_narrow.out`
- `analysis/evidence/24_decode_131_joint_trav.out`
- `data/exception_atlas.tsv`
- `data/p20_structure.json`
- `data/retained_plaintext_fragments.tsv`

`analysis/evidence/UPSTREAM_SHA256.tsv` records hashes for upstream files from which normalized extracts or archived outputs were obtained.

## Raw-workspace limit

The historical workspace that originally produced several upstream outputs is not included. The original `twosided_data.h`, `rank_data.h`, `broad_data.h`, `candidate_check.py`, `exception_fit.py`, `decode_272_allpout.py`, and `unified_dynamic_fit.py` are therefore not regenerated here.

The repository supports two reproduction levels:

1. Analyses that use only bundled data can be rerun directly.
2. Upstream START/272 outputs whose original raw arrays are absent can be checked against the archived outputs bundled here, but cannot be regenerated from the original workspace using this repository alone.

No missing raw array is reconstructed from narrative text.
