"""WP-72R adaptive full-planform phase-refinement receipt."""
import json

from c01_wp72r_adaptive_planform import generate_c01_wp72r_adaptive_planform

result = generate_c01_wp72r_adaptive_planform(
    module_mm=0.08, base_samples=48, refinement_levels=3,
    points_per_window=17, convergence_tolerance_um=0.01,
)
print(json.dumps(result, indent=2, sort_keys=True))
print(
    "ENGINEERING_DISPOSITION: adaptive full-circumference 2-D sampled "
    "refinement only; empirical convergence is not continuous-phase proof; "
    "exact CAD, 3-D, tolerance-stack, and manufacturing release remain false."
)
