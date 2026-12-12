# Adversarial audit: ita-capital-gains-definitions (claim #146)

Audited tree: C:\EN\Claude\leanlaw\lean-canadian-law, branch rules/ita-capital-gains-definitions.
The brief named HEAD 795d10a. While this audit ran, commit c732b39 ("fix cycle 4 (final
fresh reading)", 2026-12-11 21:36:49 -0500) landed on the branch; the registry entry and the
draft PR body were not updated for it. Findings below say which HEAD they are about. Both the
795d10a and the c732b39 slice, properties file and boundary suite were kernel-checked here with
`lake env lean` (exit 0 each). Nothing in the repository was modified by this audit: the block
checker was run (it rewrites the slice and results JSON) and `git status` stayed clean each
time; all scratch output is under scratchpad\audit\.

## Ranked findings

### 1. BLOCKER. Registry note and PR body counts are not reproducible from the files at HEAD

- At c732b39 the checker prints `79 rules (71 definitions), 89 override edges (32 resolved
  inside the block, 57 marked unencoded)`. The registry note (docs/rules-blocks.json, entry
  ita-capital-gains-definitions) says "84 override edges (32 resolved inside the block, 52
  marked unencoded, 41 of them deeming edges), 177 definition links"; the PR body
  (scratchpad\pr-body.md, lines 21-27 and 48) pastes the 795d10a checker line "84 override
  edges ... 52 marked unencoded". Actual definition links at c732b39: 182 (recount from
  results/ita-capital-gains-definitions-rules.json and from the DATA list in
  tools/rules_ita-capital-gains-definitions.py; per commit: 158 / 174 / 175 / 177 / 177 / 182).
- The fourth reading recorded in c732b39's commit message (Claude Sonnet 5.5, 26 findings,
  2 errors, 22 applied, 4 not sustained) has no entry in the registry's `verifications`
  array, and its artifact, verdict_03.json, exists nowhere in git history
  (`git log --all -- 'tools/_cgd_drafts/*'` shows only verdict_01 and verdict_02).
- The PR template requires every count to be derived from the files and the pasted check
  lines to be the real output. Fixing: regenerate every count from the checker and the JSON,
  add the fourth reading as a verification entry with its artifact committed, and re-paste
  the checker, comparators, accounting and boundary lines after the final data change.

### 2. MAJOR. The verification record does not meet docs/lawyer-agent.md or house practice

- The three `verifications` entries carry no `artifact` and no `notChecked` field. Every other
  done block in docs/rules-blocks.json carries `notChecked` (37 of 37), and 32 of 37 carry
  `artifact`. lawyer-agent.md ("The registry record") lists both as required; "No record, no
  run"; "the not-checked list is mandatory".
- The raw verdicts are not under verifications/ita-capital-gains-definitions/ (only the
  comparators, boundary and accounting JSONs are); verdict_01/02 live only at commit 9fd8225,
  the third re-judgement has no artifact at all (FIX_CYCLE.md summarises it), and the fourth
  (c732b39) has none in git.
- verdict_01.json and verdict_02.json are findings lists, not the output format lawyer-agent.md
  prescribes (per rule, per field, one of ok/wrong/missing/contestable with an anchored reason;
  gapCalls; escalations; guidanceNotes; notChecked; a run header with source version and packet
  path). The "55 rules right on every field" figure is 79 minus 24 rules with findings, not a
  count of `ok` verdicts; the completeness check lawyer-agent.md requires ("every rule has a
  verdict, every field has a verdict") cannot be run on these files.
- Fixing: commit the verdict files under verifications/<block-id>/, add `artifact` and
  `notChecked` to every entry, and either re-run the reading in the prescribed per-field format
  or state in the record that the readings were findings-only.

### 3. MAJOR. Status "done" on same-family readings only, with no Layer 4 and no waiver

- All four readings are Anthropic (Opus 5.5 x3, Sonnet 5.5 x1); the drafter is Opus 5.5.
  lawyer-agent.md: "a block cannot be marked done on a same-family run alone"; "A block may be
  marked done when Layers 0 to 3 are recorded clean, Layer 4 is recorded or waived with a stated
  reason". No cross-family entry, no waiver reason, status `done`. The c732b39 message calls
  Sonnet "a different model"; the project's unit is the model family.
- Readers were sub-agents of the drafting session. The brief allows "a separate run (separate
  agent, sub-agent, or fresh session)", so that part is within the rules, but the lawyer-agent
  guard against same-family leniency is exactly what the record lacks.
