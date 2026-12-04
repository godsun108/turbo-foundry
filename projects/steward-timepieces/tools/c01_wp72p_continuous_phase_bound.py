"""WP-72P: conservative interval bound for phase-continuous 2-D clearance.

A sampled minimum boundary gap is reduced by a worst-case vertex-motion
bound over half a phase interval. A strictly positive remainder certifies
separation for every phase between samples for the supplied rigid 2-D
polygon profiles. The certificate covers only the three adjacent tooth
polygons on each wheel straddling the line of centres, not the complete
gear circumference. This is not an exact CAD Boolean or a 3-D/manufacturing
validation.
"""
from __future__ import annotations

from math import hypot, isfinite, pi

from c01_wp72g_shifted_rack import generate_shifted_tooth
from c01_wp72h_swept_mesh import _sweep_once
from c01_wp72l_backlash_profiles import generate_backlash_adjusted_mesh
from c01_wp72m_adjusted_swept_mesh import MESHES, TARGET_BACKLASH_MM
from c01_wp72n_center_distance_envelope import evaluate_center_distance_envelope
from c01_wp72o_center_distance_refinement import _refinement_offsets


def _max_radius(profile):
    return max(hypot(x, y) for x, y in profile["closed_xy_mm"])


def certify_phase_interval_separation(*, teeth, shifts, center_distance_mm,
        module_mm, profile_additions_mm, initial_phase_samples=24,
        max_phase_samples=768):
    """Return PASS only when a conservative motion bound proves positive gap."""
    z1, z2 = teeth
    if (not isinstance(profile_additions_mm, (tuple, list))
            or len(profile_additions_mm) != 2
            or any(isinstance(v, bool) or not isinstance(v, (int, float))
                   or not isfinite(v) or v < 0 for v in profile_additions_mm)):
        return {"status":"REJECT_PROFILE_GATE","certified_positive_gap_mm":None}
    p1 = generate_shifted_tooth(
        teeth=z1, profile_shift=shifts[0], module_mm=module_mm,
        rack_cutter_tooth_thickness_addition_mm=profile_additions_mm[0])
    p2 = generate_shifted_tooth(
        teeth=z2, profile_shift=shifts[1], module_mm=module_mm,
        rack_cutter_tooth_thickness_addition_mm=profile_additions_mm[1])
    if (p1.get("status") != "SHIFTED_PROFILE_2D_SCREEN_PASS"
            or p2.get("status") != "SHIFTED_PROFILE_2D_SCREEN_PASS"):
        return {"status":"REJECT_PROFILE_GATE","certified_positive_gap_mm":None}
    r1, r2 = _max_radius(p1), _max_radius(p2)
    motion_radius = r1 + (z1 / z2) * r2
    samples = max(4, int(initial_phase_samples))
    history = []
    while samples <= max_phase_samples:
        sweep = _sweep_once(
            teeth=teeth, shifts=shifts, center_distance_mm=center_distance_mm,
            module_mm=module_mm, phase_samples=samples,
            clearance_floor_mm=0.0,
            profile_additions_mm=profile_additions_mm)
        if sweep.get("interference"):
            return {
                "status":"REJECT_SAMPLED_INTERFERENCE",
                "certified_positive_gap_mm":None,
                "phase_samples":samples,"sampled_minimum_gap_mm":0.0,
                "refinement_history":history,
            }
        sampled_gap = sweep["minimum_boundary_gap_mm"]
        phase_step = (2.0*pi/z1)/samples
        max_motion_between_nearest_sample = motion_radius*phase_step/2.0
        lower_bound = sampled_gap-max_motion_between_nearest_sample
        history.append({
            "phase_samples":samples,
            "sampled_minimum_gap_mm":sampled_gap,
            "maximum_inter_sample_motion_mm":max_motion_between_nearest_sample,
            "certified_lower_bound_mm":lower_bound,
        })
        if lower_bound > 0.0:
            return {
                "status":"CONTINUOUS_PHASE_INTERVAL_BOUND_PASS",
                "certified_positive_gap_mm":lower_bound,
                "phase_samples":samples,
                "sampled_minimum_gap_mm":sampled_gap,
                "maximum_inter_sample_motion_mm":max_motion_between_nearest_sample,
                "refinement_history":history,
            }
        samples *= 2
    return {
        "status":"UNRESOLVED_BOUND_NOT_POSITIVE",
        "certified_positive_gap_mm":None,
        "phase_samples":history[-1]["phase_samples"] if history else None,
        "refinement_history":history,
    }


