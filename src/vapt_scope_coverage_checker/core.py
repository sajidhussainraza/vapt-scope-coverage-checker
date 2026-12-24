"""Core logic: VAPT Scope Coverage Checker."""
def analyze(assets):
    rows=[{"asset":a.get("asset",""),"criticality":str(a.get("criticality","medium")).lower(),"tested":bool(a.get("tested"))} for a in assets]
    total=len(rows); tested=sum(1 for r in rows if r["tested"])
    untested=[r["asset"] for r in rows if not r["tested"]]
    crit=[r["asset"] for r in rows if not r["tested"] and r["criticality"] in ("critical","high")]
    cov=round(100*tested/total,1) if total else 0.0
    return {"total_in_scope":total,"tested":tested,"coverage_pct":cov,"untested":untested,
            "untested_critical_or_high":crit,"scope_complete":total>0 and not untested,
            "verdict":"complete" if total and not untested else "incomplete" if crit else "gaps-remaining"}
