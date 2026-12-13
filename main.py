# SPDX-License-Identifier: MIT
"""One-Line Hustle Roast entry.

Candidate angles considered:
- escaping a boss only to become a worse one who knows where I live;
- monetising a hobby until the hobby itself is unaffordable;
- a course on passive income costing more than the active income;
- a side hustle meant to replace the day job that still funds it.

The last angle won: the setup promises escape, the list of business
trappings builds fake legitimacy, and the callback lands the punchline.
"""

import os

LINE = (
    "My side hustle was supposed to replace my day job, but two years "
    "in it has a logo, a landing page, and exactly one reliable "
    "revenue stream: my day job."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
