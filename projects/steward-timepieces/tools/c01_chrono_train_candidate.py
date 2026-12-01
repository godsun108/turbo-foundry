"""WP-69 first C-01 chronograph train candidate: exact kinematic closure only.

This is a traceable, illustrative tooth-count schedule. The 1 rpm source,
continuous counter convention, gear counts and topology are candidate inputs,
not approved C-01 design data. No geometry, strength, torque or physical fit
is inferred.
"""
from __future__ import annotations
from fractions import Fraction
import json
from pathlib import Path
from typing import Any


def _positive_fraction(value: Any, name: str) -> Fraction:
    try:
        result = Fraction(str(value))
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be a rational number") from exc
    if result <= 0:
        raise ValueError(f"{name} must be positive")
    return result


def evaluate_candidate(data: dict[str, Any]) -> dict[str, Any]:
    for field in ("candidate_id", "status", "source", "gears", "branches"):
        if field not in data:
            raise ValueError(f"candidate requires {field}")
    if data["status"] != "illustrative_kinematic_candidate":
        raise ValueError("candidate status must remain illustrative_kinematic_candidate")
    source = data["source"]
    for field in ("arbor_id", "rpm", "assumption_id", "source_revision"):
        if not source.get(field):
            raise ValueError(f"source requires {field}")
    source_rpm = _positive_fraction(source["rpm"], "source.rpm")

    gears: dict[str, dict[str, Any]] = {}
    for gear in data["gears"]:
        for field in ("gear_id", "arbor_id", "teeth"):
            if field not in gear:
                raise ValueError(f"gear requires {field}")
        gid = gear["gear_id"]
        if gid in gears:
            raise ValueError(f"duplicate gear_id: {gid}")
        teeth = gear["teeth"]
        if isinstance(teeth, bool) or not isinstance(teeth, int) or teeth < 6:
            raise ValueError("gear teeth must be integer >= 6 for this screening model")
        gears[gid] = gear

    arbor_speeds: dict[str, Fraction] = {source["arbor_id"]: source_rpm}
    branch_results: dict[str, dict[str, Any]] = {}
    for branch in data["branches"]:
        bid = branch.get("branch_id")
        if not bid or bid in branch_results:
            raise ValueError("branch IDs must be present and unique")
        input_arbor = branch.get("input_arbor_id")
        if input_arbor not in arbor_speeds:
            raise ValueError(f"{bid}: input arbor {input_arbor!r} has no established speed")
        current_arbor = input_arbor
        speed = arbor_speeds[input_arbor]
        ratio = Fraction(1, 1)
        stages = branch.get("stages", [])
        for index, stage in enumerate(stages):
            stage_type = stage.get("stage_type", "gear_mesh")
            if stage_type == "direct_coupling":
                for field in ("input_arbor_id", "output_arbor_id", "ratio", "evidence_id", "source_revision"):
                    if not stage.get(field):
                        raise ValueError(f"{bid} direct coupling requires {field}")
                if stage["input_arbor_id"] != current_arbor:
                    raise ValueError(f"{bid}: direct coupling input does not match current arbor")
                stage_ratio = _positive_fraction(stage["ratio"], "direct coupling ratio")
                ratio *= stage_ratio
                speed *= stage_ratio
                current_arbor = stage["output_arbor_id"]
                continue
            if stage_type != "gear_mesh":
                raise ValueError(f"{bid}: unsupported stage_type {stage_type!r}")
            for field in ("driver_gear_id", "driven_gear_id", "mesh_type"):
                if not stage.get(field):
                    raise ValueError(f"{bid} stage {index} requires {field}")
            driver = gears.get(stage["driver_gear_id"])
            driven = gears.get(stage["driven_gear_id"])
            if driver is None or driven is None:
                raise ValueError(f"{bid}: stage references unknown gear")
            if driver["arbor_id"] != current_arbor:
                raise ValueError(f"{bid}: driver gear is not on current input arbor")
            if driver["arbor_id"] == driven["arbor_id"]:
                raise ValueError(f"{bid}: meshing gears cannot share an arbor")
            if stage["mesh_type"] not in ("external", "internal"):
                raise ValueError("mesh_type must be external or internal")
            sign = -1 if stage["mesh_type"] == "external" else 1
            stage_ratio = Fraction(sign * driver["teeth"], driven["teeth"])
            ratio *= stage_ratio
            speed *= stage_ratio
            current_arbor = driven["arbor_id"]
        output_arbor = branch.get("output_arbor_id")
        if current_arbor != output_arbor:
            raise ValueError(f"{bid}: path does not terminate on declared output arbor")
        if output_arbor in arbor_speeds and arbor_speeds[output_arbor] != speed:
            raise ValueError(f"{bid}: conflicting speed assigned to output arbor")
        arbor_speeds[output_arbor] = speed
        period = _positive_fraction(branch["target_period_seconds"], "target period")
        target_rpm = Fraction(60, 1) / period
        error = abs(abs(speed) - target_rpm) / target_rpm
        branch_results[bid] = {
            "input_arbor_id": input_arbor,
            "output_arbor_id": output_arbor,
            "signed_ratio": str(ratio),
            "output_rpm": str(speed),
            "target_rpm": str(target_rpm),
            "target_period_seconds": str(period),
            "absolute_fractional_error": str(error),
            "exact_kinematic_closure": error == 0,
            "direction": "same" if speed > 0 else "opposite",
            "mesh_count": len(stages),
        }

    return {
        "candidate_id": data["candidate_id"],
        "status": data["status"],
        "source_rpm_assumption": str(source_rpm),
        "branches": branch_results,
        "all_ratios_close_exactly": all(x["exact_kinematic_closure"] for x in branch_results.values()),
        "geometry_verified": False,
        "physical_fit_verified": False,
        "torque_or_power_verified": False,
        "manufacturing_release": False,
    }


def load_and_evaluate(path: str | Path) -> dict[str, Any]:
    return evaluate_candidate(json.loads(Path(path).read_text(encoding="utf-8")))


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    data_path = here.parent / "data" / "c01-chrono-train-candidate-001.json"
    print(json.dumps(load_and_evaluate(data_path), indent=2))
