# ita-capital-gains-definitions: golden cases, fixed before drafting

Claim issue #146. Written from the official XML text (eng/acts/I-3.3.xml)
before any rule is drafted (contributor-prompt step 5). The draft is
judged against these in the second reading; results go in the pull
request. They are not edited to fit the draft; a disagreement is
resolved against the statute text and recorded.

## Provision cases (kind, conditions, override edges)

### G1. 55(2): the deemed proceeds or gain

- Kind: definition (a deeming rule: it fixes what the dividend is
  treated as). Actor: "the Act".
- Conditions: subsection (2) applies to the dividend (the 55(2.1) gate);
  the dividend is a taxable dividend received by a dividend recipient;
  the portion subject to Part IV tax and not refunded on a dividend paid
  as part of the series is carved out.
- Edges: one `notwithstanding` edge, words "notwithstanding any other
  provision of this Act", target outside the slice (unencoded). Three
  `deeming` edges, one per paragraph: (a) not a dividend received by the
  recipient; (b) proceeds of disposition of the share redeemed, acquired
  or cancelled, where 84(2) or (3) applies, "except to the extent that
  the dividend is otherwise included in computing those proceeds"; (c)
  where (b) does not apply, a gain for the year from the disposition of
  a capital property. Pattern 15 check: three deemings, three edges.
- defLinks: taxable dividend, dividend, proceeds of disposition, capital
  property.

### G2. 55(2.1): when 55(2) applies

- Kind: applicationGate (fixes when 55(2) applies; it creates no exempt
  class, pattern 13). Actor: "the Act".
- Conditions, all three conjunctive: (a) the recipient, a corporation
  resident in Canada, is entitled to a deduction for the dividend under
  112(1), 112(2) or 138(6); (b) either (i) one of the purposes (for an
  84(3) dividend, one of the results) is a significant reduction in the
  capital gain that would have been realized on a disposition at fair
  market value of any share immediately before the dividend, or (ii) the
  dividend (not one on an 84(2)/(3) redemption) is on a share held as
  capital property and one of the purposes is (A) a significant
  reduction in the fair market value of any share or (B) a significant
  increase in the cost of property, measured by the cost-amount totals
  before and after; (c) the dividend exceeds the income earned or
  realized by any corporation after 1971 and before the safe-income
  determination time that could reasonably be considered to contribute
  to the capital gain on the share.
- Edges: the gate edge to 55(2), encoded, on the words "Subsection (2)
  applies to a taxable dividend".
- defLinks: taxable dividend, safe-income determination time, capital
  gain, capital property, cost amount.

### G3. 55(3): dividends taken out of 55(2)

- Kind: exemption (a real class of dividends is taken out of the 55(2)
  charge: related-party dividends under (a), butterfly dividends under
  (b)). Actor: "the Act".
- Conditions: (a) an 84(2)/(3) redemption dividend where, in the series,
  none of the five events in (a)(i) to (v) involving an unrelated person
  occurred; or (b) a dividend received in a reorganization in which a
  distributing corporation made a distribution and was wound up or had
  its shares held by each transferee corporation redeemed or cancelled
  (other than on a 51(1), 85(1) or 86(1) exchange), received on a
  permitted redemption or the winding-up.
- Edges: `exception` to 55(2), encoded, words "Subsection 55(2) does not
  apply".
- defLinks: distribution, permitted redemption, unrelated person.

### G4. 55(3.1): where 55(3)(b) does not apply

- Kind: applicationGate (it fixes when the 55(3)(b) exclusion applies).
  Actor: "the Act".
- Conditions: any one of (a) to (d) (property acquired in contemplation
  of a non-specified-corporation distribution otherwise than by the
  listed related-group routes; a sale or acquisition of control to an
  unrelated party in the series; a share of the distributing corporation
  acquired in contemplation by the listed persons; post-reorganization
  acquisitions by unrelated persons over the 10% fair market value
  thresholds in (c) or (d)).
- Edges: `notwithstanding` to 55(3), encoded, words "Notwithstanding
  subsection 55(3)"; and the gate edge to 55(3)(b) on "is not excluded
  from the application of subsection 55(2)". The target 55(3)(b) is
  encoded only if 55(3)(b) is its own rule.
- defLinks: distribution, specified corporation, qualified person,
  permitted acquisition, permitted exchange, permitted redemption,
  specified shareholder.

