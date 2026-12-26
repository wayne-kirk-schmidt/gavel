import argparse
import json
from pathlib import Path
from zipfile import ZipFile
from .matter import replay
from .audit import check

def build(case,out):
    history=list(replay(case))
    out.mkdir(parents=True,exist_ok=False)
    for state in history:
        version=state["version"]
        issues=check(state)
        ready=not issues and state["status"]["package"]=="supported"
        print(version,"READY (simulation)" if ready else "HOLD",state["comparison"])
        path=out/("v"+version+".json")
        path.write_text(json.dumps(state,indent=2))
        lines=["# "+state["matter"]+" / v"+version,"Synthetic training case only",
               state["goal"], state["strategy"], state["comparison"],
               "Affected work: "+", ".join(state["affected"]),
               "## Source index"]+[f'- {r["id"]} · {r["source"]} · {r["text"]}' for r in state["records"]]
        lines+=["## Review tasks / "+state["team"]]+["- "+x for x in issues]
        lines+=["## Coaching","How would an amendment for another order change the argument?"]
        if ready:
            lines+=["## Negotiation draft",
                    "Please reconsider the charge. "+state["comparison"]+
                    " under the reviewed amendment. We can provide the receipt for reconciliation.",
                    "Counterargument to check: Does the amendment cover this order and delivery event?"]
        report=out/("v"+version+".md")
        report.write_text("\n\n".join(lines))
        if ready:
            with ZipFile(out/"simulation.zip","x") as package:
                for f in sorted(out.glob("v*")):
                    package.write(f,f.name)
    return ready

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Replay synthetic matter into a NEW folder")
    parser.add_argument("case",type=Path)
    parser.add_argument("out",type=Path)
    a=parser.parse_args()
    build(json.loads(a.case.read_text()),a.out)
