"""v216 diagnostic (not a rescue): alpha needed for early quiet, and the dark energy it leaves today."""
import json, sys
from early import run
out = {str(al): run(al, 300, 7000+i) for i, al in enumerate((0.003, 0.01, 0.02, 0.05))}
for k, v in out.items(): print(k, {kk: (round(v[kk], 4) if isinstance(v[kk], float) else v[kk]) for kk in ("valid","frac_quiet","rms_rec","rms_today","e3_n","e3_frac_falling")})
json.dump(out, open("early_diag.json", "w"), indent=1)
