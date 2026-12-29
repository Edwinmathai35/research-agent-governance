#!/usr/bin/env python3
"""Structural task and handoff checks; never a scientific or institutional approval."""
import argparse
import datetime as dt
import json
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
REGISTRY = json.loads((ROOT / "registry.json").read_text())["agents"]
MODES = {"source_reconciliation", "desk_proposal", "desk_review", "synthetic_analysis", "approved_real_analysis",
         "approved_change_documentation", "approved_external_release_preparation"}
APPROVAL_MODES = {"approved_real_analysis", "approved_change_documentation",
                  "approved_external_release_preparation"}
STATUS = {"draft", "in_progress", "ready_for_review", "blocked", "accepted", "rejected", "superseded"}
UNRESOLVED = {"open", "blocked", "in_progress"}

def populated(value):
    if not isinstance(value, str):
        return False
    v = value.strip()
    return bool(v) and not v.upper().startswith(("REPLACE", "TODO", "TBD", "YYYY-MM-DD")) and v.lower() not in {"unknown", "n/a", "pending", "none"}

def require(errors, condition, label):
    if not condition:
        errors.append(label)

def required_text(obj, fields, errors, prefix=""):
    for field in fields:
        require(errors, populated(obj.get(field)), f"{prefix}{field}: missing or placeholder")

def rows(obj, key, errors, allow_empty=False):
    value = obj.get(key)
    if not isinstance(value, list) or (not allow_empty and not value) or any(not isinstance(i, dict) for i in value):
        errors.append(f"{key}: expected {'a' if not allow_empty else 'a possibly empty'} list of objects")
        return []
    return value

def valid_date(value):
    try:
        return isinstance(value,str) and dt.date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False

def approval_record(value, errors, prefix):
    if not isinstance(value, dict):
        errors.append(f"{prefix}: record required (human/institutional verification is separate)")
        return
    required_text(value, ["record_ref", "approver", "scope"], errors, prefix+".")
    require(errors, valid_date(value.get("date")), f"{prefix}.date: ISO date required")