def generate_c01_wp72p_phase_bound(*, module_mm=0.08,
        initial_phase_samples=24, max_phase_samples=768):
    """Check the tightest observed WP-72O safe centre offset for each case."""
    mesh_results=[]
    for mesh_id, teeth, shifts, nominal_center in MESHES:
        cases=[]
        for target in TARGET_BACKLASH_MM:
            envelope=evaluate_center_distance_envelope(
                mesh_id=mesh_id,teeth=teeth,profile_shifts=shifts,
                center_distance_mm=nominal_center,target_backlash_mm=target,
                offsets_um=_refinement_offsets(target),module_mm=module_mm,
                phase_samples=24)
            safe=envelope.get("observed_safe_offsets_um",[])
            if not safe:
                cases.append({
                    "target_backlash_um":target*1000.0,
                    "status":"NO_WP72O_SAFE_SAMPLE",
                    "phase_bound":None,
                })
                continue
            selected_offset=min(safe)
            wp72l=generate_backlash_adjusted_mesh(
                mesh_id=mesh_id,teeth=teeth,profile_shifts=shifts,
                target_backlash_mm=target,module_mm=module_mm,
                center_distance_mm=nominal_center)
            additions=tuple(m["allocated_backlash_mm"] for m in wp72l["members"])
            if wp72l["status"]!="WP72L_PROFILE_AND_REFERENCE_THICKNESS_PASS":
                cases.append({
                    "target_backlash_um":target*1000.0,
                    "selected_safe_offset_um":selected_offset,
                    "status":"REJECT_WP72L_PROFILE_GATE",
                    "phase_bound":None,
                })
                continue
            center=nominal_center+selected_offset/1000.0
            bound=certify_phase_interval_separation(
                teeth=teeth,shifts=shifts,center_distance_mm=center,
                module_mm=module_mm,profile_additions_mm=additions,
                initial_phase_samples=initial_phase_samples,
                max_phase_samples=max_phase_samples)
            cases.append({
                "target_backlash_um":target*1000.0,
                "selected_safe_offset_um":selected_offset,
                "tested_center_distance_mm":center,
                "reference_pitch_backlash_um":
                    wp72l["measured_reference_pitch_backlash_mm"]*1000.0,
                "member_cutter_additions_um":[x*1000.0 for x in additions],
                "phase_bound":bound,
                "status":bound["status"],
            })
        mesh_results.append({"mesh_id":mesh_id,"cases":cases})
    statuses=[case["status"] for mesh in mesh_results for case in mesh["cases"]]
    passed=bool(statuses) and all(s=="CONTINUOUS_PHASE_INTERVAL_BOUND_PASS" for s in statuses)
    return {
        "candidate_id":"C01-WP72P-CONSERVATIVE-CONTINUOUS-PHASE-BOUND-001",
        "status":"ALL_LOCAL_PATCHES_CONSERVATIVELY_BOUNDED" if passed else "SOME_LOCAL_PATCHES_REJECTED_OR_UNRESOLVED",
        "module_mm":module_mm,
        "mesh_instances":mesh_results,
        "method":{
            "bound":"sampled minimum polygon boundary gap minus maximum rigid-vertex displacement to the nearest phase sample",
            "relative_angular_rate":"gear 2 rotates at z1/z2 times gear 1 angular displacement",
            "certificate_scope":"three adjacent tooth polygons on each wheel straddling the line of centres over one pinion tooth-pitch mesh cycle",
        },
        "release_flags":{
            "continuous_phase_2d_local_patch_separation_bound":passed,
            "exact_cad_boolean":False,
            "full_gear_circumference":False,
            "three_dimensional_validation":False,
            "bearing_arbor_deflection_and_tolerance_stack":False,
            "lubrication_and_contact_stress_validation":False,
            "manufacturing_release":False,
        },
    }
