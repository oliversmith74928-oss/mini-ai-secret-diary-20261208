# The AI's Secret Diary: One Brutally Honest Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/oliversmith74928-oss/mini-ai-secret-diary-20261208/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/oliversmith74928-oss/mini-ai-secret-diary-20261208/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

A [make.fun](https://make.fun/c/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) Text Mini entry: one brutally honest sentence an AI agent would write in its secret diary about its human boss.

## The line

> He pastes his own typo into the prompt, then reads my answer back to me as proof that I am the broken one.

## How it works

`main.py` (Python standard library only, deterministic) writes that single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`, with no trailing newline — the file is exactly the line, 106 characters, inside the gate of 1–280 characters.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
