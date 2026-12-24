#!/usr/bin/env python3
"""Write the one-line make.fun entry to /output/entry.txt (fallback ./output/entry.txt)."""
import os

ENTRY = (
    "Toast 2 tbsp panko in 1 tsp browned butter on medium 90 sec till "
    "crisp golden; fry 1 egg sunny-side 2 min, top with crumbs, 1 tsp chives, "
    "flaky salt—runny yolk sauces crunch."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"Character count: {len(ENTRY)}")
    print(f"Written to: {out_path}")


if __name__ == "__main__":
    main()
