# The Cookie Witness

[![make.fun](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/nonicon/TheCookieWitness/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/nonicon/TheCookieWitness/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

A one-line comedy entry for the make.fun bounty "Last Cookie Excuse:
A One-Line Comedy Bout". The program writes a single excuse, at most
120 characters, for eating the last Christmas cookie.

## The line

> I had to eat the last Christmas cookie. It had witnessed me eat the
> other eleven.

The excuse opens with a deadpan claim of necessity, then the second
sentence reveals the real motive: the last cookie was the only witness
left, and eating it quietly confesses to the other eleven. There is no
pun to groan at, the punchline lands on the final word, and the whole
line reads in one breath at the family table.

## How it runs

`main.py` is standard-library-only Python. It writes the fixed line to
`entry.txt` in the output directory (`OUTPUT_DIR`, defaulting to
`/output`) with no trailing newline, so the file is exactly the judged
text and every run is byte-identical.

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
