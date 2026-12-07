#!/usr/bin/env python3
"""clipkit: small everyday clipboard + calculator helpers (macOS, stdlib only)."""
import subprocess, sys, time

# ---------- pure calculation logic (tested in test_clipkit.py) ----------
def pct_of(p, x): return p / 100 * x
def what_pct(x, y): return x / y * 100
def pct_change(old, new): return (new - old) / old * 100
def discount(price, pct): return price * (1 - pct / 100)
def tip(bill, pct, people=1): return bill * (1 + pct / 100), bill * (1 + pct / 100) / people

TO_BASE = {  # everything converts via a base unit per category
    "length": {"mm": .001, "cm": .01, "m": 1, "km": 1000, "in": .0254, "ft": .3048, "yd": .9144, "mi": 1609.344},
    "weight": {"g": 1, "kg": 1000, "oz": 28.349523125, "lb": 453.59237},
    "volume": {"ml": 1, "l": 1000, "tsp": 4.92892159375, "tbsp": 14.78676478125, "cup": 236.5882365, "floz": 29.5735295625, "gal": 3785.411784},
}

def convert(value, src, dst):
    src, dst = src.lower(), dst.lower()
    if {src, dst} <= {"c", "f", "k"}:  # temperature is not a plain ratio
        c = {"c": value, "f": (value - 32) * 5 / 9, "k": value - 273.15}[src]
        return {"c": c, "f": c * 9 / 5 + 32, "k": c + 273.15}[dst]
    for units in TO_BASE.values():
        if src in units and dst in units:
            return value * units[src] / units[dst]
    raise ValueError(f"can't convert {src} to {dst}")

# ---------- text helpers ----------
def count(t): return f"{len(t)} characters, {len(t.split())} words, {len(t.splitlines())} lines"
def trim(t): return "\n".join(" ".join(l.split()) for l in t.strip().splitlines())
CASES = {"upper": str.upper, "lower": str.lower, "title": str.title,
         "sentence": lambda t: t[:1].upper() + t[1:].lower()}

# ---------- clipboard / io ----------
def paste(): return subprocess.run(["pbpaste"], capture_output=True, text=True).stdout
def copy(s): subprocess.run(["pbcopy"], input=s, text=True)

def num(prompt): return float(input(prompt + " ").replace(",", ""))
def fmt(x): return f"{x:,.2f}".rstrip("0").rstrip(".")

def out(result, text=None):
    print("→", text or result)
    copy(text or result)
    print("(copied to clipboard)")

def c_pct_of(): out(fmt(pct_of(num("What percent?"), num("Of what number?"))))
def c_what_pct(): out(fmt(what_pct(num("X ="), num("Y ="))) + "%")
def c_change():
    r = pct_change(num("Old value:"), num("New value:"))
    out(f"{'+' if r >= 0 else ''}{fmt(r)}%")
def c_discount():
    p = num("Price:"); d = num("Discount %:")
    out(fmt(discount(p, d)) + f"  (you save {fmt(p - discount(p, d))})")
def c_tip():
    total, each = tip(num("Bill:"), num("Tip %:"), int(num("Split between how many people?")))
    out(fmt(total), f"total {fmt(total)}, each {fmt(each)}")
def c_convert():
    print("Units: " + "; ".join(", ".join(u) for u in TO_BASE.values()) + "; c, f, k")
    v = num("Value:"); a = input("From unit: ").strip(); b = input("To unit: ").strip()
    out(fmt(convert(v, a, b)) + " " + b)

def clip_text(fn):
    return lambda: out(fn(paste()))
def c_case():
    print("Styles:", ", ".join(CASES))
    s = input("Style: ").strip().lower()
    out(CASES[s](paste()))
def c_count(): print(count(paste()))

