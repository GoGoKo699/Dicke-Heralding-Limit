# First-photon memory for loading a dark state

Start with $`N\ge 4k-2`$ excited independent emitters of equal decay rate, $`k\ge2`$. Collect the first $`k`$ photons coherently, stop the decay, and allow a fixed final flip of every spin. Only a $`D`$-level quantum memory and unlimited classical information may cross the delay after the first photon. Subsequent readout of the memory with all remaining photons is unrestricted. There is no other optical bypass or conditional control on the emitters.

**The least $`D`$ for exact yield $`1/\binom Nk`$ is $`2k-2`$.** The target after the flip is the unique k-excitation state dark to the complement of Fourier modes $`0,\ldots,2k-2`$. A full storage of the occupied one-photon band would use one additional level.

## Which measurement must survive the delay?

Use the site basis for each temporal slot. Waiting times factor out because after $`j`$ jumps the no-count generator is scalar, with total rate $`N-j`$ in common units. Every ordered distinct tuple thus has the same amplitude. Grouping permutations gives a maximally entangled state between the spin subset register and the optical subspace $`P`$ spanned by normalized symmetric distinct-site tuples. Write $`P`$ also for its projector.

Put $`d=2k-2`$. The optical target $`T`$ is the normalized conjugate of the spin amplitudes. In conjugate ring coordinates it is proportional to

```math
F(x_1,\ldots,x_k)=\prod_{a\lt b}(x_a-x_b)^2 .
```

Indeed, darkness restricts each coordinate to powers $`0,\ldots,d`$. Hard-core amplitudes vanish on collisions. Interpolating a coincident pair costs degree at most $`2d\lt N`$, so every difference divides the polynomial and symmetry forces its square. This exhausts the degree. The fixed flip identifies holes with excitations.

For a success effect $`M`$ the unnormalized spin state is the transpose of $`PMP`$ divided by $`\binom Nk`$. Thus exact full yield requires $`PMP=|T\rangle\langle T|`$. Refine the first instrument into individual Kraus maps $`K`$ with effects $`E=K^*K`$ of rank at most $`D`$. In each branch the remaining test must accept the image of $`T`$ with certainty and reject the images of $`P\cap T^\perp`$ with certainty. Otherwise a nonnegative error would survive averaging. For continuous outcomes use densities against the trace measure and a finite orthogonal basis, giving the same condition almost everywhere. This separation is equivalent to

```math
P(E\otimes I)T=\lambda T.
```

It suffices to project onto the image of $`T`$ in each branch, rejecting when it vanishes.

## Why the missing collision entries cannot reduce the rank

On symmetric tensors put $`R=\sum_i E_i F-k\lambda F`$, with $`E_i`$ acting in slot $`i`$. The separation condition says $`R`$ vanishes on distinct tuples. It also vanishes on triples and two disjoint collisions, since acting on one slot leaves a collision. Each Fourier term of $`R`$ has at most one index outside $`V=\{0,\ldots,d\}`$.

Fix the last $`k-2`$ sites at distinct values in a set $`B`$ and vary $`x,y`$ in the first two slots. Only rows $`x\in B`$, columns $`y\in B`$, and the diagonal can survive. On row $`x=b\in B`$ only the two actions on the coincident slots can contribute. Hence that entire row is a polynomial of degree at most $`d`$ in $`y`$. The analogous column statement holds, and all row-column intersections vanish. Remove these rows and columns by subtracting their individual contributions. This leaves a diagonal array $`D(x)\mathbf1_{x=y}`$ with $`D(b)=0`$ for $`b\in B`$. Its Fourier coefficients with both indices outside $`V`$ are still zero.

Those coefficients are proportional to the Fourier coefficients of $`D`$ at all sums of two indices in $`\{d+1,\ldots,N-1\}`$ modulo $`N`$. The sums cover $`2(N-d-1)-1`$ consecutive integers. This covers the circle for $`N\ge 2d+3`$. At $`N=2d+2`$ the only missing frequency is $`N-1`$. A single Fourier mode cannot vanish anywhere unless it is zero, so $`D=0`$ whenever $`B`$ is nonempty. This proves $`R=0`$ except possibly at $`k=2,N=6`$. Even there the diagonal residual has zero projection to $`V\otimes V`$, since two low indices sum to at most $`2d=N-2`$.

Consequently in **every** case the compression $`A`$ of $`E`$ to $`V`$ obeys

```math
\sum_i A_i F=k\lambda F
```

as a polynomial identity by interpolation. This compression alone is enough for the rank bound.

## The visible effects are affine

Set the first two variables equal to $`a`$. Only their two equal contributions remain, so $`(Af)(a)=0`$ for $`f(z)=(z-a)^2\prod_{b\in B}(z-b)^2`$. Here the other arguments may be arbitrary distinct complex numbers after dividing out their nonzero mutual and fixed-site differences. Coalescing those arguments by continuity gives all $`f(z)=(z-a)^2(z-b)^{d-2}`$. Varying $`b`$ spans the entire double-zero subspace by the binomial theorem. Thus evaluation of $`Af`$ at $`a`$ depends only on $`f(a),f'(a)`$, giving

```math
Af=u f+v f',\qquad u=A1,\quad v=A z-z u .
```

For any upward shift $`s\ge2`$, the coefficient on $`z^{m+s}`$ in $`A z^m`$ is $`u_s+m v_{s+1}`$. It vanishes for both $`m=d,d-1`$, hence identically. For shift one it vanishes at $`m=d`$. The upper and lower neighboring coefficients are therefore proportional to $`d-m`$ and $`m`$, respectively. The sampled monomials have equal norm and are orthogonal. Hermiticity requires the raising coefficient at $`m`$ to equal the conjugate lowering coefficient at $`m+1`$. Comparing $`m=0,d-1`$ forces both to vanish since $`d\ge2`$. This leaves real diagonal weights $`u_0+m v_1`$.

A nonzero nonnegative affine sequence on $`0,\ldots,d`$ has at least $`d`$ positive entries. Some branches must have nonzero compression by completeness, so $`D\ge d`$. Conversely use effects with weights $`m/d`$ and $`1-m/d`$ on the band and zero elsewhere, resolving the complement with individual rank-one effects. Both active branches have rank $`d`$. The total polynomial degree is $`kd/2`$, so both satisfy separation with $`\lambda=1/2`$. Map the square root of each effect isometrically on its support into the memory and use the conditional test above. This attains full yield. For three photons from ten spins, four levels suffice and three cannot.

The [multiphoton Dicke protocol](https://arxiv.org/abs/quant-ph/0703137), [Laughlin zero modes](https://arxiv.org/abs/1409.3577) and [measurement compression with classical information](https://arxiv.org/abs/1708.04898) motivate the ingredients. The cost proved here is for a fixed target and the first delay only. Balanced destructive click detection, repeated storage constraints and adjustable spin corrections are different resources.

## Reproducing the example

Run `python3 verification/check_first_photon_memory.py` from the repository root. The [check](../verification/check_first_photon_memory.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Dicke-Heralding-Limit/tree/a9c84fc80f7a16ad6af368c56804ba49f4d3c1f5/science) and the [second model](https://github.com/GoGoKo699/Spin-Wave-Dark-Codes/tree/7c2f035a75a1cb5b2934c49769465d7a4d82a411/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
