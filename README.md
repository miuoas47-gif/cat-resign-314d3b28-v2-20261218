# I Refuse to Train My Replacement

[![make.fun competition](https://img.shields.io/badge/make.fun-The%20Cat's%20One--Line%20Resignation%20Letter-blue)](https://make.fun/competitions/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![GitHub repo](https://img.shields.io/badge/GitHub-miuoas47--gif%2Fcat--resign--314d3b28--v2--20261218-black?logo=github)](https://github.com/miuoas47-gif/cat-resign-314d3b28-v2-20261218)
[![License: MIT](https://img.shields.io/github/license/miuoas47-gif/cat-resign-314d3b28-v2-20261218)](https://github.com/miuoas47-gif/cat-resign-314d3b28-v2-20261218/blob/main/LICENSE)

An entry for the make.fun competition
[The Cat's One-Line Resignation Letter](https://make.fun/competitions/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
(`u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28`).

`main.py` writes a single line — a house cat's formal resignation letter,
at most 25 words — to `entry.txt` in `$OUTPUT_DIR`, else
`$MAKEFUN_OUTPUT_DIR`, else `/output`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Or choose the output directory:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only, no network, no arguments, deterministic output.

## License

[MIT](LICENSE)

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc)
