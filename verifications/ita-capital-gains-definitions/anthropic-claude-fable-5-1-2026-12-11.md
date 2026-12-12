# Verification run: ita-capital-gains-definitions, Anthropic Claude Fable 5.1, 2026-12-11

- **Block:** ita-capital-gains-definitions (Capital gains: remaining definitions, s. 54.2 and s. 55), 79 rules, on branch rules/ita-capital-gains-definitions at commit e2a8d95 (not yet on main).
- **Run:** lawyer agent, independent verification run over the finished block, blind to every earlier run's reasoning until the verdicts below were written.
- **Model family and version:** Anthropic Claude, Claude Fable 5.1 (claude-fable-5-1).
- **Drafter's family (registry):** Anthropic Claude (Claude Opus 5.5). **This judge is of the drafter's family**, so the run is filed as a **second reading (Layer 3), not a cross-family judging**. The Layer 4 waiver recorded in the registry stands; this run does not lift it.
- **Source version:** Income Tax Act (I-3.3), Justice Canada XML snapshot 855cdfc (Laws Site Update 2026-11-16), lims:pit-date 2026-06-18, lims:current-date 2026-10-29, English (eng/acts/I-3.3.xml) and French (fra/lois/I-3.3.xml). Pinned and checked against the block's recorded version before judging; they match.
- **Scope:** 79 of 79 rules, eight fields each (kind, actor, statement, conditions, amounts, formula, overrides, defLinks): 632 field verdicts; bilingual pass on every rule; gap calls and escalations recorded. Raw verdicts: `anthropic-claude-fable-5-1-2026-12-11.json` beside this file.
- **Packet:** assembled per rule by the judge from the rules file and its data/notes file (including the GOLDEN and INTERACTIONS lists), the ss. 54, 54.2, 55 and 248(1) texts extracted from both XML files, docs/error-patterns.md, docs/rule-shape.md, docs/design-plan.md (the block was claimed 2026-12-11, after the v2 rules; prose conditions are recorded as marked debt in the registry, as rule 2 requires) and the registry entry. Packet-only authority: no case law, guidance or memory was used.

## Mechanical layer (run by the judge, recorded verbatim)

| Check | Result |
|---|---|
| `lake env lean CaLaw/Rules/CapitalGainsDefinitions.lean` | exit 0, no output |
| `python tools/rules_ita-capital-gains-definitions.py` | 79 rules (71 definitions), 90 override edges (29 resolved inside the block, 61 marked unencoded), 13 combination theorems; definition links into ita-capital-gains-core: 10; all quote, override-words and section checks pass |
| `python tools/check_golden.py --committed-only` | GOLDEN CHECK PASSED (committed-only) |
| `python tools/check_counts.py` | COUNTS CHECK PASSED |
| `lake env lean tests/boundary/BoundaryCapitalGainsDefinitions.lean` | exit 0 |
| `lake env lean CaLaw/Rules/CapitalGainsDefinitionsProperties.lean` | exit 0 |
| accounting | not re-run (no accounting vars file for this block in tools/); the recorded artifact exists in verifications/ and was not opened before the verdicts were written |
| golden fact patterns by hand | F1 to F5, P1 to P3 and the three interaction theorems recomputed from the statutory text; all agree with the encoded expectations |

## Field totals

| Field | ok | wrong | missing | contestable |
|---|---|---|---|---|
| kind | 79 | 0 | 0 | 0 |
| actor | 79 | 0 | 0 | 0 |
| statement | 79 | 0 | 0 | 0 |
| conditions | 79 | 0 | 0 | 0 |
| amounts | 79 | 0 | 0 | 0 |
| formula | 79 | 0 | 0 | 0 |
| overrides | 79 | 0 | 0 | 0 |
| defLinks | 78 | 0 | 1 | 0 |
| **total** | **631** | **0** | **1** | **0** |

**Rules right on every field: 78 of 79.** No error found. No field is wrong or contestable.

## Findings (one line each)

