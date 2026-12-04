"""WP-72P conservative continuous-phase clearance receipt."""
import json
from c01_wp72p_continuous_phase_bound import generate_c01_wp72p_phase_bound

result=generate_c01_wp72p_phase_bound(
    module_mm=0.08,initial_phase_samples=24,max_phase_samples=768)
print(json.dumps(result,indent=2,sort_keys=True))
print("ENGINEERING_DISPOSITION: conservative 2-D phase interval bound only; exact CAD, 3-D, and manufacturing release remain false.")