### G5. 55(5)(f): splitting a dividend into safe-income and excess parts

- Kind: definition (a deeming rule over amounts). Actor: "the Act".
- Conditions: a corporation has received a dividend, a portion of it a
  taxable dividend (the "taxable part"), as part of a transaction, event
  or series; 55(2.3) does not apply.
- Edges: `exception` to 55(2.3), encoded, words "unless subsection (2.3)
  applies"; two `deeming` edges, (i) and (ii).
- Formulas (typed): (i) lesser(taxablePart, safeIncome); (ii)
  excess(taxablePart, (i)), the "amount, if any" floor kept (pattern 16).
- defLinks: taxable dividend, safe-income determination time, capital
  gain.

### G6. 54 exemption threshold

- Kind: definition (a computed amount). Actor: "the Act".
- Formula (typed): A - B, with A and B the described totals carried as
  variables; the statute states A - B with no "if any" on the result,
  so no floor is added.
- Edges: none of the five kinds in its own text ("computed without
  reference to subsection 66.3(3)" and the "computed as if" clause in
  (b) are read-as adjustments of A, recorded as conditions, not edges).
- defLinks: flow-through share class of property, fresh-start date,
  flow-through share, adjusted cost base (gap if not re-encoded),
  capital gain.

## Worked fact patterns (hand-computed from the text)

### F1. 55(5)(f), dividend split (two variants)

A corporation receives a $100,000 dividend, all of it taxable (taxable
part = 100,000), as part of a series. Income earned or realized that
could reasonably be considered to contribute to the capital gain on the
share, after 1971 and before the safe-income determination time, is
$30,000. 55(2.3) does not apply.

- (i) separate taxable dividend = lesser(100,000, 30,000) = **30,000**
- (ii) separate taxable dividend = excess(100,000, 30,000) = **70,000**

Variant: safe income $150,000.

- (i) = lesser(100,000, 150,000) = **100,000**
- (ii) = excess(100,000, 100,000) = **0**

### F2. 55(2.2), the amount of a stock dividend (two variants)

A corporation pays a stock dividend; the paid-up capital increase is
$10; the fair market value of the shares issued is $500,000.
Under 55(2.2), paragraph (b) of "amount" reads as the greater of the
two: greater(10, 500,000) = **500,000** (under the unmodified 248(1)
reading, the amount would be the $10 paid-up capital increase).

Variant: paid-up capital increase $600,000, fair market value $500,000:
greater(600,000, 500,000) = **600,000**.

### F3. 55(5)(b)(ii) and (iv), income earned or realized

A resident, non-private corporation for the period has capital gains
$80,000, taxable capital gains $40,000, capital losses $20,000,
allowable capital losses $10,000.

- (ii) = excess(excess(80,000, 40,000), excess(20,000, 10,000))
  = excess(40,000, 10,000) = **30,000**

For a taxation year in the period ending after February 27, 2000 and
before October 18, 2000: 14(1)(b) inclusions total $9,000; the
corporation deducted under 20(4.2) with the value for A $2,000 and for B
$1,200 (last such year).

- (iv)(A) = 1/2 x 9,000 = 4,500
- (iv)(B) = V + W = 1/2 x 2,000 + 1/3 x 1,200 = 1,000 + 400 = 1,400
- (iv) = excess(4,500, 1,400) = **3,100**

Variant (iv)(C), no 20(4.2) deduction and no 20(4.3) loss: (B) is nil,
(iv) = excess(4,500, 0) = **4,500**.

### F4. 55(1) distribution, the pro rata amount

Immediately before the transfer, the distributing corporation owns cash
(one type of property) with fair market value A = 900,000; the
transferee corporation owns shares of the distributing corporation with
fair market value B = 300,000; all issued shares are worth C =
1,200,000. B/C = 1/4. The transferee must receive cash worth equal to
or approximately A x B/C = **225,000**.

### F5. 54 exemption threshold

A taxpayer acquired flow-through shares of a class issued after the
taxpayer's fresh-start date, cost (computed without 66.3(3)) $50,000
(paragraph (a) of A); no partnership interests (paragraph (b) of A is
0). A = 50,000. At one earlier time the taxpayer realized a $20,000
capital gain on property in the class, when the threshold immediately
before was $50,000: B = lesser(20,000, 50,000) = 20,000.
Threshold = 50,000 - 20,000 = **30,000**.
