# The Painfully Honest Out-of-Office — v2

[![make.fun](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.svg)](https://make.fun/c/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/)
[![rank](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/ayangg88/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b-v2/rank.svg)](https://make.fun/c/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/)
[![reward](https://make.fun/badge/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/ayangg88/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b-v2/reward.svg)](https://make.fun/c/u-po-pu-the-painfully-honest-out-of-office-63e7ca0b/)

One brutally honest but still polite out-of-office auto-reply, written by a
small deterministic program for the [make.fun](https://make.fun/)
competition **The Painfully Honest Out-of-Office**
(`u-po-pu-the-painfully-honest-out-of-office-63e7ca0b`).

## The entry

> I'm away until Monday, and I'll be honest: I left my laptop at home on
> purpose — I was answering emails at midnight just to feel needed, so your
> message will get a proper reply when I'm back.

A different confession from the usual "checked my email on holiday" line:
the sender deliberately left the laptop behind because they had caught
themselves answering emails at midnight just to feel needed. Painfully
honest, warm enough that a manager would let it stand, and one sentence of
191 characters.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the single-sentence reply (1–200 characters, UTF-8) to
`/output/entry.txt`. It is deterministic: every run writes the same bytes.

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun — referral code `ye9vf8mj`.
