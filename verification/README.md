# Finite verification

Use Python 3.10 or later with NumPy. In the repository root run

```sh
python3 verification/verify.py
```

The test sums squared amplitudes over all final subsets and checks the probability of a repeated port. A successful run ends with `OK`. The assertions in [the script](verify.py) apply to the displayed finite cases. The general statements require the [proof](../science/result.md).

## Keeping both records

Run `python3 verification/check_mean_fidelity.py` from the root. The [script](check_mean_fidelity.py) propagates both emission orders for every port pair at 8, 16 and 32 sites, including the adaptive rotation. At eight sites the fixed mean is 4/7. The [argument](../science/mean-fidelity.md) gives the general result.
