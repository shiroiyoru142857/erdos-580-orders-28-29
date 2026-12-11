# Erdős Problem #580 at orders 28 and 29

This research draft gives a computer-assisted argument for the vertex formulation at orders 28 and 29. It uses exact computations for order 28 and derives order 29 by deleting one host vertex. Together with Marquez Rivera’s result through order 27, the draft establishes the vertex formulation through order 29. [Problem statement](https://www.erdosproblems.com/580) · [Proof through order 27](https://github.com/bmr3/Erdos580Public)

| Material | Files |
| --- | --- |
| Research draft | [PDF](erdos580-orders28-29.pdf) · [LaTeX source](erdos580-source/erdos580-orders28-29.tex) |
| Computational certificates | [Replay instructions and scope](erdos580-source/certificates/README.md) · [LaTeX and certificate ZIP](downloads/erdos580-LaTeX-and-certificates.zip) |
| Lean 4 supplement | [Formalization scope and build instructions](erdos580-lean/README.md) · [Lean 4 ZIP](downloads/erdos580-Lean4.zip) |

Run `python3 replay.py` in `erdos580-source/certificates` to reproduce the finite checks with Python 3.10+ and Node.js 18+. The Lean supplement checks selected arithmetic and finite verifications, and the implication from order 28 to order 29.
