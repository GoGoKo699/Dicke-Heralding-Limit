# Keep both photon records

In the [independent decay model](model.md), stop after two clicks. Keep every outcome, allowing a product of site phases chosen from the record. Let F be the resulting mean squared overlap with the uniform two-hole vector. For n a power of two at least eight, the optimum satisfies

```math
\frac{n}{2(n-1)}+\frac{(n-2)(\sqrt2-1)}{(n-1)^2}
\le F_{\rm opt} \le
\frac{n}{2(n-1)}+\frac{(n-2)(\sqrt n-1)}{(n-1)^2}.
```

Thus the optimum tends to one half even though the [best exact yield](result.md) is only 2/n. The shared [preparation comparison](https://github.com/GoGoKo699/Dicke-Preparation-Fidelity/blob/main/science/two-click-comparison.md) gives the fixed optical construction and the separate locality benchmark.

## Keep the probability in the amplitude

Condition on any first port and the jump times. Equal rates make the waiting law independent of the spatial record. Absorb the first row's phases and intermediate site phases into the site coordinates. The first hole is now uniform. In these coordinates the second basis still has orthonormal rows of equal modulus, even when selected adaptively.

Write one such row as z divided by √n, with unit-modulus entries in z. Choose its overall phase so the mean of z is real and nonnegative, denoted by t. For distinct sites i and j the two possible emission orders add. The amplitude of the unordered pair, **including the square root of the second port probability**, is

```math
\frac{z_i+z_j}{n\sqrt{n-1}}.
```

The last square root comes from the total rate after the first jump. Summing squared moduli gives port probability (n−2+nt²)/(n(n−1)). Completeness gives a sum of t² over the n ports equal to one by projection onto the uniform vector. Hence the probabilities sum to one.

## A bound that survives a change of basis

Let f be the unit-modulus site corrections. Put

```math
A=\sum_{i\lt j}(z_i+z_j)f_i f_j .
```

The contribution of this port to F is |A|² divided by the product of n²(n−1) and the number of unordered pairs. Write z as the entrywise exponential of twice an imaginary angle, with real angles θ. Set

```math
c_i=\cos\theta_i,\quad s_i=\sin\theta_i,\quad
h_i=e^{i\theta_i}f_i,\quad z_i=e^{2i\theta_i}.
```

The cosine subtraction identity gives

```math
A=h^{\mathsf T}(cc^{\mathsf T}+ss^{\mathsf T}-I)h.
```

Subtracting the identity removes the forbidden double emission from one site. The vectors c and s are orthogonal because the mean of z is real. Their squared norms are n(1+t)/2 and n(1−t)/2. Thus for n at least four the real symmetric matrix has operator norm n(1+t)/2−1. This also bounds the complex bilinear form after multiplication by the squared norm n of h, by Cauchy–Schwarz. The port contributes at most

```math
\frac{(n-2+nt)^2}{2n(n-1)^2}.
```

Summing and using the unit sum of t² gives

```math
F\le \frac{n}{2(n-1)}+
\frac{n-2}{(n-1)^2}\left(\sum_r t_r-1\right)
```

conditional on the first record. The sum of t is at most √n. The bound holds for every allowed second basis and survives averaging over all earlier choices.

## An adaptive improvement at finite size

Use Walsh rows for both clicks. After the first click mix the matching row and one distinct row using the unitary with diagonal entries 1/√2 and off-diagonal entries i/√2. The two original rows have real signs, so each mixed row retains constant modulus. In the first-port coordinates, up to overall phases, the two become

```math
z_j=(1\pm i w_j)/\sqrt2
```

where w has equally many signs of either kind. Both have t equal to 1/√2. Each remaining row has t zero. For the mixed rows choose θ equal to ±π/8 according to the signs. For an unchanged signed row use an overall factor i and θ equal to ±π/4. In each case c is constant, so choosing h identically one attains the norm bound. The sum of t is √2, proving the lower estimate. The exact finite optimum remains open.

[Direct jump calculation](../verification/check_mean_fidelity.py) · [Physical assumptions](model.md)
