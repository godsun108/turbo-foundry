"""Structural validator for WP-76 candidate topology study."""
from __future__ import annotations
import json
from pathlib import Path

class CandidateStudyError(ValueError):
    pass

REQUIRED_CRITERIA = {"KIN","LOSS","ENERGY","ESC","GEOM","PKG","SUPPORT","DISPLAY","SERVICE","MFG"}
REQUIRED_FALSE_FLAGS = ("exact_ratio_schedule_closed","barrel_data_measured","escapement_convention_selected","energy_feasibility_verified","physical_package_validated","architecture_selected","manufacturing_release")

def validate_study(data: dict) -> list[str]:
    if not isinstance(data, dict) or data.get("schema_version") != "1.0" or data.get("document_id") != "C01-WP-76":
        raise CandidateStudyError("unsupported schema or document id")
    anchors = data.get("kinematic_anchors")
    if not isinstance(anchors,list) or not anchors:
        raise CandidateStudyError("kinematic anchors must be non-empty")
    ids = [x.get("id") for x in anchors if isinstance(x,dict)]
    if len(ids) != len(anchors) or len(ids) != len(set(ids)):
        raise CandidateStudyError("anchor IDs must be valid and unique")
    for item in anchors:
        if item["id"] in {"CENTER_MINUTE","FOURTH_WHEEL_SECONDS"}:
            r = item.get("speed_rpm")
            if not isinstance(r,dict) or any(isinstance(v,bool) or not isinstance(v,int) or v <= 0 for v in (r.get("numerator"),r.get("denominator"))):
                raise CandidateStudyError("display anchors require positive exact rational speeds")
        if item["id"] in {"ESCAPE_WHEEL","BARREL_OUTPUT"} and item.get("speed_rpm") is not None:
            raise CandidateStudyError("unknown source speeds must remain unresolved")
    candidates = data.get("candidates")
    if not isinstance(candidates,list) or len(candidates) < 2:
        raise CandidateStudyError("at least two candidates required")
    cids=[]
    for c in candidates:
        if not isinstance(c,dict): raise CandidateStudyError("candidate must be an object")
        cids.append(c.get("id"))
        if c.get("status") != "candidate_not_selected": raise CandidateStudyError("candidate selection is not authorized")
        if not isinstance(c.get("functional_path"),list) or len(c["functional_path"]) < 4: raise CandidateStudyError("candidate path incomplete")
        if c.get("added_seconds_transfer_meshes") is not None: raise CandidateStudyError("unverified transfer mesh count must remain null")
    if len(cids) != len(set(cids)) or any(not x for x in cids): raise CandidateStudyError("candidate IDs must be unique")
    criteria=data.get("comparison_criteria")
    if not isinstance(criteria,list) or {x.get("id") for x in criteria if isinstance(x,dict)} != REQUIRED_CRITERIA:
        raise CandidateStudyError("comparison criteria incomplete")
    if any(x.get("status") != "not_evaluable" for x in criteria):
        raise CandidateStudyError("criteria cannot be evaluated without evidence")
    sel=data.get("selection")
    if not isinstance(sel,dict) or any(sel.get(k) is not None for k in ("selected_candidate","ranking","weighted_score")) or sel.get("selection_authorized") is not False:
        raise CandidateStudyError("selection, ranking and scoring must remain unset")
    flags=data.get("release_flags")
    if not isinstance(flags,dict) or flags.get("candidate_set_recorded") is not True:
        raise CandidateStudyError("candidate set flag invalid")
    for key in REQUIRED_FALSE_FLAGS:
        if flags.get(key) is not False: raise CandidateStudyError(f"{key} must remain false")
    return ["schema_valid","candidate_paths_recorded","comparison_coverage_complete","no_selection_or_release_claimed"]

def validate_file(path: str | Path) -> list[str]:
    return validate_study(json.loads(Path(path).read_text(encoding="utf-8")))

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("path",type=Path); a=p.parse_args()
    print(json.dumps({"valid":True,"checks":validate_file(a.path)},indent=2))