1. **ITA-55-3.2-A, defLinks, missing (minor, error pattern 17).** The quote reads “a specified shareholder of a transferee corporation or of a distributing corporation”; both terms are introduced for the section by the definition “distribution” (“referred to in this section as the “distributing corporation”” / “each of which is referred to in this section as a “transferee corporation””), and the sibling rules ITA-55-3.2-C and ITA-55-3.2-H link ITA-55-1-DIST for the same terms. The link is absent here. Fix: add ITA-55-1-DIST to defLinks.

## Escalations (to Layer 6 adjudication)

Three genuine two-readings cases, each a bilingual divergence the drafter recorded in the rule as “not resolved” and which no run has adjudicated. The rules carry both readings, which is the right end state pending adjudication; the field verdicts are therefore ok.

1. **ITA-54-SP, “specified property” para. (d).** A: EN “an option to acquire specified property of the taxpayer” (recursive; the optioned property must be capital property of the taxpayer). B: FR « une option portant sur l’acquisition d’un bien visé aux alinéas a), b) ou c) ou une option sur une telle option » (two levels; no capital-property requirement on the optioned property). Turns on whether an option on a share held otherwise than as capital property, or a third-level option, is specified property.
2. **ITA-55-3.4 with ITA-55-3.3.** A: EN s. 55(3.4) changes only “not less than 10% of the issued shares of any class of the capital stock of the corporation”, leaving “or of any other corporation that is related to the corporation” (narrowed by s. 55(3.3) where both apply) in place; the test stays disjunctive and the two read-as rules stack. B: FR s. 55(3.4) replaces a longer passage with one ending « et de toute autre société qui est liée à cette société », and the replaced passage contains the words s. 55(3.3) replaces, so in French the connector becomes « et » and the two rules collide where both apply. Turns on whether a holder of 10% of a related corporation's shares is a specified shareholder for “qualified person” and s. 55(3.1)(b), and on the operative French wording where both subsections apply.
3. **ITA-55-6 para. (b)(ii).** A: EN “read without reference to paragraph (a) and subparagraph (b)(ii) of that definition” removes only the ownership alternative of “permitted exchange”, so the (b)(iii) value test still applies. B: FR « compte tenu ni de son alinéa a) ni de son sous-alinéa b)(ii) » removes the French sous-alinéa b)(ii), which holds both alternatives as clauses (A) and (B), leaving only b)(i). Turns on whether a reorganization share is deemed listed when the exchange fails the value test; the French is wider. The French “specified corporation” b) (« la division b)(ii)(A) » only) supports the English as the intended meaning, but that is context, not a shared-meaning determination.

The other recorded divergences were re-verified against the French text and need no escalation: ITA-55-1-PRED (« des actions » without « l’ensemble »: the narrower EN “all the shares” is the shared meaning and the conditions carry it); ITA-55-1-SIDT (no « immédiatement »: EN narrower, carried); ITA-54-ET A(b)(iii) (« valeur marchande »: read as fair market value); ITA-248-COSTAMT (no « expressément »: EN narrower, carried); ITA-55-2(b) (« inclus dans le produit de disposition »: same effect); ITA-55-3.2-A (« avec les adaptations nécessaires »: no effect on any field); ITA-55-5-E-III (« ne sont réputées être liées entre elles que si »: converges in the determinations para. (e) governs); ITA-248-REGCHAR (b); ITA-248-TCP (d) and (e); ITA-55-1-QP (e); ITA-54.2 (« exploitait activement »: EN defined term narrower, carried by the link); the French numbering of “permitted exchange” and “specified corporation” (b). No unrecorded material divergence was found; immaterial wording differences noted in the raw file (ITA-55-1-PEX (b) « une attribution », ITA-55-4's single combined deeming sentence, ITA-55-5-E-II's relative clause) do not change any field.

## Gap calls (39, recorded per rule in the raw file; aggregated)

