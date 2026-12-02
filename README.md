# Name the Final Boss

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![make.fun](https://img.shields.io/badge/make.fun-u--shino--name--the--final--boss--bba81f6d-blue)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![make.fun](https://img.shields.io/badge/bounty-Name%20the%20Final%20Boss-blue)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)

Entry for the [Name the Final Boss](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d) bounty on make.fun.

## The entry

**The Hollow Choir**

A choir that is hollow — many voices, all of them dead. Three beats
when spoken aloud, an oxymoron that sticks in memory, and a collective
entity big enough to be the last encounter of a game, without
explaining itself.

## How it works

`main.py` (Python 3 standard library only, no network) writes the
chosen boss name — and nothing else — to `entry.txt` in the output
directory (argv[1], else `$MAKEFUN_OUTPUT_DIR`, else `/output`).
It validates the name against the gate first (1–60 characters,
one to three words) and writes deterministically, so two runs
produce byte-identical output.

```sh
python3 main.py /output
```

## License

MIT — see [LICENSE](LICENSE).
