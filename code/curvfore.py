"""v263 (see curvfore_predeclared.md): curvature decision forecast."""
import json
F={"now DESI DR2+CMB":1.1e-3,"DESI final+CMB (est.)":8e-4,"Euclid alone (opt.)":3e-3,"Euclid alone (pess.)":4.4e-3,
   "Stage IV combined":5e-4,"Stage V / CV-limited BAO, 21 cm":1e-4,"cosmic-variance floor (2e-5)":2e-5,"cosmic-variance floor (1.5e-5)":1.5e-5}
out={"F1_sigma_needed":1e-4/3,"rows":{}}
for k,s in F.items():
    out["rows"][k]=dict(sigma=s,reaches_kill_lines_3sigma=s<=1e-4/3,
        open_sig_if_0018=0.0018/s,open_sig_if_0021=0.0021/s,closed_line_excluded_sigma_if_0018=(0.0018+1e-4)/s)
    r=out["rows"][k]; print(f"{k:35s} sigma {s:.1e}  kill-lines {r['reaches_kill_lines_3sigma']}  open {r['open_sig_if_0018']:.1f}-{r['open_sig_if_0021']:.1f} sigma")
out["F1"]=[k for k,v in out["rows"].items() if v["reaches_kill_lines_3sigma"]]
json.dump(out,open("curvfore.json","w"),indent=1); print("F1 reach:",out["F1"])
