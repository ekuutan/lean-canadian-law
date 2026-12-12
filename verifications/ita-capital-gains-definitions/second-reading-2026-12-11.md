# ita-capital-gains-definitions: second reading, fix cycles and adversarial review

Run record for the block's Layer 3 readings (all same-family: Anthropic Claude), the four fix cycles, and the adversarial review. Source: Income Tax Act (I-3.3), Justice Canada XML snapshot 855cdfc (2026-11-16), lims:pit-date 2026-06-18, English and French. Packet for every reader: the rule data, the full English and French text of the in-scope provisions and the 20 s. 248(1) entries, docs/rule-shape.md, and the 10 parent definitions linked. Verdict files: second-reading-verdict-01.json (run 1), -02.json (run 2), -04.json (run 4); run 3 returned its verdict in its report (summarized below).

## Fix cycle 1

Second reading: second-reading-verdict-01.json (separate fresh-context run, Claude Opus 5.5 (claude-opus-5-5), 2026-12-11), 79 rules judged, English and French, against the official XML text.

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

Changed rules: 32. Re-judged by a separate fresh-context run: second-reading-verdict-02.json.

## Re-judgement of fix cycle 1 (second-reading-verdict-02.json)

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

## Fix cycle 4: a fourth reading of all 79 rules on a different model

A fourth separate fresh-context run, on a different model than the drafter's (Claude Sonnet 5.5, same family), judged all 79 rules field by field, English and French (second-reading-verdict-04.json): 26 findings (2 errors, 24 minor), 55 rules with no finding. Each finding was checked against the XML.

Sustained and applied (22):

