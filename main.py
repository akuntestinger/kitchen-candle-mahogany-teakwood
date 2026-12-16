#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe — make.fun entry.

Writes an original DIY candle recipe (inspired by the public Mahogany
Teakwood notes only, max 1000 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when unset.
"""

import os
import stat
from pathlib import Path

# The entry: 860 characters.
ENTRY = """Inspired-by Mahogany Teakwood Kitchen Candle (original recipe, public notes only)

Makes one 250 ml jar candle. The woods lead; frosted lavender is a cool lift, not a floral top note.
You need: 200 g soy wax flakes; 16 g fragrance total (8% load): 6 g rich mahogany fragrance oil, 5 g black teakwood fragrance oil, 3 g dark oak fragrance oil, 2 g frosted lavender fragrance oil; 1 pre-tabbed cotton wick for a 7 cm jar (about 2 g); 250 ml heatproof jar.
1. Stick wick to jar centre. Melt wax in a double boiler to 72°C; never over direct heat.
2. Remove from heat, cool to 62°C, stir in all fragrance oils for 1 minute.
3. Pour slowly at 57°C, centre wick with a clothespin, leave undisturbed.
4. Cure 7 days before first burn for best scent; trim wick to 5 mm.
Safety: never leave a burning candle unattended, and keep it away from curtains, paper and drafts."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
