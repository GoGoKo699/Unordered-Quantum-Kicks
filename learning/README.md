# Learning route

[Scientific guide](../science/README.md) · [Examples to reproduce](../verification/README.md)

## Reading bridge

Use [Stephen D. Bartlett, Terry Rudolph and Robert W. Spekkens, Reference frames, superselection rules, and quantum information, version 3](https://arxiv.org/pdf/quant-ph/0610030).

- **II.C** — Interpret group averaging as a projector on invariant operators.
- **II.C, Eqs. (2.24)–(2.26)** — Identify the irreducible and multiplicity factors and verify which survive a twirl.

The review starts with a group of unknown transformations. A counter supplies additional knowledge, so averaging the entire generated group would erase too much. Correct the action of one representative word. The remaining candidates belong to the closed commutator subgroup, but their distribution need not be Haar. The block argument proves convergence of their action on operators without assuming a uniform distribution of words in that subgroup.

## Background and preliminaries

The first 12 milestones build the language of the experiment. The remaining 18 follow its argument through the operational conclusion. Each step builds on the preceding one unless earlier steps are listed separately.

### M01 · What does a kick do?

Act on a system vector by a unitary and on a density matrix by conjugation.

Starting point · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M02 · Why can order matter?

Reversing two noncommuting letters can change the final rotation.

Builds on M01 · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M03 · When does a sign disappear?

A scalar phase cancels between a unitary and its adjoint, so Pauli anticommutation need not hurt recovery.

Builds on M02 · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M04 · Which uncertainty remains after counting?

Equal letter frequencies leave every order compatible and make the conditional distribution uniform under independent draws.

Builds on M03 · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M05 · What group do the letters define?

Close products and inverses in the finite-dimensional unitary group, allowing infinitely many limits.

Builds on M04 · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M06 · What does a commutator measure?

Swapping two neighboring operations changes a word by a conjugated commutator.

Builds on M02, M05 · [II.C](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M07 · Why close the subgroup?

Taking limits preserves fixed operator spaces and supplies compact Haar averaging.

Builds on M06 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M08 · What does an Abelian quotient remember?

In the quotient the order is irrelevant, so counts determine the product.

Builds on M04, M06, M07 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M09 · Where does a conjugation act linearly?

Use the Hilbert–Schmidt inner product on matrices to treat each letter action as unitary.

Builds on M08 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M10 · Why is a twirl a projector?

A group average fixes invariant operators, maps every input into that space and is self-adjoint.

Builds on M09 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M11 · Which quantum factors are protected?

In an irreducible decomposition, multiplicity factors retain coherences while representation factors are mixed.

Builds on M10 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

### M12 · What would a count-based decoder need?

Remove the known quotient action and identify the fate of each operator orthogonal to the protected algebra.

Builds on M08, M09, M10, M11 · [II.C, Eqs. (2.24)–(2.26)](https://arxiv.org/pdf/quant-ph/0610030) · [Removing the known order-independent action](../science/model.md)

## Narrative and innovation

### M13 · How do we choose a correction?

Take any order compatible with the counts and invert it, with no probabilistic guess about its true order.

Builds on M12 · [Removing the known order-independent action](../science/model.md)

### M14 · Why does the protected algebra survive exactly?

All representative words act identically on matrices commuting with the derived subgroup.

Builds on M13 · [Removing the known order-independent action](../science/model.md)

### M15 · What is left of a maximally entangled input?

Split it into index sectors with weights proportional to the physical dimensions.

Builds on M11, M14 · [Removing the known order-independent action](../science/model.md)

### M16 · Why cannot a decoder repair a mixed representation?

The reference factor is completely independent of the output. Its Bell overlap is bounded even after a sector-specific recovery.

Builds on M15 · [Removing the known order-independent action](../science/model.md)

### M17 · What is the limiting fidelity?

Combine the target sector weight with the observed branch probability and the irreducible Bell penalty to obtain the multiplicity sum.

Builds on M16 · [Removing the known order-independent action](../science/model.md)

### M18 · How can averaging cause strict contraction?

Equality of the squared norm of a convex combination of unit vectors requires all those vectors to agree.

Builds on M09, M14 · [Why losing the order gives a twirl](../science/proof.md)

### M19 · How can equal-count words test commutation?

Compare adjacent swaps following an arbitrary shorter word, padding the remaining steps identically.

Builds on M18 · [Why losing the order gives a twirl](../science/proof.md)

### M20 · How many preceding words are needed?

Generate the cyclic span by increasing word length. It can grow strictly at most d²−1 times.

Builds on M19 · [Why losing the order gives a twirl](../science/proof.md)

### M21 · Why does forward invariance suffice?

A finite-dimensional invariant subspace of a unitary is invariant under its inverse as well.

Builds on M20 · [Why losing the order gives a twirl](../science/proof.md)

### M22 · What would equality force?

Commuting generators on the cyclic span imply fixed action of all commutators and their limits, contradicting orthogonality.

Builds on M18, M19, M20, M21 · [Why losing the order gives a twirl](../science/proof.md)

### M23 · Where is the strict rate obtained?

Maximize the continuous mean squared norm on the compact unit sphere of the complement.

Builds on M22 · [Why losing the order gives a twirl](../science/proof.md)

### M24 · Why imagine finer histograms?

Splitting into independent blocks restores a product structure that a single total histogram lacks.

Builds on M23 · [Why losing the order gives a twirl](../science/proof.md)

### M25 · How do contractions accumulate?

Condition on previous blocks and apply the same estimate to the current vector, keeping the tail harmless.

Builds on M23, M24 · [Why losing the order gives a twirl](../science/proof.md)

### M26 · Why may the decoder forget the extra information?

Jensen's inequality bounds the conditional norm after coarsening by its finer average.

Builds on M25 · [Why losing the order gives a twirl](../science/proof.md)

### M27 · How are arbitrary inputs controlled?

Sum over an orthonormal operator basis and pass from Frobenius norm to diamond norm, allowing a reference.

Builds on M09, M26 · [Why losing the order gives a twirl](../science/proof.md)

### M28 · Why keep the histogram flag in the bound?

A decoder could exploit fluctuations between records. The average of norms controls record-dependent decisions.

Builds on M27 · [Why losing the order gives a twirl](../science/proof.md)

### M29 · How can two noncommuting alphabets differ?

Compare Pauli and Hadamard examples in the five-letter test. The former commute as conjugations, the latter do not.

Builds on M03, M22, M28 · [Why losing the order gives a twirl](../science/proof.md)

### M30 · Which knowledge survives lost timing?

Separate exact quotient correction from exponential suppression of the complement. Atypical individual records and varying alphabets need separate analysis.

Builds on M17, M23, M28, M29 · [Why losing the order gives a twirl](../science/proof.md)
