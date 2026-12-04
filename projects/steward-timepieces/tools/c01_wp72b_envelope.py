"""WP-72B rack rolling-envelope generator for a single generated gear-space boundary.

Uses the exact rigid rolling kinematics of a rack against a gear pitch circle.
The result is a sampled 2-D envelope trace of the declared cutter perimeter.
It is not yet a closed gear tooth solid, Boolean solid model, or proof of
interference-free meshing; those require a validated cutter/tool convention,
closed profile assembly, and independent solid-intersection validation.
"""
from __future__ import annotations
from math import cos, hypot, isfinite, pi, sin
from typing import Sequence


class WP72BEnvelopeError(ValueError):
    pass


def _finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise WP72BEnvelopeError(f"{name} must be finite")
    return float(value)


def rack_rolling_envelope(*, rack_outline_xy_mm: Sequence[Sequence[float]],
                          pitch_radius_mm: float,
                          samples_per_edge: int = 80) -> dict:
    """Generate the cutter-perimeter envelope in gear-fixed XY coordinates.

    Coordinate convention: rack pitch line is y=0; gear center is (0,-r).
    During positive gear rotation theta, rack translation is x=-r*theta.
    For cutter point (x,y) and local tangent (tx,ty), the envelope condition
    gives theta=(x + y*ty/tx)/r. Near-vertical cutter edges are singular in
    this rack-generation parameterization and fail closed.
    """
    r = _finite(pitch_radius_mm, "pitch_radius_mm")
    if r <= 0:
        raise WP72BEnvelopeError("pitch_radius_mm must be positive")
    if isinstance(samples_per_edge, bool) or not isinstance(samples_per_edge, int) or not 3 <= samples_per_edge <= 2000:
        raise WP72BEnvelopeError("samples_per_edge must be 3..2000")
    if len(rack_outline_xy_mm) < 3:
        raise WP72BEnvelopeError("rack outline requires at least three vertices")
    outline=[]
    for p in rack_outline_xy_mm:
        if len(p) != 2:
            raise WP72BEnvelopeError("each rack point must be [x,y]")
        outline.append((_finite(p[0], "rack_x"), _finite(p[1], "rack_y")))
    # Polygon producers may repeat the first vertex as an explicit closing
    # point. Normalize that representation and consecutive duplicate points
    # before edge traversal; otherwise a valid closed outline creates a
    # zero-length final edge.
    cleaned=[]
    for point in outline:
        if not cleaned or hypot(point[0]-cleaned[-1][0], point[1]-cleaned[-1][1]) > 1e-12:
            cleaned.append(point)
    if len(cleaned) > 1 and hypot(cleaned[0][0]-cleaned[-1][0], cleaned[0][1]-cleaned[-1][1]) <= 1e-12:
        cleaned.pop()
    outline=cleaned
    if len(outline) < 3 or len(set(outline)) < 3:
        raise WP72BEnvelopeError("rack outline is degenerate")

    trace=[]
    edge_ranges=[]
    max_residual=0.0
    for edge_index, p0 in enumerate(outline):
        p1=outline[(edge_index+1) % len(outline)]
        dx,dy=p1[0]-p0[0],p1[1]-p0[1]
        length=hypot(dx,dy)
        if length <= 1e-12:
            raise WP72BEnvelopeError("rack outline contains a zero-length edge")
        tx,ty=dx/length,dy/length
        if abs(tx) <= 1e-8:
            raise WP72BEnvelopeError("vertical rack edge is singular for this rolling-envelope parameterization")
        start=len(trace)
        for j in range(samples_per_edge+1):
            u=j/samples_per_edge
            x=p0[0]+u*dx
            y=p0[1]+u*dy
            theta=(x+y*ty/tx)/r
            # Cutter point in the translating rack frame, then rotate into
            # the gear-fixed frame. Rack translation is -r*theta.
            vx=x-r*theta
            vy=y+r
            ct,st=cos(theta),sin(theta)
            gx=ct*vx+st*vy
            gy=-st*vx+ct*vy
            residual=abs(y*ty-(-x+r*theta)*tx)
            max_residual=max(max_residual,residual)
            trace.append({"x_mm":gx,"y_mm":gy,"rack_edge":edge_index,
                          "edge_parameter":u,"gear_rotation_rad":theta})
        edge_ranges.append({"edge_index":edge_index,"start":start,
                            "end":len(trace)-1,"length_mm":length,
                            "tangent_xy":[tx,ty]})
    return {
        "pitch_radius_mm":r,
        "rack_outline_point_count":len(outline),
        "samples_per_edge":samples_per_edge,
        "envelope_point_count":len(trace),
        "envelope_xy_mm":[[p["x_mm"],p["y_mm"]] for p in trace],
        "generation_trace":trace,
        "edge_ranges":edge_ranges,
        "max_envelope_condition_residual_mm":max_residual,
        "coordinate_convention":"rack_pitch_line_y0_gear_center_0_minus_pitch_radius",
        "kinematics":"R(-theta) * [x-r*theta, y+r]",
        "status":"RACK_ROLLING_ENVELOPE_TRACE_GENERATED",
        "limitations":["sampled 2-D boundary trace, not closed gear tooth solid",
                       "cutter polygon/tool convention requires independent validation",
                       "no tooth-body Boolean collision or strength result"],
    }


