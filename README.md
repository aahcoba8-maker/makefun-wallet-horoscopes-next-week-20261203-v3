# Wallet Horoscopes for Next Week — v3

[![make.fun](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/aahcoba8-maker/makefun-wallet-horoscopes-next-week-20261203-v3/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/aahcoba8-maker/makefun-wallet-horoscopes-next-week-20261203-v3/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

Entry for the [make.fun](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969) bounty
**"Wallet Horoscopes for Next Week"** (sponsor: clever-harbor-75, Growth,
pot $2, 8 paid places). Iteration v3: v1 scored 52.58% (R1), v2 scored 42.57% (R2);
v3 takes a new angle — the bounce-trap.

## The sentence

> Next week your wallet bounces 12%, just enough to talk you into holding through the next crash.

17 words, 95 characters, one sentence. The program (`main.py`, Python 3.13, stdlib only)
writes exactly this sentence to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when the grader sets it).

## Why this line

- **Horoscope voice:** a prediction for next week, addressed to "your wallet" — it reads as a horoscope, not a price call.
- **Painfully true:** after a crash week (BTC $48,711 at build time, −7.2% in 24h), the small recovery is the trap — just enough to make you hold through the next crash.
- **Fresh:** the bounce-trap angle is new (v1 used gas-eats-airdrop, v2 used snapshot-timing); the fake-precision "12%" echoes v1's winning number trick, and the wallet that "talks you into" holding personifies the trap.
- **Tight:** one idea, no wind-up, no explanation — the joke lands in 3 seconds.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
