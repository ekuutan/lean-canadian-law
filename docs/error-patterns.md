# The error-pattern library

The distilled record of every way this project's encodings have
actually been wrong, kept as a checklist. The falsifier agent
(Layer 5) is briefed with this file; the accounting tool
(tools/accounting.py) mechanizes the patterns that have a
mechanical form; the second reading works through the rest.

**Standing rule: every new verified finding, from any source
(audit, second reading, cross-family judge, outside reader),
becomes a new entry in this file before its unit closes.** Each
human or audit discovery is purchased once and then runs free.

Each entry: what the pattern is, one real instance with its
citation, and the mechanical check that catches it where one
exists.

## Structural layer patterns (from CORRECTIONS.md and the model audit)

### 1. Reprint blocks charged to the host Act

Blocks that reprint another Act's provisions (Related Provisions,
Amendments Not in Force) were read as the host Act's own text, so
their references were charged to the host. Instance: Employment
Insurance Act, schedule 8, section 226 pointing at section 224 is
S.C. 2009, c. 2, s. 226(2) pointing at its own s. 224; it was
published as a dangling reference of the Employment Insurance Act.
Check: block-aware attribution in the generator, with golden
corpus cases per block type (CHARTER.md verification standard).

### 2. Combined and ranged labels compared as strings

A label naming two or more sections was compared whole between
the languages. Instance: "154 and 155" (English) against "154 et
155" (French) produced two false "section only in one language"
rows; 819 of the 948 English-only rows in the first publication
were this one pattern. Check: labels are split into the
designations they name before any cross-language comparison;
a golden case carries a combined label with an expected
divergence count of zero.

### 3. Adapted "as read" texts counted as host sections

Sections presented inside ReadAsText and AmendedText elements
(an adapted or amended form of a section) were counted as the
host Act's own sections and collided with the real ones.
Instance: Employment Insurance Act ss. 153.1301 to 153.1309
present ss. 44, 50, 112 and others "as read" for the emergency
benefit; the fix removed 98 false duplicate designations.
Check: ReadAsText and AmendedText content is classed as block
sections, never as host sections.

### 4. Definitions in a section's own text missed

A term counted as defined only inside a Definition element.
Instance: Employment Insurance Act s. 58 defines "insured
participant" in its own words, its term element sitting directly
in the section text; the first model published the term as
undefined in its own Act, one of 2,077 false definition faults
from this pattern. Check: term harvesting reads DefinedTermEn
elements wherever they sit, including directly in section text.

### 5. French definition terms read from the English element

The French files' definition lists were read from the English
term element, so a French file's own French definitions were
invisible to the check. Check: each language's terms are read
from that language's term element.

### 6. Annexed texts charged to the host instrument

Treaties annexed to the orders that bring them into force were
charged to the host order (1,942 references). Check: quoted and
annexed text is classed separately (results/quoted-refs.csv).

### 7. Combined reference targets compared whole

A reference target naming two designations was checked as one
string. Instance: "317(1) and (2)" was checked as a single
target. Check: targets are split into the designations they
name, including "or" forms, before resolution.

### 8. Numbering restarts at Parts inside a schedule

Section identity was (schedule, label) with no Part component,
so Parts inside one schedule that restart numbering collided.
Instance: the Radiation Emitting Devices Regulations bind a
dozen product regulations into one schedule, each Part starting
at section 1. Check: section identity carries its Part.

### 9. References re-attributed on a naming in the wrong provision

An internal-tagged reference sometimes belongs to another Act
that the citing provision itself names; an early fix attributed
on a naming anywhere in the enclosing section. Instance: two
French references in the Marine Personnel Regulations, s. 332,
were sent to the Canada Labour Code by a section-level naming,
when their own provision's "la Loi" is a defined term for the
Canada Shipping Act, 2001. Check: attribution only on a naming
in the reference's own provision, or in a provision the citing
provision points back to; the split is published as a heuristic
with its margin (host count an upper bound, cross count a floor).

