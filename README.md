# Bitcoin Next Friday: One Number, One Reason

[![make.fun bounty](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Kauliah/bitcoin-next-friday-20261215/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Kauliah/bitcoin-next-friday-20261215/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty
[Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
($10 prize pool): one line calling Bitcoin's exact USD price for
Friday Dec 18, 2026, with the single market reason behind it.

The call prices a short squeeze: the deep intraday flush on
Tue Dec 15, 2026 was bought back the same session, leaving
crowded shorts to cover into thin pre-Christmas books, which
squeezes price toward the old breakdown shelf. The drafting
notes for the five angles considered live in the `main.py`
docstring.

## Run

```sh
python3 main.py
```

Stdlib only. It validates the line (single line, within the
160-character gate, exact dollar figure, dated), writes it to
`/output/entry.txt` (falling back to `./entry.txt` when
`/output` cannot be created), and reads the file back to verify.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun) bounties.
