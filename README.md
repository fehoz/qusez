# qusez

qusez checks text strings for ansi strip problems and prints a short, stable report you can diff in CI.

qusez: compact text utility for ansi strip (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/qusez
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m qusez input.txt
```

Or from code:

```python
from main import run

status = run(["--report", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N strings |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |

## Why

Two details cause most bugs here. First, whitespace includes more than space and tab in Unicode. Second, case folding is not the same as lowercasing for some scripts.

## Edge cases it handles

- The longest common subsequence is quadratic in time without pruning.
- Grapheme clusters, not code points, are what users see as characters.
- A similarity ratio needs a stated denominator to be comparable.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Does it change my text strings?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Whitespace includes more than space and tab in Unicode. Case folding is not the same as lowercasing for some scripts. The longest common subsequence is quadratic in time without pruning. Grapheme clusters, not code points, are what users see as characters. A similarity ratio needs a stated denominator to be comparable. Unicode normalization (NFC vs NFD) changes byte-level comparisons.

## Example report

```
qusez: string 1: fix - whitespace includes more than space and tab in Unicode
qusez: string 2: fix - case folding is not the same as lowercasing for some scripts
qusez: string 3: warn - the longest common subsequence is quadratic in time without 
qusez: string 4: warn - grapheme clusters, not code points, are what users see as ch
qusez: string 5: warn - a similarity ratio needs a stated denominator to be comparab
qusez: string 6: warn - Unicode normalization (NFC vs NFD) changes byte-level compar
qusez: string 7: fix - whitespace includes more than space and tab in Unicode
qusez: string 8: warn - case folding is not the same as lowercasing for some scripts
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- 0.1.0: first release.
