# clipkit

Tiny macOS clipboard + everyday-calculator tool. One Python file, standard library only.

## Install

Needs macOS (`pbcopy`/`pbpaste`) and Python 3.8+.

```sh
git clone https://github.com/hmaniar210/clipkit && cd clipkit
python3 clipkit.py          # menu
```

## Usage

`python3 clipkit.py` shows a menu; or run an option directly: `python3 clipkit.py <name>`.
Results are printed and copied to the clipboard.

| Option | Example |
|---|---|
| `percent` | What is 15% of 240 → `36` |
| `whatpercent` | 30 is what % of 120 → `25%` |
| `change` | 50 → 75 → `+50%` |
| `discount` | 200 with 15% off → `170 (you save 30)` |
| `tip` | 100 bill, 20% tip, 4 people → `total 120, each 30` |
| `convert` | 1 mi → km → `1.61 km` (length, weight, volume, c/f/k) |
| `case` | Change copied text to upper/lower/title/sentence |
| `trim` | Collapse extra spaces and blank edges in copied text |
| `count` | Characters, words, lines of copied text |
| `watch` | Auto-rewrite anything you copy into proper English (needs the [`copilot` CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli)). Start text with `PROMPT` to improve it as an AI prompt. |

Example:

### Rewrite & PROMPT modes (`watch`)

Run `python3 clipkit.py watch`, then copy any text. It is rewritten into clear, proper English and put back on your clipboard (⌘V to paste).

Start the text with `PROMPT` to improve it as an AI prompt instead:

```
copy:   PROMPT: write code for login page
paste:  <a clearer, more specific, well-structured prompt>
```

Other examples:

```
$ python3 clipkit.py percent
What percent? 15
Of what number? 240
→ 36
(copied to clipboard)
```

## Test

```sh
python3 test_clipkit.py   # prints "ok"
```

## License

MIT