- House practice tolerates same-family-only done blocks (ita-capital-gains-core,
  ita-registered-plans, ita-corp-basics and others), so this is a repo-wide gap; it is still a
  stated rule this block does not meet. Fixing: a cross-family judge run (docs/judge-prompt.md),
  or a recorded waiver reason on the entry.

### 4. MAJOR. The second reading was not adequate as run; the fourth reading proves it

- Timeline from `git log`: first draft 20:46:46; "checking layers" 20:59:51; fix cycle 1 (which
  adds verdict_01.json, 79 rules judged EN and FR, 30 findings all checked and applied)
  21:05:29; fix cycle 2 with verdict_02.json 21:11:28; fix cycle 3 21:18:50; landing commit
  21:19:44. The whole second reading, verification of each finding against both XML texts, and
  application took at most 19 minutes; three cycles took 33 minutes.
- Then c732b39 (21:36) records a fourth, same-family reading that found 26 more items, two of
  them errors (missing read-without edges on s. 55(5)(b)(i) and (c)(i)/(ii): "determined on the
  assumption that no amounts were deductible ... section 37.1 ... paragraph 20(1)(gg)"; "any
  amount deductible under section 113 ... was not included"), six missing conditions, the actor
  of the two s. 55(3) exemption rules, s. 248(1) TCP amounts (60 months, 25%, 50%) and six
  French notes, after three cycles had declared the block clean. Reading 1 itself flagged
  missing read-without edges on five rules (findings 4, 9, 21, 28, 29) and missed the same
  defect on 55(5)(b) and (c).
- Reading 1 enforced edge-word uniqueness on ITA-55-1-SCORP, ITA-55-2, ITA-55-3.01-C and
  ITA-55-3.5 and missed ITA-248-COSTAMT, whose exception words "except as expressly otherwise
  provided in this Act" occur twice in the s. 248 text (recount: `text.count(words) == 2`).
- Fixing: a reading with per-field verdicts (finding 2) by a cross-family judge (finding 3);
  the record should state what each reading was given (packet, time, format).

### 5. MAJOR. Golden provision cases were not judged in the second reading, and two deviations are unrecorded

- PR body: "6 provision cases (G1 to G6), judged in the second reading". verdict_01.json
  contains no reference to G1-G6 or to golden.md (grep count 0). The G-case judgements in the
  PR body are the drafter's own.
- G4 (golden.md, commit 60fc8b9) fixes the s. 55(3.1) edges as "notwithstanding to 55(3)" and
  "the gate edge to 55(3)(b) on 'is not excluded from the application of subsection 55(2)'".
  The encoding (ITA-55-3.1-A to -D) has notwithstanding -> "55(3)(b)" and subjectTo -> "55(2)":
  both targets differ from the golden. The PR says "G4 holds".
- G6 says "Edges: none of the five kinds in its own text"; the encoding has three exception
  edges on ITA-54-ET (added at fix cycle 1). The PR records only the floor difference.
- golden.md and closure.md are byte-identical from their pre-drafting commits to 9fd8225, so
  "fixed before drafting" holds; the fault is in how they were judged and reported.
- Fixing: record the G4 and G6 differences with the statutory reason, and have the next reader
  judge the six cases explicitly.

### 6. MAJOR. The comparator-accounting layer is vacuous here and the registry says otherwise

- tools/comparators.py extracts comparator facts only where an `excess`/`sub`/`lesser`/`greater`
  node has a literal operand (`formula_facts`, lines 71-100), and its reverse check (C2) scans
  the text for dollar amounts (`EN_AMOUNTS = \$([\d,]+...)`). Every comparator in this block
  compares two variables and ss. 54, 55 contain no dollar amounts, so C1 and C2 checked nothing;
  only C3 (top-level floor words) ran, producing the one flag.
- comparatorsNote: "Every other comparator in the block (the s. 55(2.2) greater-of, the
  s. 55(2.3)(a), (5)(d) and (5)(f)(i) lesser-ofs, and the 'amount, if any' excesses of
  ss. 55(2.5), (5)(b) and (5)(f)(ii)) is accounted for in both languages." The tool never
  examined those comparators. The field value `run-with-findings` is defensible; the sentence is
  not. C3 also inspects only the top node: the "amount, if any" of s. 55(2.5) sits under an
  `add`, and the nested excesses of 55(5)(b) are never compared with their floor words.
- Fixing: rewrite the note to say the scan had no literal comparator facts to check and name
  what fixes the directions instead (the property theorems; see finding 7 for what they do not
  cover).

### 7. MINOR. Boundary suite and interaction theorems cannot detect realistic flips; one floor has no check at all

