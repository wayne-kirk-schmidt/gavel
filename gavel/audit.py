"""Second check over the source annotations, separate from the dependency graph."""
from datetime import date

def check(s):
    issues = []
    for kind in ("agreement","receipt","amendment"):
        items = [r for r in s["records"] if r["kind"] == kind]
        if len(items)!=1 or items[0]["order"]!=s["order"] or not items[0]["source"].strip():
            issues.append("Verify source and order for "+kind)
        elif kind=="amendment" and items[0].get("signed") is not True:
            issues.append("Obtain signed amendment")
    r=s["review"]
    if not r.get("reviewer","").strip() or any(r.get(k) is not True for k in
            ("approve","scope_confirmed","receipt_controls")):
        issues.append("Record review of scope, delivery event and authorization")
    if not issues:
        dates={x["kind"]:date.fromisoformat(x["date"]) for x in s["records"] if "date" in x}
        if dates["receipt"]>dates["amendment"]:
            issues.append("Late receipt requires a different response")
    return issues
