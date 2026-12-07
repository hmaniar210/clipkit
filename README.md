# clipkit

Tiny macOS clipboard + everyday-calculator tool. One Python file, standard library only.

## Install

Needs macOS (`pbcopy`/`pbpaste`) and Python 3.8+.

```sh
git clone https://github.com/hmaniar210/clipkit && cd clipkit
python3 clipkit.py          # starts the clipboard watcher
```

## Usage

`python3 clipkit.py` starts the clipboard watcher: you never need to run anything again. Copy text that starts with a keyword and the result replaces your clipboard (⌘V to paste), with a notification:

| Copy this | Get |
|---|---|
| `PROMPT: write login page code` | improved AI prompt |
| *(any other text)* | rewritten in proper English |
| `PERCENT 15 240` | `36` |
| `WHATPERCENT 30 120` | `25%` |
| `CHANGE 50 75` | `+50%` |
| `DISCOUNT 200 15` | `170` |
| `TIP 100 20 4` (bill, tip %, people) | `total 120, each 30` |
| `CONVERT 1 mi km` | `1.61 km` (length, weight, volume, c/f/k) |
| `UPPER` / `LOWER` / `TITLE` / `SENTENCE` + text | text in that case |
| `TRIM   messy   text ` | `messy text` |
| `COUNT some text` | `9 characters, 2 words, 1 lines` |

Keywords must be UPPERCASE so normal copying isn't hijacked. Rewrite and `PROMPT` need the `copilot` CLI.

To start it at login, keep it running in a terminal tab, or add a login item / launchd agent that runs `python3 /path/to/clipkit.py`.

### Interactive mode

`python3 clipkit.py menu` shows a menu that asks for inputs in plain language; or run one directly: `python3 clipkit.py <name>`. Results are printed and copied.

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
| `watch` | The default: the clipboard watcher described above (needs the [`copilot` CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli) for rewrite/`PROMPT`). |

Example:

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