- tests/boundary/BoundaryCapitalGainsDefinitions.lean: 22 theorems, every formula evaluated at
  all-zero and at all variables equal to 100000. With equal operands `lesser` = `greater` and
  `excess` = `sub`, so no theorem distinguishes any comparator or floor. boundaryNote states
  this honestly; `suite-passing` still reads stronger than it is. The regeneration is
  reproducible (byte-identical output from tools/boundary.py).
- ITA-55-2.5: `add(fmvShare, excess(fmvDividend, fmvShare))`. Replacing `excess` by `sub` gives
  the same value at the one interaction point (1000 + 4000 = 5000), at both boundary points, and
  there is no property for it (L3 is recorded as sampled). The floor of "the amount, if any"
  in s. 55(2.5) is therefore checked by nothing in the kernel. One case with fmvDividend <
  fmvShare would fix this.
- ITA-55-5-B: F3 uses positive differences only; dropping any inner `excess` to `sub` in
  subpara (ii), (iv) or (v) passes F3, the boundary suite and `non_private_income_nonneg`
  (the outer excesses still floor). ITA-55-2.3-A/-B: the one interaction point
  (40000, 25000) sums to 25000 under lesser and under greater alike; only
  `stock_dividend_safe_part_le_safe_income` catches the flip.
- The properties that do fix directions (min_le_left/right, max_ge, excess_nonneg) are
  one-line lemmas about min/max; none relates two rules over the full range (L2 and L3 are
  sampled at one point each). The propertiesNote's "16 theorems over the full input range" is
  accurate but the claims are weak; `distribution_share_nonneg` and
  `permitted_exchange_value_nonneg` say nothing about s. 55(1).

### 8. MINOR. `overrides_resolve` proves little for 10 of the 32 "resolved" edges

- Resolved targets: 248(1) x7, 55(1) x3, the rest specific. A target "248(1)" resolves to any
  of the 20 s. 248(1) definition rules; four edges resolve to the rule's own provision
  (ITA-248-STOCKDIV, ITA-248-AMOUNT, ITA-248-SPECSH -> 248(1); ITA-55-1-SCORP -> 55(1)), so
  the kernel theorem is satisfied by the edge's own rule. The checker sets
  `targetEncoded = kind != deeming and target in provisions` (line 1522), which is the house
  rule, but "32 resolved inside the block" overstates what is proved. Fixing: say so in the
  note, or give s. 248(1) definition rules distinct provision strings (a convention question
  for Steward).

### 9. MINOR. The slice imports a sibling slice and unions `definitionIds`: a departure no other slice makes

- CaLaw/Rules/CapitalGainsDefinitions.lean imports CaLaw.Rules.CapitalGains and defines
  `definitionIds := [...] ++ CaLaw.Rules.CapitalGains.definitionIds`. No other slice imports
  another slice (only *Properties.lean files do); ita-losses, which also depends on
  ita-capital-gains-core, has no cross-slice links. The block's own closure.md (316e79a) records
  the house practice as re-encoding, then the draft did the opposite. The brief's "use their
  rules and definitions instead of writing them again" supports the choice, and it is disclosed
  in the registry note and PR, but it was not raised as a convention change; the Python checker
  validates cross links against results/ita-capital-gains-core-rules.json while the kernel
  validates against the dependency's Lean list, two sources that can drift; and the slice now
  breaks if the core slice is renamed or lifted. Fixing: a one-line Steward acknowledgement on
  the PR, or re-encode the 10 terms.

### 10. MINOR. Accounting adjudication is mis-reasoned and not where the PR says it is

- 11 D1 flags (target ITA-248-AMOUNT) were dismissed as "the ordinary word amount in formula
  phrases, where s. 55(2.2) does not reach". ITA-248-AMOUNT is the general s. 248(1) definition
  and does reach every "amount" in the Act; s. 55(2.2) is irrelevant to the flag. The right
  ground is the CWB "ordinary sense" false-positive convention. The PR body says the
  adjudication is "in the registry note's record"; the note records only the 8 sustained links.
  verifications/ita-capital-gains-definitions/accounting-2026-12-12.json carries the 14 flags
  with no adjudication field. The scan reproduces (14 flags at c732b39).

### 11. MINOR. Dates and landing fields are inconsistent

- Registry: landedOn and updated "2026-12-12", verification entries 2 and 3 dated 2026-12-12,
  artifact file names *-2026-12-12.json. Commits are 2026-12-11 20:46 to 21:36 -0500 and
  verdict_02.json says "date": "2026-12-11". landedOn is set on an unmerged branch.

### 12. MINOR. Marked debt and strain not fully recorded

