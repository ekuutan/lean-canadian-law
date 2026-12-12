import CaLaw.Rules.CapitalGainsDefinitions
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CapitalGainsDefinitionsProperties: properties of
the s. 54 and s. 55 formulas, proved over the full input range

The combination claims made for this block's typed formulas,
each proved here for every input that is a genuine quantity
(an amount with a nonnegative value; no claim is made for
negative inputs, which the statute does not supply), using the
property layer in CaLaw.Rules.Properties:

1. The s. 54 exemption threshold is never negative, for any
   inputs (exemption_threshold_nonneg): the s. 257 floor the
   encoding carries as the formula's top-level excess.
2. The s. 55(5)(f) split. The subpara. (i) safe-income
   dividend never exceeds the taxable part
   (safe_part_le_taxable_part) or the safe income
   (safe_part_le_safe_income); the subpara. (ii) dividend is
   never negative (excess_part_nonneg) and, for nonnegative
   inputs, never exceeds the taxable part
   (excess_part_le_taxable_part). Safe income caps the part
   that escapes s. 55(2), whatever the dividend.
3. The s. 55(2.2) stock dividend amount is never less than
   either the paid-up capital increase or the fair market
   value of the shares issued (stock_dividend_ge_puc_increase,
   stock_dividend_ge_fmv): the read-as takes the greater, so
   a low paid-up capital increase cannot shrink the amount.
4. The s. 55(2.3) stock dividend split: the para. (a)
   separate dividend never exceeds safe income
   (stock_dividend_safe_part_le_safe_income), and the
   para. (b) reduced safe income is never negative for
   nonnegative inputs (safe_income_after_stock_dividend_nonneg):
   the deemed reduction cannot overdraw safe income.
5. The s. 55(5)(d) foreign affiliate income never exceeds the
   tax-free surplus balance or the fair market value of the
   affiliate's shares (affiliate_income_le_surplus,
   affiliate_income_le_share_value).
6. The s. 55(5)(b) income earned or realized is never
   negative where the subpara. (i) and (iii) amounts are
   nonnegative (non_private_income_nonneg): subparas. (ii),
   (iv) and (v) each carry the "amount, if any" floor.
7. The s. 55(1) distribution and permitted exchange targets
   are nonnegative for nonnegative inputs
   (distribution_share_nonneg, permitted_exchange_value_nonneg).

## Limits recorded

These are limits of the encoding, stated in writing as
docs/rule-shape.md requires; no rule was changed to hide them.

L1. Ratios B/C (s. 55(1) distribution and permitted exchange).
    The ratio is supplied to the formula as one exact amount,
    because the expression type has no division by a
    variable. The encoding cannot check that C is positive or
    that B does not exceed C; item 7 holds for every
    nonnegative ratio and does not depend on those facts.
    "Equal to or approximates" is a closeness test the
    formula does not state: the formula gives the pro rata
    target, not the tolerance.
L2. The s. 55(5)(f) parts add back to the taxable part
    (safe-income part plus excess part equals the taxable part,
    for nonnegative inputs). Not proved over the full range
    here: it needs an exact-equality lemma for
    min(t, s) + max(0, t - min(t, s)) that the property layer
    does not carry. The claim is checked by `decide` at the
    golden point in the slice
    (combo_safe_and_excess_parts_sum_to_taxable_part, F1); that
    evidence is sampled, one point.
L3. The s. 55(2.5) deemed value of the share is never less
    than the dividend's fair market value or the share's own.
    Not proved over the full range here (it needs a
    monotonicity lemma for a sum with a nonnegative excess
    that the property layer does not carry); checked by
    `decide` at one point in the slice
    (combo_adjusted_share_value_lifts_to_dividend). Sampled.
L4. B in the exemption threshold, and the s. 55(5)(b) inputs.
    B is a total over earlier times of lesser-of amounts, and
    is supplied as one variable: the expression type has no
    sum over a set, so nothing here checks the lesser-of
    inside B. The s. 55(5)(b) clause (C) nil case is carried by
    the environment (the s. 20(4.2) values supplied as zero),
    not by the formula.
L5. The boundary generator (tools/boundary.py) discriminates
    comparators only against literal thresholds. Every
    comparator in this block compares two variables, so the
    generated suite exercises each formula at the all-zero and
    all-rich environments only and discriminates no comparator
    flip. The flips are covered instead by items 2 to 5 above
    (each fixes the direction of a lesser-of or greater-of over
    the full range) and by the golden cases F1 and F2, whose
    variants sit on both sides of each comparison.

Every claim in items 1 to 7 is proved over the full input
range stated.

The claims are about the encoded formulas, not legal
conclusions.
-/

namespace CaLaw.Rules

open CaLaw.Rules.CapitalGainsDefinitions

