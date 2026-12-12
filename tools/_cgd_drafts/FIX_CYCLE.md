# ita-capital-gains-definitions: fix cycle 1

Second reading: verdict_01.json (separate fresh-context run, Claude Opus 5.5 (claude-opus-5-5), 2026-12-11), 79 rules judged, English and French, against the official XML text.

Findings: 30 (8 errors, 22 minor), on 24 rules; 55 rules with no finding.

Corrections by field: kind 0, actor 0, statement 5, conditions 0, overrides 13, formula 0, amounts 0, defLinks 6, quote 1, french 5, coverage 0

Every finding was checked against the English and French XML before it was applied. All 30 are sustained and applied. Finding 20 is applied in part: the targets of the read-as edges on ITA-55-2.2, ITA-55-3.2-A, ITA-55-3.3 and ITA-55-3.4 now name the provision 248(1) (so they resolve to the s. 248(1) definition rules); the s. 55(2.2) edge keeps kind exception, the house type for a read-as that replaces another provision's words (s. 118.6 in ita-non-refundable-credits), with the reason in the edge note.

| # | Rule | Field | Severity | Outcome |
|---|---|---|---|---|
| 1 | ITA-248-SPECSH | statement | error | sustained, applied |
| 2 | ITA-248-SPECSH | overrides | error | sustained, applied |
| 3 | ITA-248-AMOUNT | overrides | error | sustained, applied |
| 4 | ITA-248-STOCKDIV | overrides | minor | sustained, applied |
| 5 | ITA-248-TCP | statement | error | sustained, applied |
| 6 | ITA-248-TCP | defLinks | minor | sustained, applied |
| 7 | ITA-248-REGCHAR | statement | error | sustained, applied |
| 8 | ITA-248-PERSTRUST | defLinks | minor | sustained, applied |
| 9 | ITA-54-ET | overrides | minor | sustained, applied |
| 10 | ITA-54-ET | french | minor | sustained, applied |
| 11 | ITA-54-SP | french | error | sustained, applied |
| 12 | ITA-55-1-QP | french | minor | sustained, applied |
| 13 | ITA-55-1-QP | defLinks | minor | sustained, applied |
| 14 | ITA-55-1-SCLASS | defLinks | minor | sustained, applied |
| 15 | ITA-55-1-SIDT | defLinks | minor | sustained, applied |
| 16 | ITA-55-1-PRED | defLinks | minor | sustained, applied |
| 17 | ITA-55-1-SCORP | overrides | minor | sustained, applied |
| 18 | ITA-55-1-SCORP | overrides | minor | sustained, applied |
| 19 | ITA-55-2 | overrides | minor | sustained, applied |
| 20 | ITA-55-2.2 | overrides | minor | applied in part (target; kind kept, reason recorded) |
| 21 | ITA-55-2.4 | overrides | minor | sustained, applied |
| 22 | ITA-55-3.01-C | quote | minor | sustained, applied |
| 23 | ITA-55-3.01-E | overrides | minor | sustained, applied |
| 24 | ITA-55-3.1-C | statement | minor | sustained, applied |
| 25 | ITA-55-3.1-D | statement | minor | sustained, applied |
| 26 | ITA-55-3.4 | french | error | sustained, applied |
| 27 | ITA-55-3.5 | overrides | minor | sustained, applied |
| 28 | ITA-55-5-D | overrides | minor | sustained, applied |
| 29 | ITA-55-6 | overrides | minor | sustained, applied |
| 30 | ITA-55-6 | french | error | sustained, applied |

## Accounting layer (tools/accounting.py), after the fix cycle

21 D1 flags on the first run. 8 sustained and applied: ITA-55-2, ITA-55-2.1, ITA-55-2.3-B and ITA-55-2.4 now link ITA-55-2.2 (s. 55(2.2) fixes the amount of a stock dividend for applying s. 55(2), (2.1), (2.3) and (2.4)); ITA-55-2.3-B, ITA-55-3.01-A, -F and -G now link ITA-248-DIVIDEND.
13 not sustained: 11 are the ordinary word amount in formula phrases (the amount determined by the formula, the amount, if any, by which), where s. 55(2.2) does not reach and a link would be surplus (pattern 19); ITA-248-TAXDIV (dividend occurs only inside the term taxable dividend) and ITA-54-FSD (flow-through share occurs only inside the term flow-through share class of property, which is linked).

Changed rules: 32. Re-judged by a separate fresh-context run: verdict_02.json.

## Re-judgement of fix cycle 1 (verdict_02.json)

A separate fresh-context run (Claude Opus 5.5) judged the 32 changed rules field by field, English and French: 29 of the 30 findings applied correctly, finding 20 applied differently and judged right (the s. 55(2.2) read-as stays exception, like ss. 55(3.02), (3.2)(a), (3.3) and (3.4); s. 55(2.5) is deeming because it changes a value, not text); 7 of the 8 accounting-driven links right (ITA-55-3.01-A's dividend link is surplus: the word occurs only in the label dividend recipient); 27 of 32 rules right on every field. 7 new minor findings on 5 rules, all checked against the XML and sustained.

## Fix cycle 2

| # | Rule | Field | Outcome |
|---|---|---|---|
| 1 | ITA-248-SPECSH | statement | para. (d) summary carries "not less than 10% of the assets or the shares of any class ... of the corporation or any corporation related thereto" |
| 2 | ITA-248-SPECSH | overrides | para. (d) deeming words reduced to "shall be deemed to be a specified shareholder of the corporation at that time" |
| 3 | ITA-248-SPECSH | defLinks | ITA-248-PROP added (para. (c), "property of the partnership") |
| 4 | ITA-248-TCP | statement | look-through tied to "the particular time"; "whether or not the property exists" kept in (d)(iv) and (f) |
| 5 | ITA-248-REGCHAR | french | French para. (b) divergence recorded (« au sens du paragraphe 149.1(1) » against "described in paragraph (a)") |
| 6 | ITA-55-2.3-B | defLinks | ITA-248-DISP added ("on a disposition at fair market value") |
| 7 | ITA-55-3.01-A | defLinks | ITA-248-DIVIDEND removed (surplus) |

The five changed rules are re-judged by a third separate run.

## Re-judgement of fix cycle 2

A third separate fresh-context run (Claude Opus 5.5) judged the 5 rules fix cycle 2 changed, field by field, English and French: all 7 fixes applied; 3 of 5 rules right on every field (ITA-248-SPECSH, ITA-248-REGCHAR, ITA-55-3.01-A). Four minor findings on 2 rules, checked against the XML and sustained:

## Fix cycle 3

| # | Rule | Field | Outcome |
|---|---|---|---|
| 1 | ITA-248-TCP | french | French paras. (d) and (e) divergence recorded (« au cours de la période de 60 mois », look-through « à ce moment », against "at any particular time" and "at the particular time") |
| 2 | ITA-248-TCP | defLinks | ITA-248-DISP added ("dispositions of such property", "a disposition by a non-resident person") |
| 3 | ITA-248-TCP | statement | para. (e)(ii) summary keeps "directly or indirectly" |
| 4 | ITA-55-2.3-B | defLinks | ITA-248-STOCKDIV added (the s. 55(2.3) chapeau, "in respect of a stock dividend") |

Accounting after fix cycle 3: 14 D1 flags, none sustained: 11 are the ordinary word amount in formula phrases; ITA-248-TAXDIV, ITA-54-FSD, and ITA-55-3.01-A (dividend occurs only in the label dividend recipient, whose link the second re-judgement found surplus).
