"""WP-72Q full-circumference 2-D gear-planform receipt."""
import json
from c01_wp72q_full_planform import generate_c01_wp72q_full_planform

result = generate_c01_wp72q_full_planform(module_mm=0.08, phase_samples=48)
print(json.dumps(result, indent=2, sort_keys=True))
print("ENGINEERING_DISPOSITION: sampled full-circumference 2-D planform only; continuous phase, exact CAD, 3-D, and manufacturing release remain false.")
