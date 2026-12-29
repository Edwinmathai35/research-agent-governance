#!/usr/bin/env python3
"""Produce a completely synthetic, descriptive result packet; no real approval or inference."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import governance

def write_json(dest, data):
    dest.write_text(json.dumps(data, indent=2)+"\n",encoding="utf-8")

def sha(path):
    return "sha256:"+hashlib.sha256(path.read_bytes()).hexdigest()

def run(output_dir):
    p = Path(output_dir)
    p.mkdir(parents=True,exist_ok=True)
    # These are invented measurements in arbitrary units, not observations of people, animals or plants.
    data = [("Synthetic A-1","A",2),("Synthetic A-2","A",3),("Synthetic A-3","A",4),
            ("Synthetic B-1","B",5),("Synthetic B-2","B",6),("Synthetic B-3","B",7)]
    data_path=p/"synthetic_measurements.csv"
    with data_path.open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(["synthetic_id","group","arbitrary_measurement_units"])
        writer.writerows(data)
    with data_path.open(encoding="utf-8",newline="") as f:
        groups={g:[] for g in ["A","B"]}
        for r in csv.DictReader(f):
            groups[r["group"]].append(float(r["arbitrary_measurement_units"]))
    a=statistics.mean(groups["A"])
    b=statistics.mean(groups["B"])
    difference=b-a
    question="In these six explicitly fabricated observations, what is the descriptive difference in mean measurement between Group B and Group A (B minus A)?"
    task={"task_id":"DEMO-DESCRIPTIVE-001","agent_id":"SA","objective_id":"SYNTHETIC-DEMO",
          "objective_ref":"Invented descriptive exercise v1.0, no real project approval",
          "approved_question":question,"description":"Compute and explain only the descriptive difference of fabricated group means.",
          "mode":"synthetic_analysis","inputs":[{"reference":data_path.name,"version":sha(data_path),"access_status":"authorized"}],
          "scope_limits":["Only fabricated data produced by this demo","No real scientific, inferential, causal, or population claim"],
          "acceptance_tests":[{"id":"AT-01","criterion":"Compute group counts and arithmetic means from the CSV."},
                              {"id":"AT-02","criterion":"Compute B minus A, label arbitrary units, retain synthetic-only qualification."},
                              {"id":"AT-03","criterion":"Write a reproducible source/result record and keep result pending independent review."}],
          "deliverable":"Synthetic summary plus task and result records","owner":"Synthetic demonstration script",
          "deadline":"2030-01-01","approval_reference":"not_required_for_desk_proposal",
          "synthetic_data":True,"requires_human_acceptance":False}
    summary={"synthetic_data":True,"qualification":"Invented values; not observed data, inference or evidence of an effect.",
             "n_A":len(groups["A"]),"n_B":len(groups["B"]),"mean_A":a,"mean_B":b,"difference_B_minus_A":difference,
             "units":"arbitrary synthetic measurement units","data_version":sha(data_path),"method":"arithmetic mean of each group and subtraction B minus A"}
    summary_path=p/"synthetic_summary.json"
    write_json(summary_path,summary)
    reference=summary_path.name
    artifact_version=sha(summary_path)
    decision={"decision_id":"SYNTH-D01","question_link":"SYNTHETIC-DEMO","choice":"Descriptive arithmetic mean by group, B minus A",
              "rationale":"This directly answers the registered descriptive question without estimating a real population effect.",
              "expected_outcomes":"Any positive, zero or negative difference is reportable; no favorable value is required.",
              "alternatives":"Median difference describes a different summary. Inferential tests exceed the descriptive task.",
              "assumptions":"All six supplied synthetic values are numeric, in identical arbitrary units, and each row is counted once.",
              "limitations":"Fictional observations; no sampling or causal assumptions and no generalization.",
              "validation_test":"Re-read CSV, verify counts and independently recompute means and subtraction.",
              "evidence_ref":reference,"approval_status":"synthetic_demo_only"}
    claim={"claim_id":"SYNTH-C01","exact_claim":f"In the fabricated dataset only, B minus A equals {difference:g} arbitrary units (A mean {a:g}; B mean {b:g}).",
           "objective_link":"SYNTHETIC-DEMO","source_or_result_ref":reference,"source_version":artifact_version,
           "source_locator":"mean_A, mean_B, difference_B_minus_A",
           "qualification":"Not a real scientific effect, sampling estimate, significance test, or causal claim.",
           "support_level":"direct","verification_status":"pending_independent_review","access_status":"verified_result"}
    result={"task_id":task["task_id"],"agent_id":task["agent_id"],"objective_id":task["objective_id"],
            "objective_ref":task["objective_ref"],"approved_question":question,"task_fingerprint":governance.fingerprint(task),
            "synthetic_data":True,"status":"ready_for_review","scope_summary":"Synthetic descriptive example; no scientific conclusion or actual review claimed.",
            "artifacts":[{"reference":data_path.name,"version":sha(data_path)},{"reference":reference,"version":artifact_version}],
            "acceptance_tests":[{"id":"AT-01","outcome":"pass","evidence":f"{reference} includes counts and means."},
                                {"id":"AT-02","outcome":"pass","evidence":f"{reference} and SYNTH-C01 preserve units and synthetic limitation."},
                                {"id":"AT-03","outcome":"pass","evidence":"CSV hash, summary hash and frozen task fingerprint recorded; status ready_for_review."}],
            "method_decisions":[decision],"method_decisions_na_reason":"","claims":[claim],"claims_na_reason":"",
            "anti_drift_checks":[
                {"id":1,"outcome":"pass","evidence":"SYNTH-D01 records rationale, alternative, null/negative results and limitations."},
                {"id":2,"outcome":"pass","evidence":"A and B are explicitly groups; units are arbitrary synthetic measurement units."},
                {"id":3,"outcome":"not_applicable","evidence":"No manuscript table or figure; summary keys and claim are linked."},
                {"id":4,"outcome":"pass","evidence":"Synthetic-only limitation is explicit; no generalization."},
                {"id":5,"outcome":"pass","evidence":"Frozen exact descriptive question and task fingerprint; claim only answers subtraction."},
                {"id":6,"outcome":"not_applicable","evidence":"No literature citation used; numeric claim has a direct synthetic result reference."}],
            "issues":[],"independent_review":None,"human_acceptance":None,"human_comprehension":None,
            "next_action":"Optional separate reviewer recomputes the fictional result; do not treat this example as real scientific evidence."}
    errors=governance.check_result(task,result)
    if errors:
        raise ValueError("; ".join(errors))
    assert a==3 and b==6 and difference==3
    write_json(p/"demo_task.json",task)
    write_json(p/"demo_result.json",result)
    print(f"SYNTHETIC ONLY: A mean={a:g}; B mean={b:g}; B−A={difference:g} arbitrary units.")
    print("Result packet structurally valid; ready for independent review, not accepted scientific evidence.")
    return task, result

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",default="demo-output")
    args=parser.parse_args()
    run(args.output_dir)
