# ita-capital-gains-definitions: definition closure and sizing

Block: ita-capital-gains-definitions (claim issue #146). Scope from
docs/rules-blocks.json: the s. 54 definitions not in
ita-capital-gains-core (exemption threshold, flow-through share class
of property, flow-through entity terms, specified property); s. 54.2;
s. 55 (dividend stripping and safe income).

Source: Justice Canada laws-lois-xml, eng/acts/I-3.3.xml and
fra/lois/I-3.3.xml, as fetched on 2026-12-10 (repo main bd97b0d).
Counted before any drafting. This is a counting and listing job, not
an encoding.

## Scope as read from the source

s. 54 carries 14 term entries. ita-capital-gains-core encodes 7
(adjusted cost base, capital property, listed personal property,
personal-use property, principal residence, proceeds of disposition,
superficial loss). Of the other 7 (one term, personal-use property,
appears twice in the element list):

| s. 54 term | Status | In this block |
|---|---|---|
| disposition | [Repealed, 2001, c. 17, s. 37] | no rule (tombstone) |
| eligible capital property | [Repealed, 2016, c. 12, s. 17] | no rule (tombstone) |
| exemption threshold | live; formula A - B | yes |
| flow-through share class of property | live | yes |
| fresh-start date | live (the "flow-through entity terms" of the scope) | yes |
| specified property | live | yes |

s. 54.2: one deeming sentence (shares deemed capital property).

s. 55: 18 subsections ((1), (2), (2.1)-(2.5), (3), (3.01), (3.02),
(3.1)-(3.5), (4), (5), (6)), 74 paragraphs, 59 subparagraphs, and 9
defined terms in 55(1).

## Sizing

| Part | Rules (estimate) |
|---|---|
| s. 54: 4 live terms | 4 |
| s. 54.2 | 1 |
| 55(1): 9 terms | 9 |
| 55(2), (2.1) to (2.5) | 8 |
| 55(3) chapeau, (3)(a), (3)(b) | 3 |
| 55(3.01)(a) to (h) | 8 |
| 55(3.02) | 1 |
| 55(3.1) and (a) to (d) | 5 |
| 55(3.2)(a) to (h) | 8 |
| 55(3.3), (3.4), (3.5), (4) | 4 |
| 55(5)(a) to (f) | 8 |
| 55(6) | 1 |
| Operative and in-block definition rules | about 60 |
| Closure definitions re-encoded in the slice (below) | about 30 |
| **Total** | **about 90** |

Correction to the claim's first estimate (about 55): that counted
operative rules only. The house practice (ita-capital-gains-core,
ita-dividends-integration, ita-seniors-families) re-encodes in the slice
the s. 248(1) and s. 89(1) definitions its rules link to, because
`def_links_resolve` checks links against the slice's own definition
rules. Doing the same here adds about 30 definition rules. Posted on
the claim issue as a sizing correction.

## Closure: terms defined inside the block (encoded, one rule each)

s. 54 (4): exemption threshold, flow-through share class of property,
fresh-start date, specified property.

55(1) (9): distribution, permitted acquisition, permitted exchange,
permitted redemption, qualified person, safe-income determination time,
specified class, specified corporation, specified wholly-owned
corporation.

55(3.01)(a) (1): unrelated person (for 55(3)(a)).

In-provision labels carried in the statements of the rules that set
them, not as separate rules: distributing corporation and transferee
corporation (55(1) distribution); acquiror (55(1) permitted exchange
(b) and specified corporation (b)); participant (permitted exchange
(b)); exchanged shares, new shares, amended shares (qualified person);
dividend recipient (55(2.1), 55(3)); dividend payer (55(3)(a)(iii)(A));
predecessor corporation (55(3.2)(b), 55(3.5)); vendor (55(3.1)(b)(i));
taxable part (55(5)(f)); reorganization share, old share, new share
(55(6)).

Deemed quantities inside the block: "income earned or realized" for a
non-private resident corporation (55(5)(b)), a private corporation
(55(5)(c)) and a foreign affiliate (55(5)(d)).

## Closure: terms defined outside the block

Re-encoded in the slice as definition rules (the rules link to them):

| Term | Defined in | Already encoded elsewhere |
|---|---|---|
| dividend | 248(1) | DIV-248-DIVIDEND |
| taxable dividend | 248(1) -> 89(1) | DIV-89-1-TAXABLE-DIV |
| stock dividend | 248(1) | no |
| amount | 248(1) (read as modified by 55(2.2)) | DIV-248-AMOUNT, SF-248-AMOUNT |
| capital gain | 248(1) -> 39(1) | ITA-248-CG, DIV-248-CAP-GAIN |
| taxable capital gain | 248(1) -> 38 | DIV-248-TCG |
| capital loss | 248(1) -> 39(1) | ITA-248-CL |
| allowable capital loss | 248(1) -> 38 | ITA-248-ACL |
| capital property | 54 | ITA-54-CP |
| proceeds of disposition | 54 | ITA-54-POD |
| public corporation | 248(1) -> 89(1) | DIV-89-1-PUB-CORP |
| private corporation | 248(1) -> 89(1) | DIV-89-1-PRIV-CORP |
| paid-up capital | 248(1) -> 89(1) | DIV-89-1-PUC |
| capital dividend account | 89(1) | DIV-89-1-CDA |
| specified shareholder | 248(1) (read as modified by 55(3.2)(a), (3.3), (3.4)) | no |
| subsidiary wholly-owned corporation | 248(1) | no |
| designated stock exchange | 248(1) | DIV-248-DSE |
| taxable Canadian property | 248(1) | no |
| foreign affiliate | 248(1) -> 95(1) | ITA-95-1-FA |
| non-resident | 248(1) | DIV-248-NONRES |
| taxable income earned in Canada | 248(1) -> 115 | DIV-248-TIEC |
| personal trust | 248(1) | no |
| capital interest | 248(1) -> 108(1) | no |
| registered charity | 248(1) | no |
| share | 248(1) | DIV-248-SHARE |
| shareholder | 248(1) | DIV-248-SHAREHOLDER |
| corporation | 248(1) | ITA-248-CORP |
| active business | 248(1) | DIV-248-ACTIVE-BUS |
| cost amount | 248(1) | no |
| flow-through share | 248(1) -> 66(15) | no |

The final list is fixed when the rules are drafted: a term goes in only
if a rule's defLinks uses it, and no surplus link is kept
(error-patterns.md pattern 19).

Named gaps, not encoded (meaning outside this block, or outside the
statute book):

- related persons, arm's length (s. 251; 55(5)(e)(iv) disapplies
  251(3) and 251(5)(b) for s. 55)