def fingerprint(task):
    return hashlib.sha256(json.dumps(task,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()

def unverified(value):
    return isinstance(value,str) and value.strip().upper()=="UNVERIFIED"

def comprehension_record(value,errors,prefix):
    if not isinstance(value,dict):
        errors.append(f"{prefix}: investigator teach-back record required")
    else:
        required_text(value,["record_ref","investigator","method_rationale","assumptions","interpretation","boundaries"],errors,prefix+".")
        require(errors,valid_date(value.get("date")),f"{prefix}.date required")

def check_task(task):
    e=[]
    if not isinstance(task, dict): return ["task: expected object"]
    required_text(task, ["task_id","objective_id","objective_ref","approved_question","description","deliverable","owner"], e)
    require(e, task.get("agent_id") in REGISTRY, "agent_id: unknown role")
    mode=task.get("mode")
    require(e, mode in MODES, "mode: unsupported or physical work outside scope")
    if mode == "source_reconciliation":
        require(e, task.get("agent_id")=="RD", "source_reconciliation is restricted to Research Director")
        require(e, all(unverified(task.get(k)) for k in ("objective_id","objective_ref","approved_question")), "bootstrap uses UNVERIFIED scope markers")
        require(e, task.get("synthetic_data") is False,"bootstrap does not analyze data")
    else:
        require(e, all(not unverified(task.get(k)) for k in ("objective_id","objective_ref","approved_question")), "unverified objective/question allowed only in source reconciliation")
    require(e, type(task.get("synthetic_data")) is bool, "synthetic_data: boolean required")
    require(e, type(task.get("requires_human_acceptance")) is bool, "requires_human_acceptance: boolean required")
    require(e, mode!="synthetic_analysis" or task.get("synthetic_data") is True, "synthetic_analysis must be visibly labelled synthetic")
    require(e, mode!="approved_real_analysis" or task.get("synthetic_data") is False, "approved_real_analysis must not mislabel data")
    require(e, valid_date(task.get("deadline")), "deadline: ISO date YYYY-MM-DD required")
    for i,r in enumerate(rows(task,"inputs",e)):
        required_text(r, ["reference","version"], e, f"inputs[{i}].")
        require(e, r.get("access_status")=="authorized", f"inputs[{i}]: source/data access must be authorized")
    limits=task.get("scope_limits")
    require(e, isinstance(limits,list) and bool(limits) and all(populated(x) for x in limits), "scope_limits: explicit bounded constraints required")
    ts=rows(task,"acceptance_tests",e)
    ids=[]
    for i,r in enumerate(ts):
        required_text(r, ["id","criterion"], e, f"acceptance_tests[{i}].")
        ids.append(str(r.get("id")))
    require(e, len(set(ids))==len(ids), "acceptance_tests: duplicate ids")
    if mode in APPROVAL_MODES:
        approval_record(task.get("approval_reference"), e, "approval_reference")
        comprehension_record(task.get("pre_execution_comprehension"),e,"pre_execution_comprehension")
        require(e, task.get("requires_human_acceptance") is True, "this mode requires human acceptance")
    else:
        ref=task.get("approval_reference")
        if ref!="not_required_for_desk_proposal":
            approval_record(ref,e,"approval_reference")
    return e

def check_result(task,result):
    e=check_task(task)
    if not isinstance(task,dict) or not isinstance(result,dict): return e+["result: expected object"]
    for key in ("task_id","agent_id","objective_id","objective_ref","approved_question","synthetic_data"):
        require(e,task.get(key)==result.get(key),f"{key}: task/result mismatch")
    require(e,result.get("task_fingerprint")==fingerprint(task),"task_fingerprint: source task changed or fingerprint missing")
    status=result.get("status")
    require(e,status in STATUS,"status: unknown")
    required_text(result,["scope_summary","next_action"],e)
    accepted=status=="accepted"
    artifacts=rows(result,"artifacts",e,allow_empty=status in {"draft","in_progress","blocked","rejected"})
    for i,a in enumerate(artifacts): required_text(a,["reference","version"],e,f"artifacts[{i}].")
    expected={str(t.get("id")) for t in task.get("acceptance_tests",[]) if isinstance(t,dict)} if isinstance(task.get("acceptance_tests"),list) else set()
    actual=[]
    for i,r in enumerate(rows(result,"acceptance_tests",e)):
        required_text(r,["id","evidence"],e,f"acceptance_tests[{i}].")
        actual.append(str(r.get("id")))
        require(e,r.get("outcome") in {"pass","fail","blocked","not_run"},f"acceptance_tests[{i}]: invalid outcome")
        if accepted: require(e,r.get("outcome")=="pass",f"acceptance_tests[{i}]: accepted result needs pass")
    require(e,set(actual)==expected and len(actual)==len(set(actual)),"acceptance tests must cover exact task test ids once")
    decisions=rows(result,"method_decisions",e,True)
    if task.get("mode")=="source_reconciliation": require(e,not decisions,"bootstrap cannot make scientific method decisions")
    if not decisions: require(e,populated(result.get("method_decisions_na_reason")),"method_decisions: rationale or explicit non-applicability reason required")
    for i,d in enumerate(decisions):
        required_text(d,["decision_id","question_link","choice","rationale","expected_outcomes","alternatives","assumptions","limitations","validation_test","evidence_ref","approval_status"],e,f"method_decisions[{i}].")
        if accepted and task.get("mode") in APPROVAL_MODES: require(e,d.get("approval_status")=="approved","approved-mode accepted method decision must be approved")
    ids=[str(x.get("decision_id")) for x in decisions]
    require(e,len(ids)==len(set(ids)),"duplicate decision ids")
    claims=rows(result,"claims",e,True)
    if task.get("mode")=="source_reconciliation": require(e,not claims,"bootstrap cannot assert scientific claims")
    if not claims: require(e,populated(result.get("claims_na_reason")),"claims: evidence mapping or explicit non-applicability reason required")
    for i,c in enumerate(claims):
        required_text(c,["claim_id","exact_claim","objective_link","source_or_result_ref","source_version","source_locator","qualification","support_level","verification_status","access_status"],e,f"claims[{i}].")
        if accepted:
            require(e,c.get("access_status") in {"full_text_checked","verified_result"},"accepted detailed claim requires accessible checked source/result")
            require(e,c.get("verification_status")=="verified",f"claims[{i}]: accepted claim needs verification")
            require(e,c.get("support_level") in {"direct","qualified_indirect","qualified_inference"},f"claims[{i}]: unsupported, overstated or contradictory support for accepted claim")
    ids=[str(x.get("claim_id")) for x in claims]
    require(e,len(ids)==len(set(ids)),"duplicate claim ids")
    checks=[]
    for i,c in enumerate(rows(result,"anti_drift_checks",e)):
        checks.append(c.get("id"))
        require(e,c.get("outcome") in {"pass","fail","blocked","not_applicable","not_run"},f"anti_drift_checks[{i}]: invalid outcome")
        required_text(c,["evidence"],e,f"anti_drift_checks[{i}].")
        if accepted: require(e,c.get("outcome") in {"pass","not_applicable"},f"anti_drift_checks[{i}]: unresolved drift check")
    require(e,len(checks)==6 and all(type(x) is int for x in checks) and set(checks)==set(range(1,7)), "all six integrity checks required once")
    issues=rows(result,"issues",e,True)
    if status=="blocked": require(e,bool(issues),"blocked results require a specific issue")
    for i,x in enumerate(issues):
        required_text(x,["issue_id","severity","description","owner","corrective_action","acceptance_test","escalation"],e,f"issues[{i}].")
        require(e,valid_date(x.get("deadline")),f"issues[{i}].deadline: ISO date required")
        require(e,x.get("severity") in {"critical","major","minor"} and x.get("status") in UNRESOLVED|{"closed"},f"issues[{i}]: invalid severity/status")
        if x.get("status")=="closed":
            required_text(x,["closure_evidence","verified_by"],e,f"issues[{i}].")
        if accepted and x.get("severity") in {"critical","major"}:
            require(e,x.get("status")=="closed",f"issues[{i}]: unresolved critical/major issue")
    ids=[str(x.get("issue_id")) for x in issues]
    require(e,len(ids)==len(set(ids)),"duplicate issue ids")
    if accepted:
        review=result.get("independent_review")
        if not isinstance(review,dict):
            e.append("accepted result requires independent_review record")
        else:
            required_text(review,["record_ref","reviewer_id","identity","disposition","coverage"],e,"independent_review.")
            require(e,review.get("independence_confirmed") is True,"independent review: independence statement required")
            require(e,valid_date(review.get("date")),"independent_review.date: ISO date required")
            require(e,review.get("reviewer_id") in {"IR","RA"} and review.get("reviewer_id")!=result.get("agent_id"),"independent_review: distinct Independent Reviewer or Auditor required")
            require(e,review.get("disposition")=="pass","independent_review: pass required")
            require(e,str(review.get("identity","")).strip().casefold()!=str(task.get("owner","")).strip().casefold(),"independent review identity must differ from author/owner")
        if task.get("requires_human_acceptance"):
            approval_record(result.get("human_acceptance"),e,"human_acceptance")
            comprehension_record(result.get("human_comprehension"),e,"human_comprehension")
    return e

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def prompt(task, context_path=None):
    profile=ROOT/REGISTRY[task["agent_id"]]["profile"]
    template=json.loads((ROOT/"templates/result.json").read_text())
    for k in ("task_id","agent_id","objective_id","objective_ref","approved_question","synthetic_data"): template[k]=task[k]
    template["task_fingerprint"]=fingerprint(task)
    context=Path(context_path) if context_path else ROOT/"PROJECT_BASELINE.md"
    context_bytes=context.read_bytes()
    context_text=context_bytes.decode("utf-8")
    context_hash=hashlib.sha256(context_bytes).hexdigest()
    parts=["# Shared constitution", (ROOT/"AGENTS.md").read_text(), "# Investigator-provided context (not independent proof of authorization)",
           "Context SHA-256: "+context_hash, context_text, "# Role profile",profile.read_text(),
           "# Task packet",json.dumps(task,indent=2), "# Required result template",
           json.dumps(template,indent=2),
           "# Result field guide",(ROOT/"templates/result_fields.md").read_text(),
           "Attach the actual authorized current sources named in the task before execution. Return a completed result packet. Never treat a structural pass as scientific verification."]
    return "\n\n".join(parts)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="command",required=True)
    for name in ("check-task","prompt"):
        s=sub.add_parser(name); s.add_argument("task")
        if name=="prompt": s.add_argument("--context",help="authorized private context file; review generated prompt before sharing")
    s=sub.add_parser("check-result"); s.add_argument("task"); s.add_argument("result")
    args=ap.parse_args()
    try:
        task=load(args.task)
        errors=check_result(task,load(args.result)) if args.command=="check-result" else check_task(task)
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(f"BLOCK: invalid input: {exc}",file=sys.stderr); return 2
    if errors:
        print("BLOCK: structural check failed:",file=sys.stderr)
        for err in errors: print("- "+err,file=sys.stderr)
        return 1
    if args.command=="prompt":
        try: print(prompt(task,args.context))
        except (OSError,UnicodeError) as exc:
            print(f"BLOCK: context or profile cannot be read: {exc}",file=sys.stderr); return 2
    else: print("PASS — structure only; scientific evidence and actual approvals require independent verification.")
    return 0

if __name__=="__main__":
    sys.exit(main())
