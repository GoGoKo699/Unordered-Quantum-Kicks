# Why losing the order gives a twirl

## One block contracts every unprotected direction in mean square

Let B_m average the uncorrected conjugation matrices of all words with histogram m. Conditional on counts all permutations are equally likely. Set the test block length to L=d²+1. For a unit vector X orthogonal to K consider

```math
\sum_m p_m\|B_m X\|_2^2,
```

where the norm is Hilbert–Schmidt and the probabilities now refer to a single block. The expression is at most one. Equality would require all words of length L with the same counts to send X to the same vector. This follows by strict convexity of squared norm and positivity of every word probability.

Take any product V of length at most L−2 acting first and compare two words that apply a and b in opposite orders immediately afterwards. Pad both words on the left by the same letters to reach L and cancel that unitary padding. Equality forces

```math
(R_aR_b-R_bR_a)VX=0.
```

The span of products of length at most t applied to X starts with dimension one. If two consecutive spans agree, the earlier span is invariant under every letter and, by finite dimensionality, under their inverses. Otherwise dimension increases. Hence by t=d²−1 the whole cyclic subspace has been reached. Every pair of generators commutes on this subspace. By products, inversion and continuity the commutator subgroup acts trivially there. This puts X in K, a contradiction.

By compactness the displayed mean square has maximum q strictly below one on the unit sphere of the complement. It is the largest eigenvalue there of the average of B_m† B_m. If the complement is empty the correction is exact.

## From blocks back to the original record

Split the word into full independent length-L blocks and a possible tail. Temporarily reveal the histogram in each block. Conditional on these finer data the average product is the product of independent block averages. Apply the mean-square bound successively by conditioning on previous blocks. The tail has norm at most one. The expected squared norm on each initial unit vector in the complement is at most

```math
q^{\lfloor n/L\rfloor}.
```

Condition back to the single total histogram. Convexity cannot increase the expected squared norm. Final correction by the chosen representative also preserves the norm. Sum over an orthonormal basis of the complement and use the exact action on K. The expected squared Frobenius norm of the matrix representing C_m−T is at most d² times the same power of q.

For a map on d-level systems its diamond norm is at most d times this matrix Frobenius norm. Indeed an auxiliary space of dimension d suffices, trace norm on the enlarged output is at most d times Hilbert–Schmidt norm, and the induced Hilbert–Schmidt norm is unchanged by tensoring with the identity. Cauchy–Schwarz now gives the announced exponential bound, including eventual exact agreement if q=0. This argument does not assume conditional independence given only the final counts.

## A qubit diagnostic

For Pauli X and Z the minus sign between opposite orders vanishes in conjugation. For Hadamard and Z both letters are involutions. Their product is a rotation about Y by a quarter turn of the Bloch sphere. Their commutator generates the even powers of that rotation, since quotienting by its square makes the two involutions commute. The surviving operators are I and Y. At the other extreme a dense SU(2) alphabet has H equal to SU(2). For instance every diagonal special unitary in two dimensions is a commutator of its diagonal square root with a determinant-one basis swap, and conjugates exhaust SU(2).

[Removing the known order-independent action](model.md) · [Reproduction](../verification/README.md) · [Sources](../references/README.md)