Definitions by cross-reference not encoded: s. 89(1) (taxable dividend, paid-up capital, private and public corporation, capital dividend account para. (h)); s. 95(1) (foreign affiliate); s. 66(15) (flow-through share); s. 108(1) (capital interest); s. 125(7) (specified investment business, personal services business); s. 149.1(1) (charitable organization, private and public foundation); s. 110.6(1) (qualified small business corporation share, family farm or fishing corporation share); s. 248(1) and 108(2) (graduated rate estate, unit trust, mutual fund corporation and trust, Canadian resource and timber resource property); Division D of Part I; Income Tax Regulations s. 5905(5.5) and (5.6). Provisions outside the closure named in conditions or edges: ss. 251 (related, arm's length, 251(3), 251(5)(b)), 256 (control), 248(10) (series), 248(5) (substituted property), 84(2) and (3), 87(11), 88(1), 93, 112, 113, 116(6), 138(6), 186 (Part IV), 14(1)(b), 20(4.2), (4.3), 37.1, 66(18), 66.3(3), 53(1)(e)(vii.1), 53(2)(c)(ii)(C) and (D), 38.1(a), 262 designations, para. 20(1)(gg) of the 1952 Act. Case-law and corporate-law terms: fair market value, “equal to or approximates”, significant, purpose, one of the main purposes, reorganization, ordinary course of business, all or substantially all, identical property (no general definition), statutory right of dissent.

## Guidance notes

None: no field was read from practice knowledge; every verdict rests on the packet text.

## Disagreements with earlier runs

Earlier runs' raw verdicts (second-reading-verdict-01, -02, -04, -05, -06, the run record and the adversarial review) were read only after the verdicts above were written.

1. **ITA-55-3.2-A defLinks.** Runs 5 and 6 marked it ok; this run marks it missing (no link to ITA-55-1-DIST for “transferee corporation” and “distributing corporation”, which the sibling rules 3.2-C and 3.2-H link). New finding, not raised by any earlier run.
2. **Items earlier readers marked contestable or missing that the drafter did not sustain, where this run sides with the drafter and marks the field ok:** run 5's as-if edges on ITA-55-1-PEX para. (a) and ITA-55-1-QP para. (d) (counterfactual facts, not overrides); run 5's exception edges for the in-text carve-outs of ITA-55-3.01-E, ITA-55-5-E-I and ITA-55-3.2-C (rule-shape places carve-outs written inside the provision's own text in conditions; ITA-55-5-E-III differs because its unless clause names encoded provisions); run 6's edges for the s. 13(7) read-as and read-without inside “cost amount” para. (a) (the paragraph is not encoded and the statement names it); run 6's notwithstanding target on ITA-55-3.1-A to -D (target 55(3)(b) with words “Notwithstanding subsection 55(3)”: the override operates on para. (b), the only exclusion s. 55(3.1) reverses, and the note records it); run 4's ITA-248-STOCKDIV link to ITA-248-DIVIDEND (the text disregards that definition), ITA-248-TIEC exception edge (the definition's own floor), ITA-248-AMOUNT typed formula (prose summary of a multi-case definition; the typed greater-of lives in ITA-55-2.2) and ITA-55-5-E-IV conditions (a bare read-without).
3. **Disposition of the recorded bilingual divergences.** Earlier runs asked that they be recorded in the rules and stopped there; this run escalates three of them (ITA-54-SP (d), ITA-55-3.4 with (3.3), ITA-55-6 (b)(ii)) to Layer 6, because each is a genuine two-readings case with a result that turns on it and none has been adjudicated. This is a difference in disposition, not in any field verdict: the rules record both readings and are judged ok.
4. Every item earlier runs sustained and the drafter applied (fix cycles 1 to 6) was re-judged on the fixed text and found right; no fix is disputed.

## Not checked

case law; guidance divergence; provisions outside the closure (the named gaps above were not read); versions after the pinned date. The French version **was** checked for every rule.

## Bottom line

The block as it stands at e2a8d95 encodes ss. 54 (remaining definitions), 54.2, 55 and the 20 s. 248(1) entries faithfully to both official texts: 631 of 632 fields ok, one minor missing definition link (ITA-55-3.2-A to ITA-55-1-DIST), no wrong or contestable field, three bilingual escalations for adjudication, all mechanical layers clean. Because this judge is of the drafter's model family, the run is a same-family second reading and cannot by itself supply the Layer 4 cross-family judging the registry records as waived.
