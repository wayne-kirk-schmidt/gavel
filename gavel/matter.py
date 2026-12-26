"""Replay a bounded delivery dispute. Structured dates are user annotations."""
import hashlib
import json
from datetime import date
from gbr import resolve, affected

GRAPH = {"package":["brief","response","authorization"],
         "response":["comparison"], "brief":["comparison","receipt"],
         "comparison":["agreement","receipt","amendment","scope","event"]}

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True).encode()).hexdigest()

def replay(case):
    records = list(case["record"])
    if sorted(x["kind"] for x in records) != ["agreement","lead","receipt"]:
        raise ValueError("Expected one agreement, one lead and one receipt")
    if not case["goal"].strip() or not case["order"].strip():
        raise ValueError("Goal and order required")
    previous = {}
    for stage in range(3):
        if stage == 1 and case["update"]:
            records = records + [case["update"]]
        if len(set(x["id"] for x in records)) != len(records):
            raise ValueError("Duplicate evidence ID")
        facts = {}
        for item in records:
            kind = item["kind"]
            if kind == "lead":
                continue
            date.fromisoformat(item["date"])
            valid = item["order"] == case["order"] and bool(item["source"].strip())
            if kind == "amendment":
                valid = valid and item.get("signed") is True
            facts[kind] = "supported" if valid else "conflict"
        if case["update"] and case["update"]["kind"] != "amendment":
            raise ValueError("Expected amendment")
        review = case["review"] if stage == 2 else {}
        if review.get("reviewer","").strip():
            for key,field in (("scope","scope_confirmed"),("event","receipt_controls"),
                              ("authorization","approve")):
                if review.get(field) is True:
                    facts[key] = "supported"
        result = resolve("package",GRAPH,facts)
        changes = [k for k in facts if facts[k] != previous.get("facts",{}).get(k)]
        dates = {x["kind"]:x.get("date") for x in records}
        comparison = "Withheld pending evidence and scope review"
        if result["status"]["comparison"] == "supported":
            days = (date.fromisoformat(dates["amendment"]) - date.fromisoformat(dates["receipt"])).days
            comparison = f"Receipt {abs(days)} days " + ("before deadline" if days>0 else "after deadline" if days<0 else "on deadline")
        snapshot = dict(version=f"1.{stage}",parent=previous.get("hash"),facts=facts,
                        records=records,review=review,comparison=comparison,
                        matter=case["matter"],goal=case["goal"],strategy=case["strategy"],
                        order=case["order"],team=case["team"],affected=affected(GRAPH,changes),**result)
        snapshot["hash"] = digest(snapshot)
        yield snapshot
        previous = snapshot