### 10. References in marginal notes counted as enacted text

References sitting in marginal notes, headings, and forms were
counted as ordinary references of the enacted text. Instance:
231 of the 5,631 definition faults sit in marginal notes, which
are not part of the enacted text (Interpretation Act, s. 14).
Check: every reference records the element it sits in, and the
fault files carry the context as a column.

### 11. Repealed placeholders resolved as live targets

References resolving only to a repealed placeholder (a section
whose whole text is a repeal note) were counted as resolving.
Instance: 149 references resolve only to placeholders, of the
38,739 placeholders in the corpus. Check: tombstones are their
own class in the headline counts and in fault reporting.

### 12. Tagging differences counted as language divergences

One version tags a reference and the other prints it untagged;
the row was published as an English/French divergence.
Instance: 1,232 of the first publication's divergence rows were
this pattern. Check: tagging gaps are filed separately
(results/tagging-gaps.csv) and never counted as divergences.

## Rules layer patterns (from the F6 pilot)

### 13. A gate encoded as an exemption

A provision that fixes when another rule applies at all was
encoded as an exemption, inventing an exempt class that does not
exist. Instance: the GAAR application gate, Income Tax Act
s. 245(4), in the pilot's first pass; caught on second reading.
Check: no complete mechanical form. A provision whose text fixes
the application of another provision must be kind
applicationGate; the second reading checks kind against text
first, before any other field.

### 14. A saving encoded as a condition

A provision that preserves a right or power from another rule's
effect was encoded as a condition of the rule it saves from.
Instance: the pilot's first pass; caught on second reading.
Check: no complete mechanical form. Trigger accounting (Layer 1)
confirms the saving's edge exists; the kind call is the second
reading's.

### 15. A second deeming in one provision missed

A provision with two deeming sentences carried one deeming edge.
Instance: Income Tax Act s. 104(2) in the pilot; the second
deeming was found on second reading. Check: trigger accounting
counts deeming occurrences in the provision text against
deeming edges (Layer 1, T1 family).

## Rules layer patterns (from stage 1, Canada Workers Benefit)

### 16. The dropped formula floor

A benefit formula whose statute deems paid "the amount, if any"
was drafted as a bare subtraction, which can go negative.
Instance: all five benefit formulas of Income Tax Act
ss. 122.7(2) and (3) in the stage 1 draft; every number, rate,
and threshold was right, and the missing words were the law.
Check: Layer 1 floor accounting (T4 in tools/accounting.py):
where the floor words appear, a formula whose top operation is
a bare subtraction is flagged. The lawyer agent's step 4
(operative-phrase accounting) is the reading-level form.

### 17. Dropped definition links

A rule used a defined term, or a quantity another provision
deems, without linking the definition. Instance: 10 of stage 1's
17 defects; six were the one link to the s. 122.72(4)
specified-months definition, repeated across s. 122.72, and
three rules missed both s. 122.7(1.3) deeming rules for the
spouse-adjusted net income their formulas consume. Check:
Layer 1 definition-closure accounting (D1 and D3 in
tools/accounting.py).

### 18. Missing override edges

A provision that replaces or displaces another provision's
amounts carried no edge. Instance: s. 122.71 (replaces the
s. 122.7(2) and (3) amounts where a provincial agreement is in
force) and s. 122.72(5) (displaces eligibility under
s. 122.72(1)), both with empty override lists in the draft.
Check: Layer 1 replacement and displacement accounting (T2 and
T3 in tools/accounting.py).

### 19. A surplus definition link

The mirror of pattern 17: a link to a definition the rule does
not use. Instance: the stage 1 re-read found the s. 122.7(3)(c)
rule's link to the eligible-dependant definition unused (that
branch turns on the spouse's disability deduction, not on a
dependant) and removed it. Check: no mechanical form. The
accounting tool flags missing links, not surplus ones; on the
fixed rules it flags the (3)(c) rule's missing eligible-dependant
link as a false positive, which is this limit seen from the
other side: inside one shared provision text, a machine cannot
attribute a mention to the branch that uses it. The re-reading
is the check.