/-- A sum of nonnegative amounts is nonnegative. -/
theorem cgd_add_nonneg {a b : Amount} (ha : ale (Amount.ofInt 0) a)
    (hb : ale (Amount.ofInt 0) b) :
    ale (Amount.ofInt 0) (amountAdd a b) := by
  have ha' : 0 ≤ a.num := ale_zero_iff.mp ha
  have hb' : 0 ≤ b.num := ale_zero_iff.mp hb
  show (0 : Int) * ((amountAdd a b).den : Int)
      ≤ (amountAdd a b).num * (1 : Int)
  simp only [amountAdd]
  have h1 := Int.mul_nonneg ha' (Int.natCast_nonneg b.den)
  have h2 := Int.mul_nonneg hb' (Int.natCast_nonneg a.den)
  omega

/-- The maximum is at least its left argument. -/
theorem cgd_max_ge_left {a b : Amount} : ale a (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [amountMax, if_pos h1]
    exact (le_iff a b).mp h1
  · rw [amountMax, if_neg h1]
    exact ale_refl a

/-- The maximum is at least its right argument. -/
theorem cgd_max_ge_right {a b : Amount} : ale b (amountMax a b) := by
  by_cases h1 : amountLe a b = true
  · rw [amountMax, if_pos h1]
    exact ale_refl b
  · rw [amountMax, if_neg h1]
    have h2 : ¬ ale a b := fun h => h1 ((le_iff a b).mpr h)
    have h3 := lt_of_not_ale h2
    show b.num * (a.den : Int) ≤ a.num * (b.den : Int)
    omega

/-! ## 1. Exemption threshold, s. 54 -/

/-- The exemption threshold is never negative: the s. 257
    floor carried as the formula's top-level excess. -/
theorem exemption_threshold_nonneg (c p b : Amount) :
    ale (Amount.ofInt 0) (exemptionThreshold c p b) :=
  excess_nonneg

/-! ## 2. The safe-income split, s. 55(5)(f) -/

theorem safe_part_le_taxable_part (t s : Amount) :
    ale (safeIncomeDividend t s) t :=
  min_le_left

theorem safe_part_le_safe_income (t s : Amount) :
    ale (safeIncomeDividend t s) s :=
  min_le_right

theorem excess_part_nonneg (t s : Amount) :
    ale (Amount.ofInt 0) (excessDividend t s) :=
  excess_nonneg

theorem excess_part_le_taxable_part (t s : Amount)
    (ht : ale (Amount.ofInt 0) t) (hs : ale (Amount.ofInt 0) s) :
    ale (excessDividend t s) t :=
  excess_le_left ht (min_nonneg ht hs)

/-! ## 3. The stock dividend amount, s. 55(2.2) -/

theorem stock_dividend_ge_puc_increase (p f : Amount) :
    ale p (stockDividendAmount p f) :=
  cgd_max_ge_left

theorem stock_dividend_ge_fmv (p f : Amount) :
    ale f (stockDividendAmount p f) :=
  cgd_max_ge_right

/-! ## 4. Stock dividends and safe income, s. 55(2.3) -/

theorem stock_dividend_safe_part_le_safe_income (a s : Amount) :
    ale (stockDividendSafePart a s) s :=
  min_le_right

theorem safe_income_after_stock_dividend_nonneg (a s : Amount) :
    ale (Amount.ofInt 0) (safeIncomeAfterStockDividend a s) :=
  sub_nonneg_of_le min_le_right

/-! ## 5. Foreign affiliate income, s. 55(5)(d) -/

theorem affiliate_income_le_surplus (t f : Amount) :
    ale (affiliateIncome t f) t :=
  min_le_left

theorem affiliate_income_le_share_value (t f : Amount) :
    ale (affiliateIncome t f) f :=
  min_le_right

/-! ## 6. Income earned or realized, s. 55(5)(b) -/

theorem non_private_income_nonneg
    (i cg tcg cl acl iii inc2000 a2000 b2000 incAfter aAfter bAfter : Amount)
    (hi : ale (Amount.ofInt 0) i) (hiii : ale (Amount.ofInt 0) iii) :
    ale (Amount.ofInt 0)
      (nonPrivateIncome i cg tcg cl acl iii inc2000 a2000 b2000 incAfter aAfter bAfter) :=
  cgd_add_nonneg hi
    (cgd_add_nonneg excess_nonneg
      (cgd_add_nonneg hiii (cgd_add_nonneg excess_nonneg excess_nonneg)))

/-! ## 7. The s. 55(1) pro rata targets -/

theorem distribution_share_nonneg (a r : Amount)
    (ha : ale (Amount.ofInt 0) a) (hr : ale (Amount.ofInt 0) r) :
    ale (Amount.ofInt 0) (distributionShare a r) :=
  mul_nonneg ha hr

theorem permitted_exchange_value_nonneg (a r dd : Amount)
    (ha : ale (Amount.ofInt 0) a) (hr : ale (Amount.ofInt 0) r)
    (hd : ale (Amount.ofInt 0) dd) :
    ale (Amount.ofInt 0) (permittedExchangeValue a r dd) :=
  cgd_add_nonneg (mul_nonneg ha hr) hd

end CaLaw.Rules
