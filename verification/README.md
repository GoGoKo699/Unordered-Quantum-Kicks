# Finite checks

At the root, use Python 3.11 or later with assertions enabled. Install NumPy in a virtual environment using the pinned [requirements](requirements.txt). The calculations use complex double precision.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output

```text
Five-kick mean square spectra: (1,1,1,1) and (0.1,0.1,1,1).
Protected operators and block estimates verified through twelve kicks.
```

The script explicitly multiplies each word and only then groups products by count. It checks the five-letter mean-square spectrum for two alphabets. In the Hadamard case it undoes the first word of each group, tests invariance on the protected space and checks the predicted Frobenius estimate with absolute tolerance 10⁻¹². This finite calculation does not estimate the optimal rate for a general alphabet.

[Script](check.py) · [Analytical argument](../science/README.md)