### 20. A flipped comparator in a typed formula

A cap encoded with the wrong direction: the formula takes the
greater of the cap and the computed amount where the text
takes the lesser, so the benefit grows past its ceiling
instead of stopping at it. Instance: seeded, not live. In the
2026-12-09 seeded-defect run (tests/seeded/), the s. 122.7(2)
single rule's 1,395 cap was encoded with `greater` in place of
`lesser`, in both the rule data and the Lean slice copy.
Check: comparator accounting (tools/comparators.py), which
reads the comparator phrase attached to each amount in the
official text, English and French, and compares it with the
formula; and the generated boundary suite (13 of its theorems
fail on the seeded copy). Number accounting does not catch
this class: every number is present and correct, only the
direction is wrong.

### 21. A threshold corrupted inside the formula only

The formula's literal threshold diverges from the text while
the rule's amounts list still carries the correct number, so
text-to-encoding number checks pass over a wrong computation.
Two seeded instances, 2026-12-09, both on the s. 122.7(2)
single rule: an off-by-one shift (the phase-out threshold
22,944 encoded as 22,945 in the formula), and a units slip
(the phase-in threshold 3,000 encoded as 300,000, a factor of
100). Check: comparator accounting, which reads the formula's
own literals against the text's amounts, catches both; the
generated boundary suite catches both (1 and 4 failing
theorems). Number accounting misses both, for two distinct
reasons worth remembering: it checks the text against the
amounts list, not against the formula's literals, and its
reverse check groups rules by shared provision text, so a
sibling rule carrying the correct number masks the corrupted
one. A number check that never reads the formula is not a
check of the computation.

### 22. Algebraic formulas missing the general statutory nil floor (ITA s. 257)