- errors (2): ITA-55-5-B and ITA-55-5-C compute income "on the assumption that" amounts under s. 37.1, para. 20(1)(gg) of the 1952 Act and (for (c)(ii)) s. 113 are not deductible or not included: read-without edges added (5 edges)
- defLinks (3): ITA-248-COSTAMT (property, capital property), ITA-55-2.3-A (disposition, dividend), ITA-55-5-F-I (disposition)
- conditions (6): ITA-55-3.01-C, -3.01-H, -3.2-F, -3.2-G, -5-A, -5-E-II now carry their trigger as a condition
- overrides (1): ITA-248-COSTAMT's statement says the s. 13(7) read-as and read-without inside its unencoded para. (a) are not carried
- amounts (1): ITA-248-TCP carries 60 months, 1/2 and 1/4
- actor (2): ITA-55-3-A and -3-B, exemptions, now name the dividend recipient as actor
- statement (1): a gloss not in the text removed from ITA-55-3.02
- french (6): recorded on ITA-248-COSTAMT (« sauf disposition contraire », no "expressly"), ITA-55-1-PRED (no « l'ensemble » in (a) and (b)), ITA-55-1-SIDT (no "immediately"), ITA-55-2 (para. (b) « inclus dans le produit »), ITA-55-3.2-A (« avec les adaptations nécessaires »), ITA-248-REGCHAR (registration clause in the French chapeau)

Not sustained (4):

- ITA-248-STOCKDIV link to ITA-248-DIVIDEND: the definition says "determined without reference to the definition dividend", so a link would contradict the text.
- ITA-248-TIEC edge for "except that in no case may ... be less than nil": the definition's own floor, carried in the statement; it overrides no other provision.
- ITA-248-AMOUNT typed formula: the rule summarizes a multi-case definition; the typed greater-of lives in ITA-55-2.2, where this block uses it.
- ITA-55-5-E-IV conditions: a bare read-without with no trigger to record.

## Re-judgement of fix cycle 2 (third run, 5 rules)

This run returned its verdict in its report, not as a file. Summary: all 7 fix-cycle-2 fixes applied; 3 of 5 rules right on every field (ITA-248-SPECSH, -REGCHAR, ITA-55-3.01-A); 4 minor findings on ITA-248-TCP (French divergence in paras. (d) and (e), DISP link, "directly or indirectly" in (e)(ii)) and ITA-55-2.3-B (STOCKDIV link), all applied as fix cycle 3.

## Adversarial review (adversarial-review-2026-12-11.md)

A separate run on a different model (Claude Fable 5.1, same family), briefed to break the encoding and the process, audited the tools, the process record and about 45 rules against the XML, and recomputed F1, F3 and F5 by hand. 12 findings; disposition:

1. Registry and PR counts stale after fix cycle 4, fourth reading not recorded: sustained; counts are now computed from the files, and every run is recorded.
2. Verification entries lacked `artifact` and `notChecked`; verdicts not under verifications/: sustained; added. The verdicts of runs 1, 2 and 4 are findings lists, not per-field verdict tables: recorded as such in each entry's scope ("rules with no finding" is the measure, not a per-field tally).
3. Done on same-family runs only, no Layer 4 judge or waiver: sustained; Layer 4 is waived with a stated reason in `notChecked` (the house form used by ita-non-refundable-credits), every run is labelled same-family, and any contributor can add a cross-family judge per docs/verification.md.
4. Second reading thin as run (later runs found more): sustained as a fact; the fourth reading and fix cycle 4 are the response, and the record states it.
5. Golden provision cases G1 to G6 were not given to the second reader, and two deviations were unrecorded: sustained; the comparison is below, made by the drafter and labelled so.
6. Comparator note overclaimed: sustained; the scan finds no literal amounts in these formulas and so checks only the top-level floor (C3); the note now says so.
7. Boundary suite and golden cases cannot see some floors: sustained in part; three golden points added after drafting (labelled) that fail if the s. 55(2.5), s. 55(5)(b)(ii) or exemption-threshold floor is dropped. The properties remain bound lemmas; the limits stay recorded.
8. Edges resolving to the rule's own provision: sustained; the four such edges (ITA-248-STOCKDIV, -AMOUNT, -SPECSH, ITA-55-1-SCORP) now name their target in words and are not marked encoded. Six resolved edges still target a definitions provision shared by several rules (248(1) or 55(1)); the note says so.
9. Importing CaLaw.Rules.CapitalGains for definitions departs from house practice: disclosed, not changed. The agent brief says "Use their rules and definitions instead of writing them again"; the departure is named in the note and the pull request for Steward to rule on.
10. Accounting adjudication reasoning: sustained; restated: the 11 flags are the plain word amount in formula phrases; the s. 248(1) definition gives the general meaning of amount Act-wide, and house practice (ita-capital-gains-core) links it from no formula rule; the 3 others are terms that occur only inside a longer term or label.
11. Dates inconsistent: sustained; all artifacts and entries use 2026-12-11, the date of the runs.
12. Prose-condition debt and the s. 55(3.1) strain not in the note: sustained; both added.

## Golden provision cases against the encoding (drafter's comparison, not a reader's)

- G1 s. 55(2): holds (definition, a notwithstanding edge outside the block, three deeming edges).
- G2 s. 55(2.1): holds (applicationGate, subjectTo edge to s. 55(2)).
- G3 s. 55(3): holds, with s. 55(3) carried as two rules, (a) and (b), so that the s. 55(3.1) edges can resolve to (b).
- G4 s. 55(3.1): deviates. The golden case put the notwithstanding edge on s. 55(3) and a gate edge to s. 55(3)(b); the encoding puts the notwithstanding edge on s. 55(3)(b) (the paragraph the override operates on) and a subjectTo edge to s. 55(2) (the provision the gate reapplies), on four rules (a) to (d). Resolved against the text: "Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply is not excluded from the application of subsection 55(2)".
- G5 s. 55(5)(f): holds (exception edges to s. 55(2.3), two deemings, lesser and excess formulas).
- G6 s. 54 exemption threshold: deviates twice. The golden case said no floor; the encoding floors at nil under s. 257 (error pattern 22). The golden case said no edges; the encoding carries three exception edges for "computed without reference to subsection 66.3(3)" and "computed as if subparagraph 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply", added on the second reading's finding. Both resolved against the text.

## Fix cycle 5: a fifth reading, per-field verdicts (second-reading-verdict-05.json)

A fifth separate fresh-context run (Claude Opus 5.5), on the data after fix cycle 4 and the adversarial-review fixes, wrote a verdict for every field of every rule (790 field verdicts): 779 ok, 0 wrong, 4 missing, 7 contestable; 69 of 79 rules right on every field; no error. This run re-judges fix cycle 4 and the audit fixes, which no reader had re-judged before. Each item was checked against the XML.

Sustained and applied (6):

- ITA-54.2 french: the French uses the ordinary words « une entreprise qu’elle exploitait activement », not the defined term; recorded.
- ITA-248-REGCHAR conditions: the residence and creation test added as a condition.
- ITA-55-1-PEX statement: "equal to or approximates" named as a gap, as in ITA-55-1-DIST.
- ITA-55-2.4 defLinks: ITA-248-DIVIDEND added.
- ITA-55-3.02 overrides: the two read-as substitutions now carry one edge each.
- ITA-55-5-E-III french: the French « ne sont réputées être liées entre elles que si » recorded.

Not sustained (5), with reasons:

- ITA-55-1-PEX "or would, if the shares were capital property to the holder thereof, apply" and ITA-55-1-QP "would be shares of a specified class if they were not convertible": counterfactual facts that borrow another provision's test; no provision's text or effect is displaced, so there is no override to edge (contrast s. 55(2.4)(c), which reads s. 55(2.1) without its para. (c)).
- ITA-55-3.01-E "unless, under the income tax laws ...", ITA-55-5-E-I "except in the case where ...", ITA-55-3.2-C "unless (i) ...": carve-outs written inside the provision's own text, which docs/rule-shape.md places in conditions ("including extent limits ... and carve-outs written inside the provision's own text"); ITA-55-5-E-III differs because its unless clause names other encoded provisions.

## Fix cycle 6: a sixth reading on a third model (second-reading-verdict-06.json)

A sixth separate fresh-context run, on Claude Fable 5.1 (a third model of the same family; it had not read the rules before), wrote a verdict for every field of every rule after fix cycle 5: 790 field verdicts, 774 ok, 0 wrong, 3 missing, 13 contestable; 68 of 79 rules right on every field; no error. It verified all 14 recorded bilingual notes against the French text and found no unrecorded divergence. Each item was checked against the XML.

Sustained and applied (11):

- defLinks (3): ITA-248-COSTAMT (adjusted cost base), ITA-248-AMOUNT (dividend), ITA-55-2.2 (dividend).
- statement (1): ITA-248-SPECSH now says the s. 55(3.2)(a), (3.3) and (3.4) read-as rules apply only for the purposes each names.
- conditions (7): in-text carve-outs moved from the statement into conditions on ITA-54-ET (B's time window), ITA-55-3-A, ITA-55-3.1-B, -C and -D; gap notes moved out of conditions into the statement on ITA-55-3.1-A, -3.1-B and ITA-55-3.01-G.

Not sustained (2):

- ITA-248-COSTAMT edges for the s. 13(7) read-as and read-without inside para. (a): that paragraph is not encoded, and the statement names the gap (fix cycle 4).
- ITA-55-3.1-A to -D notwithstanding edge targeting s. 55(3)(b) while the words say "Notwithstanding subsection 55(3)": a deliberate choice recorded in the edge note and in the golden comparison (G4): the override operates on para. (b), the only exclusion s. 55(3.1) reverses.

## Judge-prompt run (anthropic-claude-fable-5-1-2026-12-11.json and .md)

A seventh run followed docs/judge-prompt.md itself, adapted only to target this branch and to write its files outside the repository: the judge (Claude Fable 5.1, same family) pinned the source, assembled its own packets per rule from the repository and the XML (with the golden cases and docs/error-patterns.md), re-ran the mechanical layer, recomputed F1 to F5, P1 to P3 and the interaction theorems by hand, and judged every rule with the twelve-step procedure, blind to earlier verdicts until its own were written. Result at e2a8d95: 632 field verdicts, 631 ok, 0 wrong, 1 missing, 0 contestable; 78 of 79 rules right on every field; every fix of cycles 1 to 6 re-judged and found right; it sided with the drafter on every earlier item not sustained.

- Fix cycle 7: its one finding, ITA-55-3.2-A missing the link to ITA-55-1-DIST for "transferee corporation" and "distributing corporation" (as ITA-55-3.2-C and -H have), sustained and applied.
- Three escalations to Layer 6, each a bilingual divergence the rules record as not resolved: s. 54 specified property (d); s. 55(3.4) with (3.3); s. 55(6)(b)(ii). Layer 6 needs a further model family, which was not available; under docs/lawyer-agent.md each stands as a recorded contestable point: the rule carries both readings, and no field turns on choosing one.
- 39 gap calls, all outside the closure.

## Fix cycle 8: an eighth reading on Claude Sonnet 5.5 (second-reading-verdict-08.json)

An eighth separate fresh-context run, on Claude Sonnet 5.5 (same family; packet only: the 79 rules at 944ffd0, the EN and FR text, docs/rule-shape.md and the parent block's definitions; no repository access, no earlier verdicts), judged eight fields of every rule: 632 field verdicts, 600 ok, 1 wrong, 5 missing, 26 contestable; 56 of 79 rules right on every field. It is the first reader to see fix cycle 7. Each item was checked against the XML.

Sustained and applied (8):

- statement and conditions, ITA-55-3.1-B (error): subpara. (ii) dropped the limiting words "control of a distributing corporation that made a distribution as part of the series or of a transferee corporation in relation to the distributing corporation" (FR « qui a effectué une attribution dans le cadre de la série »); restored in the statement and the subpara. (ii) condition. No earlier run raised it.
- statement, ITA-55-2.1 and ITA-55-2.4: "only if" replaced by the text's "if"; each statement now says the only-if effect comes from the gated provision, which operates only "if this subsection applies".
- conditions, ITA-248-SWOC, ITA-248-ACTBUS, ITA-248-TIEC: the in-text carve-outs (directors' qualifying shares; specified investment and personal services business) and the nil floor added as conditions, consistent with fix cycle 6.
- conditions, ITA-55-3.2-H: the shareholder-and-specified-shareholder trigger added.
- defLinks, ITA-55-3-A: ITA-55-3.01-B to -H added; s. 55(3.01) applies "for the purposes of paragraph 55(3)(a)" in every paragraph.

Not sustained (with reasons):

- ITA-248-REGCHAR (contestable, flagged as error): the reader's packet text flattened the XML, so the application-and-registration clause looked like part of para. (b) in English. In the XML it is a ContinuedDefinition after both paragraphs, governing both, as the French chapeau does. The rule's "in either case" reading is right in both languages; no divergence.
- kind, ITA-55-2.1, -2.4 and ITA-55-3.1-A to -D (applicationGate): CaLaw/Rules.lean has carried the applicationGate kind since the Stage 1 extension of 2026-12-09; docs/rule-shape.md (lines 103 to 109) predates it. Doc drift, reported in the pull request, not edited here.
- ITA-248-TCP conditions empty: the definition body is its statement; the reader notes the limits are carried there.
- ITA-248-AMOUNT conditions, formula, and the AMOUNT and SPECSH "notwithstanding paragraph (b)" edges: adjudicated in fix cycle 4 and confirmed by the judge-prompt run (the typed greater-of lives in ITA-55-2.2).
- ITA-55-3.1-C and -D amounts: the exclusion of property more than 10% attributable to the corporation's shares filters which property counts and is in conditions; amounts records the two thresholds the outcome turns on.
- overrides on ITA-55-5-E-III, -5-F-I, -5-F-II, -2.5, -5-B, -5-C, -2.4, ITA-55-1-SCORP, ITA-55-6: read-without, read-as and deeming words are edges under rule-shape.md; the judge-prompt run confirmed them (5-E-III's unless clause names encoded provisions).

After the fixes: lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag and accounting 14 flags, unchanged; design rules 0 errors. Fix cycle 8 has not been re-read.

## Fix cycle 9: a ninth reading on Claude Fable 5.1 (second-reading-verdict-09.json)

A ninth separate fresh-context run, on Claude Fable 5.1 (same family; packet only, as run 8, plus the rule-kind list from CaLaw/Rules.lean and a note that the plain-text extraction flattens flush text after a definition's last paragraph), judged eight fields of every rule at 2e900c8, the first reader of fix cycle 8: 632 field verdicts, 626 ok, 0 wrong, 0 missing, 6 contestable; 74 of 79 rules right on every field; no error. Every fix of cycle 8 judged right, including the restored s. 55(3.1)(b)(ii) clause. Each item was checked against the XML.

Sustained and applied (5):

- overrides and conditions, ITA-55-5-C: the exception edge to s. 113 removed. Subpara. (ii) assumes an amount "was not included in the corporation's income"; it does not displace s. 113. The assumption is now a condition. The edges to s. 37.1 and para. 20(1)(gg) (a read-without: "no amounts were deductible ... under") stand.
- statement, ITA-248-SPECSH para. (d): "at that time" restored ("if the individual or any person related to the individual were at that time a specified shareholder").
- statement and conditions, ITA-54-ET: the time index on the fresh-start date restored ("in respect of the flow-through share class of property at that time" in A(a); "at the particular time" in A(b)(i)(A)).
- statement, ITA-248-AMOUNT: now says why the definition stays in prose (three cases by the applicable provision) and where the typed greater-of lives (ITA-55-2.2). The formula field stays empty, as adjudicated in fix cycle 4.

Not sustained (1):

- ITA-55-2.5 deeming edge: "is to be determined as if the fair market value of the share ... was increased" fixes, for clause 55(2.1)(b)(ii)(A), the value another provision uses: the effect of a deeming. The as-if edges rejected in fix cycle 5 (PEX, QP) were hypotheticals inside the rule's own test. Run 8 raised the same point.

After the fixes: 89 override edges (29 resolved, 60 marked unencoded); lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag and accounting 14 flags, unchanged; design rules 0 errors. Fix cycle 9 has not been re-read.

## Fix cycle 10: a targeted re-read of fix cycle 9 on Claude Opus 5.5 (second-reading-verdict-10.json)

A tenth separate fresh-context run, on Claude Opus 5.5 (same family; same packet as run 9, with ITA-55-5-B and ITA-55-2.2 as context only), judged the four rules fix cycle 9 changed (ITA-55-5-C, ITA-248-SPECSH, ITA-54-ET, ITA-248-AMOUNT) at 8501966: 32 field verdicts, 23 ok, 2 wrong, 4 missing, 3 contestable; no error (all minor); ITA-54-ET clean, so the fix-cycle-9 time index there stands. No unrecorded material French divergence. Each item was checked against the XML.

Sustained and applied (6):

- statement, ITA-248-SPECSH (wrong, minor): the summary of paras. (b), (c), (d) and (e) dropped "at that time" (shares owned by the trust or partnership property "at that time", fair market value "at that time", "a specified shareholder of the corporation at that time", "owned at that time by the trust"), and (d) read "performs services for" for "performs services on behalf of". Restored.
- conditions, ITA-248-SPECSH: the para. (d) and (e) triggers added. amounts: para. (d)'s own 10% threshold added (entitlement_fraction).
- statement, ITA-248-AMOUNT (wrong, minor): "at the time of payment" restored on the fair market value of the shares paid as the dividend.
- conditions, ITA-248-AMOUNT: one condition per paragraph (the provisions that trigger (a), s. 191.1 for (b) with its Part VI.1 split, and "in any other case").
- conditions, ITA-55-5-C: the subpara. (i) assumption added as a condition, as (ii) is; the same added to ITA-55-5-B for consistency. The read-without edges stay.

Not sustained (3):

- the "notwithstanding paragraph (b)" edges on ITA-248-SPECSH and ITA-248-AMOUNT: tools/accounting.py check T1 requires every override trigger phrase in a rule's text to be covered by an edge's recorded words, so the edge is what accounts for "notwithstanding"; moving it to a condition would raise a T flag. The condition now also says para. (a) applies notwithstanding para. (b).
- ITA-55-5-C overrides (contestable): the reader itself calls the read-without edges defensible and matching ITA-55-5-B; kept.

The lesson repeats run 8's: summaries of long multi-paragraph definitions lose time and capacity qualifiers ("at that time", "on behalf of", "at the time of payment"). Runs 9 and 10 found five of them that runs 1 to 8 missed.

After the fixes: lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag and accounting 14 flags, unchanged; design rules 0 errors. Fix cycle 10 has not been re-read.

## Fix cycle 11: qualifier sweep (qualifier-sweep-2026-12-12.md)

In place of an eleventh reader, a deterministic sweep compared 48 limiting phrases between each rule's provision text and its summary: 36 flags over 20 rules, each read against the XML. 6 sustained on 3 rules and applied (ITA-248-SPECSH, ITA-248-TCP, ITA-55-1-PRED); 30 not sustained (paraphrased, repeated in lists, inside unencoded paragraphs, or a packet-selection mismatch). Full adjudication in qualifier-sweep-2026-12-12.md. After the fixes: lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag and accounting 14 flags, unchanged; design rules 0 errors.

## Fix cycle 12: process-audit findings (packet selection, links)

A separate process audit (another session, 2026-12-12) reported that tools/accounting.py's packet selection (label_of and find_labelled, lines 120 to 135) compares labels case-insensitively and takes the first labelled descendant in document order, so a paragraph "(b)" rule can get clause "(B)" of an earlier subparagraph. Checked against the pinned XML: for ITA-55-3-B, ITA-55-3.1-B, ITA-55-3.1-C, ITA-55-3.1-D and ITA-55-5-C the selected element does not contain the rule's quote. (ITA-55-2.3-A also fails a quote-in-packet test, but correctly: its quote spans the s. 55(2.3) chapeau and para. (a).) The accounting check and the qualifier sweep had therefore read the wrong text for those five rules.

The tool is not changed in this PR. A locally patched copy (case-sensitive labels, structural children nearest first) was run on this block instead (accounting-corrected-packets-2026-12-12.json): 18 D1 flags against 14 with the shipped tool. The four new ones are the plain word amount in ITA-55-3.1-C, -3.1-D and -5-C, and dividend inside the term capital dividend account in ITA-55-5-C: the same classes the registry note already dismisses. The qualifier sweep on corrected packets raised two new flags, both on ITA-55-3.1-C and -D, and dropped two packet-mismatch flags. Read against the XML:

- Sustained and applied: s. 55(3.1)(c)(ii)(B) and (d)(ii)(B) test whether more than 10% of fair market value was attributable "at any time after the distribution and before the end of the series"; the summaries had dropped "at any time". Restored on both.
- Not sustained: "at the time of acquisition", written "at acquisition".

The audit's other points, each checked:

- Statements that say "only if" or "solely" where the text does not (ITA-55-3.1-C, -3.1-D, -3.01-F, -3.2-G): not sustained. "Solely" is in the enacted text of each ("consists solely of money", "solely for money", "solely because of"); the 3.1-C and -D conditions' "a property counts only if acquired otherwise than" restates "the fair market value ... of a property that was acquired ... otherwise than".
- Unlinked property and disposition, which D1 does not test because the definitions sit in the parent block: sustained for consistency with the 19 rules that already link ITA-248-PROP and the 18 that link ITA-248-DISP. ITA-248-PROP added to ITA-54-SP, ITA-55-2, ITA-55-3.02, ITA-55-1-PEX and ITA-55-6; ITA-248-DISP to ITA-55-3.01-D. ITA-55-3-B was not changed: neither its quote nor its statement uses the word.
- docs/error-patterns.md standing rule: two new entries (28, a summary drops a limiting qualifier; 29, an assumption about an amount encoded as an override edge). The block's other sustained findings fit existing entries (17 and 19 links, 18 edges, 23 statement paraphrase, 24 bilingual) or are placements under rule-shape.md's conventions.

After the fixes: lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag; accounting 14 flags (shipped tool) and 18 (corrected packets), none sustained; design rules 0 errors.

## Fix cycle 13: an eleventh reading of the 14 rules changed in fix cycles 10 to 12 (second-reading-verdict-11.json)

A separate fresh-context run on Claude Sonnet 5.5 (a different model from the drafter's; packet only, as run 9) judged the 14 rules fix cycles 10 to 12 changed (ITA-248-SPECSH, -AMOUNT, -TCP, ITA-54-SP, ITA-55-1-PEX, -1-PRED, ITA-55-2, -3.01-D, -3.02, -3.1-C, -3.1-D, -5-B, -5-C, -6) at d36abd6, with a brief to walk every limiting qualifier paragraph by paragraph: 112 field verdicts, 100 ok, 7 wrong, 1 missing, 4 contestable; no error (all minor); 4 rules right on every field (ITA-248-SPECSH, ITA-55-1-PRED, ITA-55-5-C, ITA-55-6), so the fixes of cycles 10 to 12 on those rules stand. Each item was checked against the XML.

Sustained and applied (10):

- ITA-248-AMOUNT statement: "the paid-up capital increase" spelled out once as "the amount by which the paid-up capital of the corporation that paid the dividend is increased by reason of the payment of the dividend".
- ITA-248-TCP statement: "an insurer's designated insurance property for the year" ("for the year" restored). Conditions: the purpose limit on paras. (g) to (k) added (raised before in run 8 and not sustained then; two readers now, and ITA-55-6 carries its purpose limit the same way).
- ITA-55-1-PEX statement: B is the fair market value of the shares "owned at that time by the participant"; C's dissent exclusion restored to "redeemed, acquired or cancelled by the distributing corporation ... by the holder of the share". Conditions: the subpara. (b)(ii) and (b)(iii) tests added.
- ITA-55-3.01-D conditions: "only for the purposes of para. 55(3)(a)".
- ITA-55-3.02 statement: "the transfer referred to in that definition".
- ITA-55-3.1-C and -3.1-D statements: "as part of the series of transactions or events that includes the receipt of the dividend" restored in subpara. (i).
- ITA-55-5-B statement: the para. 14(1)(b) amounts are those included "in respect of a business carried on by the corporation", and clause (B)'s s. 20(4.2) deduction is one "in respect of a debt established by it to have become a bad debt".

Not sustained (4):

- ITA-54-SP "In Subdivision c": the s. 54 chapeau reads "In this Subdivision" (XML); the packet text had dropped it.
- ITA-55-2 defLinks to ITA-55-2.1 for "dividend recipient": the block checker accepts only definition rules as defLinks, and ITA-55-2.1 is an applicationGate; the statement already names s. 55(2.1). Tried and reverted.
- Bilingual, ITA-55-3.1-C payer: the French « reçu par une société cessionnaire d'une société cédante » states the payer (« d' », from); no divergence.
- Bilingual, ITA-55-3.1-C and -D "at any time" in (ii)(B): the French « est attribuable, après l'attribution et avant la fin de la série » has no « à un moment donné »; the reader judged it probably equivalent. Recorded here, not escalated.

After the fixes: lake build 74 jobs; slice, properties and boundary exit 0; checker, golden and counts pass; comparators 1 flag; accounting 14 flags (shipped tool) and 18 (corrected packets), unchanged; qualifier sweep on corrected packets 28 flags, no new ones (two on ITA-55-1-PEX cleared); design rules 0 errors.