- The PR's Design Plan v2 section says all 79 rules keep prose conditions as marked debt; the
  registry note does not record that debt (rule-shape.md: recorded "as marked debt under Marked
  gaps"). The applicationGate treatment of s. 55(3.1) (an exemption-switch carried as a gate
  with subjectTo -> 55(2) and notwithstanding -> 55(3)(b) while the words name "subsection
  55(3)") is a judgment the golden case made differently (finding 5) and the "strained" section
  does not call it strain.

## What was checked and found sound

- Mechanical layer at both 795d10a and c732b39: block checker passes; `lake env lean` exits 0
  on the slice, the properties file and the boundary suite; `check_golden.py --committed-only`
  PASSED; `check_counts.py` PASSED; `check_design_rules.py` 9 warnings, all pre-existing on
  main; results JSON and slice regenerate byte-identically; boundary suite regenerates
  byte-identically; comparators and accounting runs reproduce (1 flag; 14 flags).
- Claim issue #146 (read with `gh issue view`): Steward's "approved whole" decision and the
  statement hash stmt-4e9afa92 are on the record as the PR and registry say.
- Verdict tallies in verdict_01.json recount exactly: 30 findings, 24 rules, 8 errors, by field
  statement 5 / overrides 13 / defLinks 6 / french 5 / quote 1; verdict_02.json: 32 rules,
  27 right, 7 new findings on 5 rules. FIX_CYCLE.md's tables match them.
- Law spot-check against src-data/laws-lois-xml/eng/acts/I-3.3.xml (and fra/lois/I-3.3.xml for
  the bilingual notes), rule by rule: ITA-55-2 (carve-out, three deemings, notwithstanding
  words), ITA-55-2.1 (paras (a) to (c) conjunctive, (b)(i)/(ii)(A)/(B), safe-income words),
  ITA-55-2.2 (greater of PUC increase and FMV), ITA-55-2.3-A/B, ITA-55-2.4, ITA-55-2.5,
  ITA-55-3-A (subparas (i) to (v) including "any combination of shares of the capital stock and
  debt", "more than 10%"), ITA-55-3-B, ITA-55-3.01-A to -H, ITA-55-3.1-B ((i)(A)(I)/(II)
  "10% or more", (B), (C), (ii), (iii)(A) to (D)), ITA-55-3.1-C/-D, ITA-55-3.2-A to -H,
  ITA-55-3.3, ITA-55-3.4, ITA-55-3.5, ITA-55-4, ITA-55-5-A to -F (V = 1/2 of A, W = 1/3 of B;
  X = A, Y = 1/3 of B; clause (C) nil), ITA-55-6, ITA-55-1-DIST/PEX/PRED/QP/SIDT/SCLASS/SCORP/
  SWOC, ITA-54-ET (A(a), A(b)(i) to (iii), B lesser-of, 38.1(a) carve-out), ITA-54-FTSCP,
  ITA-54-FSD, ITA-54-SP, ITA-54.2: statements, conditions and formulas match the enacted text.
  The s. 257 floor on ITA-54-ET is right (algebraic formula, no "if any"; error pattern 22).
- Bilingual notes verified in the French XML: s. 55(6)(b)(ii) "compte tenu ni de son alinéa a)
  ni de son sous-alinéa b)(ii)" against société déterminée b) "la division b)(ii)(A)", with the
  French permitted-exchange clauses b)(ii)(A)/(B); s. 55(3.4) "et de toute autre société" and
  its overlap with the s. 55(3.3) replaced passage; s. 54 bien déterminé d) "une option sur une
  telle option"; exemption threshold A(b)(iii) "valeur marchande".
- Golden fact patterns recomputed by hand from the statute words: F1 (s. 55(5)(f): lesser(100000,
  30000) = 30000; excess(100000, 30000) = 70000; variant 100000 and 0); F3 (s. 55(5)(b)(ii):
  (80000 - 40000) - (20000 - 10000) = 30000; (iv): 1/2 x 9000 = 4500, V + W = 1/2 x 2000 +
  1/3 x 1200 = 1400, 4500 - 1400 = 3100; variant (C) nil: 4500); F5 (s. 54: 50000 + 0 -
  lesser(20000, 50000) = 30000). All agree with the encoded theorems. F3's inputs do
  discriminate the 1/2 and 1/3 coefficients and the argument order of each excess.
- Properties file: every theorem is proved (no sorry, no native_decide anywhere in the three
  files); the limits L1 to L5 are stated truthfully.
- Not checked: `lake build CaLaw` (forbidden for this audit); the PR body's "74 jobs" claim is
  taken from the commit messages; the fourth reading's content beyond the diff in c732b39.
