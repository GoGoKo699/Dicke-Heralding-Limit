# How often can fluorescence herald an exact Dicke state?

Collect every photon from n independent excited atoms. A lossless balanced interferometer can change after every count. If n > 4(k−1), the best chance of stopping at an exact k-hole Dicke state after local phase corrections is k! / n^(k−1). Accepting repeated clicks in the same Fourier port attains the bound. Feedback cannot add a second successful continuation at any step.

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [First-photon memory for a dark state](science/first-photon-memory.md)

Full heralding yield requires and suffices with 2k−2 memory levels across the first delay for N ≥ 4k−2. At k = 3 and N = 10 the minimum is four. The [joint analysis](science/first-photon-memory.md) connects this model with [Spin-Wave-Dark-Codes](https://github.com/GoGoKo699/Spin-Wave-Dark-Codes).

## What if we keep every outcome?

After two photons the optimal mean squared overlap tends to **one half** along powers of two, even though exact heralding succeeds at most 2/n of the time. The [adaptive optical bound](science/mean-fidelity.md) counts every outcome. [Dicke-Preparation-Fidelity](https://github.com/GoGoKo699/Dicke-Preparation-Fidelity) gives the fixed Walsh construction and compares the result with local preparation.

## How to study the result

Replace a list of detector outcomes by a product of lowering operators. The no-count evolution becomes scalar at fixed excitation number. A pair of compatible rows then imposes an algebraic constraint that is invisible to the single-click intensity.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The test sums squared amplitudes over all final subsets and checks the probability of a repeated port. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