An algebraic formula lacking an express `"positive or negative"`
(`"positif ou négatif"`) carve-out was encoded with unfloored
`Expr.sub` instead of `Expr.excess`, omitting the general nil
floor imposed by Income Tax Act s. 257 (and comparable general
statutory floor provisions such as Excise Tax Act s. 125).
Unlike Pattern 16, these provisions write `"the amount determined
by the formula ..."` without `"the amount, if any"` in the local
subsection, so Layer 1 floor accounting (`T4` in
`tools/accounting.py`) and checks that look only for local
floor phrases miss them. Instance: eight formula rules in
`ita-registered-plans` (`ITA-146-8.92`, `ITA-146.3-6.3`,
`ITA-146.2-9-C`, `ITA-146.6-5`, `ITA-146.6-12`, `ITA-204.2-1.2`,
`ITA-207.01-1-EFA-A` outer and inner `D(ii)`, and
`ITA-207.01-1-TPIB`; finding #223), where `ITA-207.01-1-EFA-A`
evaluated to `-8,000` at all-zero inputs in
`tests/boundary/BoundaryRegisteredPlans.lean`. Check: audit all
`Expr.sub` nodes in typed formulas against the Act's general nil
floor section and verify at zero/small inputs in the boundary
suite (`tools/boundary.py`).
### 23. A statement narrows a statutory condition beyond the enacted text

A rule's `statement` paraphrases a statutory condition by
substituting a narrower qualifying phrase than both the rule's
own `conditions` list and the official English and French texts,
silently excluding real cases that satisfy the provision.
Instance: Income Tax Act s. 146(8.1)(a)(ii) (`ITA-146-8.1` in
`ita-registered-plans`, Finding #274, fixed in PR #287), where
`statement` restricted estate property-rights orders or
agreements to `"on marriage or common-law partnership breakdown"`
while `conditions[1]` and the statute cover rights `"in respect
of property as a result of marriage or common-law partnership"` /
`"relatif aux droits d’un époux ou conjoint de fait relativement
aux biens découlant du mariage ou de l’union de fait"` (for
example, surviving-spouse property elections on death without
breakdown). Check: no complete mechanical form. Trigger and
comparator accounting pass because the rule's edges, links, and
`conditions` already match the statute; only a second reading
comparing `statement` against both `conditions` and the bilingual
enacted text catches the paraphrase narrowing.
## Rules layer patterns (from bilingual judging and the finding protocol)

### 24. Silent single-language encoding of a disjoint bilingual divergence

A rule follows only one official language version where the English and
French statutory texts designate irreconcilable, disjoint categories
with no shared meaning under *R. v. Daoust*, without recording the
conflict or the contextual basis for provisionally encoding one text.
Instance: `ITA-207.01-8` (`s. 207.01(8)(c)`) and `ITA-207.01-12`
(`s. 207.01(12)(d)`) in `ita-registered-plans` (Finding #275,
`fix-ita-207-01-bilingual`), where the English Income Tax Act
(`I-3.3.xml`, `lims:pit-date 2026-06-18`) names `"a RRIF or RRSP"` and
the official French text names `"un REEE ou un REEI"` (RESP or RDSP —
disjoint registered plan types), while both rules initially carried
only `"RRIF or RRSP"` with zero mention of the French text. Check:
Step 7 of `docs/lawyer-agent.md` (*R. v. Daoust* bilingual pass)
comparing English and French plan types, actors, cross-references,
dates, and comparators/directions, paired with targeted XML
cross-checks; any irreconcilable divergence must be flagged for
adjudication and explicitly recorded in `statement` and the affected
`conditions` with the Step 2 statutory context (here, `s. 207.05(4)`
agrees across both EN `"RRIF or RRSP"` and FR `"FERR ou un REER"`).
### 25. An adjacent subsection mis-cited in a prose cross-reference

A rule's `statement` (or named-gap parenthetical) cites an
adjacent subsection rather than the subsection that actually
enacts the referenced rule, typically when consecutive
subsections govern the same mechanism and the cited neighbour is
left unencoded. Instance: Employment Insurance Act `s. 23.1(8)`
(`EIA-23.1-8` in `ei-special-benefits`, Finding #271, PR #283):
the statement parenthetically cited `s. 23.1(8.1)` for dividing
weeks per prescribed rules when claimants cannot agree, when
`s. 23.1(8.1)` ("Maximum number of weeks that can be divided" /
"Nombre maximal de semaines pouvant être partagées") only states
the 26-week combined ceiling across `s. 23.1` and `s. 152.06`,
and `s. 23.1(9)` ("Failure to agree" / "Absence d’entente") is
the actual failure-to-agree division rule. Check: no mechanical
form. Layer 0–2 checks verify verbatim `quote` and
`overrides.words` substrings and encoded `overrides.target`
resolution, not parenthetical subsection citations inside prose
`statement` or `conditions` strings; the second reading must
verify every cited unencoded subsection number against both
official English and French statutory texts.
### 26. Statutory deductibility recast as actual claiming

A statement or typed formula variable replaces the statute's
legal eligibility test ("deductible" / "not deductible") with an
actual-claim test ("unclaimed" / "prior deductions"). Under tax
provisions that reduce future relief by amounts that were
*deductible* in earlier years—whether or not the taxpayer actually
claimed them—substituting "unclaimed" or "prior deducted" overstates
what remains available when an earlier deduction went unclaimed, and
a parenthetical gloss in the statement cannot cure misleading input
names in the formula AST. Instance: Income Tax Act s. 91(4)
(`ITA-91-4`, Finding #272), whose statement originally recast
`"not deductible under this subsection in any previous year"`
(`"qui n’était pas déductible ... au cours d’une année antérieure"`)
and `"deductible under this subsection in any of the 5 immediately
preceding taxation years"` (`"montants ... qui sont déductibles"`)
as `"unclaimed foreign accrual tax"` and `"prior s. 91(4)
deductions"`, and whose typed formula retained `unclaimedFat` and
`priorDeducted` until renamed on Gate 4 follow-up. Check: no
mechanical form. Formula checks read operators and literals rather
than variable names, and a prose gloss can mask the mismatch; the
second reading checks formula variable names, conditions, and
statements directly against both English and French texts.
### 27. A statutory exclusion dropped from a parallel branch

A parenthetical exclusion repeated across parallel branches of a
definition or multi-limb rule is preserved in the first branch and
dropped from a later parallel branch, silently widening the second
branch beyond both official texts. Instance: Income Tax Act
s. 146(1) `"earned income"` (`ITA-146-1-EI`, Finding #273, fixed in
PR #286). Inclusion `(a)` (resident employment/business/property
income) retained `"(other than an amount described in paragraph
12(1)(z))"` (`"sauf un montant visé à l’alinéa 12(1)z)"`), while
Inclusion `(c)` (non-resident Canadian employment/business income)
dropped the same `paragraph 12(1)(z)` carve-out, exposing amateur
athlete trust payments already included under Inclusion `(b.2)` to
double counting. Check: no complete mechanical form; section-level
accounting passes because the excluded citation already appears in
the earlier branch. Second-reading checks compare every parallel
branch (resident vs. non-resident, spouse vs. dependant, earlier vs.
later paragraph) individually against both official texts for
repeated parenthetical carve-outs (`"other than..."` / `"sauf..."`).

### 28. A summary drops a limiting qualifier

A rule's `statement` (or a condition) summarizes a provision but
drops a word or phrase that limits who, what or when the provision
reaches: a time index (`"at that time"`, `"at any time"`, `"at the
time of payment"`), a capacity (`"on behalf of"`), or a restriction
on which entity counts. The summary then reads wider than both
official texts. Unlike pattern 23 (a narrower paraphrase), this one
widens. Instance: Income Tax Act s. 55(3.1)(b)(ii)
(`ITA-55-3.1-B` in `ita-capital-gains-definitions`, second reading
run 8, fixed in fix cycle 8), where the statement read "control of
the distributing or a transferee corporation was acquired" for
`"control of a distributing corporation that made a distribution as
part of the series or of a transferee corporation in relation to
the distributing corporation"` (`"qui a effectué une attribution
dans le cadre de la série"`). Seven full-block readings had passed
it. The same block had more, found by runs 9 and 10 and a qualifier
sweep (s. 248(1) "specified shareholder" (b) to (e) and "amount",
s. 54 "exemption threshold", s. 55(1) "permitted redemption",
s. 248(1) "taxable Canadian property" (b) and (e), s. 55(3.1)(c)
and (d)). Check: partial mechanical form. A sweep counting a fixed
list of limiting phrases in the provision text against the summary
found seven of them
(`verifications/ita-capital-gains-definitions/qualifier-sweep-2026-12-12.md`),
but a backtest on two other blocks caught 1 of 15 later fixes, so
the phrase list does not generalise. Second readings compare every
qualifier in long multi-paragraph definitions against the summary,
paragraph by paragraph.

### 29. An assumption about an amount encoded as an override edge

A provision computes a quantity "on the assumption that" some
amount was or was not included or deductible, and the encoding
records the assumption as an `exception` edge against the provision
the amount comes from, as if that provision were displaced. It is
not: the provision still applies; only the computation assumes a
value. Instance: Income Tax Act s. 55(5)(c)(ii) (`ITA-55-5-C` in
`ita-capital-gains-definitions`, second reading run 9, fixed in fix
cycle 9), where an exception edge targeted s. 113 for `"any amount
deductible under section 113 and included in the corporation's
capital dividend account ... was not included in the corporation's
income"`. Fix: carry the assumption as a condition. A read-without
of a deduction (`"no amounts were deductible ... under section
37.1"`, subpara. (i)) remains an edge. Check: no mechanical form;
trigger accounting (T) is satisfied either way, because the
deeming edge covers "on the assumption that".
