"""Write the Kitchen Perfumery inspired-by Black Opium recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = """ONE BOTTLE, TWO DILUTIONS: 40.00g, 15% EDP
0.01g scale, amber glass. IFRA-documented materials; obey supplier Category 4 limits.
Concentrate 6.00g (absolutes unless noted): vanilla 1.50, coffee 1.35, benzoin resinoid 0.60, jasmine 0.60, pear accord 0.60, orange blossom 0.45, patchouli oil 0.30, cedarwood oil 0.30, pink-pepper oil 0.15, tonka 0.15. Coffee+vanilla 47.5%; pear-pepper top, white-flower heart.
Stage 1: +14.00g perfumery alcohol, seal dark 48h. Blotter dried 30 min, sealed as REF; judge balance, not strength.
Fix, subtracting from Stage-2 alcohol (total/15% holds): too sweet +coffee ≤0.10g; bitter +vanilla ≤0.10g; flat top +pear ≤0.10g, pepper ≤0.02g; rest 24h.
Stage 2: top to 40.00g (20.00g unfixed); macerate 14d dark, swirl daily week 1; blotter vs REF 0/30/120 min; rest 48h, filter if hazy.
Safety: patch-test 24h; avoid eyes/broken skin/children; flammable, no heat. Vanillin/coumarin in vanilla/tonka: no 1:1 pure-powder swaps. Label date/allergens."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # newline="\n" keeps the byte count identical on every platform.
    (output_dir / "entry.txt").write_text(
        RECIPE + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
