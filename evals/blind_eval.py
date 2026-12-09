"""Prepare blinded paired outputs and report human ratings; standard library only."""
import argparse
import collections
import json
import random
from pathlib import Path

DIMENSIONS = ("naturalness", "purpose_fit", "structure", "restraint")


def read(path):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8-sig").splitlines() if x.strip()]


def write(path, rows):
    Path(path).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def _req_id(row, field, label):
    if not isinstance(row, dict):
        raise ValueError(f"invalid {label} record")
    val = row.get(field)
    if not isinstance(val, str) or not val.strip() or val != val.strip():
        raise ValueError(f"invalid {label} {field}")
    return val


def prepare(cases, outputs, seed):
    if not isinstance(cases, list) or not cases:
        raise ValueError("invalid or empty cases")
    if not isinstance(outputs, list):
        raise ValueError("invalid outputs")
    case_map = {}
    for row in cases:
        cid = _req_id(row, "id", "case")
        if cid in case_map:
            raise ValueError("duplicate case")
        case_map[cid] = row
    groups = collections.defaultdict(dict)
    for row in outputs:
        cid = _req_id(row, "id", "output")
        system = _req_id(row, "system", "output")
        text = row.get("text")
        if cid not in case_map or system in groups[cid]:
            raise ValueError("unknown or duplicate output")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("empty output")
        groups[cid][system] = text
    systems = {s for g in groups.values() for s in g}
    if len(systems) < 2 or set(groups) != set(case_map) or any(set(g) != systems for g in groups.values()):
        raise ValueError("incomplete comparison matrix")
    rng = random.Random(seed)
    blinded = []
    key = []
    for cid, case in sorted(case_map.items()):
        ordered = sorted(groups[cid].items())
        rng.shuffle(ordered)
        for idx, (system, output) in enumerate(ordered):
            alias = f"{cid}-{idx + 1}"
            blinded.append({"alias": alias, "case": case, "output": output})
            key.append({"alias": alias, "id": cid, "system": system})
    rng.shuffle(blinded)
    return blinded, key


def _validate_eval(key, ratings):
    if not isinstance(key, list) or not key or not isinstance(ratings, list):
        raise ValueError("empty key or invalid ratings")
    lookup = {}
    by_case = collections.defaultdict(set)
    for row in key:
        alias = _req_id(row, "alias", "key")
        cid = _req_id(row, "id", "key")
        system = _req_id(row, "system", "key")
        if alias in lookup:
            raise ValueError("duplicate alias")
        if system in by_case[cid]:
            raise ValueError("duplicate case/system")
        lookup[alias] = {"alias": alias, "id": cid, "system": system}
        by_case[cid].add(system)
    systems = {r["system"] for r in lookup.values()}
    if len(systems) < 2 or any(v != systems for v in by_case.values()):
        raise ValueError("incomplete key matrix")
    seen = set()
    normalized = []
    for row in ratings:
        alias = _req_id(row, "alias", "rating")
        reviewer = _req_id(row, "reviewer", "rating")
        if alias not in lookup:
            raise ValueError("unknown alias")
        pair = (alias, reviewer)
        if pair in seen:
            raise ValueError("duplicate rating")
        seen.add(pair)
        if type(row.get("facts_pass")) is not bool or any(
            type(row.get(d)) is not int or not 1 <= row[d] <= 5 for d in DIMENSIONS
        ):
            raise ValueError("invalid rating")
        normalized.append(row)
    reviewers = {r["reviewer"] for r in normalized}
    if not reviewers or seen != {(a, v) for a in lookup for v in reviewers}:
        raise ValueError("incomplete reviewer matrix")
    return lookup, systems, sorted(reviewers), normalized


