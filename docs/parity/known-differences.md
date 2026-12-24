# Known differences between PHP OrangeHRM and OrangeHRM-Python

The [A/B parity tests](../knowledge-base/ab-parity.md) send the same requests to both apps. A difference that is understood and accepted is listed in
[`tests/parity/known_differences.py`](../../tests/parity/known_differences.py) and is also written here.
Each entry needs a reason that the port's README ("Differences from upstream") or a bug report backs up.

| Request | Difference | Why | Reference |
|---|---|---|---|
| none | | | |

First run (December 24, 2026): 228 comparisons, no unexpected differences, so the register is empty. The two apps differ on purpose in other places, which the parity tests do not look at: the address form (`/web/` against `/web/index.php/`, both accepted), the token format and the storage.