- control of a corporation (s. 256, case law; ITA-256-7 in ita-losses
  applies to s. 55)
- series of transactions or events (248(10), encoded as ITA-248-10 in
  ita-anti-avoidance)
- qualified small business corporation share; share of the capital
  stock of a family farm or fishing corporation (110.6(1))
- tax-free surplus balance (Income Tax Regulations 5905(5.5), (5.6))
- flow-through share agreement, principal-business corporation (66(15))
- identical property (no general definition; 248(12) deems identity)
- Part IV tax (s. 186), the s. 112(1), (2) and 138(6) deductions, the
  84(2) and (3) deemed dividends, the 51(1), 85(1), 86(1) exchanges,
  the 87(11) and 88(1) amalgamation and winding-up rules, 66(18),
  66.3(3), 53(1)(e)(vii.1), 53(2)(c)(ii)(C) and (D), 38.1(a), 14(1)(b),
  20(1)(gg) of the 1952 Act, 20(4.2), 20(4.3), 37.1, 113, 116(6), 93
- taxation year (s. 249)
- undefined in the statute (case law): fair market value, significant
  (reduction, increase), income earned or realized (safe income) beyond
  the 55(5) deemings, reorganization, directors' qualifying shares,
  statutory right of dissent, ordinary course of business, purpose
  ("one of the purposes", "one of the main purposes")

## Closure size

- In-block definitions: 14 (4 + 9 + 1), plus 3 deemed income
  quantities.
- Outside the block, re-encoded: about 30.
- Outside the block, named gaps: about 25 terms and cross-references.
- Total closure: about 70 terms. Sizing trigger (over 40) met; Steward
  decision requested on claim #146.

## Machinery

- No new kind needed: applicationGate (55(2.1), (2.4)) and saving exist.
- Typed formulas (Expr): exemption threshold (A - B); the 55(1)
  distribution and permitted exchange proportions (A x B/C, and
  (A x B/C) + D: Expr has no variable-by-variable division, so B/C is
  carried as one ratio variable, as ita-capital-gains-core does with
  `frac`); 55(2.2) greater of; 55(5)(b) totals and excesses with the
  1/2, 1/3 rates; 55(5)(d) lesser of; 55(5)(f) lesser of and excess.
  The comparator, boundary and properties layers apply.
