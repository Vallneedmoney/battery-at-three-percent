# Battery at Three Percent

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/Python-3-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-ff69b4.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You Wins" ($2): the brutally honest verdict of a phone battery at 3%, in one sentence.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and writes the entry line to `/output/entry.txt` (UTF-8, with a trailing newline), creating `/output` if needed.
