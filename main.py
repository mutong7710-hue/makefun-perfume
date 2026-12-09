from pathlib import Path

RECIPE = (
    "Inspired-by Madam Moiselle, 30ml: 24ml perfumer's alcohol + 6ml oils. "
    "Top (2ml): bergamot 0.8, sweet orange 0.6, mandarin 0.4, neroli 0.2. "
    "Heart (2.2ml): Turkish rose 0.8, jasmine 0.7, ylang ylang 0.4, mimosa 0.3. "
    "Base (1.8ml): patchouli 0.6, white musk 0.5, vanilla 0.3, vetiver 0.2, "
    "tonka 0.1, opoponax 0.1. Blend oils, add alcohol, macerate dark 3 weeks, "
    "shake daily, rest 48h in freezer, filter. Patch-test; keep citrus oils "
    "under IFRA limits, avoid sun on sprayed skin."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    emit()