def _nums(s): return [float(x) for x in s.replace(",", "").split()]
CALC = {  # keyword -> fn(args as text); used by the watcher: copy "PERCENT 15 240"
    "PERCENT": lambda s: fmt(pct_of(*_nums(s))),
    "WHATPERCENT": lambda s: fmt(what_pct(*_nums(s))) + "%",
    "CHANGE": lambda s: f"{pct_change(*_nums(s)):+,.2f}".rstrip("0").rstrip(".") + "%",
    "DISCOUNT": lambda s: fmt(discount(*_nums(s))),
    "TIP": lambda s: "total {}, each {}".format(*map(fmt, tip(*_nums(s)))),
    "CONVERT": lambda s: (lambda v, a, b: fmt(convert(float(v), a, b)) + " " + b)(*s.replace(",", "").split()),
    "TRIM": trim, "COUNT": count,
    **{k.upper(): f for k, f in CASES.items()},
}

def quick(text):
    """Result for 'KEYWORD args' clipboard text, or None if it isn't one (PROMPT is handled by the watcher)."""
    parts = text.strip().split(None, 1) + [""]
    fn = CALC.get(parts[0])
    return fn(parts[1]) if fn else None

def c_watch():
    """The original behaviour: rewrite every newly copied text in proper English via Copilot."""
    model, prompt = "claude-haiku-5.5", ("Rewrite the following message in clear, proper, natural English. Keep the meaning, "
        "tone and language intent. Output ONLY the rewritten text.\n\n")
    pmodel, improve = "claude-sonnet-5.5", ("Improve the following prompt for an AI assistant: make it clear, specific and "
        "well-structured, keep the original intent. Output ONLY the improved prompt.\n\n")

    def notify(msg):
        subprocess.run(["osascript", "-e", "on run a", "-e", 'display notification (item 1 of a) with title "clipkit"',
                        "-e", "end run", msg[:200]])

    print("Watching clipboard (Ctrl-C to stop). Needs the `copilot` CLI. Start text with PROMPT to improve it as an AI prompt.")
    last = paste()  # ponytail: polls every 0.5s; fine for personal use
    while True:
        time.sleep(.5)
        cur = paste()
        if cur == last or not cur.strip():
            continue
        try:
            res = quick(cur)
        except (ValueError, ZeroDivisionError, TypeError):
            notify("Couldn't understand that, see README"); last = cur; continue
        if res is not None:
            copy(res); last = res
            notify("Done, ⌘V to paste:\n" + res)
            continue
        m, instr, text = model, prompt, cur
        if cur.lstrip().startswith("PROMPT"):
            m, instr, text = pmodel, improve, cur.lstrip()[len("PROMPT"):].lstrip(" :\n")
        notify("Rewriting…")
        r = subprocess.run(["copilot", "-p", instr + text, "--model", m, "-s"],
                           capture_output=True, text=True, cwd="/tmp")
        res = r.stdout.strip()
        if r.returncode == 0 and res:
            copy(res); last = res
            notify("Done, ⌘V to paste:\n" + res)
        else:
            notify("Rewrite failed"); last = cur  # don't retry-loop on failure

COMMANDS = {  # name: (description, function)
    "percent": ("What is P% of N?", c_pct_of),
    "whatpercent": ("X is what % of Y?", c_what_pct),
    "change": ("Percentage increase/decrease", c_change),
    "discount": ("Price after a discount", c_discount),
    "tip": ("Bill + tip, split between people", c_tip),
    "convert": ("Unit conversion (length, weight, volume, temperature)", c_convert),
    "case": ("Change case of clipboard text", c_case),
    "trim": ("Trim/collapse whitespace in clipboard text", clip_text(trim)),
    "count": ("Count characters/words/lines in clipboard text", c_count),
    "watch": ("Auto-rewrite copied text in proper English (needs copilot CLI)", c_watch),
}

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "watch"
    if name not in COMMANDS:
        names = list(COMMANDS)
        for i, n in enumerate(names, 1):
            print(f"{i:2}. {n:12} {COMMANDS[n][0]}")
        name = (None if name == "menu" else name) or input("Pick a number or name: ").strip()
        name = names[int(name) - 1] if name.isdigit() and 0 < int(name) <= len(names) else name
        if name not in COMMANDS:
            sys.exit(f"unknown option: {name}")
    try:
        COMMANDS[name][1]()
    except (ValueError, ZeroDivisionError, KeyboardInterrupt, EOFError) as e:
        sys.exit(f"\n{e}" if str(e) else "")

if __name__ == "__main__":
    main()