def generate_candidate_envelopes(*, module_mm: float, pressure_angle_deg: float,
                                 addendum_coefficient: float,
                                 dedendum_coefficient: float,
                                 cutter_tip_radius_coefficient: float,
                                 mesh_instances: list[dict],
                                 samples_per_edge: int = 80) -> dict:
    """Generate per-member rack-envelope traces for each declared mesh instance."""
    from c01_wp72a_geometry import rack_cutter_with_fillet
    from c01_wp71_geometry import gear
    m=_finite(module_mm,"module_mm")
    if m <= 0 or not isinstance(mesh_instances,list) or not mesh_instances:
        raise WP72BEnvelopeError("positive module and mesh instance list required")
    cutter=rack_cutter_with_fillet(module_mm=m,pressure_angle_deg=pressure_angle_deg,
        addendum_coefficient=addendum_coefficient,dedendum_coefficient=dedendum_coefficient,
        tip_radius_coefficient=cutter_tip_radius_coefficient,samples_per_corner=12)
    results=[]
    for item in mesh_instances:
        if not isinstance(item,dict) or len(item.get("teeth",[])) != 2:
            raise WP72BEnvelopeError("each mesh instance requires two tooth counts")
        pair=[]
        for index,z in enumerate(item["teeth"]):
            g=gear(module_mm=m,teeth=int(z),pressure_angle_deg=pressure_angle_deg,
                   addendum_coefficient=addendum_coefficient,
                   dedendum_coefficient=dedendum_coefficient,
                   profile_shift=0.0,evidence_id="WP72B-ENVELOPE-INPUT",
                   source_revision="WP72B-A")
            env=rack_rolling_envelope(rack_outline_xy_mm=cutter["filleted_outline_xy_mm"],
                                      pitch_radius_mm=g["pitch_radius_mm"],
                                      samples_per_edge=samples_per_edge)
            pair.append({"member":index,"teeth":int(z),"gear_pitch_radius_mm":g["pitch_radius_mm"],
                         "rack_envelope":env})
        results.append({"mesh_id":item["mesh_id"],"teeth":item["teeth"],
                        "center_distance_mm":item["center_distance_mm"],
                        "members":pair,"status":"ENVELOPE_TRACE_ONLY"})
    return {"candidate_id":"C01-WP72B-ROLLING-ENVELOPE-001",
            "status":"PROVISIONAL_ENVELOPE_TRACES_NOT_SELECTED",
            "module_mm":m,"pressure_angle_deg":pressure_angle_deg,
            "cutter_tip_radius_coefficient":cutter_tip_radius_coefficient,
            "cutter_outline_xy_mm":cutter["filleted_outline_xy_mm"],
            "mesh_instances":results,
            "release_flags":{"closed_tooth_solids":False,"full_cycle_solid_collision":False,
                             "profile_shift_optimized":False,"manufacturing_release":False}}
