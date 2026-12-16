#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue entry. Prints the line and writes /output/entry.txt."""
import os
LINE = "1) Spoon the unburnt top rice into a clean bowl. 2) Press 1 slice of white bread on top and cover for 5 minutes. 3) Remove bread, fluff with 1 tsp lemon juice."
def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
