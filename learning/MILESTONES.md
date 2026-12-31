# How often can fluorescence herald an exact Dicke state?

The first 12 steps build the model. Before moving to the proof, answer the question in step 12. **How do products encode records?** The remaining 18 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **What is a hole?** Track ground-state sites in the excited array.
2. **Why are sites distinct?** Exclude repeated lowering on one atom.
3. **Where does indistinguishability enter?** Coherently add emitter amplitudes in one port.
4. **What is balanced?** Use one equal-modulus unitary row per port.
5. **How is probability normalized?** Sum over all output ports.
6. **What happens between clicks?** Identify the scalar no-count operator.
7. **Which control is causal?** Condition the next basis only on past data.
8. **What can a phase fix?** Rescale a hole amplitude without changing its modulus.
9. **Which state is wanted?** Normalize the uniform k-subset vector.
10. **What counts as success?** Require exact output on each accepted branch.
11. **Why can times be fixed?** Separate the jump probabilities from total decay.
12. **How do products encode records?** Identify square-free monomials with hole sets.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

13. **What does a pair test?** Cancel the two completions of a monomial.
14. **When can pairs be disjoint?** Compute the matching number of unequal ratios.
15. **How many exceptional sites remain?** Find the majority phase of each factor.
16. **Why is the first count special?** Use it as a shared reference for later branches.
17. **What goes wrong with adding exceptions?** Allow each leaf its own correction.
18. **How does symmetry simplify two factors?** Average their quotient on common sites.
19. **When is a sum an indeterminate?** Keep at least k unrestricted sites.
20. **Why shift the variable?** Turn the target into a pure power.
21. **What does divisibility require?** Extract the linear remainder coefficient.
22. **How does integration help?** Recognize a complete homogeneous polynomial.
23. **What if k sites are exceptional?** Force both endpoint zeros.
24. **Where do the first moments come from?** Interpolate at distinct roots.
25. **What about repeated roots?** Divide the derivative by the repeated part.
26. **Why must every moment vanish?** Integrate an endpoint derivative and use induction.
27. **Why is there one viable sibling?** Rule out orthogonality using a strict majority.
28. **Which jump is strongest?** Bound the incidence norm by its row and column sums.
29. **How is the bound attained?** Repeat the first Fourier port.
30. **Where does the proof stop?** Identify the roles of exactness and balanced collection.

## Applying the final milestone to [first-photon memory for a dark state](../science/first-photon-memory.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (Cambridge, 2018) for the relation between channels, measurement effects and outcome probabilities. Derive the compressed success effect on the distinct-emitter subspace, then test a rank-three first instrument. Compare your calculation with the [finite check](../verification/check_first_photon_memory.py).

## A second use of step 30

Combine steps 5, 9 and 16. Derive the port probabilities in [the mean score](../science/mean-fidelity.md) before normalizing the conditional state. Use [Aulbach’s normalization](BRIDGE.md) to reproduce the eight-site example and test the effect of rotating two rows.
