"""Prepare blinded paired outputs and report human ratings; standard library only."""
import argparse, json, random, collections
from pathlib import Path

def read(path):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip()]

def write(path, rows):
    Path(path).write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows),encoding="utf-8")

def prepare(cases, outputs, seed):
    if not cases or any(not isinstance(r.get("id"), str) or not r["id"].strip() for r in cases):
        raise ValueError("invalid or empty cases")
    case_map = {r["id"]:r for r in cases}
    if len(case_map)!=len(cases): raise ValueError("duplicate case")
    groups=collections.defaultdict(dict)
    for r in outputs:
        if not isinstance(r.get("system"), str) or not r["system"].strip(): raise ValueError("invalid system")
        if r["id"] not in case_map or r["system"] in groups[r["id"]]: raise ValueError("unknown or duplicate output")
        if not isinstance(r["text"],str) or not r["text"].strip(): raise ValueError("empty output")
        groups[r["id"]][r["system"]]=r["text"]
    systems=set(outputs_row["system"] for outputs_row in outputs)
    if len(systems)<2 or set(groups)!=set(case_map) or any(set(g)!=systems for g in groups.values()):
        raise ValueError("incomplete comparison matrix")
    rng=random.Random(seed); blinded=[]; key=[]
    for cid,c in case_map.items():
        ordered=sorted(groups[cid].items()); rng.shuffle(ordered)
        for idx,(system,output) in enumerate(ordered):
            alias=f"{cid}-{idx+1}"
            blinded.append({"alias":alias,"case":c,"output":output})
            key.append({"alias":alias,"id":cid,"system":system})
    rng.shuffle(blinded)
    return blinded,key

def report(key, ratings):
    lookup={r["alias"]:r for r in key}; seen=set(); groups=collections.defaultdict(list)
    if not key or len(lookup)!=len(key): raise ValueError("empty key or duplicate alias")
    by_case=collections.defaultdict(set)
    for r in key:
        if r["system"] in by_case[r["id"]]: raise ValueError("duplicate case/system")
        by_case[r["id"]].add(r["system"])
    systems={r["system"] for r in key}
    if len(systems)<2 or any(v!=systems for v in by_case.values()): raise ValueError("incomplete key matrix")
    dimensions=("naturalness","purpose_fit","structure","restraint")
    for r in ratings:
        if r["alias"] not in lookup or not isinstance(r.get("reviewer"),str) or not r["reviewer"].strip(): raise ValueError("unknown alias or reviewer")
        pair=(r["alias"],r["reviewer"])
        if pair in seen: raise ValueError("duplicate rating")
        seen.add(pair)
        if type(r["facts_pass"]) is not bool or any(type(r[d]) is not int or not 1<=r[d]<=5 for d in dimensions):
            raise ValueError("invalid rating")
        groups[lookup[r["alias"]]["system"]].append(r)
    reviewers={r["reviewer"] for r in ratings}
    if not reviewers or seen!={(a,v) for a in lookup for v in reviewers}: raise ValueError("incomplete reviewer matrix")
    return {s:{"ratings":len(rows),"fact_passes":sum(r["facts_pass"] for r in rows),
               "fact_pass_rate":round(sum(r["facts_pass"] for r in rows)/len(rows),6),
               "mean_dimensions_all":{d:round(sum(r[d] for r in rows)/len(rows),3) for d in dimensions},
               "mean_dimensions_fact_pass_only":{d:round(sum(r[d] for r in rows if r["facts_pass"])/sum(r["facts_pass"] for r in rows),3) if any(r["facts_pass"] for r in rows) else None for d in dimensions}}
            for s,rows in sorted(groups.items())}

if __name__=="__main__":
    p=argparse.ArgumentParser(); sp=p.add_subparsers(dest="cmd",required=True)
    a=sp.add_parser("prepare")
    for name in ("cases","outputs","blind","key"): a.add_argument(name)
    a.add_argument("--seed",type=int,default=2026)
    b=sp.add_parser("report"); b.add_argument("key"); b.add_argument("ratings")
    args=p.parse_args()
    if args.cmd=="prepare":
        blind,key=prepare(read(args.cases),read(args.outputs),args.seed)
        write(args.blind,blind); write(args.key,key)
    else: print(json.dumps(report(read(args.key),read(args.ratings)),ensure_ascii=False,indent=2))
