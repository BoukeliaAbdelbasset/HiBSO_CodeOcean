
This directory contains **only publicly redistributable and deterministic synthetic datasets** for offline reproducible execution of HiBSO and its reviewer notebooks. No restricted, private, or internal clinical slides (`INT1–INT24`) are included.
Every individual file is strictly under **90 MB** for GitHub and Code Ocean compatibility.
## Dataset Summary
| Directory / File | Files | Total Size | Source & License |
| --- | ---: | ---: | --- |
| `external_colorectal_meta/` | 4 | 25.25 MB | Visium HD CRC `P2CRC` metadata, coordinates, features, and expression-blind pathologist labels (Zenodo `10.5281/zenodo.11402686`, Oliveira et al., *Nat. Genet.* 2025). CC0. |
| `external_dlpfc/` | 25 | 134.47 MB | Human DLPFC 10x Visium (12 sections across 3 donors: `151507–151510`, `151669–151676`) + cortical layer map (Maynard et al., *Nat. Neurosci.* 2021). Public research release. |
| `external_her2st/` | 17 | 8.26 MB | HER2+ Breast Cancer Spatial Transcriptomics (`A1–H1`, `J1`, 8 patients) with pathologist-labeled coordinates (Andersson et al., *Nat. Commun.* 2021). Public research release. |
| `external_xenium_brca_rep1/` | 3 | 28.12 MB | 10x Genomics Xenium FFPE Human Breast Cancer Rep1 matrix, cell coordinates & cell-type annotations (Janesick et al., *Nat. Commun.* 2023). CC-BY-4.0. |
| `gse300147_processed/` | 19 | 61.27 MB | Preprocessed HNSCC Visium matrices (`18` `.npz` files + `common_genes.json`, GEO `GSE300147`; McCord et al.). Public GEO release. |
| `sample_synthetic_3cavity.npz` | 1 | 34.1 KB | Deterministic 3-cavity irregular domain (`N=420`, 3 holes, `Y_step`, `Y_null`, seed `42`). MIT License. |
| `sample_visium_brca1/` | 3 | 27.22 MB | 10x Genomics Visium Human Breast Cancer (Block A Section 1) + SEDR pathologist labels. CC-BY-4.0 / MIT. |
## Large Raw Files Excluded (> 90 MB GitHub Limit)
Two raw files from Zenodo `10.5281/zenodo.11402686` (`external_colorectal`, CC0) exceed GitHub's 100 MB single-file limit and are **not** bundled here. Download them directly from Zenodo if needed:
- `segmented_nuclei/output/counts.mtx` (~1.06 GB)
- `2um_squares_annotation.csv` (~308 MB)
## Per-File SHA-256 Checksums
| File | Size (bytes) | SHA-256 |
| --- | ---: | --- |
| `external_colorectal_meta/16um_squares_annotation.csv` | `4822149` | `fe96044af0da57d8fe0e290e348c262053b8c54c8a73d88ac96bf0cad641b8c2` |
| `external_colorectal_meta/coordinates.tsv` | `13222867` | `51f97dd472348e3978a41684a7e0a8db11601f06fce4c4c72d8f649d8dbc261f` |
| `external_colorectal_meta/features.tsv` | `2526539` | `8da9586f93e068ac5316b3e988203e62c7e56907c6e89381603bd007324c53e2` |
| `external_colorectal_meta/labels.tsv` | `5901777` | `6990df03cc777341b6ccc0087a104730ddcd884fe71f0f604071bca719c85204` |
| `external_dlpfc/151507_filtered_feature_bc_matrix.h5` | `10239582` | `686521ab02a68dfdd810c3cde26daea2257d016c8047859877ffb8c7ac5bdd01` |
| `external_dlpfc/151507_tissue_positions_list.txt` | `186265` | `5c5be4dcd51c914bad02634f1ed2d96bd0c200ae487e236f644d94ded983efd0` |
| `external_dlpfc/151508_filtered_feature_bc_matrix.h5` | `9253574` | `48ab74b340c79f19070e433b8b7db67932a6e889d421a691f70293587fff0621` |
| `external_dlpfc/151508_tissue_positions_list.txt` | `186319` | `cf10de46b124381a2cd28dbe3e8bdcfa469ceb5659f26de1039c9a5b9da1a257` |
| `external_dlpfc/151509_filtered_feature_bc_matrix.h5` | `11518800` | `35a4850aebdfdccb9fdf2f79cebeebc037684a79c03adb4bcdffa7c7c68486fc` |
| `external_dlpfc/151509_tissue_positions_list.txt` | `186375` | `badca077b07d5268bb222e7bfdd0b31d179fa97f51870e28f562ef4f961e8d6a` |
| `external_dlpfc/151510_filtered_feature_bc_matrix.h5` | `10794504` | `421a77bad2e08326a627d91a8994e1f47afb61b75aba815204b2b37c2aed26e9` |
| `external_dlpfc/151510_tissue_positions_list.txt` | `186399` | `1152698bac69bbdc1eaa5e83ef0565492b4709ccf64abe113f7ef266b735edb4` |
| `external_dlpfc/151669_filtered_feature_bc_matrix.h5` | `11041430` | `4c92c56291f22c31abdc76eb4d7e638ffc5b72e3c08de1142cd76ca731cbea14` |
| `external_dlpfc/151669_tissue_positions_list.txt` | `186818` | `00147e492d41a3724c413934ef777c94f72f15636933346783fcd3e7903bddb4` |
| `external_dlpfc/151670_filtered_feature_bc_matrix.h5` | `10043925` | `931f50b5de5aaa6a9e9c9d795f072a1f1f7f42a1602c849c61540b7f2258a5b1` |
| `external_dlpfc/151670_tissue_positions_list.txt` | `186856` | `cf1cf68a6efe052f10b86b32c0b7f142d6d4bfcfa107aafa92c56234b08ec25a` |
| `external_dlpfc/151671_filtered_feature_bc_matrix.h5` | `12476058` | `6b6b86696b377fb44fd367e80c3820209f8977cb62af4b4715c37c6faf80baa5` |
| `external_dlpfc/151671_tissue_positions_list.txt` | `186921` | `fbf0e0b41bb6d10b0e87accc62fa1e17d5b5e0a7bd9f193173499c6c3f7d46b2` |
| `external_dlpfc/151672_filtered_feature_bc_matrix.h5` | `11704470` | `a28ad2b88314d16b1bbde612fb80d12460ce84981cf4c00902ca046cafae4009` |
| `external_dlpfc/151672_tissue_positions_list.txt` | `186985` | `45e98bc3304158b3ab5a71e6851ccc95cdf723ce7b4e593ba5af9259cb3b66f1` |
| `external_dlpfc/151673_filtered_feature_bc_matrix.h5` | `12887164` | `216e8010e1c313925afa0f174207da7c8947497c960e81b07edbd16176460413` |
| `external_dlpfc/151673_tissue_positions_list.txt` | `186583` | `c1ce0eafc855982bb2a9773f147ce6c5aef68dfd06600caa8a7e7a0e6f7cc5e8` |
| `external_dlpfc/151674_filtered_feature_bc_matrix.h5` | `15416986` | `0ecbabdb0ea98893f41bf7b557d8de50f1e9833eb2e55b69740b85b985c01880` |
| `external_dlpfc/151674_tissue_positions_list.txt` | `186575` | `bc8738299011382ad81a35d81c5bcb1546b17b5c10a5a6411baf9bc1f58acca7` |
| `external_dlpfc/151675_filtered_feature_bc_matrix.h5` | `10881953` | `eba1f479b85df34dd6b58144c1fcdfbf2ad8fb01fe80caabb9bf64a2ce36394a` |
| `external_dlpfc/151675_tissue_positions_list.txt` | `186612` | `2c857eeddd96898d5d17bd066ee9f55fb8f0c7c7758cb8c26f71dc95d60024ff` |
| `external_dlpfc/151676_filtered_feature_bc_matrix.h5` | `11127959` | `f436605010a0133c96d1135f22fdd789317779287af58ba5af764fc1b28ea041` |
| `external_dlpfc/151676_tissue_positions_list.txt` | `186592` | `2b655c9ead1fa5686ef9a49ab8452d56cd849dc1d15779b215e4f9726ebe55c0` |
| `external_dlpfc/barcode_level_layer_map.tsv` | `1372541` | `b5d81f0e61810bb74d8a02495eda8f84e0eb9335211dcdd03513d747036e5ca9` |
| `external_her2st/cnts/A1.tsv.gz` | `1033376` | `d91035e5d8a9c4ce7865e4c61446deec1a7318602d41b3220e9fcb3ce7e41fe3` |
| `external_her2st/cnts/B1.tsv.gz` | `657516` | `97b3abf2676c596ac7dd53829780005724cab62a6f676697516006481a443f74` |
| `external_her2st/cnts/C1.tsv.gz` | `752999` | `8383130eebf0f9f8186f006ed6b704149ba62303605a312a9080fa9901be9c20` |
| `external_her2st/cnts/D1.tsv.gz` | `1251370` | `8fe13d29763b3f6a9e85322dae97e05c4ca42b57cef4b1077c88b9b7b6a980ac` |
| `external_her2st/cnts/E1.tsv.gz` | `1017499` | `b2f572ea0a95d256cb172a9284e96b6d2ff236398d4934a992df85c96d11c4cc` |
| `external_her2st/cnts/F1.tsv.gz` | `1778749` | `187aa13f204d514851d3674dfa09b4a8d7f2676f1d40d2ef63e9e368c7cf672a` |
| `external_her2st/cnts/G2.tsv.gz` | `954118` | `9d51a5ed85bdf60069dcf51beeffba4e90e35e8630ec3b707a2453ffdd608e3b` |
| `external_her2st/cnts/H1.tsv.gz` | `972770` | `90b391782535f38c9ab20fe8b38f44ebbfdad2201075a677a198cbef12c29b07` |
| `external_her2st/lbl/A1_labeled_coordinates.tsv` | `22117` | `23a0a68dccd54a8397ea4066994edb7110e88373d5b3bc6e35254dda9253fa5f` |
| `external_her2st/lbl/B1_labeled_coordinates.tsv` | `18510` | `f7050caa71c47a4c95fcca2a7f29560d387310877b1c9e4a54f841059db837ee` |
| `external_her2st/lbl/C1_labeled_coordinates.tsv` | `11396` | `41b6e1bbb1031480d969e725e739971cb39dbdb6e2b6d662d585bebacf093040` |
| `external_her2st/lbl/D1_labeled_coordinates.tsv` | `19707` | `c8bf26103d1aac42611d9c85ba3db9c596b9a80ec045ca9b246b8d14d8b3c20f` |
| `external_her2st/lbl/E1_labeled_coordinates.tsv` | `37579` | `29db60fe5b306bb982fbd2bbdd1f9c60eedf90c6ac1d56bedd3c18ed5a369829` |
| `external_her2st/lbl/F1_labeled_coordinates.tsv` | `43854` | `3b59970f0c6ba09d8e0fc9286ace2a295bf06d36c59684162b7a8aca0e021ec5` |
| `external_her2st/lbl/G2_labeled_coordinates.tsv` | `29799` | `8466275647ad125569ee94d099cc7b78c15028968ba1dd267a85a81c001a16ff` |
| `external_her2st/lbl/H1_labeled_coordinates.tsv` | `38594` | `b65cbc99ed7a01281bc2eb87be87b902312e47ca91bc1f00ff351489b78434c3` |
| `external_her2st/lbl/J1_labeled_coordinates.tsv` | `16280` | `36fa0cdccfd07ca4f77940481f893a6a8b92762bc27abd891cc246fdf2beece1` |
| `external_xenium_brca_rep1/xenium_brca_Cell_Barcode_Type_Matrices.xlsx` | `9409803` | `f70003c8bc7fe0bbc5b5b5b5cbe051719843d51de4cb7ab15fa893039c549c25` |
| `external_xenium_brca_rep1/xenium_brca_rep1_cell_feature_matrix.h5` | `12148885` | `681e1c1dfce0e517aa63a43dcdbe25df3de81498a3684f4168c9a8e166a48404` |
| `external_xenium_brca_rep1/xenium_brca_rep1_cells.csv.gz` | `7930261` | `8fc6f2b4c000c42ca97a1bb904a8d7608b33fa69ff86b1be0291016acbc2649c` |
| `gse300147_processed/GSM9054471.npz` | `3172183` | `d5c625d9aa448452e95caa26e42d5f3ee7c3445cddb9335dbde24076971a36f9` |
| `gse300147_processed/GSM9054472.npz` | `3515818` | `99983c2cd5756b701b98e23a41757620c34e94abe6896014009b0c9824d1f6ff` |
| `gse300147_processed/GSM9054473.npz` | `3886870` | `c639d02c0d71e13d71bddc528a1133df1f04609a3bb9501cb44ee7dfdc620728` |
| `gse300147_processed/GSM9054474.npz` | `4002712` | `765b43ad2aa2cad5eeeb00a194c96b1663a1d279ea8b803067f59fa732eabbe4` |
| `gse300147_processed/GSM9054475.npz` | `3776896` | `8d1470f7522019ce9d13408efd3e21b15262df44d5779f6986eaf00b63ff22f0` |
| `gse300147_processed/GSM9054476.npz` | `2918956` | `19c6629c23f3a393edc3865bdd3ea0d5c83e1cf8548c705f434a6d804afe7724` |
| `gse300147_processed/GSM9054477.npz` | `3626349` | `db47015cc6223ff2c2131bfbec55e51ab66a36c4312621e8537fd8b608ad7518` |
| `gse300147_processed/GSM9054478.npz` | `3907161` | `f3f8f1ba635402cf1705db652dd6f408f2e0684f1d1fc9fd91c7fdc2cf7b30fb` |
| `gse300147_processed/GSM9054479.npz` | `3743182` | `c4b592e3afc7f599761a9b999ae43e1b176fd1d12448113fa10ee822f5c65d79` |
| `gse300147_processed/GSM9054480.npz` | `3765385` | `4ae112f7bd974a17c59e501edc31af054367d1eba72d96a4eca5bcc6391ea252` |
| `gse300147_processed/GSM9054481.npz` | `3466987` | `a6f6a5206231a72b2482cadf096714f3736317738d8a449885b6996e40505e59` |
| `gse300147_processed/GSM9054482.npz` | `3633057` | `717bac605cf1b2a184c643e99f30293a8cd986890230b58c198309c8534c7f7f` |
| `gse300147_processed/GSM9054483.npz` | `3011397` | `51b6b84e80361e79ebbc38437522a57c45b2b8e99e5c15ea877b1c26ba2f1e04` |
| `gse300147_processed/GSM9054484.npz` | `3196384` | `45e5d2c6ff9350ba2315d8acbc5d24c8d6a0e57aeab1e1e0158aa044dcc14b3d` |
| `gse300147_processed/GSM9054485.npz` | `2889438` | `db43215c86d212367a5e749208407ee3641569ba1e5d53ea1ec5fca5ce4f038d` |
| `gse300147_processed/GSM9054486.npz` | `3711907` | `28d4cad3f4f486471185b8bf159589896743a674fc9486f767453088bddea5fa` |
| `gse300147_processed/GSM9054487.npz` | `4044178` | `b9bb3b0a356dd4d2d4163f72d921dca3d997756e3fddd5fe1eaceccc708d2f47` |
| `gse300147_processed/GSM9054488.npz` | `3966856` | `11da3edc885466b0ae3ae5bbdb9cfb6fbf3c1b76a7165c7adf6f6beb4277b08d` |
| `gse300147_processed/common_genes.json` | `6204` | `a7a5902cc0e24b2f1f9443f93e8417f9f32b9d7041710204775ceb7786aaf33b` |
| `sample_synthetic_3cavity.npz` | `34905` | `5e3db40893aabe88a8053db9d351c88e491cbc604f63761733ae4a17ed5e3cb2` |
| `sample_visium_brca1/brca1_filtered_feature_bc_matrix.h5` | `28201028` | `b3cbb6ead60afad848ebcc07a34835613d9d2d79e416ad8300b210d9de584b65` |
| `sample_visium_brca1/brca1_metadata.tsv` | `146266` | `90aec08305574d0081e9b4705cd85f2ad4958e760f5d5a579bba35bfc469e91a` |
| `sample_visium_brca1/tissue_positions_list.csv` | `191224` | `284f439570700a566512e469cddfb1bc59ac135b523a74c806a4fb59d41c2547` |
