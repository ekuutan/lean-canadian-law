# Qualifier sweep, 2026-12-12

A deterministic check run after fix cycle 10, in place of another reader. Runs 8 to 10 each found summaries that had dropped a time or capacity qualifier ("that made a distribution", "at that time", "on behalf of", "at the time of payment"). The sweep counts 48 limiting phrases in each rule's provision text (selected from the official XML as tools/accounting.py selects it) and in the rule's summary (statement and conditions, not the verbatim quote), and flags every phrase that occurs fewer times in the summary. Every flag was then read against the text by the drafter. The script is appended below; it is not added to tools/ in this PR.

Result at 3d4b540: 79 rules, 36 flags over 20 rules (qualifier-sweep-2026-12-12.json).

## Sustained and applied (fix cycle 11): 6 flags, 3 rules

- ITA-248-SPECSH: "for the purposes of this definition" (the deeming paragraphs apply only for the definition) and "all" in paras. (b) and (c) ("all such shares", "all the shares").
- ITA-248-TCP: para. (b)'s exclusion for a non-resident spelled out (ships and aircraft used principally in international traffic, and property pertaining to their operation, if the country of residence does not tax gains of persons resident in Canada), where the summary said "certain ships and aircraft"; para. (e)'s partnerships in which a membership interest is held "directly or indirectly through one or more partnerships".
- ITA-55-1-PRED: the specified-class share's cost "at the time of its issuance" equal to fair market value "at that time".

## Not sustained: 30 flags

- Paraphrased with the same limit (19): "in respect of" written as "for" or "of" (ITA-248-TCP, ITA-55-1-DIST, -QP, -SCLASS, ITA-55-2.1, ITA-55-5-B); "at arm's length" as "non-arm's length" (ITA-248-TCP, ITA-55-1-SCLASS); "at that time" carried by "immediately before the transfer" (ITA-55-1-DIST) or by "that 60-month period" (ITA-248-TCP); ITA-55-3-A's "immediately before the particular time", once in the statement and once in conditions; "if any" (ITA-54-FTSCP, ITA-55-2); "at the time" as "when" (ITA-55-3.01-G); ITA-55-1-SCORP's "for paras. (c) and (d)"; ITA-55-3.4's quoted read-as text; ITA-55-5-E-III's "deemed related".
- Repeated occurrences of a qualifier the summary states once for a list (4): ITA-55-1-PEX ("immediately before", "all the" in the formula variables); ITA-248-AMOUNT's para. (b) ("that greater amount" refers back to (a)); ITA-248-TCP's closing purposes clause.
- Inside paragraphs the block does not encode rule by rule (5): ITA-248-COSTAMT paras. (a) to (f).
- Packet selection picked another paragraph with the same label (2): ITA-55-3-B and ITA-55-3.1-D. The sweep reuses accounting.py's selection, which for these two rules returns a different "(b)" and "(d)" in s. 55; the flagged words are not in their provisions. Reported as a possible accounting.py limit; not investigated here.

After the fixes, the sweep reports 30 flags over 18 rules, all in the not-sustained list above.

## Script

```python
"""Qualifier-preservation sweep (one-off, scratchpad).

For each rule, take its provision text from the official XML (the same packet
selection tools/accounting.py uses), count each limiting qualifier phrase in
that text, and count it in the rule's summary (statement + conditions; the
verbatim quote is excluded). Flag every phrase whose summary count is lower
than its text count. Deterministic; every flag needs a human (drafter) look,
because a summary may carry the qualifier in other words.

usage: python qualifier_sweep.py <repo> <rules.json> <xml> <out.json>
"""
import json
import re
import sys

repo, rules_path, xml_path, out_path = sys.argv[1:5]
sys.path.insert(0, repo + "/tools")
import accounting as A  # noqa: E402

QUALIFIERS = [
    # time
    "at that time", "at the particular time", "at any particular time", "at any time",
    "at the time of payment", "at the time of the", "at the time",
    "immediately before", "immediately after", "throughout", "at the end of",
    "before the particular time", "after the particular time", "in the year",
    "during the series", "as part of the series", "in contemplation of",
    "after 1971", "before 1995", "60-month period",
    # capacity, scope, degree
    "on behalf of", "directly or indirectly", "by virtue of any arrangement",
    "otherwise than", "other than", "except", "only", "not less than", "more than",
    "less than", "greater than", "all or substantially all", "all the",
    "in relation to", "in respect of", "as capital property", "resident in canada",
    "at arm's length", "not related", "related to", "that made a distribution",
    "for the purposes of", "for the purpose of", "expressly", "if any",
    "may become", "any discretionary power", "significant",
]


def count(phrase, text):
    return len(re.findall(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", text))


def main():
    data = json.load(open(rules_path, encoding="utf-8"))
    rules = data["rules"] if isinstance(data, dict) else data
    wanted = {r["section"] for r in rules}
    sections, parent = A.load_sections(xml_path, wanted)
    flags = []
    for r in rules:
        el = A.packet_element(sections[r["section"]], parent, r)
        text = A.elem_text(el) if el is not None else ""
        summary = A.norm(" ".join([r.get("statement") or ""] + list(r.get("conditions") or [])))
        for q in QUALIFIERS:
            # longer phrases first: don't double-count "at the time" inside "at the time of payment"
            t, s = count(q, text), count(q, summary)
            longer = [x for x in QUALIFIERS if x != q and q in x]
            t -= sum(count(x, text) for x in longer)
            s -= sum(count(x, summary) for x in longer)
            if t > s:
                flags.append({"rule": r["id"], "phrase": q, "inText": t, "inSummary": max(s, 0)})
    json.dump({"rules": len(rules), "qualifiers": QUALIFIERS, "flags": flags},
              open(out_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    by = {}
    for f in flags:
        by.setdefault(f["phrase"], []).append(f["rule"])
    for q, ids in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print(f"{len(ids):3d}  {q}: {', '.join(ids)}")
    print(f"qualifier sweep: {len(rules)} rules, {len(flags)} flags over {len({f['rule'] for f in flags})} rules")


main()
```

## Addendum: re-run on corrected packets (fix cycle 12)

The packet-selection mismatch noted above is a defect in tools/accounting.py (case-insensitive labels, first descendant in document order); see the run record, fix cycle 12. Re-run with a locally corrected copy: the two mismatch flags (ITA-55-3-B "not less than", ITA-55-3.1-D "at arm's length") disappear, and ITA-55-3.1-C and -D gain "at the time" (paraphrased as "at acquisition", not sustained) and "at any time" (sustained: "at any time after the distribution and before the end of the series", restored). Final: 30 flags over 18 rules, all adjudicated.

A backtest by the process audit replayed this sweep, unchanged, on the fix histories of ita-registered-plans and bia-property-exemptions: it caught 1 of 15 later qualifier or scope fixes, because the dropped phrases there were statute-specific. A fixed phrase list does not generalise; this is a block-specific check, not a candidate for tools/ as written.
