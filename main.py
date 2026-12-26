# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "Whisk 1:1 flour to buttermilk plus 1 tsp baking powder, rest 10m, medium-low heat, flip once bubbles pop and stay open, and dab excess butter with paper towel so batch one isn't sacrificial."
assert 1 <= len(ENTRY) <= 200

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-pancake-recipe.
# Revision alpha for makefun-pancake-recipe.
# Revision beta for makefun-pancake-recipe.
# Revision beta for makefun-pancake-recipe.
