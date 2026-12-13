"""Check recording coverage before interpreting EVT-Albert's average time."""
import statistics

DESCRIPTION = (
    "Audit synthetic EVT session timing by outcome. Use only outcome and optional "
    "sec_to_target. Omit unmeasured times. Exclude identifiers, notes and personal data."
)
_SESSION = {
    "type": "object", "additionalProperties": False, "required": ["outcome"],
    "properties": {
        "outcome": {"type": "string", "enum": ["success", "partial", "failure"]},
        "sec_to_target": {"type": "number", "minimum": 0, "maximum": 1000000},
    },
}
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["sessions"],
    "properties": {"sessions": {
        "type": "array", "minItems": 1, "maxItems": 512, "items": _SESSION,
    }},
}
EXAMPLE = {"sessions": [
    {"outcome": "success", "sec_to_target": 10},
    {"outcome": "success", "sec_to_target": 30},
    {"outcome": "partial", "sec_to_target": 45},
    {"outcome": "failure"},
]}


def _coverage(rows):
    times = [r["sec_to_target"] for r in rows if "sec_to_target" in r]
    return {
        "sessions": len(rows), "timed": len(times), "missing": len(rows) - len(times),
        "timed_fraction": len(times) / len(rows),
        "mean_seconds_observed": statistics.fmean(times) if times else None,
        "median_seconds_observed": statistics.median(times) if times else None,
    }


def analyse(data: dict) -> dict:
    rows = data["sessions"]
    overall = _coverage(rows)
    groups = {
        label: _coverage([r for r in rows if r["outcome"] == label])
        for label in sorted({r["outcome"] for r in rows})
    }
    if not overall["timed"]:
        action = "No times were recorded. Report counts alone."
    elif any(not g["timed"] for g in groups.values()):
        action = "An entire outcome group is absent from the average. Check the timing protocol."
    elif overall["missing"]:
        action = "Report timed denominators and distinguish unrecorded from unreached targets."
    else:
        action = "Check that the target and timing procedure were consistent across sessions."
    return {
        "overall": overall, "by_outcome": groups, "next": action,
        "scope": "Observed times only. Missing times are not zero. No causal or clinical inference.",
    }
