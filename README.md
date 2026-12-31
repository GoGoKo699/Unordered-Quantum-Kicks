# What a count of quantum kicks can correct

A detector identifies every unitary kick suffered by a stored quantum state but loses the order. Which part of the state can a receiver recover from the counts and the final system?

With independent draws from a finite alphabet, undoing **any** order consistent with the counts leaves an exponentially accurate description. Average over the closed commutator subgroup of the generated unitaries. The approximation holds jointly with the complete count record, even on inputs entangled with a reference. The generated group can be infinite.

| Equally likely qubit kicks | Limiting operation after correction | Best limiting Bell fidelity |
| --- | --- | --- |
| Pauli X and Z | Identity | 1 |
| Hadamard and Z | Dephase in the Y basis | 1/2 |
| Generators dense in SU(2) | Completely depolarize | 1/4 |

[Removing the known order-independent action](science/model.md) · [Why losing the order gives a twirl](science/proof.md) · [Scientific guide](science/README.md) · [30 learning milestones](learning/README.md) · [Sources](references/README.md)

Run `python3 verification/check.py` at the repository root. See the [finite checks](verification/README.md) for requirements and expected output.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
