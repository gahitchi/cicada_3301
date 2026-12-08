# Archy import, 2026-12-08

New files from Archy (`~/cicada-validation/liberprimus`) that were not in the cicada-official, external or community-archive manifests (matched by sha256), or in the project library. The user approved the import on 2026-12-08.

All 126 files are inside `archy-import-2026-12-08.tar`, stored at their source paths relative to the repo root. The tar keeps their bytes exact, so the shared folder can't add C2PA to the two GIFs.
- tar sha256: `bc502ccb59acb634b3592352d9e247260c5cd327ec1eef40c79bc3da9fb8b575`
- tar size: 13,690,880 bytes
- Check after extracting: `sha256sum -c` against the table below (the README's own list), or the `SHA256SUMS.txt` sent beside it.

Source context:
- liberprimus repo: origin github.com/murphyaidanbusiness-ux/liberprimus, HEAD 627fa7c. The LP2 results, visual-audit zip, scan_audit/index.html and lane X outputs are not in git: they are untracked, and `null2.jsonl` has local edits.
- dl/dukotah: clone of github.com/Dukotah/cicada3301 at commit f63501d8f2d8 (2026-11-05). Our archive is at 978b8cff14ae.

| Source path (under ~/cicada-validation/liberprimus/) | Bytes | sha256 |
| --- | --- | --- |
| agents/laneX_general_alphabet/out/null2.jsonl | 57455 | `d494452c215ab8a7a632b04cd70633fccd478ba96a94c9f439e572d7016fc326` |
| agents/laneX_general_alphabet/out/null.jsonl | 38390 | `8c102cc52990ce13111a7f37214aa8d7b3619bdf703f99d429a24e8814056f2d` |
| agents/laneX_general_alphabet/out/plants.jsonl | 67934 | `b1cb46e79aa89fb972b79fd3c02a5886a1befca4885de45c6b909013c9e1288e` |
| agents/laneX_general_alphabet/out/real.jsonl | 1924 | `462401700bdf40671fe4b280fc53d3858f25bee60264cb4146681ab527cd62ec` |
| lp2_constrained_walk_holdout.json | 9350 | `de40600d4d1472019974ce2f915ccda4acf951623bb0de557568084a56048599` |
| lp2_fivestate_results.json | 6180 | `3225fcaf914a3ed46ff869c1bb849c35e8429cf4a4cf01d58e351f146bda037e` |
| lp2_seam_conditioned_holdout.json | 12677 | `3e181de45051acd81cb9c5d7d979c893a774d08ba84300827e805712740fda9d` |
| lp2_seam_register_sensitivity.json | 12476 | `0142f8138855e261ffb500f35cbf817c09f8030b1ab4c48ae9bbbb7172883124` |
| lp2_symbol_holdout.json | 1698 | `0a7ec0ed34d0b266ca98212805d50d9782246e69b35c5bd8edfaf785b83f2259` |
| lp2_visual_audit.zip | 11580235 | `dc4d31347e7a8de59fcc8d40935a7cbb5cc9a6efd18c878a1f45a37a3fe732b6` |
| scan_audit/index.html | 10610 | `4ba4153bfc691661b62de2e57e3cfe43bd010012e5dea497d1c05f8d15da1b69` |
| dl/dukotah/corpus/A-primary-artifacts/2016-2017/ia_troll-or-real-cicada.gif | 25101 | `f25d5d100cafbee0898a4e301cb5bbae31c3539213765bf26d7e41c4e5d30ef4` |
| dl/dukotah/corpus/A-primary-artifacts/2017-1711141131131/20170602212138_62and17.gif | 56971 | `224c21590bcef6274792c1c73e8cdf8a154fc8a8b598e16e15caa7115b47e1c6` |
| dl/dukotah/corpus/H-branch-recovery/absent_from_master.txt | 4996 | `93fd0125a500bbf62af4a6148928c39b0c81b28f1054274294c8c5c34d75d280` |
| dl/dukotah/corpus/H-branch-recovery/all_branch_files.txt | 5097 | `85c1f3d441a643e54457fb13e1ed91d59eac157cc06e7002627d3d5829fe4e9c` |
| dl/dukotah/corpus/H-branch-recovery/extract.py | 3040 | `43918227c0d282c26061a0582a1dcb5b5c83b2c4135574212f4a3eb2009cd4f4` |
| dl/dukotah/corpus/H-branch-recovery/files_claude_cicada-3301-scope-cigxzi.txt | 1378 | `4a4635ed2bd2db21910076f1f14f307ecd41ab7a8e99bfffd037743ceeae096d` |
| dl/dukotah/corpus/H-branch-recovery/files_claude_master-roadmap-libra-qk527u.txt | 2261 | `2b24cf49e45d1867e2071977a0d886d14d41537bdd2ba9e5165db7f1f41d41d1` |
| dl/dukotah/corpus/H-branch-recovery/files_research_round-10-exclusion-power-corrected.txt | 1150 | `afc786d344b99455d1a8f96fbf66045538e0f75cd26591f47f695e825cfd3c78` |
| dl/dukotah/corpus/H-branch-recovery/files_research_round-11-dqt-matrix-disambiguation.txt | 1437 | `3d774876957fadf15af3b18cbd1ec8ec0c0588a1a104752b64369bab78d8649c` |
| dl/dukotah/corpus/H-branch-recovery/files_research_round-12-external-status-sweep.txt | 1473 | `95d23bc72188e9af4800d815fc170ccc8e14656e836d41ef574cff7d7392441c` |
| dl/dukotah/corpus/H-branch-recovery/files_research_round-8-artifact-provenance.txt | 521 | `e87b5a33c452dab5de1d363e0bfbd81f64e68a8c6ba107d3f790db2d81e29632` |
| dl/dukotah/corpus/H-branch-recovery/files_research_round-9-stylometry-exclusion.txt | 937 | `a0e063c26cd87659729fccd4e7fd685ddc7d37bcdfefd022b9b60f58b943c071` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/cicada_pubkey.asc | 151959 | `8ddb7c873fd569c5378305dcc4b0dbc79289fed54d276713453b4b8c17357cc9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/latin_caesar.txt | 393692 | `a4ec9621b0c2e1171ab0322ea17d14f2f68ed4ce41bcadb211280066e2800d40` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P1-skip-beam.py | 16620 | `85571a6712998c4116fef383b04b5257b349140f589aaf569b9665144b62825f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P1-skip-beam_RESULT.md | 5411 | `69418f06cc78d7e81e77dd2514c94096e06a6a2a9cd06e7efb8dcba81dafa559` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P2-payload-prf.py | 10224 | `07750335f75c17d9d29e32905a908b6a080b560256e65bb7c8cbfb960d6fffe5` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P2-payload-prf_RESULT.md | 3377 | `7a7b942c26b81599e135a2dc0c6e659e7b901aa077e4745c2c2264afdb6c49a7` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P3-wordlen-skeleton.py | 9760 | `4a5f055e3c69d0725b41995279c9c4899713c9e11c7f3099c6913722cbcd8344` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P3-wordlen-skeleton_RESULT.md | 3960 | `927eb52c91a82f1098fed2bae4642f88a9b6aea5609ef9913fdd7744eafaa373` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P4-doublet-forensics.py | 11735 | `1ef9e611f19228a9bb1538abe23a63f2203a9300492019a13d75f92b83e8b8ee` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P4-doublet-forensics_RESULT.md | 3944 | `a0d9f7b738cb1d7bcfeb7aaa404ec968d18604f346f8d376a7f7d00febc43a1f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P5-generator-fingerprint.py | 9601 | `78cab1baad9eea3d56c7e7d7b09a05f38feb21bc7131a02fecd75c02b0c03e12` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P5-generator-fingerprint_RESULT.md | 4185 | `d16a19025678e692da15db39feb4f7dcba410e014e95ac903c1b060a5830b404` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P6-homophonic.py | 22265 | `7fc20f026a252a6e3955853acc3ca4e733ff7abb74d9726050d12ba9f01bd517` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P6-homophonic_RESULT.md | 6751 | `dfd8dbd903a9fb8e24d21967cbf1a290744ed185f2aaac33dc015f4623fe2f8f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P7-pad-inversion.py | 11963 | `748527bd58af4307aaf952f49da01c725cdb6adb89ba2580dad16988607d6338` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P7-pad-inversion_RESULT.md | 5273 | `c174e7d93b8b04d4aa42218eca0400d80cad10e95eb6adb8448e83537471de53` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P7_synthetic_validation.py | 1397 | `04390470a2fcdf60dde77bd306c7d63cd1dd156dfa36addd7e9c01e7ca46bfe7` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P8_run.log | 2921 | `b02eb4721f612021e0445274319c35104ad15fc15700ff73c68e1251eb667d59` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P8-total-structure.py | 12834 | `f567444888b0db2ee06061ec92f72caa8ca0ce31a84a80435f4106b88fdc65e4` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P8-total-structure_RESULT.md | 5560 | `04e494b3f19aa2e6a030f2a2b27647d03f1b1ffc627065c34f7e2bbd15f56e18` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P9_result.json | 9098 | `681e5f7ae7ea57971509583a1897a7757b315bfa9c7b866f46eb74f630bcb291` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P9-rsa-rescore.py | 17682 | `0ed3dc3edbf1c688ab48b5dc926f2e17769cbe2bd25fa9bd059f06993bffa81f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/campaign15/P9-rsa-rescore_RESULT.md | 6946 | `aa5b62585e012ca3b36c094cc2a8823b6e05a892658607ffee40aab3acea76a5` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_cicada-3301-scope-cigxzi/liber-primus/analysis/CAMPAIGN-XV-FINDINGS.md | 8593 | `d41560541ad78bac27c44ee26dccb2bd85f8b1f7251cde76ea12a78edebec0db` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/ARTICLE-DRAFT.md | 5366 | `6f987fecab3ada8674f2043c6f4ff6c69c5c76675b0e6e51b5a34e27ddfb9f75` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/a2_altbase.py | 5188 | `c7e9dbd1f833523a7350b4374e546c4c3e3d8ea10673d791b0f8d412b8bc86f8` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/a2_altbase_results.json | 1057 | `e538ace5879e3687d65b3968eae9d2bb444ff37c39ec5eb188f7e781d08bc9fb` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/a2_tokenpad.py | 6475 | `ece101a84c8c4a71b50cd585bf1f40e1394b3974550c5b4c549e2ed2d084b38b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/a2_tokenpad_results.json | 1594 | `1f0b9f2fa1e7d2d32203c8a925e3c03069e45672feb1804b5071086cc6fd8eb5` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b1_mayan.py | 3940 | `91a07e323f082405917392d07b914cf8fb806bdbeac2c03ff7d07626200aa890` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b1_mayan_results.json | 473 | `584209c1f560c6079efd46296cca71b86dff097c052de4da4a538a9e22d7a3ce` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b2_onion_xor.py | 6223 | `b787d97ad4b6a97b3ef43cc5380e26c73053b03522b87f833490fe7d03917ac9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b2_onion_xor_results.json | 1386 | `eb1a6e6c84437174c437d04f10a0cb97fb3ec5832bb16b58e0b5d65c8b61069b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b3_hints.py | 5219 | `99205c0d8a99f4510f5399aa75eab8dcf2358192dd7ffd2c3e6eb08a9e7e2df2` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b3_hints_results.json | 573 | `f09dfcb6a0a2dc8a51a7c079dae183984de629021881ab8885dd29d328c23e2c` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b4_hash_kdf.py | 4440 | `4288f9bfbd9e6208caaf22afdf3b68214eb11ecd0218e9b5bfc57515d57c761f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/b4_hash_kdf_results.json | 615 | `cfc154c348fcd01f651545b5110b3b050dd62928f75572790359c17785fa33ad` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/build_pagemap.py | 4160 | `8b5f0f62f1d87cfb6b1025b3e3a0987c09a36306eb515ccc3ad17f7d210cd20d` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/c1_skipkey.py | 5297 | `f1d0e1155fa9fdfed98d982e785603d45a8306f13c712286361cbad388c19abc` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/c1_skipkey_results.json | 3635 | `d427d2c9b3d2b446038207d4233df26000083bf2f7be743f42cf01dcde7df1ba` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/c2_cuneiform.py | 3786 | `1f4f15001fea18be1ef23bb15d47168e21d32e820817c074ff70e066a09b53e9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/c2_cuneiform_results.json | 570 | `79e1641e94d5def342235e93d2669a42ec69461b3c7941cffbbb2eaebc13ee25` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/CAMPAIGN-VII-FINDINGS.md | 11265 | `0927ffc8231dda3b821d9d5dfb1aa5009dd2aad14d61cef03548115784a80760` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/false_holes.py | 7899 | `a988ecf3f21f4ddc1b335f5df2a4c7c878a6d16ae34037621639328d442b2b48` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/false_holes_results.json | 1717 | `194fe2dbcc7784fe5264e884ff121d6c1d01d8a300ad612c13c6449e5deb6d29` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/hill5_magic.py | 5600 | `05681e933c73c0de7a058bfe74b65b61c1dd92daf53a08b5933544e288daf1f7` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/hill5_magic_results.json | 1091 | `56236e83e68ccf1dc4e48d916b8656f8b2bddac13c18672e0dc6c0fb56aa2f0b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/HINT-DERIVED-METHODS.md | 4802 | `dfa96b14d0d38546acf684ce3a23ed80082eb0291a0542adc75c5d62daa13db0` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/reading_direction.py | 5017 | `a78fa5ce256b68fe560f21bb0de0838321fc8d1a3f4f3aa8e9ca73bcd402a0ac` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/reading_direction_results.json | 734 | `8039afda4e799d43050e45aa44d472c346755361ab060956b0d9623367490baf` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/token_as_ciphertext.py | 4718 | `ff3284dd1b12b576519b113661438d92d13602404886b18656001ad5833d182d` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/token_as_ciphertext_results.json | 307 | `92109eb8e18d6c8a626bc36ff523230d7ba5b758a378c563da6a6fc452d5c896` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/token_as_index.py | 2825 | `8b1ab40ceb93fbd23350dde11720f6b457b8210f0795a1d5629ccc6361ec1f65` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/token_as_index_results.json | 789 | `fc4827909666b084c0c50856babb17d575401256539029047d0f57dab70aa132` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/wordsum_selfkey.py | 4849 | `d25ace00b47e394369ac12a0346bd8242d58f4d943abae1e6cd99a0317b880a5` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/analysis/campaign7/wordsum_selfkey_results.json | 474 | `8b27550b19f290ffcfc0a8fd992b4a5a701a0334a5ce8a7c344bebad07b2f260` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/liber-primus/PAGE-MAP.md | 6027 | `c5a5dbe4e41d8d3e39cea3285c8acffa40eac9f5cac0a6d78d9786609624fcba` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/MASTER-ROADMAP.md | 17912 | `5cacef8905809476ed06da2a761fa2430b8f23a7e03caf4cc604586de6a7aed2` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/NEGATIVE-RESULTS.md | 13651 | `d85968b3294464c08cb15e55f05802057fd4b087b67003e4f2edfabeedf60473` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/krisyotam_HINTS-NEVER-USED.md | 10274 | `1b1faf879278a7cb2537216d9efc41ff4d817bf353f29e3d1d9b61ed6000a779` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/krisyotam_README.md | 16109 | `205dbf7cf1c100e614dfc21d6447bfe621f886963afc02d94759c24c02407516` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/r4nd0m_LiberPrimusSolver_README.md | 5663 | `19c341977629e917beca1d65aabf96157a3ff2137a976b5ced399155241b5fe1` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/r4nd0m_tasks.examples.txt | 6691 | `256171b543abef774a5eab6ed7c1a406c56393849d2002b0a5606a6289834185` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/relikd_LiberPrayground_README.md | 19184 | `a9334bd3fe434adfbb056f2eb7234e0ba7f7e4afd9810242c832ea3471fc3bbf` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/COMMUNITY-RESEARCH.md | 6708 | `9584fcd72236224366296f62aac5d1172a1e14a1975287d3d082eb7649d315d0` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/scream314_2012.md | 68624 | `e0254abcbffd3f163b0858611be6d32a74cfb646885bdac48671f2d90c32510e` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/scream314_2013.md | 199 | `6850b0e5d07bed32b3613d4c7da50e0fc36542239a5ff5188b524494e9edda75` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/scream314_2014.md | 33440 | `d2e546fd4e5505a3a3aa45dc6a453fd181b2d0a4f3295361f0e754e3a40ae56b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/scream314_2017-pgp-message.md | 1216 | `92cc67f5c77997def74231e070c0201fec560c4357311958e0febe12f9bcab78` |
| dl/dukotah/corpus/H-branch-recovery/recovered/claude_master-roadmap-libra-qk527u/sources/community/scream314_liber_primus.md | 137957 | `0f7545d470f2056b45b5de2c8c116ecdea66969fdca6be57ccbd8e591e40ee92` |
| dl/dukotah/corpus/H-branch-recovery/RECOVERED.json | 51487 | `360f2e11c3ef0872621c2c6468b4f9ea882fc7a60cdee748443ae1c7b550d069` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-10-exclusion-power-corrected/research/experiments/r10-01-exclusion-power-corrected/PRE-REGISTRATION.md | 4067 | `0143bd00a76955aa3648ab27d28550c9386b6d36cf14eeb06341c76a51604e2d` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-10-exclusion-power-corrected/research/experiments/r10-01-exclusion-power-corrected/results.json | 65294 | `e7197517690e4c8002ea522458596c9aa9a9a660fc4dbbacfb6410c187b18312` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-10-exclusion-power-corrected/research/experiments/r10-01-exclusion-power-corrected/run_experiment.py | 36786 | `23d24f61636e05ce8a463ad58790a3a086895d8634d62bed77a5fdfda544a4f3` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-10-exclusion-power-corrected/research/OPEN_QUESTIONS.md | 6358 | `bcf4106af1d75d4917aad8a62d976c9641cac7087c02bc881f01c5d0aae40b51` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-10-exclusion-power-corrected/research/README.md | 7186 | `5d5668f07a539e63743ae44e9f3f74ab27bb9018a96c305db58f714cb6f2670f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/experiments/r11-01-dqt-matrix-disambiguation/dqt_disambiguate.py | 8446 | `439ebc2b018185859b160a9e358dc56b72b54cf9e71f46a6b9dad63bd8a7ad21` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/experiments/r11-01-dqt-matrix-disambiguation/EXECUTION-NOTE.md | 2438 | `d13360804a8ac5f1835c914b82602a56b6eed365fae034241287dd13294ea075` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/experiments/r11-01-dqt-matrix-disambiguation/PRE-REGISTRATION.md | 3655 | `5887ba5d8f31fc3e7d85a248a67fae998cde91309dc69bc4ba18fcf56544f95d` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/experiments/r11-01-dqt-matrix-disambiguation/results.json | 3812 | `b7cf4318c00b29d438d9494a2316d2df71ad3c5a83fc350c05c217cbe4641d65` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/OPEN_QUESTIONS.md | 5749 | `ec3bd5b5b58576af94bad37bb956e3646ab1c900cc23f62d421de5d37be80fac` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-11-dqt-matrix-disambiguation/research/README.md | 8058 | `1501c5e68fa4236633f54f5f0688b4cebc4461133487b78e3feb3aa858d86c5c` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-12-external-status-sweep/research/EXTERNAL-STATUS-2026-08.md | 8102 | `a9ea8e468516417a85c4705e7c7c6e45be81f0fc619ece8e7fc407e2b2eab1c9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-12-external-status-sweep/research/OPEN_QUESTIONS.md | 6239 | `e6aa4d71055d36fbaeb51e0f1582a2a0e68bd0d79de9212e4cbb9dc21231cb04` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-12-external-status-sweep/research/README.md | 8704 | `38455818c06858e2dcbf37b351cdcc150324578ef6873ec7f2d3614c1d5d6027` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-01-icc-interior-parse/EXECUTION-NOTE.md | 1999 | `bfb1b7a0a58434282eacaa8c64395c0aa4d4f4fdcc004cae2a2d3fc3a6ceb49f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-01-icc-interior-parse/parse_icc.py | 5798 | `ce81788c68d5ae2b1c3cf2c58690b435161c3e40b8d0c95d2be02c2e39be3557` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-01-icc-interior-parse/PRE-REGISTRATION.md | 3110 | `6027e3d30042b2480a39b2b4fbaa8e9d3eb6952e39556bb7a54d59990be5a58b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-01-icc-interior-parse/results.json | 1317 | `1353361c3c7f6b3cf71966c959f092981f2e9aa36eed1ea65a1b3f2708fc8b84` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-02-dqt-page-membership/dqt_runs.py | 5075 | `cae9bc76177ae63d48f2eeb5226162953724b77cde7110ea96d7833317cd4c3b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-02-dqt-page-membership/PRE-REGISTRATION.md | 2977 | `14ec747566caf36055699e8e8952b634d4d49dce1bb65077baa560be5b693bb6` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/experiments/r8-02-dqt-page-membership/results.json | 2340 | `7a3adf3e73fddc247763d1d188be6e59949981cea2a9dd49a75e1810380cc6b9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/OPEN_QUESTIONS.md | 5696 | `3de6baa6964df85db41f2b1b2b8350bef901aa44b82d29d45e5eaf77b048cced` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-8-artifact-provenance/research/README.md | 5374 | `6a62f8c99bbd83da62128d7f15d836a3e569b5ac00dfbe7ecc0097525cf804f9` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/corpus/freq_tables.json | 39320 | `75ffe04449055a24e5136e5656427178bdf29b979f7fe85a832a374360c8c48e` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/corpus/.gitignore | 136 | `64a72ae05cc5637cf894eff7bf3df54a3e5f76cfae0f09359f95afb04b7c491b` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/GATE2-VERDICT.md | 4077 | `7324a37930878a0f9169be31ba08408567c5deb916e8c5500729fd9a835e07c8` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/PRE-REGISTRATION.md | 7800 | `4e4b34c385e317420decc178a377da4671824e3c6e45ed483332b46d69196e35` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/results.json | 34727 | `54ea65d18d2633eff2d23e1577db18fa239c42ec923fd3c76d9b81728e7e5e7f` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/experiments/r9-01-burrows-delta-exclusion/run_experiment.py | 28300 | `2c637ea0bf2ac251ca535fe460b428cf7c4fd8be7c1125923f0f948e920a4e43` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/OPEN_QUESTIONS.md | 6945 | `83cc28529e70c362e50273746d0cfe4565b27aff62719f4367fcc08fda9c08c0` |
| dl/dukotah/corpus/H-branch-recovery/recovered/research_round-9-stylometry-exclusion/research/README.md | 6318 | `84b40ae28cc0d4de866fbaa3c940df52ee2a70beb7baabc1242ad1223448c0b9` |
| dl/dukotah/corpus/H-branch-recovery/REPORT-H.md | 6255 | `53f474253f729c57cbfee137ca7d831adfe187783631856f4f9c3601bc3ab515` |
