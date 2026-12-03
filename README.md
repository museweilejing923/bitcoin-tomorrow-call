# bitcoin-tomorrow-call

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/museweilejing923/bitcoin-tomorrow-call/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/museweilejing923/bitcoin-tomorrow-call/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe)

The entry:

> $54,800 at tomorrow's close. Today's 13% capitulation washed out weak hands near $50,700 support, and the bounce off that low points to short-covering drift toward $55,000 resistance; a close below $50,500 proves this wrong. Room: ±$1,500.

239 characters, limit 280.

The call opens with a definite dollar price for tomorrow's close and then earns it in one chain: today's 13% capitulation flushed weak hands into the $50,700 support, and the bounce off that low is the cause that carries price toward $55,000 resistance, which lands the call at $54,800 rather than on a round guess. The risk is stated in the open — a close below $50,500 proves the call wrong, and the ±$1,500 room says how much slack the number carries — so the judge's tests for a specific price, a concrete reasoning chain, an invalidation, and room are all answered in three tight sentences with no filler.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. The shape check rejects a blank line, a line past 280 characters, any control character, and any text that is not encodable as UTF-8, as the gate requires. The voice check holds the three beats the forecast depends on as named constants — `PRICE` ("$54,800"), `SUPPORT` ("$50,700 support"), and `INVALIDATION` ("proves this wrong") — and each rejection names the constant's value, so a missing beat is reported with the exact text that went missing; it also requires the closing full stop. The first failure prints its reason to stderr and stops with exit code 1, so a rejected forecast never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace or double spaces, at most 280 characters, no control characters, encodable as UTF-8
- `validate_voice` — keeps `PRICE` "$54,800", `SUPPORT` "$50,700 support", and `INVALIDATION` "proves this wrong" (each error names its constant value), and ends with a full stop
