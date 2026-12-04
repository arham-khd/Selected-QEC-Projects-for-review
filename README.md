# QEC decoder research — public selection

Selected **existing research notebooks and validation scripts** by Arham Khalid,
an Engineering Physics undergraduate at IIT Delhi. This public selection supports
an intended Unitary Foundation microgrant application on reusable temporal-noise
decoder evaluation. It is not a new implementation, a finished software package,
or an announcement of a grant award or endorsement.

The code files are unchanged copies of selected files from the private research
archive at commit `01fc287d875d91bea1344a4b5c898c43e6fd6e6a`.
[TRANSFER_MANIFEST.json](TRANSFER_MANIFEST.json) records each original Git blob
hash. The private repository's history and excluded material are not included.

## Start here

| Existing notebook | Research question | Inputs |
| --- | --- | --- |
| [Correlation ladder V1](correlated-noise/ladder/QEC_Correlation_Ladder_V1.ipynb) | Which decoder components help under spatial, temporal and joint correlations? | Synthetic surface-code faults generated within the notebook; no prior experiment files |
| [PID decoder V1.2](correlated-noise/pid/PID_decoder_V1_2.ipynb) | Can a causal PI noise observer improve on fixed MWPM, and does a derivative term add value? | Simulated noise; fitting, selection and evaluation are separated |
| [Hardware soft-decoding proof of concept](hardware-aware/Hardware_Soft_Decoding_POC_v1.ipynb) | Does a hardware monitor add useful information beyond analog readout? | Simulated repetition-code data; incremental monitor benefit remains unresolved |
| [Hardware soft-decoding report](hardware-aware/Hardware_Soft_Decoding_POC_Report.tex) | Model, analysis and limits of the proof of concept | LaTeX source accompanying the notebook |
| [History-aware Willow V9](history-aware/willow/willow_history_aware_correlation_native_v9.ipynb) | Can preceding syndrome rounds inform detector prediction and logical decisions? | Public original Willow data and the input artifacts specified in its setup cells |
| [V27.2 broad-patch validation](willow/exact-and-frontier/willow_v27_2_broad_patch_validation_and_robustness.ipynb) | Does a local correlation model transfer across placements and perturbations? | Original Willow d3/r50 records and the stated configuration |
| [V29 synthetic frontier benchmark](willow/exact-and-frontier/willow_v29_frontier_correlations_synthetic_noise_benchmark.ipynb) | How do exact and approximate frontier methods behave under controlled synthetic noise? | Generated surface-code models and faults; no hardware dataset required |
| [V30 paper-reproduction baseline](willow/exact-and-frontier/willow_v30_zohar_matthew_baseline_reproduction.ipynb) | Can the supplied-DEM, correlated-PyMatching baseline be reproduced before augmentation? | Original Willow d5/d7 data across round counts |
| [Zohar–Matthew reproduction V1](willow/exact-and-frontier/Zohar_Matthew_result_reproduction_v1.ipynb) | Does mechanism discovery, DEM augmentation and rate relearning improve matched decoding? | Public Willow data and the frozen input manifest from the V30 run |
| [V31 exact DEM augmentation](willow/exact-and-frontier/willow_v31_exact_decoder_dem_augmentation.ipynb) | How do four noise models compare under the same exact logical-sector decoder? | Original Willow d3/r50 X/Z data; older caches are optional |

The research proposal would make selected workflows easier for others to reuse.
That future packaging, interface work and user validation have not already been
delivered by this transfer. No external user adoption or maintainer approval is
claimed.

## Run an existing notebook

1. Download the chosen `.ipynb`, upload it to Google Colab and follow its first
   setup cells. Most notebooks save resumable work to Google Drive.
2. Synthetic notebooks generate their own records. Full defaults can be large
   research runs; they are not all quick demonstrations. For example, the
   correlation ladder's main protocol uses 540,000 shots plus reference checks.
3. For Willow experiments, obtain the original
   `google_105Q_surface_code_d3_d5_d7.zip` from the
   [public Google Quantum AI dataset](https://zenodo.org/records/13273331), extract
   it, and set the notebook's input paths. The archive is approximately 5.7 GB.
4. Respect the input/cache requirements in each file. Some historical notebooks
   require artifacts from prior runs; the public selection is not a promise that
   every historical workflow runs from a clean machine without those artifacts.

The archive contains code and Markdown with saved execution outputs cleared.
No raw experimental data, run caches or trained models are redistributed.
Each external dataset and dependency retains its own terms and attribution.

## Existing validation scripts

The original scripts exercise synthetic checks without accessing Google Drive
or historical raw records. The matching GitHub Actions workflows are copied too.
Their dependency versions and commands remain unchanged.

```bash
python -m pip install numpy==2.2.6 numba==0.61.2 stim==1.16.0 pymatching==2.4.0 scipy pandas matplotlib threadpoolctl tqdm nbformat
python scripts/validate_zohar_matthew_v1.py
python scripts/validate_willow_v31.py
```

The checks cover numerical mechanics, candidate-search equivalence, synthetic
augmentation, exact inference and selected data-handling/reporting checks.
Passing them does not establish a hardware accuracy gain or reproduce a paper's
experimental result. The notebook introductions describe further limitations.

## Research status and attribution

- V30/V1 refer to Schwartzman-Nowik, Stafford, Varbanov and Camps,
  [arXiv:2611.06605v1](https://arxiv.org/html/2611.06605v1). V1 is an independent
  reimplementation, not the authors' source code. Reported paper targets are
  reference values, not measured outcomes of the notebook.
- V31 uses previously examined historical records. Its stated splits do not
  constitute a prospective hardware evaluation, and record positions are not
  certified acquisition times. No V31 hardware improvement is claimed here.
- The soft-decoding proof of concept uses simulated data and does not establish
  a hardware-monitor advantage on a quantum processor.
- Existing references and caveats inside each notebook are retained. Earlier
  notebooks remain research artifacts, with assumptions and reproducibility
  limits that should be reviewed before drawing new conclusions.
- The work uses upstream tools including [Stim](https://github.com/quantumlib/Stim)
  and [PyMatching](https://github.com/oscarhiggott/PyMatching). No upstream
  sponsorship or endorsement is implied.

## Publication boundary

Only the files listed in the transfer manifest were copied. Privately supplied
preview-dependent experiments, private correspondence, source data, execution
outputs, the full research archive and its history remain excluded.

No licence file existed in the source selection, and no new licence grant has
been added during this transfer. **Public visibility is not an open-source
licence.** A suitable licence and any necessary rights/attribution review remain
to be settled before presenting this selection as a reusable open-source release.
