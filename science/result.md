# Why one port per continuation suffices

## A constraint on any successful record

Identify a hole on site i with a commuting symbol $`x_i`$ satisfying $`x_i^2=0`$. A click multiplies the polynomial state by $`\ell_u=\sum u_i x_i`$. A site phase rescales its variable. Move all applied phases to the last step by incorporating earlier known phases into the later rows, which preserves flatness and orthogonality at every fork. Along a successful path the product must be proportional to

```math
 e_k(zx)=\sum_{|S|=k}\prod_{i\in S} z_i x_i,\qquad |z_i|=1.
```

The unknown final corrections may depend on the entire path. The following restriction holds for every factor u in this product.

Choose any k disjoint pairs of sites. Define a linear functional on degree k by retaining only terms with one site from each pair. On a pair (a,b) give the two choices weights $`u_b,-u_a`$, respectively, and multiply the weights across pairs. Applied to $`\ell_u`$ times an arbitrary degree k−1 monomial, this gives zero. Indeed, the monomial must occupy k−1 distinct pairs to contribute, and the two possible completions cancel. Applied to the target it gives

```math
 \prod_{(a,b)}(u_b z_a-u_a z_b).
```

Thus among the k pairs at least one has equal ratios $`u_i/z_i`$. If the most common ratio occurs M times, the largest number of disjoint unequal pairs is $`\min(\lfloor n/2\rfloor,n-M)`$. When a strict majority exists pair each outsider with a majority site. Otherwise sort into contiguous color classes and pair positions i and $`i+\lfloor n/2\rfloor`$ for the first half, omitting an odd leftover. Consequently for k at least two in the stated range, every factor agrees with a scalar multiple of z on at least n−k+1 sites.

## Different final phases cannot rescue two siblings

Fix a first row and a later fork. Any viable next row agrees up to a scalar with that first row except at most 2(k−1) sites, by the preceding argument on a completion of the record. Comparing two such rows loses up to 4(k−1) sites. Orthogonality would require at least half of all sites to disagree. This direct count alone would require the stronger condition n greater than 8(k−1).

## Two factors have fewer joint exceptions

Absorb z into the variables and normalize the majority entry of each of two rows to one. Call their exception union E. We prove $`|E|\le k-1`$. On the other sites G both factors are identical. Since $`|G|\ge n-2(k-1)\ge k`$, the sum y of the G variables behaves like an ordinary indeterminate up to degree k. Its rth power is r! times the elementary symmetric polynomial on G. Average the remaining quotient over permutations of G. Invariance of the target and the two selected factors leaves the identity unchanged. The averaged quotient is a polynomial in y and the exceptional variables because invariant coefficients on G depend only on the subset size. There are no relations in y through degree k over the square-free algebra on E.

Change indeterminate to $`Y=y+\sum_{i\in E}x_i`$. Thus $`Y^k`$ is divisible by $`(Y-A)(Y-B)`$ where $`A=\sum (1-u_i)x_i`$ and B is defined with the second normalized row v. The coefficient of Y in the remainder is $`\sum_{j=0}^{k-1} A^j B^{k-1-j}`$, by monic division, valid even with zero divisors. This is also $`k\int_0^1(tA+(1-t)B)^{k-1}dt`$ by integrating the binomial expansion.

Suppose E contains k sites. Retain any such k and put $`l_i(t)=t(1-u_i)+(1-t)(1-v_i)`$ there. None is identically zero, and their product P vanishes at both endpoints because neither row has k exceptions. The vanishing coefficient above, read on every subset omitting one site, says

```math
 \int_0^1 P(t)/l_i(t)\,dt=0\quad\text{for every }i.
```

Here the quotient is cancellation of a polynomial factor. Let Q be the monic product over the d distinct roots of the nonconstant factors, and write P = QH. The polynomials $`Q/(t-r)`$ for these roots span degrees below d by evaluation at the roots. Thus H has zero moments up through degree d−1. Put $`V=P'/H`$, a polynomial of degree d−1 with leading coefficient deg P, by the multiplicity formula for the derivative. Integrating the derivative of $`t^j P`$ gives

```math
 \int_0^1 H(t)\,[jt^{j-1}Q(t)+t^j V(t)]\,dt=0,\qquad j\ge1.
```

The bracket has degree d+j−1 and leading coefficient j+deg P. Induction annihilates all remaining moments. Testing with the polynomial having conjugated coefficients of H forces its squared norm to vanish, a contradiction. This proves the joint bound even for complex phases.

## Counting the successful leaves

Each viable continuation now agrees with the first row up to phase outside at most k−1 sites. Two viable siblings therefore agree up to phase on strictly more than half the sites, since $`n\gt4(k-1)`$. Their equal-modulus entries make orthogonality impossible. At any later count and any realized waiting time there is at most one viable port. This reasoning permits different final corrections on different leaves.

On the j-hole sector every balanced jump is unitarily phase-equivalent to the collective lowering operator divided by $`\sqrt n`$. Its squared norm is $`(j+1)(n-j)/n`$. Indeed its unscaled incidence matrix has column sums n−j and row sums j+1, giving the upper bound by Cauchy–Schwarz and equality on the uniform state. Dividing by the total rate gives at most $`(j+1)/n`$ conditional probability for the unique viable continuation. Multiply from j = 1 through k−1. All first clicks can be kept.

A fixed Fourier interferometer attains this product. Keep the first detector and require each subsequent click to hit that same port. The atomic state after j counts has coefficients equal to a common constant times the product of those site phases over the holes. Removing the phases yields the symmetric state, and each repeated jump saturates the norm bound. For k = 1 no repeat is needed.


[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