def report(key, ratings):
    lookup, systems, _, normalized = _validate_eval(key, ratings)
    groups = collections.defaultdict(list)
    passes_by_case_rev = collections.defaultdict(set)
    for row in normalized:
        meta = lookup[row["alias"]]
        groups[meta["system"]].append((meta["id"], row))
        if row["facts_pass"]:
            passes_by_case_rev[(meta["id"], row["reviewer"])].add(meta["system"])
    common_pairs = {pair for pair, passed in passes_by_case_rev.items() if passed == systems}
    out = {}
    for system, items in sorted(groups.items()):
        rows = [row for _, row in items]
        pass_rows = [row for row in rows if row["facts_pass"]]
        common_rows = [row for cid, row in items if (cid, row["reviewer"]) in common_pairs]
        failed_cases = sorted({cid for cid, row in items if not row["facts_pass"]})
        out[system] = {
            "ratings": len(rows),
            "fact_passes": len(pass_rows),
            "fact_pass_rate": round(len(pass_rows) / len(rows), 6),
            "fact_failed_cases": failed_cases,
            "mean_dimensions_all": {d: round(sum(r[d] for r in rows) / len(rows), 3) for d in DIMENSIONS},
            "mean_dimensions_fact_pass_only": {
                d: round(sum(r[d] for r in pass_rows) / len(pass_rows), 3) if pass_rows else None
                for d in DIMENSIONS
            },
            "common_fact_pass_ratings": len(common_rows),
            "mean_dimensions_common_fact_pass": {
                d: round(sum(r[d] for r in common_rows) / len(common_rows), 3) if common_rows else None
                for d in DIMENSIONS
            },
        }
    return out


def agreement(key, ratings):
    lookup, _, reviewers, normalized = _validate_eval(key, ratings)
    if len(reviewers) < 2:
        return {
            "reviewers": reviewers,
            "items": len(lookup),
            "facts_pass_unanimous_rate": None,
            "dimension_mean_abs_diff": {d: None for d in DIMENSIONS},
        }
    by_alias = collections.defaultdict(list)
    for row in normalized:
        by_alias[row["alias"]].append(row)
    unanimous = sum(1 for rows in by_alias.values() if len({r["facts_pass"] for r in rows}) == 1)
    dim_mad = {}
    for d in DIMENSIONS:
        diffs = []
        for rows in by_alias.values():
            vals = [r[d] for r in rows]
            for i in range(len(vals)):
                for j in range(i + 1, len(vals)):
                    diffs.append(abs(vals[i] - vals[j]))
        dim_mad[d] = round(sum(diffs) / len(diffs), 3)
    return {
        "reviewers": reviewers,
        "items": len(lookup),
        "facts_pass_unanimous_rate": round(unanimous / len(lookup), 6),
        "dimension_mean_abs_diff": dim_mad,
    }


def main(argv=None):
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("prepare")
    for name in ("cases", "outputs", "blind", "key"):
        a.add_argument(name)
    a.add_argument("--seed", type=int, default=2026)
    b = sp.add_parser("report")
    b.add_argument("key")
    b.add_argument("ratings")
    c = sp.add_parser("agreement")
    c.add_argument("key")
    c.add_argument("ratings")
    args = p.parse_args(argv)
    try:
        if args.cmd == "prepare":
            cases_path = Path(args.cases).resolve()
            outputs_path = Path(args.outputs).resolve()
            blind_path = Path(args.blind).resolve()
            key_path = Path(args.key).resolve()
            if blind_path == key_path:
                p.error("blind and key output paths must differ")
            if blind_path in (cases_path, outputs_path) or key_path in (cases_path, outputs_path):
                p.error("output paths must not overwrite cases or outputs inputs")
            blind, key = prepare(read(args.cases), read(args.outputs), args.seed)
            write(args.blind, blind)
            write(args.key, key)
        elif args.cmd == "report":
            print(json.dumps(report(read(args.key), read(args.ratings)), ensure_ascii=False, indent=2))
        else:
            print(json.dumps(agreement(read(args.key), read(args.ratings)), ensure_ascii=False, indent=2))
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
