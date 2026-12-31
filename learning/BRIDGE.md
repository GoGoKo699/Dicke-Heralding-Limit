# From the source to the experiment

[M. B. Plenio and P. L. Knight, *The Quantum Jump Approach to Dissipative Dynamics in Quantum Optics*, v1](https://arxiv.org/abs/quant-ph/9702007v1), section IV, develops the conditioning on counts and no counts.

Replace a list of detector outcomes by a product of lowering operators. The no-count evolution becomes scalar at fixed excitation number. A pair of compatible rows then imposes an algebraic constraint that is invisible to the single-click intensity.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). Identify square-free monomials with hole sets. In the [derivation](../science/result.md), use it as a shared reference for later branches. Then reproduce the [small case](../verification/README.md).

Collect every photon from n independent excited atoms. A lossless balanced interferometer can change after every count. If n > 4(k−1), the best chance of stopping at an exact k-hole Dicke state after local phase corrections is k! / n^(k−1). Accepting repeated clicks in the same Fourier port attains the bound. Feedback cannot add a second successful continuation at any step.

## From an accepted record to an average

Read Martin Aulbach, [*Classification of Entanglement in Symmetric States*](https://arxiv.org/pdf/1110.5200v1), equations (1.16) and (2.13). Identify the two ones with holes. The normalization in (1.16) converts the sum of pair amplitudes into a target overlap. Undo the negative logarithm in (2.13) to compare with independent spins. Apply [step 30](MILESTONES.md) to all second ports, retaining the squared norm of each jump.
