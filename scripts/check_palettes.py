"""Check palette contrast and valid profile references, not color-vision accessibility."""
import json
import re
from pathlib import Path

def luminance(color):
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
        raise ValueError(f"invalid color: {color}")
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return sum(a*b for a,b in zip(linear, (0.2126, 0.7152, 0.0722)))

def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

def main():
    data = json.loads((Path(__file__).resolve().parents[1] / "references/palettes.json").read_text(encoding="utf-8"))
    families = data["families"]
    for name, c in families.items():
        t = contrast(c["text"], c["fill"])
        s = contrast(c["stroke"], c["fill"])
        w = contrast(c["stroke"], data["background"])
        if t < 4.5 or min(s,w) < 3:
            raise ValueError(f"{name}: contrast failed: {t:.2f}, {s:.2f}, {w:.2f}")
        print(f"PASS {name}: text/fill {t:.2f}, stroke/fill {s:.2f}, stroke/background {w:.2f}")
    for profile, roles in data["profiles"].items():
        if not roles or any(c not in families for c in roles.values()):
            raise ValueError(f"{profile}: undefined family")
    print(f"PASS {len(data['profiles'])} role profiles")

if __name__ == "__main__":
    main()
