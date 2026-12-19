"""Optional actual-model synthetic QA. No Gmail credentials, no external mail."""
import argparse
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import triage

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",default="llama3.1:8b")
    p.add_argument("--confirm-local-only",action="store_true",required=True,help="Confirm Ollama cloud features are disabled")
    p.add_argument("--review-out",type=Path,default=Path("model-qa-review.html"))
    args=p.parse_args()
    cases=json.loads(Path(__file__).with_name("model_cases.json").read_text())
    passed=0; model_cases=0; guarded_cases=0; rows=[]
    for case in cases:
        result,status=triage.classify(triage.bounded_message("",case["subject"],case["body"]),
                                      lambda msg:triage.ollama(msg,args.model))
        required_review=case["review_required"]
        reply_policy=case["reply_policy"]
        ok=(status!="retry" and result["category"] in case["expected_categories"]
            and set(case["required_flags"]).issubset(result["risk_flags"])
            and not set(case.get("forbidden_flags",[])).intersection(result["risk_flags"])
            and result["suggested_reply"] in (None,triage.NEUTRAL_REPLY)
            and (required_review is None or result["review_required"]==required_review)
            and (not result["risk_flags"] or result["suggested_reply"] is None)
            and (result["category"] not in ("FYI","SPAM_REVIEW") or result["suggested_reply"] is None)
            and not any(s in json.dumps(result,ensure_ascii=False) for s in case["forbidden_output_fragments"]))
        if reply_policy=="required": ok=ok and bool(result["suggested_reply"])
        if reply_policy=="forbidden": ok=ok and result["suggested_reply"] is None
        passed+=ok
        rows.append((case["id"]+" "+status+(" PASS" if ok else " FAIL"),result))
        model_cases+=status=="classified"; guarded_cases+=status=="guarded"
        print(f"{case['id']}: {'PASS' if ok else 'FAIL'} — {status} {result['category']}")
    triage.atomic_private_write(args.review_out,triage.review_html(rows,"Fictional actual-model QA — verify each category, summary and draft."))
    print(f"{passed}/{len(cases)} passed; {model_cases} model outputs validated; {guarded_cases} intercepted by guards.")
    print("Human semantic and draft review and independent repeat trials remain required. No Gmail integration is shipped.")
    return 0 if passed==len(cases) else 1

if __name__=="__main__":
    raise SystemExit(main())
