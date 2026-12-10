"""v218: fork L vs H via black-hole area quantization. See forkbh_predeclared.md"""
import math, json
alpha_H = 4*math.log(3)
lo, hi = 15.6-13.3, 15.6+20.5
spacing = alpha_H/(32*math.pi)            # Schwarzschild: d(M omega) = kappa*dA/(8 pi) with kappa = 1/(4M) -> alpha/(32 pi)
w220, g220 = 0.3737, 0.0890
out = dict(alpha_H=alpha_H, interval=[lo, hi], F1_pass=lo <= alpha_H <= hi,
           alt_values=dict(k2_4ln2=4*math.log(2), bekenstein_8ln2=8*math.log(2), maggiore_8pi=8*math.pi),
           line_spacing_Momega=spacing, n_at_220=w220/spacing, lines_per_mode_width=2*g220/spacing,
           few_percent_separates_from=dict(k2=abs(alpha_H-4*math.log(2))/alpha_H, b8ln2=abs(alpha_H-8*math.log(2))/alpha_H))
print(json.dumps(out, indent=1)); json.dump(out, open("forkbh.json", "w"), indent=1)
