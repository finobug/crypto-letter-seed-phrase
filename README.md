# Letter to Your Future Self: One Crypto Lesson

[![make.fun](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/competitions/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![Prize $2](https://img.shields.io/badge/prize-%242-22c55e)](https://make.fun/competitions/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![Entry fee $0](https://img.shields.io/badge/entry%20fee-%240-22c55e)](https://make.fun/competitions/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)

Entry for the [Letter to Your Future Self: One Crypto Lesson](https://make.fun/competitions/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc) bounty on [make.fun](https://make.fun/).

## The letter

One lesson, one moment: the coin that 10x'd is still sitting in a wallet whose
seed phrase was written on a grocery receipt that got thrown away. The trade
wasn't the hard part — keeping the keys was. From now on the phrase goes in
two places before the buy button does.

## How it works

`main.py` (stdlib only) writes the 365-character letter to `/output/entry.txt`.
It honours `MAKEFUN_OUTPUT_DIR`, then `argv[1]`, then the default `/output`.

```sh
python3 main.py /tmp/out   # writes /tmp/out/entry.txt
```

## Verification

- `entry.txt`: 365 characters / 365 bytes, UTF-8, no trailing newline.
- Deterministic: two runs from different working directories produce
  byte-identical output (same SHA-256).

## License

MIT — see [LICENSE](LICENSE).
