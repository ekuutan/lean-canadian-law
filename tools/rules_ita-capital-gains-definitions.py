#!/usr/bin/env python3
"""Rules layer: Income Tax Act (I-3.3), block ita-capital-gains-definitions:
Capital gains: remaining definitions, s. 54.2 and s. 55.

Registry scope: the s. 54 definitions not in ita-capital-gains-core
(exemption threshold, flow-through share class of property, the
flow-through entity term fresh-start date, specified property);
s. 54.2; s. 55 (dividend stripping and safe income). The s. 54
entries "disposition" and "eligible capital property" are repealed
(2001, c. 17, s. 37; 2016, c. 12, s. 17) and yield no rules.

Claim issue #146; Steward approved the block whole on the claim
(about 90 rules estimated, closure over 40 terms). Statement hash
stmt-4e9afa92.

Encoded by the house method: the definition closure and the golden
cases and worked fact patterns were fixed before drafting
(tools/_cgd_drafts/closure.md, commit 316e79a; golden.md, commit
60fc8b9). The first pass is judged by a separate second reading
against the official English and French XML text.

Dependency: ita-capital-gains-core. Its definitions (adjusted cost
base, capital property, proceeds of disposition, capital gain,
capital loss, allowable capital loss, taxable capital gain,
property, disposition, s. 257) are used, not written again, as the
block's agent brief directs: the slice imports
CaLaw.Rules.CapitalGains and its definition list is the union of
this slice's definitions and that slice's, so def_links_resolve
checks links into the dependency in the kernel. The s. 248(1)
entries this block links to that no dependency encodes are
encoded here, term by term.

Run: python3 tools/rules_ita-capital-gains-definitions.py
Then: lake build CaLaw (the slice is imported by CaLaw.lean)
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "I-3.3"
BLOCK = "ita-capital-gains-definitions"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CapitalGainsDefinitions.lean")
NAMESPACE = "CaLaw.Rules.CapitalGainsDefinitions"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

# The dependency block whose definitions this block links to.
DEP_EXPORT = os.path.join(ROOT, "results", "ita-capital-gains-core-rules.json")
DEP_MODULE = "CaLaw.Rules.CapitalGains"

VARS = {
    # s. 54 exemption threshold
    "etCostShares", "etAcbPartnerships", "etB",
    # 55(1) distribution and permitted exchange
    "distA", "distRatioBC", "peA", "peRatioBC", "peD",
    # 55(2.2), (2.3), (2.5)
    "pucIncrease", "fmvStockDividendShares", "stockDividendAmount",
    "safeIncome", "fmvShare", "fmvDividend",
    # 55(5)(b)
    "incomeNoResearchDeduction", "periodCapitalGains", "periodTaxableCapitalGains",
    "periodCapitalLosses", "periodAllowableCapitalLosses", "priorSubparaIiiAmounts",
    "inclusions14b2000", "value20_4_2A_2000", "value20_4_2B_2000",
    "inclusions14bAfter2000", "value20_4_2A_after2000", "value20_4_2B_after2000",
    # 55(5)(d)
    "taxFreeSurplusBalance", "fmvAffiliateShares",
    # 55(5)(f)
    "taxablePart",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": str(x)}


def var(x):
    return {"var": x}


def add(a, b):
    return {"add": [a, b]}


def sub(a, b):
    return {"sub": [a, b]}


def mul(a, b):
    return {"mul": [a, b]}


def rate(r, e):
    return {"rate": [r, e]}


def excess(a, b):
    return {"excess": [a, b]}


def lesser(a, b):
    return {"lesser": [a, b]}


def greater(a, b):
    return {"greater": [a, b]}


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), quote="",
         formula=None, amounts=(), def_links=()):
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": formula,
        "amounts": list(amounts),
        "defLinks": list(def_links),
    }


ACT = "the Act"

# The s. 55(5)(f) and 55(2.1)(c) safe-income words, used in several
# conditions.
SAFE = ("the income earned or realized by any corporation, after 1971 and "
        "before the safe-income determination time for the transaction, event "
        "or series, that could reasonably be considered to contribute to the "
        "capital gain that could be realized on a disposition at fair market "
        "value, immediately before the dividend, of the share on which the "
        "dividend is received")

DATA = [
    # =====================================================================
    # s. 248(1) entries this block links to, not encoded by a dependency
    # =====================================================================
    rule(
        "ITA-248-DIVIDEND", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “dividend” includes a stock dividend, other than a stock dividend paid to a corporation or to a mutual fund trust by a non-resident corporation.",
        conditions=["a stock dividend paid by a non-resident corporation to a corporation or to a mutual fund trust is not included"],
        quote="dividend includes a stock dividend (other than a stock dividend that is paid to a corporation or to a mutual fund trust by a non-resident corporation);",
        def_links=["ITA-248-STOCKDIV", "ITA-248-NONRES"],
    ),
    rule(
        "ITA-248-TAXDIV", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “taxable dividend” has the meaning assigned by s. 89(1). A definition by cross-reference; the s. 89(1) definition itself is not encoded in this block (named gap).",
        quote="taxable dividend has the meaning assigned by subsection 89(1);",
    ),
    rule(
        "ITA-248-STOCKDIV", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “stock dividend” includes any dividend (determined without reference to the definition “dividend” in s. 248(1)) paid by a corporation to the extent that it is paid by the issuance of shares of any class of its capital stock.",
        conditions=["only to the extent the dividend is paid by the issuance of shares of the paying corporation's own capital stock"],
        overrides=[
            edge("exception", "the definition dividend in subsection 248(1)",
                 "determined without reference to the definition dividend in this subsection",
                 "a read-without: the definition dividend (ITA-248-DIVIDEND, provision 248(1)) is disregarded in deciding what a dividend is for this definition. Named in words and not marked encoded: the target shares this rule's provision 248(1)."),
        ],
        quote="stock dividend includes any dividend (determined without reference to the definition dividend in this subsection) paid by a corporation to the extent that it is paid by the issuance of shares of any class of the capital stock of the corporation;",
    ),
    rule(
        "ITA-248-AMOUNT", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “amount” means money, rights or things expressed in terms of the amount of money or the value in terms of money of the right or thing, except that the amount of a stock dividend is fixed by the paragraphs of the definition: (a) where s. 112(2.1), (2.2) or (2.4), s. 187.2 or 187.3, or s. 258(3) or (5) applies, the greater of the amount by which the paid-up capital of the corporation that paid the dividend is increased by reason of the payment of the dividend (the paid-up capital increase) and the fair market value of the shares paid as the dividend at the time of payment, notwithstanding para. (b); (b) where s. 191.1 applies, that greater amount for the purposes of Part VI.1 and the paid-up capital increase for any other purpose; (c) in any other case, the paid-up capital increase. Para. (b) is the one s. 55(2.2) (ITA-55-2.2) has read differently for the purposes of s. 55(2), (2.1), (2.3) and (2.4). The definition is carried in prose because its amount turns on which provision applies (three cases); the typed greater-of computation is ITA-55-2.2's.",
        conditions=["the stock dividend rules in paras. (a) to (c) displace the general meaning for the amount of a stock dividend", "para. (a): s. 112(2.1), (2.2) or (2.4), s. 187.2 or 187.3, or s. 258(3) or (5) applies to the stock dividend; applies notwithstanding para. (b)", "para. (b): s. 191.1 applies to the stock dividend; the greater amount is used for the purposes of Part VI.1 and the paid-up capital increase for any other purpose", "para. (c): in any other case"],
        overrides=[
            edge("notwithstanding", "paragraph (b) of the definition amount in subsection 248(1)",
                 "notwithstanding paragraph (b), in any case where subsection 112(2.1), 112(2.2) or 112(2.4)",
                 "para. (a) prevails over para. (b) of the same definition for stock dividends to which s. 112(2.1), (2.2) or (2.4), s. 187.2 or 187.3, or s. 258(3) or (5) applies. Para. (b) is the paragraph s. 55(2.2) re-reads. The target is a paragraph of this same definition, named in words and not marked encoded."),
        ],
        quote="amount means money, rights or things expressed in terms of the amount of money or the value in terms of money of the right or thing, except that,",
        def_links=["ITA-248-STOCKDIV", "ITA-248-PUC", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-248-PRIVCORP", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “private corporation” has the meaning assigned by s. 89(1). A definition by cross-reference; the s. 89(1) definition is not encoded in this block (named gap).",
        quote="private corporation has the meaning assigned by subsection 89(1);",
    ),
    rule(
        "ITA-248-PUBCORP", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “public corporation” has the meaning assigned by s. 89(1). A definition by cross-reference; the s. 89(1) definition is not encoded in this block (named gap).",
        quote="public corporation has the meaning assigned by subsection 89(1);",
    ),
    rule(
        "ITA-248-PUC", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “paid-up capital” has the meaning assigned by s. 89(1). A definition by cross-reference; the s. 89(1) definition is not encoded in this block (named gap).",
        quote="paid-up capital has the meaning assigned by subsection 89(1);",
    ),
    rule(
        "ITA-248-SPECSH", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, a “specified shareholder” of a corporation in a taxation year is a taxpayer who owns, directly or indirectly, at any time in the year, not less than 10% of the issued shares of any class of the capital stock of the corporation or of any other corporation that is related to the corporation. Paras. (a) to (e) of the definition are deeming rules that apply for the purposes of this definition, carried here in summary with one edge each: (a) a taxpayer is deemed to own each share owned at that time by a person with whom the taxpayer does not deal at arm's length; (b) each beneficiary of a trust is deemed to own the proportion of all such shares owned by the trust at that time that the fair market value at that time of the beneficiary's beneficial interest is of the fair market value at that time of all beneficial interests; (c) each member of a partnership is deemed to own the proportion of all the shares of any class of the capital stock of a corporation that are property of the partnership at that time that the fair market value at that time of the member's interest is of the fair market value at that time of all members' interests; (d) an individual who performs services on behalf of a corporation that would be carrying on a personal services business if the individual or a related person were at that time a specified shareholder is deemed a specified shareholder of the corporation at that time where the individual, or a person or partnership not dealing at arm's length with the individual, is, or by virtue of any arrangement may become, entitled, directly or indirectly, to not less than 10% of the assets or the shares of any class of the capital stock of the corporation or of any corporation related to it; and (e), notwithstanding para. (b), where a beneficiary's share of the trust's income or capital depends on the exercise or non-exercise of a discretionary power by any person, the beneficiary is deemed to own each share owned at that time by the trust. Within s. 55, for the purposes each names, the definition is read as modified by s. 55(3.2)(a) (ITA-55-3.2-A, for the vendor under para. 55(3.1)(b)), s. 55(3.3) (ITA-55-3.3, for subpara. 55(3.1)(b)(i) and para. 55(3.2)(h)) and s. 55(3.4) (ITA-55-3.4, for the definition qualified person, subpara. 55(3.1)(b)(i) and para. 55(3.2)(h) as it applies for subpara. 55(3.1)(b)(iii)); and, for s. 55, the relationship and control tests within it are read under s. 55(5)(e) (ITA-55-5-E-I to ITA-55-5-E-IV).",
        conditions=[
            "ownership of not less than 10% of the issued shares of any class, directly or indirectly, at any time in the year",
            "the shares may be of the corporation or of any other corporation related to the corporation",
            "para. (d): the individual performs services on behalf of a corporation that would be carrying on a personal services business if the individual or a related person were at that time a specified shareholder, and the individual, or a person or partnership not dealing at arm's length with the individual, is, or by virtue of any arrangement may become, entitled, directly or indirectly, to not less than 10% of the assets or the shares of any class of the corporation or of a related corporation",
            "para. (e): a beneficiary's share of the income or capital of the trust depends on the exercise by any person of, or the failure by any person to exercise, any discretionary power",
        ],
        quote="specified shareholder of a corporation in a taxation year means a taxpayer who owns, directly or indirectly, at any time in the year, not less than 10% of the issued shares of any class of the capital stock of the corporation or of any other corporation that is related to the corporation",
        overrides=[
            edge("deeming", "shares owned by a non-arm's length person, as owned by the taxpayer",
                 "a taxpayer shall be deemed to own each share of the capital stock of a corporation owned at that time by a person with whom the taxpayer does not deal at arm’s length",
                 "para. (a) deeming; the target is a subject matter."),
            edge("deeming", "a proportion of the trust's shares, as owned by each beneficiary",
                 "each beneficiary of a trust shall be deemed to own that proportion of all such shares owned by the trust at that time",
                 "para. (b) deeming; the target is a subject matter."),
            edge("deeming", "a proportion of the partnership's shares, as owned by each member",
                 "each member of a partnership shall be deemed to own that proportion of all the shares of any class of the capital stock of a corporation that are property of the partnership at that time",
                 "para. (c) deeming; the target is a subject matter."),
            edge("deeming", "the service-providing individual, as a specified shareholder",
                 "shall be deemed to be a specified shareholder of the corporation at that time",
                 "para. (d) deeming; the target is a subject matter."),
            edge("notwithstanding", "paragraph (b) of the definition specified shareholder in subsection 248(1)",
                 "notwithstanding paragraph (b), where a beneficiary’s share of the income or capital of the trust depends",
                 "para. (e) prevails over para. (b) of the same definition for a discretionary trust. The target is a paragraph of this same definition, so it is named in words and not marked encoded (an edge to the rule's own provision would resolve trivially)."),
            edge("deeming", "each share owned by a discretionary trust, as owned by the beneficiary",
                 "the beneficiary shall be deemed to own each share of the capital stock of a corporation owned at that time by the trust",
                 "para. (e) deeming; the target is a subject matter."),
        ],
        amounts=[("ownership_fraction", 1, 10), ("entitlement_fraction", 1, 10)],
        def_links=["ITA-248-PROP"],
    ),
    rule(
        "ITA-248-SWOC", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, a “subsidiary wholly-owned corporation” is a corporation all the issued share capital of which, except directors' qualifying shares, belongs to the corporation to which it is subsidiary.",
        conditions=[
            "directors' qualifying shares are disregarded in testing whether all the issued share capital belongs to the parent corporation",
        ],
        quote="subsidiary wholly-owned corporation means a corporation all the issued share capital of which (except directors’ qualifying shares) belongs to the corporation to which it is subsidiary;",
    ),
    rule(
        "ITA-248-DSE", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, a “designated stock exchange” is a stock exchange, or that part of a stock exchange, for which a designation by the Minister of Finance under s. 262 is in effect. The designations themselves are ministerial acts outside the statute book (named gap).",
        quote="designated stock exchange means a stock exchange, or that part of a stock exchange, for which a designation by the Minister of Finance under section 262 is in effect;",
    ),
    rule(
        "ITA-248-TCP", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “taxable Canadian property” of a taxpayer at any time in a taxation year is a property of the taxpayer described in paras. (a) to (f) of the definition, and, for the purposes of s. 2, s. 107(2.001), ss. 128.1 and 150, and paras. 85(1)(i) and 97(2)(c) as applied to a disposition by a non-resident person, also the property in paras. (g) to (k) (Canadian resource property, timber resource property, an income interest in a trust resident in Canada, a right under an agreement referred to in para. 96(1.1)(a), a life insurance policy in Canada). Paras. (a) to (f), in summary: (a) real or immovable property situated in Canada; (b) property used or held in, included in Class 14.1 in respect of, or described in an inventory of, a business carried on in Canada (other than property used in carrying on an insurance business and, where the taxpayer is non-resident, ships and aircraft used principally in international traffic and personal or movable property pertaining to their operation, if the country in which the taxpayer is resident does not impose tax on gains of persons resident in Canada from dispositions of such property); (c) an insurer's designated insurance property for the year; (d) a share of a corporation (other than a mutual fund corporation) not listed on a designated stock exchange, an interest in a partnership, or an interest in a trust (other than a unit of a mutual fund trust or an income interest in a trust resident in Canada), if at any particular time during the 60-month period ending at that time more than 50% of its fair market value was derived directly or indirectly (otherwise than through entities whose shares or interests were not themselves taxable Canadian property at the particular time) from real or immovable property in Canada, Canadian resource properties, timber resource properties, or options, interests or rights in them, whether or not the property exists; (e) a listed share, a share of a mutual fund corporation or a unit of a mutual fund trust, if at any particular time during that 60-month period 25% or more of the issued shares of any class or units were owned by the taxpayer, non-arm's length persons, or partnerships in which either holds a membership interest directly or indirectly through one or more partnerships, and more than 50% of its fair market value was derived directly or indirectly from para. (d)(i) to (iv) property; (f) an option in respect of, an interest in, or a civil-law right in, property in paras. (a) to (e), whether or not the property exists. Only the chapeau and this summary are encoded; the paragraphs are not encoded rule by rule. Bilingual note on paras. (d) and (e): the English tests at any particular time during the 60-month period, and in (d) tests the intermediaries' own status at the particular time; the French reads « au cours de la période de 60 mois se terminant au moment donné » with no counterpart of at any particular time, and tests the intermediaries « à ce moment », whose most natural antecedent is the « moment donné » that ends the period. Recorded, not resolved. Section 55(6) (ITA-55-6) deems a reorganization share listed for the purposes of this definition.",
        conditions=[
            "paras. (g) to (k) are included only for the purposes of s. 2, s. 107(2.001), ss. 128.1 and 150, and paras. 85(1)(i) and 97(2)(c) as applied to a disposition by a non-resident person",
        ],
        quote="taxable Canadian property of a taxpayer at any time in a taxation year means a property of the taxpayer that is",
        amounts=[("lookback_months", 60, 1), ("fmv_derived_fraction", 1, 2), ("listed_ownership_fraction", 1, 4)],
        def_links=["ITA-248-DSE", "ITA-248-NONRES", "ITA-248-PROP", "ITA-248-DISP"],
    ),
    rule(
        "ITA-248-FA", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “foreign affiliate” has the meaning assigned by s. 95(1). A definition by cross-reference; the s. 95(1) definition is not encoded in this block (named gap).",
        quote="foreign affiliate has the meaning assigned by subsection 95(1);",
    ),
    rule(
        "ITA-248-FTS", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “flow-through share” has the meaning assigned by s. 66(15). A definition by cross-reference; the s. 66(15) definition is not encoded in this block (named gap).",
        quote="flow-through share has the meaning assigned by subsection 66(15);",
    ),
    rule(
        "ITA-248-CAPINT", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “capital interest” of a taxpayer in a trust has the meaning assigned by s. 108(1). A definition by cross-reference; the s. 108(1) definition is not encoded in this block (named gap).",
        quote="capital interest of a taxpayer in a trust has the meaning assigned by subsection 108(1);",
    ),
    rule(
        "ITA-248-PERSTRUST", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, a “personal trust” is a trust (other than a trust that is, or was at any time after 1999, a unit trust) that is (a) a graduated rate estate, or (b) a trust in which no beneficial interest was acquired for consideration payable directly or indirectly to the trust or to any person or partnership that has made a contribution to the trust by way of transfer, assignment or other disposition of property.",
        conditions=["a trust that is, or was at any time after 1999, a unit trust is excluded"],
        quote="personal trust means a trust (other than a trust that is, or was at any time after 1999, a unit trust) that is",
        def_links=["ITA-248-PROP", "ITA-248-DISP"],
    ),
    rule(
        "ITA-248-COSTAMT", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “cost amount” to a taxpayer of any property at any time is, except as expressly otherwise provided, the amount fixed by the paragraph of the definition that fits the property (depreciable property, capital property, inventory, a debt, and so on). Only the chapeau is encoded; the paragraphs are not encoded rule by rule. Para. (a) itself reads s. 13(7) without para. 13(7)(e) and with paras. 13(7)(b) and (d)(i) read as it sets out; those read-as and read-without provisions sit inside a paragraph that is not encoded and are not carried as edges. Bilingual note: the French chapeau reads « sauf disposition contraire de la présente loi », without a counterpart of expressly. Recorded, not resolved.",
        conditions=["except as expressly otherwise provided in the Act"],
        overrides=[
            edge("exception", "any provision of this Act that expressly provides otherwise",
                 "at any time means, except as expressly otherwise provided in this Act,",
                 "the definition yields to express contrary provision; target outside the block. The words start before the override phrase so they occur once in s. 248 (the same phrase opens another definition)."),
        ],
        quote="cost amount to a taxpayer of any property at any time means, except as expressly otherwise provided in this Act,",
        def_links=["ITA-248-PROP", "ITA-54-CP", "ITA-54-ACB"],
    ),
    rule(
        "ITA-248-ACTBUS", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “active business”, in relation to any business carried on by a taxpayer resident in Canada, means any business carried on by the taxpayer other than a specified investment business or a personal services business. Those two terms (s. 125(7)) are not encoded in this block (named gap).",
        conditions=[
            "the business is not a specified investment business or a personal services business",
        ],
        quote="in relation to any business carried on by a taxpayer resident in Canada, means any business carried on by the taxpayer other than a specified investment business or a personal services business;",
    ),
    rule(
        "ITA-248-NONRES", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “non-resident” means not resident in Canada.",
        quote="non-resident means not resident in Canada;",
    ),
    rule(
        "ITA-248-TIEC", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, “taxable income earned in Canada” means a taxpayer's taxable income earned in Canada determined in accordance with Division D of Part I, except that in no case may it be less than nil. Division D is not encoded in this block (named gap).",
        conditions=[
            "in no case is taxable income earned in Canada less than nil",
        ],
        quote="taxable income earned in Canada means a taxpayer’s taxable income earned in Canada determined in accordance with Division D of Part I, except that in no case may a taxpayer’s taxable income earned in Canada be less than nil;",
    ),
    rule(
        "ITA-248-REGCHAR", "248(1)", "248", "definition", ACT,
        "In the Income Tax Act, a “registered charity” at any time is (a) a charitable organization, private foundation or public foundation, within the meanings of s. 149.1(1), that is resident in Canada and was created or established in Canada, or (b) a branch, section, parish, congregation or other division of such an organization or foundation that is resident in Canada, was created or established in Canada and receives donations on its own behalf; in either case, one that has applied to the Minister in prescribed form for registration and that is at that time registered as a charitable organization, private foundation or public foundation. s. 149.1(1) is not encoded in this block (named gap). Bilingual note on para. (b): the English makes the division one of an organization or foundation described in para. (a), so the parent must itself be resident in Canada and created or established in Canada; the French b) names the parent only « au sens du paragraphe 149.1(1) », with the residence and creation tests attached to the division. Recorded, not resolved. The French places the application and registration clause in the chapeau, governing both paragraphs, which matches the in-either-case reading carried here.",
        conditions=[
            "the organization or foundation (para. (a)), or the division (para. (b)), is resident in Canada and was created or established in Canada",
            "para. (b): the division receives donations on its own behalf",
            "the organization, foundation or division has applied to the Minister in prescribed form for registration and is at that time registered",
        ],
        quote="registered charity at any time means",
    ),
    # =====================================================================
    # s. 54: the remaining definitions
    # =====================================================================
    rule(
        "ITA-54-ET", "54", "54", "definition", ACT,
        "In Subdivision c, the “exemption threshold” of a taxpayer at a particular time in respect of a flow-through share class of property is A - B, where A is the total of (a) the costs to the taxpayer, computed without reference to s. 66.3(3), of flow-through shares included at any time before the particular time in the class and issued by a corporation to the taxpayer on or after the taxpayer's fresh-start date in respect of the class at that time (other than shares the taxpayer was obligated, before March 22, 2011, to acquire under a flow-through share agreement with the corporation) (etCostShares), and (b) the adjusted cost bases to the taxpayer of partnership interests included at any time before the particular time in the class, computed as if subpara. 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply to amounts incurred by the partnership in respect of a flow-through share it holds directly or indirectly, where the three conditions of subparas. (b)(i) to (iii) are met (etAcbPartnerships); and B is the total, if any, of all amounts each of which is the lesser of (a) the capital gains (other than those referred to in para. 38.1(a)) from dispositions of property in the class at an earlier time that is before the particular time and after the taxpayer first acquired a flow-through share or partnership interest described in A, and (b) the exemption threshold immediately before that earlier time (etB). Formula: excess(etCostShares + etAcbPartnerships, etB). The text writes A - B without “if any” on the result; it is an algebraic formula, so s. 257 (ITA-257) deems a negative result nil. B is a total over earlier times, each a lesser-of, carried as one variable: the expression type has no sum over a set. Bilingual note: in A(b)(iii) the French text says « valeur marchande » where the English says fair market value (the French elsewhere, as in the flow-through share class of property, says « juste valeur marchande »); read as fair market value. Recorded, not resolved.",
        conditions=[
            "A(a) counts only flow-through shares issued to the taxpayer on or after the taxpayer's fresh-start date in respect of the class at that time",
            "A(a) excludes a flow-through share the taxpayer was obligated, before March 22, 2011, to acquire under a flow-through share agreement with the corporation",
            "A(a) costs are computed without reference to s. 66.3(3)",
            "A(b) partnership ACB is computed as if subpara. 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply to amounts incurred by the partnership in respect of a flow-through share held directly or indirectly through another partnership",
            "A(b)(i): the taxpayer (A) acquired the interest on or after the fresh-start date in respect of the class at the particular time (other than an interest the taxpayer was obligated, before August 16, 2011, to acquire under a written agreement), or (B) contributed capital to the partnership on or after August 16, 2011",
            "A(b)(ii): at any time after the acquisition or contribution, the taxpayer is deemed by s. 66(18) to have made or incurred an outlay or expense in respect of a flow-through share held by the partnership, directly or indirectly",
            "A(b)(iii): at any time between the acquisition or contribution and the particular time, more than 50% of the fair market value of the partnership's assets is attributable to property included in a flow-through share class of property",
            "B(a) excludes a capital gain referred to in para. 38.1(a)",
            "B(a) counts capital gains at an earlier time that is before the particular time and after the first time the taxpayer acquired a flow-through share described in para. (a) of A or a partnership interest described in para. (b) of A",
        ],
        overrides=[
            edge("exception", "66.3(3)",
                 "computed without reference to subsection 66.3(3)",
                 "a read-without in A(a): the cost of a flow-through share is computed without s. 66.3(3). Target outside the block."),
            edge("exception", "53(1)(e)(vii.1)",
                 "computed as if subparagraph 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply",
                 "an as-if in A(b): the partnership interest's adjusted cost base is computed as if these ACB adjustments did not apply to amounts incurred in respect of a flow-through share. This edge names subpara. 53(1)(e)(vii.1), the next names clauses 53(2)(c)(ii)(C) and (D). Targets outside the block."),
            edge("exception", "53(2)(c)(ii)(C) and (D)",
                 "computed as if subparagraph 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply"),
        ],
        quote="of a taxpayer at a particular time in respect of a flow-through share class of property, means the amount determined by the formula",
        formula=excess(add(var("etCostShares"), var("etAcbPartnerships")), var("etB")),
        amounts=[("partnership_asset_fmv_fraction", 1, 2)],
        def_links=["ITA-54-FTSCP", "ITA-54-FSD", "ITA-248-FTS", "ITA-54-ACB", "ITA-248-CG", "ITA-248-DISP", "ITA-248-PROP", "ITA-257"],
    ),
    rule(
        "ITA-54-FTSCP", "54", "54", "definition", ACT,
        "In Subdivision c, a “flow-through share class of property” is a group of properties (a) in respect of a class of shares of the capital stock of a corporation, each of which is (i) a share of the class, if any share of the class or any right described in subpara. (ii) is, at any time, a flow-through share to any person, (ii) a right to acquire a share of the class, on the same condition, or (iii) a property identical to a property described in subpara. (i) or (ii); or (b) each of which is an interest in a partnership, if at any time more than 50% of the fair market value of the partnership's assets is attributable to property included in a flow-through share class of property. “Identical property” has no general definition in the Act (named gap).",
        conditions=[
            "para. (a)(i) and (ii): any share of the class, or any right to acquire one, is at any time a flow-through share to any person",
            "para. (b): at any time more than 50% of the fair market value of the partnership's assets is attributable to property included in a flow-through share class of property",
        ],
        quote="means a group of properties, (a) in respect of a class of shares of the capital stock of a corporation, each of which is",
        amounts=[("partnership_asset_fmv_fraction", 1, 2)],
        def_links=["ITA-248-FTS", "ITA-248-PROP"],
    ),
    rule(
        "ITA-54-FSD", "54", "54", "definition", ACT,
        "In Subdivision c, the “fresh-start date” of a taxpayer at a particular time in respect of a flow-through share class of property is (a) for a partnership interest included in the class, the later of August 16, 2011 and the last day, if any, before the particular time on which the taxpayer held an interest in the partnership, and (b) for any other property included in the class, the later of March 22, 2011 and the last day, if any, before the particular time on which the taxpayer disposed of all property included in the class.",
        conditions=[
            "para. (a) applies to a partnership interest included in the class; para. (b) to any other property included in the class",
            "the fresh-start date is a day, the later of the fixed date and the last qualifying day before the particular time, if any",
        ],
        quote="of a taxpayer at a particular time in respect of a flow-through share class of property, means (a) in the case of a partnership interest that is included in the flow-through share class of property, the day that is the later of",
        def_links=["ITA-54-FTSCP", "ITA-248-DISP", "ITA-248-PROP"],
    ),
    rule(
        "ITA-54-SP", "54", "54", "definition", ACT,
        "In Subdivision c, “specified property” of a taxpayer is capital property of the taxpayer that is (a) a share, (b) a capital interest in a trust, (c) an interest in a partnership, or (d) an option to acquire specified property of the taxpayer. Bilingual note on para. (d): the English text reads an option to acquire specified property of the taxpayer (recursive), the French text reads an option to acquire a property described in para. (a), (b) or (c), or an option on such an option (« une option portant sur l’acquisition d’un bien visé aux alinéas a), b) ou c) ou une option sur une telle option »). The two readings coincide for an option on property in paras. (a) to (c) and for an option on such an option. They differ in two ways: the French text stops at an option on such an option (two levels), while the English recursion reaches options of any depth; and the English text requires the optioned property to be specified property, that is capital property, of the taxpayer, while the French requires only that it be property described in para. (a), (b) or (c). Recorded, not resolved.",
        conditions=[
            "the property is capital property of the taxpayer",
            "para. (d) EN: an option to acquire specified property of the taxpayer; FR: an option to acquire a property described in para. (a), (b) or (c), or an option on such an option",
        ],
        quote="of a taxpayer is capital property of the taxpayer that is (a) a share, (b) a capital interest in a trust, (c) an interest in a partnership, or (d) an option to acquire specified property of the taxpayer;",
        def_links=["ITA-54-CP", "ITA-248-CAPINT", "ITA-248-PROP"],
    ),
    # =====================================================================
    # s. 54.2
    # =====================================================================
    rule(
        "ITA-54.2", "54.2", "54.2", "definition", ACT,
        "Where any person has disposed of property that consisted of all or substantially all of the assets used in an active business carried on by that person to a corporation for consideration that included shares of the corporation, the shares are deemed to be capital property of the person. “All or substantially all” is not defined in the Act (named gap). Bilingual note: the French reads « une entreprise qu’elle exploitait activement », the ordinary words, not the defined term « entreprise exploitée activement » that the English active business points to. Recorded, not resolved.",
        conditions=[
            "the property disposed of consisted of all or substantially all of the assets used in an active business carried on by the person",
            "the disposition was to a corporation for consideration that included shares of that corporation",
        ],
        overrides=[
            edge("deeming", "the shares received as consideration, as capital property of the person",
                 "the shares shall be deemed to be capital property of the person",
                 "deeming; the target is a subject matter."),
        ],
        quote="Where any person has disposed of property that consisted of all or substantially all of the assets used in an active business carried on by that person to a corporation for consideration that included shares of the corporation, the shares shall be deemed to be capital property of the person.",
        def_links=["ITA-54-CP", "ITA-248-ACTBUS", "ITA-248-DISP", "ITA-248-PROP"],
    ),
    # =====================================================================
    # s. 55(1): definitions
    # =====================================================================
    rule(
        "ITA-55-1-DIST", "55(1)", "55", "definition", ACT,
        "In s. 55, a “distribution” is a direct or indirect transfer of property of a corporation (the “distributing corporation”) to one or more corporations (each a “transferee corporation”) where, for each type of property owned by the distributing corporation immediately before the transfer, each transferee corporation receives property of that type with a fair market value equal to or approximating A x B/C, where A is the fair market value, immediately before the transfer, of all property of that type owned by the distributing corporation; B is the fair market value, immediately before the transfer, of all the shares of the distributing corporation owned by the transferee corporation; and C is the fair market value, immediately before the transfer, of all the issued shares of the distributing corporation. Formula: distA x distRatioBC, where distRatioBC is B/C carried as one exact amount (the expression type has no division by a variable). The formula gives the pro rata target; “equal to or approximates” is a test of closeness the formula does not state (named gap). For a transfer by a specified corporation to an acquiror, s. 55(3.02) (ITA-55-3.02) reads “each type of property” and “property of that type” as “property”.",
        conditions=[
            "the test applies to each type of property owned by the distributing corporation immediately before the transfer",
            "each transferee corporation receives property of that type whose fair market value is equal to or approximates the formula amount",
            "all values are taken immediately before the transfer",
        ],
        quote="means a direct or indirect transfer of property of a corporation (referred to in this section as the “distributing corporation”) to one or more corporations (each of which is referred to in this section as a “transferee corporation”) where, in respect of each type of property owned by the distributing corporation immediately before the transfer, each transferee corporation receives property of that type the fair market value of which is equal to or approximates the amount determined by the formula",
        formula=mul(var("distA"), var("distRatioBC")),
        def_links=["ITA-248-PROP"],
    ),
    rule(
        "ITA-55-1-PACQ", "55(1)", "55", "definition", ACT,
        "In s. 55, a “permitted acquisition”, in relation to a distribution by a distributing corporation, is an acquisition of property by a person or partnership on, or as part of, (a) a distribution, or (b) a permitted exchange or permitted redemption in relation to a distribution by another distributing corporation.",
        quote="in relation to a distribution by a distributing corporation, means an acquisition of property by a person or partnership on, or as part of, (a) a distribution, or (b) a permitted exchange or permitted redemption in relation to a distribution by another distributing corporation;",
        def_links=["ITA-55-1-DIST", "ITA-55-1-PEX", "ITA-55-1-PRED", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-1-PEX", "55(1)", "55", "definition", ACT,
        "In s. 55, a “permitted exchange”, in relation to a distribution by a distributing corporation, is (a) an exchange of shares for shares of the distributing corporation to which s. 51(1) or 86(1) applies, or would apply if the shares were capital property to the holder, other than an exchange that resulted in an acquisition of control of the distributing corporation by any person or group of persons; and (b) an exchange of shares of the distributing corporation by one or more of its shareholders (each a “participant”) for shares of another corporation (the “acquiror”) in contemplation of the distribution where (i) no share of the acquiror outstanding immediately after the exchange (other than directors' qualifying shares) is owned at that time by anyone other than a participant, and either (ii) the acquiror owns, immediately before the distribution, all the shares of the distributing corporation that were owned immediately before the exchange by a participant, or (iii) the fair market value, immediately before the distribution, of each participant's shares of the acquiror is equal to or approximates (A x B/C) + D, where A is the fair market value immediately before the distribution of all the acquiror's outstanding shares (other than shares issued to participants for shares of a specified class all of which the acquiror acquired on the exchange), B is the fair market value immediately before the exchange of all the shares of the distributing corporation owned at that time by the participant (other than shares of a specified class none or all of which the acquiror acquired on the exchange), C is the fair market value immediately before the exchange of all the distributing corporation's outstanding shares (other than shares of a specified class none or all of which the acquiror acquired on the exchange, and shares to be redeemed, acquired or cancelled by the distributing corporation on the exercise of a statutory right of dissent by the holder of the share), and D is the fair market value immediately before the distribution of all the shares the acquiror issued to the participant for shares of a specified class all of which the acquiror acquired on the exchange. Formula (subpara. (b)(iii)): peA x peRatioBC + peD, with B/C carried as one exact amount. Acquisition of control (s. 256) and statutory right of dissent are not encoded in this block (named gaps). French numbering: the French text numbers the English subparas. (b)(ii) and (b)(iii) as clauses b)(ii)(A) and (B) under one subpara. b)(ii) (« l’un des faits suivants se vérifie »); cross-references to this definition differ in consequence (see ITA-55-6). As in the definition distribution, the formula gives the subpara. (b)(iii) target; equal to or approximates is a closeness test the formula does not state (named gap).",
        conditions=[
            "para. (a): s. 51(1) or 86(1) applies, or would apply if the shares were capital property to the holder",
            "para. (a): the exchange did not result in an acquisition of control of the distributing corporation by any person or group of persons",
            "para. (b): the exchange is in contemplation of the distribution",
            "para. (b)(i): no share of the acquiror outstanding immediately after the exchange, other than directors' qualifying shares, is owned at that time by a person or partnership other than a participant",
            "para. (b): either subpara. (ii) or subpara. (iii) is met", "subpara. (b)(ii): the acquiror owns, immediately before the distribution, all the shares of the distributing corporation that were owned immediately before the exchange by a participant", "subpara. (b)(iii): the fair market value, immediately before the distribution, of each participant's shares of the acquiror is equal to or approximates (A x B/C) + D",
        ],
        quote="in relation to a distribution by a distributing corporation, means (a) an exchange of shares for shares of the capital stock of the distributing corporation to which subsection 51(1) or 86(1) applies or would, if the shares were capital property to the holder thereof, apply,",
        formula=add(mul(var("peA"), var("peRatioBC")), var("peD")),
        def_links=["ITA-55-1-DIST", "ITA-55-1-SCLASS", "ITA-54-CP", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-1-PRED", "55(1)", "55", "definition", ACT,
        "In s. 55, a “permitted redemption”, in relation to a distribution by a distributing corporation, is (a) a redemption or purchase for cancellation by the distributing corporation, as part of the reorganization in which the distribution was made, of all its shares owned immediately before the distribution by a transferee corporation in relation to it; (b) a redemption or purchase for cancellation by a transferee corporation in relation to the distributing corporation, or by a corporation that was immediately after the redemption or purchase a subsidiary wholly-owned corporation of the transferee corporation, as part of that reorganization, of all the shares of the transferee corporation or the subsidiary that the distributing corporation acquired in consideration for the transfer of property received by the transferee corporation on the distribution; and (c) a redemption or purchase for cancellation by the distributing corporation, in contemplation of the distribution, of all its shares each of which is (i) a share of a specified class whose cost to its original owner at the time of its issuance equalled the fair market value at that time of the consideration for which it was issued, or (ii) a share issued in contemplation of the distribution by the distributing corporation in exchange for a share described in subpara. (c)(i). “Reorganization” is not defined in the Act (named gap). Bilingual note: the English paras. (a) and (b) require the redemption of all the shares described; the French reads « des actions » without « l’ensemble » in (a) and (b), where (c) has « de l’ensemble des actions ». Recorded, not resolved.",
        conditions=[
            "paras. (a) and (b): as part of the reorganization in which the distribution was made",
            "para. (c): in contemplation of the distribution",
            "each paragraph requires the redemption or purchase for cancellation of all the shares it describes",
        ],
        quote="in relation to a distribution by a distributing corporation, means (a) a redemption or purchase for cancellation by the distributing corporation, as part of the reorganization in which the distribution was made,",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SCLASS", "ITA-248-SWOC", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-1-QP", "55(1)", "55", "definition", ACT,
        "In s. 55, a “qualified person”, in relation to a distribution, is a person or partnership with whom the distributing corporation deals at arm's length at all times during the series of transactions or events that includes the distribution, if (a) at any time before the distribution, either (i) all the shares of each class of the distributing corporation that includes shares causing that person or partnership to be a specified shareholder of it (the “exchanged shares”) are, in the circumstances of para. (a) of “permitted exchange”, exchanged solely for shares of a specified class of the distributing corporation (the “new shares”), or (ii) the terms of all the exchanged shares are amended (the “amended shares”) and the amended shares are shares of a specified class; (b) immediately before the exchange or amendment, the exchanged shares are listed on a designated stock exchange; (c) immediately after, the new or amended shares are so listed; (d) the exchanged shares would be shares of a specified class if they were not convertible into or exchangeable for other shares; (e) the new or amended shares and the exchanged shares are non-voting for the election of the board of directors except on a failure or default under their terms; and (f) no holder of the new or amended shares is entitled on their redemption, cancellation or acquisition by the distributing corporation or a non-arm's length person to an amount (other than a premium for early redemption) greater than the fair market value of the consideration for which the exchanged shares were issued plus unpaid dividends on the new or amended shares. Arm's length (s. 251) and series of transactions (s. 248(10)) are not encoded in this block (named gaps). For this definition, “specified shareholder” is read as in s. 55(3.4) (ITA-55-3.4). Bilingual note on para. (e): the English requires the new or amended shares, and the exchanged shares, to be non-voting; the French pairs the exchanged shares with the amended shares as alternatives (« ni les actions échangées ou les actions modifiées, selon le cas, ni les nouvelles actions »), so on the amendment route the French does not separately require the pre-amendment shares to be non-voting. Recorded, not resolved.",
        conditions=[
            "the distributing corporation deals at arm's length with the person or partnership at all times during the series that includes the distribution",
            "all of paras. (a) to (f) are met",
        ],
        quote="in relation to a distribution, means a person or partnership with whom the distributing corporation deals at arm’s length at all times during the course of the series of transactions or events that includes the distribution if",
        def_links=["ITA-55-1-DIST", "ITA-55-1-PEX", "ITA-55-1-SCLASS", "ITA-248-SPECSH", "ITA-248-DSE", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-1-SIDT", "55(1)", "55", "definition", ACT,
        "In s. 55, the “safe-income determination time” for a transaction or event or a series of transactions or events is the earlier of (a) the time immediately after the earliest disposition or increase in interest described in any of subparas. 55(3)(a)(i) to (v) that resulted from the transaction, event or series, and (b) the time immediately before the earliest time that a dividend is paid as part of the transaction, event or series. Bilingual note: the English reads immediately after and immediately before; the French reads « le moment après » and « le moment avant » without a counterpart of immediately. Recorded, not resolved.",
        quote="for a transaction or event or a series of transactions or events means the time that is the earlier of",
        def_links=["ITA-248-DISP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-1-SCLASS", "55(1)", "55", "definition", ACT,
        "In s. 55, a “specified class” is a class of shares of a distributing corporation where (a) the paid-up capital of the class immediately before the beginning of the series of transactions or events that includes a distribution by the distributing corporation was not less than the fair market value of the consideration for which the shares of the class then outstanding were issued; (b) neither the terms of the shares nor any agreement in respect of them make them convertible into or exchangeable for shares other than shares of a specified class or shares of a transferee corporation in relation to the distributing corporation; (c) no holder is entitled on redemption, cancellation or acquisition by the corporation or a non-arm's length person to an amount (other than a premium for early redemption) greater than the fair market value of the consideration for which the shares were issued plus unpaid dividends on them; and (d) the shares are non-voting for the election of the board of directors except on a failure or default under their terms.",
        conditions=["all of paras. (a) to (d) are met"],
        quote="means a class of shares of the capital stock of a distributing corporation where (a) the paid-up capital in respect of the class immediately before the beginning of the series of transactions or events that includes a distribution by the distributing corporation was not less than the fair market value of the consideration for which the shares of that class then outstanding were issued,",
        def_links=["ITA-55-1-DIST", "ITA-248-PUC", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-1-SCORP", "55(1)", "55", "definition", ACT,
        "In s. 55, a “specified corporation” in relation to a distribution is a distributing corporation (a) that is a public corporation or a specified wholly-owned corporation of a public corporation, (b) whose shares are exchanged for shares of another corporation (an “acquiror”) in an exchange to which the definition “permitted exchange” would apply if read without para. (a) and subpara. (b)(ii) of it, (c) that does not make a distribution, to a corporation that is not an acquiror, after 1998 and before the day three years after the para. (b) exchange, and (d) in relation to which no acquiror makes a distribution in that period. For paras. (c) and (d), (e) a corporation formed by an amalgamation of two or more corporations is deemed the same corporation as, and a continuation of, each of them, and (f) on a winding-up to which s. 88(1) applies, the parent is deemed the same corporation as, and a continuation of, the subsidiary.",
        conditions=[
            "all of paras. (a) to (d) are met",
            "the three-year period in paras. (c) and (d) runs from the day the shares are exchanged in the para. (b) exchange",
        ],
        overrides=[
            edge("deeming", "a corporation formed by amalgamation, as the same corporation as each predecessor, for paras. (c) and (d)",
                 "a corporation that is formed by an amalgamation of two or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations",
                 "para. (e) deeming; the target is a subject matter."),
            edge("deeming", "the parent on a s. 88(1) winding-up, as the same corporation as the subsidiary, for paras. (c) and (d)",
                 "and (f) where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary",
                 "para. (f) deeming; the target is a subject matter. The words begin at the paragraph letter so they occur once in s. 55 (s. 55(3.01)(c) has the same sentence)."),
            edge("exception", "paragraph (a) and subparagraph (b)(ii) of the definition permitted exchange in subsection 55(1)",
                 "if that definition were read without reference to paragraph (a) and subparagraph (b)(ii) of that definition",
                 "a read-without of the definition permitted exchange (ITA-55-1-PEX) for para. (b): only the participant-ownership test of subpara. (b)(i) and the subpara. (b)(iii) value test remain. French numbering: the French definition numbers the English subparas. (b)(ii) and (iii) as clauses b)(ii)(A) and (B), and this paragraph's French text disregards « la division b)(ii)(A) », the same test. Named in words and not marked encoded: the target shares this rule's provision 55(1)."),
        ],
        quote="in relation to a distribution means a distributing corporation (a) that is a public corporation or a specified wholly-owned corporation of a public corporation,",
        amounts=[("no_distribution_window_years", 3, 1)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PEX", "ITA-55-1-SWOC", "ITA-248-PUBCORP"],
    ),
    rule(
        "ITA-55-1-SWOC", "55(1)", "55", "definition", ACT,
        "In s. 55, a “specified wholly-owned corporation” of a public corporation is a corporation all of whose outstanding shares (other than directors' qualifying shares and shares of a specified class) are held by (a) the public corporation, (b) a specified wholly-owned corporation of the public corporation, or (c) any combination of corporations described in para. (a) or (b).",
        quote="of a public corporation means a corporation all of the outstanding shares of the capital stock of which (other than directors’ qualifying shares and shares of a specified class) are held by",
        def_links=["ITA-55-1-SCLASS", "ITA-248-PUBCORP"],
    ),
    # =====================================================================
    # s. 55(2) to (2.5): the charge and its gates
    # =====================================================================
    rule(
        "ITA-55-2", "55(2)", "55", "definition", ACT,
        "If s. 55(2) applies to a taxable dividend received by a dividend recipient (the s. 55(2.1) gate, ITA-55-2.1), notwithstanding any other provision of the Act, the amount of the dividend (other than any portion subject to Part IV tax that is not refunded as a consequence of the payment of a dividend by a corporation as part of the series referred to in s. 55(2.1)) is deemed (a) not to be a dividend received by the dividend recipient; (b) if the dividend is received on a redemption, acquisition or cancellation of a share by its issuing corporation to which s. 84(2) or (3) applies, to be proceeds of disposition of that share, except to the extent the dividend is otherwise included in computing those proceeds; and (c) if para. (b) does not apply, to be a gain of the dividend recipient, for the year in which the dividend was received, from the disposition of a capital property. Part IV tax (s. 186) and ss. 84(2) and (3) are not encoded in this block (named gaps). Bilingual note on para. (b): the English deems the amount to be proceeds of disposition of the share; the French deems it « inclus dans le produit de disposition ». The effect is the same (the amount is in the proceeds, except to the extent already included). Recorded, not resolved.",
        conditions=[
            "s. 55(2) applies to the dividend (s. 55(2.1))",
            "the portion subject to Part IV tax and not refunded as a consequence of a dividend paid as part of the series is carved out",
            "para. (b): the dividend is received on a redemption, acquisition or cancellation of a share by its issuing corporation to which s. 84(2) or (3) applies; except to the extent the dividend is otherwise included in computing the proceeds",
            "para. (c): para. (b) does not apply",
        ],
        overrides=[
            edge("notwithstanding", "any other provision of this Act",
                 "notwithstanding any other provision of this Act, the amount of the dividend",
                 "the charge prevails over the rest of the Act, including the dividend deductions in s. 112 and 138(6); target outside the block."),
            edge("deeming", "the dividend amount, as not a dividend received by the dividend recipient",
                 "not to be a dividend received by the dividend recipient;",
                 "para. (a) deeming; the target is a subject matter."),
            edge("deeming", "the dividend amount, as proceeds of disposition of the share redeemed, acquired or cancelled",
                 "to be proceeds of disposition of the share that is redeemed, acquired or cancelled except to the extent that the dividend is otherwise included in computing those proceeds;",
                 "para. (b) deeming; the target is a subject matter."),
            edge("deeming", "the dividend amount, as a gain from the disposition of a capital property",
                 "to be a gain of the dividend recipient, for the year in which the dividend was received, from the disposition of a capital property.",
                 "para. (c) deeming; the target is a subject matter."),
        ],
        quote="If this subsection applies to a taxable dividend received by a dividend recipient, notwithstanding any other provision of this Act, the amount of the dividend",
        def_links=["ITA-248-TAXDIV", "ITA-248-DIVIDEND", "ITA-54-POD", "ITA-54-CP", "ITA-248-DISP", "ITA-55-2.2", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-2.1", "55(2.1)", "55", "applicationGate", ACT,
        "Application gate for s. 55(2): s. 55(2) applies to a taxable dividend received by a corporation resident in Canada (the “dividend recipient”) as part of a transaction or event or a series of transactions or events if all three conditions are met (s. 55(2) operates only “if this subsection applies”, so these are also the only conditions on which it applies): (a) the dividend recipient is entitled to a deduction for the dividend under s. 112(1) or (2) or 138(6); (b) either (i) one of the purposes of the payment or receipt of the dividend (or, for a dividend under s. 84(3), one of its results) is to effect a significant reduction in the portion of the capital gain that, but for the dividend, would have been realized on a disposition at fair market value of any share immediately before the dividend, or (ii) the dividend (other than one received on a redemption, acquisition or cancellation of a share by its issuer to which s. 84(2) or (3) applies) is received on a share held as capital property by the dividend recipient and one of the purposes of its payment or receipt is to effect (A) a significant reduction in the fair market value of any share, or (B) a significant increase in the cost of property, such that the total of the cost amounts of all the dividend recipient's properties immediately after the dividend is significantly greater than that total immediately before; and (c) the amount of the dividend exceeds the income earned or realized by any corporation after 1971 and before the safe-income determination time that could reasonably be considered to contribute to the capital gain that could be realized on a disposition at fair market value, immediately before the dividend, of the share on which the dividend is received (safe income). “Significant”, “purpose” and safe income beyond the s. 55(5) rules are fixed by case law (named gaps).",
        conditions=[
            "the dividend recipient is a corporation resident in Canada and the dividend is received as part of a transaction, event or series",
            "para. (a): the dividend recipient is entitled to a deduction for the dividend under s. 112(1) or (2) or 138(6)",
            "para. (b): either the subpara. (i) capital-gain-reduction purpose (or, for a s. 84(3) dividend, result), or the subpara. (ii) share-value-reduction or cost-increase purpose for a dividend on a share held as capital property (not an s. 84(2) or (3) redemption dividend)",
            "para. (c): the dividend exceeds " + SAFE,
            "paras. (a), (b) and (c) are conjunctive",
        ],
        overrides=[
            edge("subjectTo", "55(2)",
                 "Subsection (2) applies to a taxable dividend received by a corporation resident in Canada",
                 "s. 55(2.1) gates the application of s. 55(2); the edge sits on s. 55(2.1) where the gating words appear."),
        ],
        quote="Subsection (2) applies to a taxable dividend received by a corporation resident in Canada (in subsections (2) to (2.2) and (2.4) referred to as the dividend recipient ) as part of a transaction or event or a series of transactions or events if",
        def_links=["ITA-248-TAXDIV", "ITA-248-DIVIDEND", "ITA-55-1-SIDT", "ITA-248-CG", "ITA-54-CP", "ITA-248-COSTAMT", "ITA-248-DISP", "ITA-248-PROP", "ITA-55-2.2"],
    ),
    rule(
        "ITA-55-2.2", "55(2.2)", "55", "definition", ACT,
        "For the purpose of applying s. 55(2), (2.1), (2.3) and (2.4), the amount of a stock dividend, and the dividend recipient's entitlement to a deduction under s. 112(1) or (2) or 138(6) in respect of that amount, are determined as if para. (b) of the definition “amount” in s. 248(1) read: in the case of a stock dividend paid by a corporation, the greater of (i) the amount by which the paid-up capital of the paying corporation is increased by reason of the payment of the dividend, and (ii) the fair market value of the share or shares issued as a stock dividend at the time of payment. Formula: greater(pucIncrease, fmvStockDividendShares).",
        conditions=["only for the purposes of s. 55(2), (2.1), (2.3) and (2.4)"],
        overrides=[
            edge("exception", "248(1)",
                 "are to be determined as if paragraph (b) of the definition amount in subsection 248(1) read as follows:",
                 "a read-as: for these purposes the stock dividend amount is the greater of the paid-up capital increase and the fair market value of the shares issued, displacing para. (b) of the definition amount (ITA-248-AMOUNT, provision 248(1)). Typed exception, as the house types a read-as that replaces another provision's words (the s. 118.6 read-as in ita-non-refundable-credits); s. 55(2.5) is typed deeming because it deems a value of a subject matter, not the text of a provision."),
        ],
        quote="For the purpose of applying subsections (2), (2.1), (2.3) and (2.4), the amount of a stock dividend and the dividend recipient’s entitlement to a deduction under subsection 112(1) or (2) or 138(6) in respect of the amount of that dividend are to be determined as if paragraph (b) of the definition",
        formula=greater(var("pucIncrease"), var("fmvStockDividendShares")),
        def_links=["ITA-248-AMOUNT", "ITA-248-STOCKDIV", "ITA-248-PUC", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-2.3-A", "55(2.3)(a)", "55", "definition", ACT,
        "If s. 55(2.3) applies in respect of a stock dividend (the s. 55(2.4) gate, ITA-55-2.4), (a) the amount of the stock dividend is deemed, for the purpose of s. 55(2), to be a separate taxable dividend to the extent of the portion of the amount that does not exceed the safe income on the share on which the dividend is received. Formula: lesser(stockDividendAmount, safeIncome), with stockDividendAmount as determined under s. 55(2.2).",
        conditions=[
            "s. 55(2.3) applies in respect of the stock dividend (s. 55(2.4))",
            "only for the purpose of s. 55(2)",
            "safeIncome is " + SAFE,
        ],
        overrides=[
            edge("deeming", "the stock dividend amount, as a separate taxable dividend up to safe income",
                 "the amount of the stock dividend is deemed for the purpose of subsection (2) to be a separate taxable dividend to the extent of the portion of the amount that does not exceed the amount of the income earned or realized by any corporation",
                 "para. (a) deeming; the target is a subject matter."),
        ],
        quote="If this subsection applies in respect of a stock dividend (a) the amount of the stock dividend is deemed for the purpose of subsection (2) to be a separate taxable dividend to the extent of the portion of the amount that does not exceed the amount of the income earned or realized by any corporation",
        formula=lesser(var("stockDividendAmount"), var("safeIncome")),
        def_links=["ITA-248-STOCKDIV", "ITA-248-TAXDIV", "ITA-55-2.2", "ITA-55-1-SIDT", "ITA-248-CG", "ITA-248-DISP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-2.3-B", "55(2.3)(b)", "55", "definition", ACT,
        "If s. 55(2.3) applies in respect of a stock dividend, (b) the amount of the separate taxable dividend under para. (a) is deemed to reduce the safe income on the share on which the dividend is received. Formula: safeIncome - lesser(stockDividendAmount, safeIncome), the para. (a) amount taken from safe income; the result is never negative because the para. (a) amount does not exceed safe income.",
        conditions=[
            "s. 55(2.3) applies in respect of the stock dividend (s. 55(2.4))",
            "safeIncome is " + SAFE,
        ],
        overrides=[
            edge("deeming", "the safe income on the share, as reduced by the separate taxable dividend",
                 "the amount of the separate taxable dividend referred to in paragraph (a) is deemed to reduce the amount of the income earned or realized by any corporation",
                 "para. (b) deeming; the target is a subject matter."),
        ],
        quote="the amount of the separate taxable dividend referred to in paragraph (a) is deemed to reduce the amount of the income earned or realized by any corporation",
        formula=sub(var("safeIncome"), lesser(var("stockDividendAmount"), var("safeIncome"))),
        def_links=["ITA-55-2.3-A", "ITA-55-1-SIDT", "ITA-248-TAXDIV", "ITA-248-CG", "ITA-55-2.2", "ITA-248-DIVIDEND", "ITA-248-DISP", "ITA-248-STOCKDIV"],
    ),
    rule(
        "ITA-55-2.4", "55(2.4)", "55", "applicationGate", ACT,
        "Application gate for s. 55(2.3): s. 55(2.3) applies in respect of a stock dividend if (a) a dividend recipient holds a share on which it receives the stock dividend; (b) the fair market value of the share or shares issued as the stock dividend exceeds the amount by which the paid-up capital of the paying corporation is increased because of the dividend; and (c) s. 55(2) would apply to the dividend if s. 55(2.1) were read without its para. (c) (the safe-income test). Section 55(2.3) operates only “if this subsection applies”, so these are also the only conditions on which it applies.",
        conditions=[
            "para. (a): a dividend recipient holds the share on which it receives the stock dividend",
            "para. (b): the fair market value of the shares issued as the stock dividend exceeds the paid-up capital increase",
            "para. (c): s. 55(2) would apply if s. 55(2.1) were read without para. (c)",
            "paras. (a), (b) and (c) are conjunctive",
        ],
        overrides=[
            edge("subjectTo", "55(2.3)(a)",
                 "Subsection (2.3) applies in respect of a stock dividend if",
                 "s. 55(2.4) gates the application of s. 55(2.3); the edge sits on s. 55(2.4) where the gating words appear. The gate reaches both paragraphs of s. 55(2.3); this edge names para. (a) and the next names para. (b)."),
            edge("subjectTo", "55(2.3)(b)",
                 "Subsection (2.3) applies in respect of a stock dividend if"),
            edge("exception", "55(2.1)",
                 "if subsection (2.1) were read without reference to its paragraph (c)",
                 "a read-without of s. 55(2.1)(c) (the safe-income test) for the hypothetical test in para. (c) only."),
        ],
        quote="Subsection (2.3) applies in respect of a stock dividend if (a) a dividend recipient holds a share upon which it receives the stock dividend;",
        def_links=["ITA-248-STOCKDIV", "ITA-248-PUC", "ITA-55-2.2", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-2.5", "55(2.5)", "55", "definition", ACT,
        "For the purpose of applying clause 55(2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the fair market value of any share is determined as if the fair market value of the share immediately before the dividend were increased by the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share. Formula: fmvShare + excess(fmvDividend, fmvShare), the deemed pre-dividend value of the share.",
        conditions=["only for the purpose of clause 55(2.1)(b)(ii)(A)"],
        overrides=[
            edge("deeming", "the fair market value of the share immediately before the dividend, for clause 55(2.1)(b)(ii)(A)",
                 "is to be determined as if the fair market value of the share, immediately before the dividend, was increased by an amount equal to the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share",
                 "an as-if increase of the share's value; the target is a subject matter."),
        ],
        quote="For the purpose of applying clause (2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the fair market value of any share is to be determined as if the fair market value of the share, immediately before the dividend, was increased by an amount equal to the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share.",
        formula=add(var("fmvShare"), excess(var("fmvDividend"), var("fmvShare"))),
        def_links=["ITA-248-DIVIDEND"],
    ),
    # =====================================================================
    # s. 55(3) to (3.5): the exclusions and their interpretation
    # =====================================================================
    rule(
        "ITA-55-3-A", "55(3)(a)", "55", "exemption", "a corporation that receives a dividend (the dividend recipient)",
        "Section 55(2) does not apply to a dividend received by a corporation (the “dividend recipient”) (a) on a redemption, acquisition or cancellation of a share by its issuing corporation to which s. 84(2) or (3) applies, if, as part of the transaction, event or series in which the dividend is received, there was not at any particular time (i) a disposition of property (other than money disposed of on paying a dividend or reducing paid-up capital, and property disposed of for proceeds not less than its fair market value) to a person or partnership that was an unrelated person immediately before that time; (ii) a significant increase (other than as a consequence of a disposition of shares for proceeds not less than their fair market value) in the total direct interest in any corporation of one or more unrelated persons or partnerships; (iii) a disposition to an unrelated person of (A) shares of the corporation that paid the dividend (the “dividend payer”) or (B) property (other than shares of the dividend recipient) more than 10% of whose fair market value was, at any time during the series, derived from any combination of shares and debt of the dividend payer; (iv) after the dividend was received, a disposition to an unrelated person of (A) shares of the dividend recipient or (B) property more than 10% of whose fair market value was, at any time during the series, derived from any combination of shares and debt of the dividend recipient; or (v) a significant increase in the total of all direct interests in the dividend payer of one or more unrelated persons. “Unrelated person” and the other interpretation rules for this paragraph are in s. 55(3.01) (ITA-55-3.01-A to -H).",
        conditions=[
            "the dividend is received on a redemption, acquisition or cancellation of a share by its issuing corporation to which s. 84(2) or (3) applies",
            "none of the events in subparas. (i) to (v) occurred at any particular time as part of the transaction, event or series",
            "unrelated status is tested immediately before the particular time",
            "subpara. (iv) counts only dispositions after the dividend was received",
            "subpara. (i) excludes money disposed of on the payment of a dividend or on a reduction of the paid-up capital of a share, and property disposed of for proceeds not less than its fair market value",
            "subpara. (ii) excludes an increase that is a consequence of a disposition of shares for proceeds of disposition not less than their fair market value",
            "subpara. (iii)(B) excludes shares of the capital stock of the dividend recipient and reaches property more than 10% of whose fair market value was, at any time during the series, derived from any combination of shares and debt of the dividend payer",
            "subpara. (iv)(B) reaches property more than 10% of whose fair market value was, at any time during the series, derived from any combination of shares and debt of the dividend recipient",
        ],
        overrides=[
            edge("exception", "55(2)",
                 "Subsection 55(2) does not apply to any dividend received by a corporation",
                 "s. 55(3) takes the dividends described in paras. (a) and (b) out of s. 55(2); this edge is the para. (a) branch, the next rule carries the para. (b) branch on the same words."),
        ],
        quote="in the case of a dividend that is received on a redemption, acquisition or cancellation of a share, by the corporation that issued the share, to which subsection 84(2) or (3) applies, if, as part of a transaction or event or a series of transactions or events as a part of which the dividend is received, there was not at any particular time",
        amounts=[("derived_fmv_fraction", 1, 10)],
        def_links=["ITA-55-3.01-A", "ITA-248-DIVIDEND", "ITA-248-DISP", "ITA-248-PROP", "ITA-54-POD", "ITA-248-PUC", "ITA-55-3.01-B", "ITA-55-3.01-C", "ITA-55-3.01-D", "ITA-55-3.01-E", "ITA-55-3.01-F", "ITA-55-3.01-G", "ITA-55-3.01-H"],
    ),
    rule(
        "ITA-55-3-B", "55(3)(b)", "55", "exemption", "a corporation that receives a dividend (the dividend recipient)",
        "Section 55(2) does not apply to a dividend received by a corporation (b) if the dividend was received (i) in the course of a reorganization in which (A) a distributing corporation made a distribution to one or more transferee corporations, and (B) the distributing corporation was wound up, or all its shares owned by each transferee corporation immediately before the distribution were redeemed or cancelled otherwise than on an exchange to which s. 51(1), 85(1) or 86(1) applies, and (ii) on a permitted redemption in relation to the distribution or on the winding-up of the distributing corporation. Section 55(3.1) (ITA-55-3.1-A to -D) takes some of these dividends back into s. 55(2).",
        conditions=[
            "the dividend is received in the course of a reorganization in which a distributing corporation made a distribution to one or more transferee corporations",
            "the distributing corporation was wound up, or all its shares owned by each transferee corporation immediately before the distribution were redeemed or cancelled otherwise than on an exchange to which s. 51(1), 85(1) or 86(1) applies",
            "the dividend is received on a permitted redemption in relation to the distribution or on the winding-up of the distributing corporation",
        ],
        overrides=[
            edge("exception", "55(2)",
                 "Subsection 55(2) does not apply to any dividend received by a corporation"),
        ],
        quote="in the course of a reorganization in which (A) a distributing corporation made a distribution to one or more transferee corporations, and",
        def_links=["ITA-55-1-DIST", "ITA-55-1-PRED", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.01-A", "55(3.01)(a)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), an “unrelated person” is a person (other than the dividend recipient) to whom the dividend recipient is not related, or a partnership any member of which (other than the dividend recipient) is not related to the dividend recipient. Related persons (s. 251, as read under s. 55(5)(e)) are not encoded in this block (named gap).",
        quote="an unrelated person means a person (other than the dividend recipient) to whom the dividend recipient is not related or a partnership any member of which (other than the dividend recipient) is not related to the dividend recipient;",
    ),
    rule(
        "ITA-55-3.01-B", "55(3.01)(b)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a corporation formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations.",
        overrides=[
            edge("deeming", "a corporation formed by amalgamation, as the same corporation as each predecessor, for para. 55(3)(a)",
                 "a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations;",
                 "deeming; the target is a subject matter."),
        ],
        quote="a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations;",
    ),
    rule(
        "ITA-55-3.01-C", "55(3.01)(c)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), where there has been a winding-up of a corporation to which s. 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary. Section 88(1) is not encoded in this block (named gap).",
        conditions=[
            "there has been a winding-up of a corporation to which s. 88(1) applies",
        ],
        overrides=[
            edge("deeming", "the parent on a s. 88(1) winding-up, as the same corporation as the subsidiary, for para. 55(3)(a)",
                 "(c) where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary;",
                 "deeming; the target is a subject matter. The words begin at the paragraph letter so they occur once in s. 55 (the definition specified corporation (f) has the same sentence)."),
        ],
        quote="(c) where there has been a winding-up of a corporation to which subsection 88(1) applies, the parent is deemed to be the same corporation as, and a continuation of, the subsidiary;",
    ),
    rule(
        "ITA-55-3.01-D", "55(3.01)(d)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), proceeds of disposition are determined without reference to (i) subpara. (j)(i) of the definition “proceeds of disposition” in s. 54 and (ii) s. 93.",
        conditions=[
            "only for the purposes of para. 55(3)(a)",
        ],
        overrides=[
            edge("exception", "subparagraph (j)(i) of the definition proceeds of disposition in section 54",
                 "proceeds of disposition are to be determined without reference to",
                 "a read-without: for para. 55(3)(a), subpara. (j)(i) of the s. 54 definition (encoded in the dependency in summary, ITA-54-POD) and s. 93 do not apply in determining proceeds. Target is a subparagraph of a definition, not a rule provision, so it is not marked encoded."),
            edge("exception", "93",
                 "proceeds of disposition are to be determined without reference to"),
        ],
        quote="proceeds of disposition are to be determined without reference to (i) subparagraph (j)(i) of the definition",
        def_links=["ITA-54-POD", "ITA-248-DISP"],
    ),
    rule(
        "ITA-55-3.01-E", "55(3.01)(e)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), notwithstanding any other provision of the Act, where a non-resident person disposes of a property in a taxation year and the gain or loss is not included in computing the person's taxable income earned in Canada for the year, the person is deemed to have disposed of the property for proceeds of disposition less than its fair market value, unless, under the income tax laws of the country in which the person is resident, the gain or loss is computed as if the property were disposed of for proceeds not less than its fair market value and the gain or loss so computed is recognized for the purposes of those laws.",
        conditions=[
            "the disposing person is non-resident",
            "the gain or loss is not included in computing the person's taxable income earned in Canada for the year",
            "the deeming does not apply where the foreign law computes the gain or loss at not less than fair market value and recognizes it",
        ],
        overrides=[
            edge("notwithstanding", "any other provision of this Act",
                 "notwithstanding any other provision of this Act, where",
                 "target outside the block."),
            edge("deeming", "the non-resident's disposition, as one for proceeds less than fair market value",
                 "the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value",
                 "deeming; the target is a subject matter. The unless clause is carried in conditions."),
        ],
        quote="where a non-resident person disposes of a property in a taxation year and the gain or loss from the disposition is not included in computing the person’s taxable income earned in Canada for the year, the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value unless,",
        def_links=["ITA-248-NONRES", "ITA-248-TIEC", "ITA-54-POD", "ITA-248-DISP", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-3.01-F", "55(3.01)(f)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a significant increase in the total direct interest in a corporation that would otherwise be described in subpara. 55(3)(a)(ii) is deemed not to be so described if the increase resulted from the issuance of shares of the corporation solely for money and the shares were redeemed, acquired or cancelled by the corporation before the dividend was received.",
        conditions=[
            "the increase resulted from the issuance of shares of the corporation solely for money",
            "the shares were redeemed, acquired or cancelled by the corporation before the dividend was received",
        ],
        overrides=[
            edge("deeming", "the increase, as not described in subpara. 55(3)(a)(ii)",
                 "is deemed not to be described in that subparagraph if the increase was the result of the issuance of shares of the capital stock of the corporation solely for money",
                 "deeming; the target is a subject matter (an event's classification)."),
        ],
        quote="a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subparagraph (3)(a)(ii) is deemed not to be described in that subparagraph",
        def_links=["ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.01-G", "55(3.01)(g)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a disposition of property that would otherwise be described in subpara. 55(3)(a)(i), or a significant increase in the total direct interest in a corporation that would otherwise be described in subpara. 55(3)(a)(ii), is deemed not to be so described if (i) the dividend payer was related to the dividend recipient immediately before the dividend was received, (ii) the dividend payer did not, as part of the series that includes the receipt of the dividend, cease to be related to the dividend recipient, (iii) the disposition or increase occurred before the dividend was received, (iv) the disposition or increase was the result of the disposition of shares to, or the acquisition of shares of, a particular corporation, and (v) when the dividend was received, all the shares of the dividend recipient and the dividend payer were owned by the particular corporation, a corporation controlling it, a corporation it controls, or any combination of them. Control (s. 256) and related persons (s. 251) are named gaps.",
        conditions=[
            "all of subparas. (i) to (v) are met",
            "subparas. (i) and (ii): the dividend payer was related to the dividend recipient immediately before the dividend was received and did not cease to be related to it as part of the series",
        ],
        overrides=[
            edge("deeming", "the disposition or increase, as not described in subpara. 55(3)(a)(i) or (ii)",
                 "is deemed not to be described in those subparagraphs if",
                 "deeming; the target is a subject matter (an event's classification)."),
        ],
        quote="a disposition of property that would, but for this paragraph, be described in subparagraph (3)(a)(i), or a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subparagraph (3)(a)(ii), is deemed not to be described in those subparagraphs if",
        def_links=["ITA-248-DISP", "ITA-248-PROP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.01-H", "55(3.01)(h)", "55", "definition", ACT,
        "For the purposes of para. 55(3)(a), a winding-up of a subsidiary wholly-owned corporation to which s. 88(1) applies, or an amalgamation to which s. 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations, is deemed not to result in a significant increase in the total direct interest, or in the total of all direct interests, in the subsidiary or subsidiaries. Sections 87(11) and 88(1) are not encoded in this block (named gaps).",
        conditions=[
            "a winding-up of a subsidiary wholly-owned corporation to which s. 88(1) applies, or an amalgamation to which s. 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations",
        ],
        overrides=[
            edge("deeming", "the winding-up or amalgamation, as not a significant increase in direct interest",
                 "is deemed not to result in a significant increase in the total direct interest, or in the total of all direct interests, in the subsidiary or subsidiaries, as the case may be.",
                 "deeming; the target is a subject matter."),
        ],
        quote="a winding-up of a subsidiary wholly-owned corporation to which subsection 88(1) applies, or an amalgamation to which subsection 87(11) applies of a corporation with one or more subsidiary wholly-owned corporations,",
        def_links=["ITA-248-SWOC"],
    ),
    rule(
        "ITA-55-3.02", "55(3.02)", "55", "definition", ACT,
        "For the purposes of the definition “distribution” in s. 55(1), where the transfer referred to in that definition is by a specified corporation to an acquiror described in the definition “specified corporation”, the references in “distribution” to (a) “each type of property” are read as “property”, and (b) “property of that type” is read as “property”.",
        conditions=["the transfer is by a specified corporation to an acquiror described in the definition specified corporation"],
        overrides=[
            edge("exception", "55(1)",
                 "(a) “each type of property” shall be read as “property”;",
                 "a read-as that displaces the type-by-type test in the definition distribution (ITA-55-1-DIST) for a specified corporation's transfer to an acquiror. The target 55(1) resolves to the s. 55(1) definition rules; the definition affected is distribution. This edge carries para. (a), the next para. (b)."),
            edge("exception", "55(1)",
                 "(b) “property of that type” shall be read as “property”."),
        ],
        quote="For the purposes of the definition distribution in subsection (1), where the transfer referred to in that definition is by a specified corporation to an acquiror described in the definition specified corporation in subsection (1),",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SCORP", "ITA-248-PROP"],
    ),
    rule(
        "ITA-55-3.1-A", "55(3.1)(a)", "55", "applicationGate", ACT,
        "Notwithstanding s. 55(3), a dividend to which s. 55(2) would apply but for para. 55(3)(b) is not excluded from s. 55(2) where (a) in contemplation of and before a distribution (other than one by a specified corporation) made in the course of the reorganization in which the dividend was received, property became property of the distributing corporation, a corporation controlled by it, or a predecessor corporation of either, otherwise than as a result of (i) an amalgamation of corporations each related to the distributing corporation, (ii) an amalgamation of a predecessor corporation of the distributing corporation and one or more corporations it controls, (iii) a reorganization in which a dividend was received to which s. 55(2) would apply but for para. 55(3)(b), or (iv) a disposition of property (A) by any of those corporations to a corporation controlled by the distributing corporation or its predecessor, (B) by a corporation so controlled to the distributing corporation or predecessor, or (C) by any of those corporations for consideration consisting only of money or non-convertible indebtedness, or any combination of them. Control (s. 256) and related persons (s. 251) are named gaps.",
        conditions=[
            "the dividend is one to which s. 55(2) would apply but for para. 55(3)(b)",
            "the distribution is not by a specified corporation",
            "the property became property of the listed corporations in contemplation of and before the distribution, otherwise than by a route in subparas. (i) to (iv)",
            "the routes in subparas. (i) to (iv) that do not count: an amalgamation of corporations each related to the distributing corporation; an amalgamation of a predecessor corporation with corporations it controls; a reorganization in which a dividend was received to which s. 55(2) would apply but for para. 55(3)(b); and the dispositions listed in clauses (iv)(A) to (C), within the group or for money or non-convertible indebtedness only",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)",
                 "Notwithstanding subsection 55(3)",
                 "s. 55(3.1) takes back into s. 55(2) a dividend the para. 55(3)(b) exclusion would otherwise remove; the words name s. 55(3) whole, and the override operates on para. (b). The same words carry the edges on ITA-55-3.1-B to -D."),
            edge("subjectTo", "55(2)",
                 "is not excluded from the application of subsection 55(2) where",
                 "the gate reapplies s. 55(2) in the para. (a) circumstances; the edge sits on s. 55(3.1) where the gating words appear. The same words carry the edges on ITA-55-3.1-B to -D."),
        ],
        quote="in contemplation of and before a distribution (other than a distribution by a specified corporation) made in the course of the reorganization in which the dividend was received, property became property of the distributing corporation,",
        def_links=["ITA-55-1-DIST", "ITA-55-1-SCORP", "ITA-248-PROP", "ITA-248-DISP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.1-B", "55(3.1)(b)", "55", "applicationGate", ACT,
        "Notwithstanding s. 55(3), a dividend to which s. 55(2) would apply but for para. 55(3)(b) is not excluded from s. 55(2) where (b) the dividend was received as part of a series of transactions or events in which (i) a person or partnership (the “vendor”) disposed of property that is (A)(I) a share of a distributing corporation that made a distribution as part of the series or of a transferee corporation in relation to it, or (II) property 10% or more of whose fair market value was, at any time during the series, derived from such shares, where (B) the vendor (other than a qualified person in relation to the distribution) was at any time during the series a specified shareholder of the distributing or transferee corporation, and (C) the property, or property substituted for it (other than property received by the transferee corporation on the distribution), was acquired (otherwise than on a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution) by a person (other than the vendor) who was not related to the vendor or ceased to be related as part of the series, or by a partnership; (ii) control of a distributing corporation that made a distribution as part of the series, or of a transferee corporation in relation to that distributing corporation, was acquired by any person or group of persons, otherwise than as a result of a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution; or (iii) in contemplation of the distribution, a share of the distributing corporation was acquired (otherwise than on a permitted acquisition or permitted exchange or on an amalgamation of 2 or more predecessor corporations of the distributing corporation) by (A) a transferee corporation, or a person or partnership not dealing at arm's length with it, from a person to whom the acquiror was not related or from a partnership, (B) a person or member of a group who acquired control of the distributing corporation as part of the series, (C) a partnership any interest in which is held, directly or indirectly, by a clause (B) person, or (D) a person or partnership not dealing at arm's length with a clause (B) person or clause (C) partnership. Interpretation: s. 55(3.2) (ITA-55-3.2-A to -H), and s. 55(3.3) and (3.4) for specified shareholder. Bilingual and typographic note: the English text of subparas. (i)(C) and (ii) prints “the (distribution)” with stray parentheses; the reading is “the distribution”. Clause (iii)(A) refers to “the acquiror”, a term this paragraph does not introduce (it is introduced in the definitions “permitted exchange” and “specified corporation”); recorded, not resolved. Series (s. 248(10)), control (s. 256), related persons and arm's length (s. 251) and substituted property (s. 248(5)) are named gaps.",
        conditions=[
            "the dividend is one to which s. 55(2) would apply but for para. 55(3)(b)",
            "the dividend was received as part of a series in which any of subparas. (i), (ii) or (iii) occurred",
            "subpara. (i)(A)(II): the 10% threshold is 10% or more of fair market value at any time during the series",
            "subpara. (i)(B): the vendor is not a qualified person in relation to the distribution and was, at any time during the series, a specified shareholder of the distributing or transferee corporation",
            "subpara. (i)(C): property received by the transferee corporation on the distribution is excluded; the acquisition is otherwise than on a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution; the acquirer is a person other than the vendor who was not related to the vendor or ceased to be related as part of the series, or a partnership",
            "subpara. (ii): the corporation whose control is acquired is a distributing corporation that made a distribution as part of the series, or a transferee corporation in relation to that distributing corporation; control acquired otherwise than as a result of a permitted acquisition, permitted exchange or permitted redemption in relation to the distribution",
            "subpara. (iii): the share is acquired otherwise than on a permitted acquisition or permitted exchange in relation to the distribution, or on an amalgamation of 2 or more predecessor corporations of the distributing corporation",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)"),
            edge("subjectTo", "55(2)", "is not excluded from the application of subsection 55(2) where"),
        ],
        quote="the dividend was received as part of a series of transactions or events in which (i) a person or partnership (referred to in this subparagraph as the “vendor”) disposed of property and",
        amounts=[("derived_fmv_fraction", 1, 10)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-QP", "ITA-55-1-PACQ", "ITA-55-1-PEX", "ITA-55-1-PRED", "ITA-248-SPECSH", "ITA-248-DISP", "ITA-248-PROP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.1-C", "55(3.1)(c)", "55", "applicationGate", ACT,
        "Notwithstanding s. 55(3), a dividend to which s. 55(2) would apply but for para. 55(3)(b) is not excluded from s. 55(2) where (c) the dividend was received by a transferee corporation from a distributing corporation that, immediately after the reorganization in which a distribution was made and the dividend received, was not related to the transferee corporation, and the total fair market value, at acquisition, of properties that (i) were acquired, as part of the series of transactions or events that includes the receipt of the dividend, by a person (other than the transferee corporation) not related to the transferee corporation, or who ceased to be related as part of the series, or by a partnership, otherwise than (A) by a disposition in the ordinary course of business or before the distribution solely for money or non-convertible indebtedness, (B) on a permitted acquisition, or (C) on an amalgamation of corporations related to each other immediately before it, and (ii) are properties (other than money, non-convertible indebtedness, shares of the transferee corporation, and property more than 10% of whose fair market value is attributable to such shares) that (A) the transferee corporation received on the distribution, (B) more than 10% of whose fair market value was, at any time after the distribution and before the end of the series, attributable to clause (A) or (C) property (other than money and non-convertible indebtedness), or (C) to which the fair market value of clause (A) property was at any time in the series wholly or partly attributable, is greater than 10% of the fair market value, at the time of the distribution, of all the property (other than money and non-convertible indebtedness) the transferee corporation received on the distribution. Section 55(3.5) (ITA-55-3.5) treats an amalgamation of related corporations as a continuation for this paragraph. “Ordinary course of business” is a case-law term (named gap).",
        conditions=[
            "the dividend is one to which s. 55(2) would apply but for para. 55(3)(b)",
            "subpara. (i): a property counts only if acquired otherwise than (A) as a result of a disposition in the ordinary course of business, or before the distribution for consideration consisting solely of money or non-convertible indebtedness, (B) on a permitted acquisition in relation to a distribution, or (C) as a result of an amalgamation of 2 or more corporations related to each other immediately before it",
            "subpara. (ii): money, non-convertible indebtedness, shares of the transferee corporation and property more than 10% of whose fair market value is attributable to such shares are excluded; clause (B) counts attribution only to property other than money and non-convertible indebtedness",
            "the distributing corporation was not related to the transferee corporation immediately after the reorganization",
            "the acquired-property total is greater than 10% of the fair market value, at the time of the distribution, of the property (other than money and non-convertible indebtedness) received by the transferee corporation on the distribution",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)"),
            edge("subjectTo", "55(2)", "is not excluded from the application of subsection 55(2) where"),
        ],
        quote="the dividend was received by a transferee corporation from a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation",
        amounts=[("acquired_property_fmv_fraction", 1, 10), ("attributable_fmv_fraction", 1, 10)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PACQ", "ITA-248-PROP", "ITA-248-DISP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.1-D", "55(3.1)(d)", "55", "applicationGate", ACT,
        "Notwithstanding s. 55(3), a dividend to which s. 55(2) would apply but for para. 55(3)(b) is not excluded from s. 55(2) where (d) the dividend was received by a distributing corporation that, immediately after the reorganization in which a distribution was made and the dividend received, was not related to the transferee corporation that paid the dividend, and the total fair market value, at acquisition, of properties that (i) were acquired, as part of the series of transactions or events that includes the receipt of the dividend, by a person (other than the distributing corporation) not related to the distributing corporation, or who ceased to be related as part of the series, or by a partnership, otherwise than (A) by a disposition in the ordinary course of business or before the distribution solely for money or non-convertible indebtedness, (B) on a permitted acquisition, or (C) on an amalgamation of corporations related to each other immediately before it, and (ii) are properties (other than money, non-convertible indebtedness, shares of the distributing corporation, and property more than 10% of whose fair market value is attributable to such shares) that (A) the distributing corporation owned immediately before the distribution and did not dispose of on it, (B) more than 10% of whose fair market value was, at any time after the distribution and before the end of the series, attributable to clause (A) or (C) property (other than money and non-convertible indebtedness), or (C) to which the fair market value of clause (A) property was at any time in the series wholly or partly attributable, is greater than 10% of the fair market value, at the time of the distribution, of all the property (other than money and non-convertible indebtedness) the distributing corporation owned immediately before that time and did not dispose of on the distribution. Section 55(3.5) (ITA-55-3.5) applies to this paragraph as to para. (c).",
        conditions=[
            "the dividend is one to which s. 55(2) would apply but for para. 55(3)(b)",
            "subpara. (i): a property counts only if acquired otherwise than (A) as a result of a disposition in the ordinary course of business, or before the distribution for consideration consisting solely of money or non-convertible indebtedness, (B) on a permitted acquisition in relation to a distribution, or (C) as a result of an amalgamation of 2 or more corporations related to each other immediately before it",
            "subpara. (ii): money, non-convertible indebtedness, shares of the distributing corporation and property more than 10% of whose fair market value is attributable to such shares are excluded; clause (B) counts attribution only to property other than money and non-convertible indebtedness",
            "the distributing corporation was not related to the paying transferee corporation immediately after the reorganization",
            "the acquired-property total is greater than 10% of the fair market value, at the time of the distribution, of the property (other than money and non-convertible indebtedness) the distributing corporation kept",
        ],
        overrides=[
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)"),
            edge("subjectTo", "55(2)", "is not excluded from the application of subsection 55(2) where"),
        ],
        quote="the dividend was received by a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation that paid the dividend",
        amounts=[("acquired_property_fmv_fraction", 1, 10), ("attributable_fmv_fraction", 1, 10)],
        def_links=["ITA-55-1-DIST", "ITA-55-1-PACQ", "ITA-248-PROP", "ITA-248-DISP", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-3.2-A", "55(3.2)(a)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (a) in determining whether the vendor in subpara. 55(3.1)(b)(i) is at any time a specified shareholder of a transferee or distributing corporation, the references in the definition “specified shareholder” in s. 248(1) to “taxpayer” are read as “person or partnership”. Bilingual note: the French adds « avec les adaptations nécessaires » to the read-as; the English has no such words. Recorded, not resolved.",
        conditions=["only for para. 55(3.1)(b), and only for the vendor in subpara. (i)"],
        overrides=[
            edge("exception", "248(1)",
                 "the references in the definition specified shareholder in subsection 248(1) to “taxpayer” shall be read as “person or partnership”;",
                 "a read-as of the s. 248(1) definition (ITA-248-SPECSH); the target is one definition among many under the provision 248(1), so the edge names the provision 248(1), which resolves to the s. 248(1) definition rules of this slice."),
        ],
        quote="in determining whether the vendor referred to in subparagraph 55(3.1)(b)(i) is at any time a specified shareholder of a transferee corporation or of a distributing corporation,",
        def_links=["ITA-248-SPECSH", "ITA-55-1-DIST"],
    ),
    rule(
        "ITA-55-3.2-B", "55(3.2)(b)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (b) a corporation formed by the amalgamation of 2 or more corporations (each a “predecessor corporation”) is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
        overrides=[
            edge("deeming", "a corporation formed by amalgamation, as the same corporation as each predecessor, for para. 55(3.1)(b)",
                 "shall be deemed to be the same corporation as, and a continuation of, each of the predecessor corporations;",
                 "deeming; the target is a subject matter."),
        ],
        quote="a corporation that is formed by the amalgamation of 2 or more corporations (each of which is referred to in this paragraph as a “predecessor corporation”) shall be deemed to be the same corporation as, and a continuation of, each of the predecessor corporations;",
    ),
    rule(
        "ITA-55-3.2-C", "55(3.2)(c)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (c) subject to para. 55(3.2)(d), each particular person who acquired a share of a distributing corporation in contemplation of a distribution by it is deemed, in respect of that acquisition, not to be related to the person from whom the share was acquired, unless (i) the particular person acquired all the shares of the distributing corporation owned by the other person at any time during the series that included the distribution and before the acquisition, or (ii) the particular person was related to the distributing corporation immediately after the reorganization in which the distribution was made.",
        conditions=[
            "the share is acquired in contemplation of a distribution by the distributing corporation",
            "the deeming does not apply where subpara. (i) or (ii) is met",
        ],
        overrides=[
            edge("subjectTo", "55(3.2)(d)",
                 "subject to paragraph 55(3.2)(d)",
                 "para. (d) (a share acquired from a personal trust) prevails over para. (c)."),
            edge("deeming", "the acquirer, as not related to the person from whom the share was acquired",
                 "shall be deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share unless",
                 "deeming; the target is a subject matter."),
        ],
        quote="each particular person who acquired a share of the capital stock of a distributing corporation in contemplation of a distribution by the distributing corporation shall be deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share unless",
        def_links=["ITA-55-1-DIST"],
    ),
    rule(
        "ITA-55-3.2-D", "55(3.2)(d)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (d) where a share is acquired by an individual from a personal trust in satisfaction of all or part of the individual's capital interest in the trust, the individual is deemed, in respect of that acquisition, to be related to the trust.",
        conditions=["the share is acquired from a personal trust in satisfaction of all or part of the individual's capital interest in it"],
        overrides=[
            edge("deeming", "the individual, as related to the personal trust",
                 "the individual shall be deemed, in respect of that acquisition, to be related to the trust;",
                 "deeming; the target is a subject matter."),
        ],
        quote="where a share is acquired by an individual from a personal trust in satisfaction of all or a part of the individual’s capital interest in the trust, the individual shall be deemed, in respect of that acquisition, to be related to the trust;",
        def_links=["ITA-248-PERSTRUST", "ITA-248-CAPINT"],
    ),
    rule(
        "ITA-55-3.2-E", "55(3.2)(e)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (e) subject to para. 55(3.2)(f), where at any time a share of a corporation is redeemed or cancelled (otherwise than on an amalgamation where the only consideration received or receivable for the share is a share of the amalgamated corporation), the corporation is deemed to have acquired the share at that time.",
        conditions=["not where the share is cancelled on an amalgamation for consideration consisting only of a share of the amalgamated corporation"],
        overrides=[
            edge("subjectTo", "55(3.2)(f)",
                 "subject to paragraph 55(3.2)(f)",
                 "para. (f) (redemption on a statutory right of dissent) prevails over para. (e)."),
            edge("deeming", "the redeeming or cancelling corporation, as having acquired the share",
                 "the corporation shall be deemed to have acquired the share at that time;",
                 "deeming; the target is a subject matter."),
        ],
        quote="where at any time a share of the capital stock of a corporation is redeemed or cancelled (otherwise than on an amalgamation where the only consideration received or receivable for the share by the shareholder on the amalgamation is a share of the capital stock of the corporation formed by the amalgamation),",
    ),
    rule(
        "ITA-55-3.2-F", "55(3.2)(f)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (f) where a share is redeemed, acquired or cancelled by the corporation on the exercise of a statutory right of dissent by its holder, the corporation is deemed not to have acquired the share. Statutory right of dissent arises under corporate law, outside the Act (named gap).",
        conditions=[
            "the share is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by its holder",
        ],
        overrides=[
            edge("deeming", "the corporation, as not having acquired the dissenter's share",
                 "the corporation shall be deemed not to have acquired the share;",
                 "deeming; the target is a subject matter."),
        ],
        quote="where a share of the capital stock of a corporation is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by the holder of the share, the corporation shall be deemed not to have acquired the share;",
    ),
    rule(
        "ITA-55-3.2-G", "55(3.2)(g)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (g) control of a corporation is deemed not to have been acquired by a person or group of persons where it is acquired solely because of (i) the incorporation of the corporation, or (ii) the acquisition by an individual of one or more shares for the sole purpose of qualifying as a director.",
        conditions=[
            "control is acquired solely because of the incorporation of the corporation, or the acquisition by an individual of shares for the sole purpose of qualifying as a director",
        ],
        overrides=[
            edge("deeming", "the incorporation or director-qualifying acquisition, as not an acquisition of control",
                 "control of a corporation shall be deemed not to have been acquired by a person or group of persons where it is so acquired solely because of",
                 "deeming; the target is a subject matter."),
        ],
        quote="control of a corporation shall be deemed not to have been acquired by a person or group of persons where it is so acquired solely because of",
    ),
    rule(
        "ITA-55-3.2-H", "55(3.2)(h)", "55", "definition", ACT,
        "For the purpose of para. 55(3.1)(b), (h) in relation to a distribution, each corporation (other than a qualified person in relation to the distribution) that is a shareholder and a specified shareholder of the distributing corporation at any time during a series that includes the distribution is deemed to be a transferee corporation in relation to the distributing corporation. For this paragraph, “specified shareholder” is read as in s. 55(3.3) and, as the paragraph applies for subpara. 55(3.1)(b)(iii), as in s. 55(3.4).",
        conditions=["the corporation is not a qualified person in relation to the distribution", "the corporation is, at any time during a series that includes the distribution, both a shareholder and a specified shareholder of the distributing corporation"],
        overrides=[
            edge("deeming", "the shareholder corporation, as a transferee corporation",
                 "is deemed to be a transferee corporation in relation to the distributing corporation.",
                 "deeming; the target is a subject matter."),
        ],
        quote="in relation to a distribution each corporation (other than a qualified person in relation to the distribution) that is a shareholder and a specified shareholder of the distributing corporation",
        def_links=["ITA-55-1-DIST", "ITA-55-1-QP", "ITA-248-SPECSH"],
    ),
    rule(
        "ITA-55-3.3", "55(3.3)", "55", "definition", ACT,
        "In determining whether a person is a specified shareholder of a corporation for the purposes of subpara. 55(3.1)(b)(i) and para. 55(3.2)(h), the reference in the definition “specified shareholder” in s. 248(1) to “or of any other corporation that is related to the corporation” is read as “or of any other corporation that is related to the corporation and that has a significant direct or indirect interest in any issued shares of the capital stock of the corporation”. See the bilingual note on ITA-55-3.4: in French the passage this subsection replaces is also inside the passage s. 55(3.4) replaces.",
        conditions=["only for subpara. 55(3.1)(b)(i) and para. 55(3.2)(h)"],
        overrides=[
            edge("exception", "248(1)",
                 "the reference in the definition specified shareholder in subsection 248(1) to “or of any other corporation that is related to the corporation” shall be read as",
                 "a read-as narrowing the related-corporation limb of ITA-248-SPECSH; the target is the provision 248(1), which resolves to the s. 248(1) definition rules of this slice."),
        ],
        quote="In determining whether a person is a specified shareholder of a corporation for the purposes of subparagraph 55(3.1)(b)(i) and paragraph 55(3.2)(h),",
        def_links=["ITA-248-SPECSH"],
    ),
    rule(
        "ITA-55-3.4", "55(3.4)", "55", "definition", ACT,
        "In determining whether a person is a specified shareholder of a corporation for the purposes of the definition “qualified person” in s. 55(1), subpara. 55(3.1)(b)(i) and para. 55(3.2)(h) as it applies for subpara. 55(3.1)(b)(iii), the reference in the definition “specified shareholder” in s. 248(1) to “not less than 10% of the issued shares of any class of the capital stock of the corporation” is read as that phrase followed by “other than shares of a specified class (within the meaning of subsection 55(1))”. Bilingual note: the French text replaces a longer passage, « au moins 10 % des actions émises d’une catégorie donnée du capital-actions de la société ou de toute autre société qui est liée à celle-ci », with one ending « et de toute autre société qui est liée à cette société »: “or” becomes « et », and the replaced French passage overlaps the passage s. 55(3.3) replaces (« ou de toute autre société qui est liée à celle-ci »), so in French the two read-as rules collide where both apply (subpara. 55(3.1)(b)(i), and para. 55(3.2)(h) as it applies for subpara. 55(3.1)(b)(iii)); in English they change separate phrases and stack. Recorded, not resolved.",
        conditions=["only for the definition qualified person, subpara. 55(3.1)(b)(i), and para. 55(3.2)(h) as it applies for subpara. 55(3.1)(b)(iii)"],
        overrides=[
            edge("exception", "248(1)",
                 "in the definition specified shareholder in subsection 248(1) is to be read as",
                 "a read-as excluding specified-class shares from the 10% count of ITA-248-SPECSH; the target is the provision 248(1), which resolves to the s. 248(1) definition rules of this slice."),
        ],
        quote="In determining whether a person is a specified shareholder of a corporation for the purposes of the definition qualified person in subsection (1), subparagraph (3.1)(b)(i) and paragraph (3.2)(h) as it applies for the purpose of subparagraph (3.1)(b)(iii),",
        amounts=[("ownership_fraction", 1, 10)],
        def_links=["ITA-248-SPECSH", "ITA-55-1-SCLASS", "ITA-55-1-QP"],
    ),
    rule(
        "ITA-55-3.5", "55(3.5)", "55", "definition", ACT,
        "For the purposes of paras. 55(3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations (each a “predecessor corporation”) that were related to each other immediately before the amalgamation is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
        conditions=["the predecessor corporations were related to each other immediately before the amalgamation"],
        overrides=[
            edge("deeming", "a corporation formed by amalgamation of related corporations, as the same corporation as each predecessor, for paras. 55(3.1)(c) and (d)",
                 "is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
                 "deeming; the target is a subject matter."),
        ],
        quote="For the purposes of paragraphs (3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations",
    ),
    rule(
        "ITA-55-4", "55(4)", "55", "definition", ACT,
        "For the purposes of s. 55, where it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause 2 or more persons to be related to each other, or to cause a corporation to control another corporation, so that s. 55(2) would not otherwise apply to a dividend, those persons are deemed not to be related to each other, or the corporation is deemed not to control the other corporation, as the case may be. “One of the main purposes” is a case-law test (named gap).",
        conditions=[
            "it can reasonably be considered that one of the main purposes of the transactions or events was to cause the relationship or the control",
            "the relationship or control would otherwise keep s. 55(2) from applying to a dividend",
        ],
        overrides=[
            edge("deeming", "the persons, as not related to each other, for s. 55",
                 "those persons shall be deemed not to be related to each other",
                 "first deeming; the target is a subject matter."),
            edge("deeming", "the corporation, as not controlling the other corporation, for s. 55",
                 "the corporation shall be deemed not to control the other corporation",
                 "second deeming; the target is a subject matter."),
        ],
        quote="where it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause 2 or more persons to be related to each other or to cause a corporation to control another corporation, so that subsection 55(2) would, but for this subsection, not apply to a dividend,",
        def_links=["ITA-248-DIVIDEND"],
    ),
    # =====================================================================
    # s. 55(5): applicable rules
    # =====================================================================
    rule(
        "ITA-55-5-A", "55(5)(a)", "55", "definition", ACT,
        "For the purposes of s. 55, (a) where a dividend referred to in s. 55(2) was received by a corporation as part of a transaction, event or series, the portion of a capital gain attributable to any income expected to be earned or realized by a corporation after the safe-income determination time is deemed to be a portion of a capital gain attributable to anything other than income.",
        conditions=[
            "a dividend referred to in s. 55(2) was received by a corporation as part of a transaction, event or series",
        ],
        overrides=[
            edge("deeming", "the portion of a capital gain attributable to expected post-determination income, as attributable to anything other than income",
                 "is deemed to be a portion of a capital gain attributable to anything other than income;",
                 "deeming; the target is a subject matter."),
        ],
        quote="where a dividend referred to in subsection 55(2) was received by a corporation as part of a transaction or event or a series of transactions or events, the portion of a capital gain attributable to any income expected to be earned or realized by a corporation after the safe-income determination time",
        def_links=["ITA-248-CG", "ITA-55-1-SIDT", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-5-B", "55(5)(b)", "55", "definition", ACT,
        "For the purposes of s. 55, (b) the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation is deemed to be the total of (i) its income for the period otherwise determined on the assumption that nothing was deductible under s. 37.1 or para. 20(1)(gg) of the 1952 Act (incomeNoResearchDeduction); (ii) the amount, if any, by which (A) the excess, if any, of the period's capital gains over its taxable capital gains exceeds (B) the excess, if any, of its capital losses over its allowable capital losses; (iii) amounts required to be included under subpara. (iii) as it read for taxation years ending before February 28, 2000 (priorSubparaIiiAmounts); (iv) the amount, if any, by which (A) 1/2 of the amounts required by para. 14(1)(b) to be included in computing the corporation's income in respect of a business carried on by the corporation for taxation years in the period ending after February 27, 2000 and before October 18, 2000 exceeds (B), where the corporation deducted an amount under s. 20(4.2) in respect of a debt established by it to have become a bad debt, or has an allowable capital loss under s. 20(4.3) for such a year, V + W, V being 1/2 of the s. 20(4.2) value for A and W 1/3 of the s. 20(4.2) value for B for the last such year in the period, and (C) in any other case nil; and (v) the amount, if any, by which (A) the amounts so required to be included for taxation years in the period ending after October 17, 2000 exceed (B), on the same condition for such years, X + Y, X being the s. 20(4.2) value for A and Y 1/3 of the s. 20(4.2) value for B for the last such year in the period, and (C) in any other case nil. Formula: incomeNoResearchDeduction + excess(excess(periodCapitalGains, periodTaxableCapitalGains), excess(periodCapitalLosses, periodAllowableCapitalLosses)) + priorSubparaIiiAmounts + excess(1/2 of inclusions14b2000, 1/2 of value20_4_2A_2000 + 1/3 of value20_4_2B_2000) + excess(inclusions14bAfter2000, value20_4_2A_after2000 + 1/3 of value20_4_2B_after2000). Clause (C) is carried by the environment: where neither condition of clause (B) holds, the s. 20(4.2) values are zero. Sections 14(1)(b), 20(4.2), 20(4.3) and 37.1 are not encoded in this block (named gaps).",
        conditions=[
            "the corporation was resident in Canada and not a private corporation throughout the period", "subpara. (i): income otherwise determined is computed on the assumption that no amounts were deductible by the corporation under s. 37.1 (as it applies for taxation years that ended before 1995 in (c)) or para. 20(1)(gg) of the 1952 Act",
            "subpara. (iv) counts taxation years in the period ending after February 27, 2000 and before October 18, 2000",
            "subpara. (v) counts taxation years in the period ending after October 17, 2000",
            "clause (B) of subparas. (iv) and (v) applies only where the corporation deducted under s. 20(4.2) for a bad debt, or has an allowable capital loss because of s. 20(4.3), for such a year; otherwise clause (C), nil",
        ],
        overrides=[
            edge("deeming", "the income earned or realized by a resident non-private corporation for the period",
                 "the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation shall be deemed to be the total of",
                 "deeming of a computed quantity; the target is a subject matter."),
            edge("exception", "37.1",
                 "determined on the assumption that no amounts were deductible by the corporation by reason of section 37.1 of this Act or paragraph 20(1)(gg) of the",
                 "a read-without in subpara. (i): income is computed as if nothing were deductible under s. 37.1 or para. 20(1)(gg) of the 1952 Act. This edge names s. 37.1, the next para. 20(1)(gg) of the 1952 Act. Targets outside the block."),
            edge("exception", "paragraph 20(1)(gg) of the Income Tax Act, chapter 148 of the Revised Statutes of Canada, 1952",
                 "determined on the assumption that no amounts were deductible by the corporation by reason of section 37.1 of this Act or paragraph 20(1)(gg) of the"),
        ],
        quote="the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation shall be deemed to be the total of",
        formula=add(var("incomeNoResearchDeduction"),
                    add(excess(excess(var("periodCapitalGains"), var("periodTaxableCapitalGains")),
                               excess(var("periodCapitalLosses"), var("periodAllowableCapitalLosses"))),
                        add(var("priorSubparaIiiAmounts"),
                            add(excess(rate("1/2", var("inclusions14b2000")),
                                       add(rate("1/2", var("value20_4_2A_2000")), rate("1/3", var("value20_4_2B_2000")))),
                                excess(var("inclusions14bAfter2000"),
                                       add(var("value20_4_2A_after2000"), rate("1/3", var("value20_4_2B_after2000")))))))),
        amounts=[("iv_A_fraction", 1, 2), ("V_fraction", 1, 2), ("W_fraction", 1, 3), ("Y_fraction", 1, 3)],
        def_links=["ITA-248-PRIVCORP", "ITA-248-CG", "ITA-38-AF", "ITA-248-CL", "ITA-248-ACL"],
    ),
    rule(
        "ITA-55-5-C", "55(5)(c)", "55", "definition", ACT,
        "For the purposes of s. 55, (c) the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that (i) nothing was deductible under s. 37.1 (as it applies for taxation years ending before 1995) or para. 20(1)(gg) of the 1952 Act, and (ii) any amount deductible under s. 113 and included in the corporation's capital dividend account under para. (h) of that definition in s. 89(1) was not included in its income. The income otherwise determined and the s. 113 and capital dividend account amounts are not encoded in this block (named gaps).",
        conditions=["the corporation was a private corporation throughout the period", "subpara. (i): income otherwise determined is computed on the assumption that no amounts were deductible by the corporation under s. 37.1 (as it applies for taxation years that ended before 1995 in (c)) or para. 20(1)(gg) of the 1952 Act", "subpara. (ii): income otherwise determined is computed on the assumption that any amount deductible under s. 113 and included in the capital dividend account under para. (h) of that definition in s. 89(1) was not included in the corporation's income"],
        overrides=[
            edge("deeming", "the income earned or realized by a private corporation for the period",
                 "the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that",
                 "deeming of a computed quantity; the target is a subject matter."),
            edge("exception", "37.1",
                 "no amounts were deductible by the corporation under section 37.1 of this Act, as that section applies for taxation years that ended before 1995, or paragraph 20(1)(gg) of the",
                 "subpara. (i) assumption, a read-without of s. 37.1 (for taxation years ending before 1995) and para. 20(1)(gg) of the 1952 Act. This edge names s. 37.1, the next para. 20(1)(gg). Targets outside the block."),
            edge("exception", "paragraph 20(1)(gg) of the Income Tax Act, chapter 148 of the Revised Statutes of Canada, 1952",
                 "no amounts were deductible by the corporation under section 37.1 of this Act, as that section applies for taxation years that ended before 1995, or paragraph 20(1)(gg) of the"),
        ],
        quote="the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that",
        def_links=["ITA-248-PRIVCORP"],
    ),
    rule(
        "ITA-55-5-D", "55(5)(d)", "55", "definition", ACT,
        "For the purposes of s. 55, (d) the income earned or realized by a corporation (the “affiliate”) for a period ending at a time when it was a foreign affiliate of another corporation is deemed to be the lesser of (i) the amount that would be the affiliate's tax-free surplus balance (Income Tax Regulations s. 5905(5.5)) in respect of the other corporation at that time if the Regulations were read without s. 5905(5.6), and (ii) the fair market value at that time of all the issued and outstanding shares of the affiliate. Formula: lesser(taxFreeSurplusBalance, fmvAffiliateShares). The Regulations are not encoded in this block (named gap).",
        conditions=[
            "the period ends at a time when the affiliate was a foreign affiliate of the other corporation",
            "the tax-free surplus balance is computed as if the Regulations were read without s. 5905(5.6)",
        ],
        overrides=[
            edge("deeming", "the income earned or realized by a foreign affiliate for the period",
                 "for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of",
                 "deeming of a computed quantity; the target is a subject matter."),
            edge("exception", "Income Tax Regulations s. 5905(5.6)",
                 "if the Income Tax Regulations were read without reference to their subsection 5905(5.6)",
                 "a read-without in subpara. (i); target outside the statute (the Regulations)."),
        ],
        quote="for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of",
        formula=lesser(var("taxFreeSurplusBalance"), var("fmvAffiliateShares")),
        def_links=["ITA-248-FA"],
    ),
    rule(
        "ITA-55-5-E-I", "55(5)(e)(i)", "55", "definition", ACT,
        "For the purposes of s. 55, in determining whether persons are related, whether a person is a specified shareholder, and whether control of a corporation has been acquired, (e)(i) a person is deemed to deal at arm's length with, and not to be related to, a brother or sister, except where the dividend was received or paid, as part of a transaction, event or series, by a corporation a share of which is a qualified small business corporation share or a share of a family farm or fishing corporation within s. 110.6(1). Those s. 110.6(1) terms are not encoded in this block (named gap).",
        conditions=[
            "the deeming does not apply where the dividend was received or paid, as part of a transaction, event or series, by a corporation a share of which is a qualified small business corporation share or a share of a family farm or fishing corporation (s. 110.6(1))",
        ],
        overrides=[
            edge("deeming", "siblings, as dealing at arm's length and not related",
                 "a person shall be deemed to be dealing with another person at arm’s length and not to be related to the other person if the person is the brother or sister of the other person,",
                 "deeming; the target is a subject matter. The except clause is carried in conditions."),
        ],
        quote="a person shall be deemed to be dealing with another person at arm’s length and not to be related to the other person if the person is the brother or sister of the other person, except in the case where",
        def_links=["ITA-248-SPECSH", "ITA-248-DIVIDEND"],
    ),
    rule(
        "ITA-55-5-E-II", "55(5)(e)(ii)", "55", "definition", ACT,
        "For the purposes of s. 55, in the same determinations, (e)(ii) where at any time a person is related to each beneficiary (other than a registered charity) under a trust who is or may (otherwise than because of the death of another beneficiary) be entitled to share in the income or capital of the trust, the person and the trust are deemed to be related at that time and, for this purpose, a person is deemed to be related to himself, herself or itself.",
        conditions=[
            "the person is related to each beneficiary (other than a registered charity) who is or may (otherwise than because of the death of another beneficiary) be entitled to share in the trust's income or capital",
        ],
        overrides=[
            edge("deeming", "the person and the trust, as related",
                 "the person and the trust shall be deemed to be related at that time to each other",
                 "first deeming; the target is a subject matter."),
            edge("deeming", "a person, as related to itself",
                 "a person shall be deemed to be related to himself, herself or itself,",
                 "second deeming; the target is a subject matter."),
        ],
        quote="where at any time a person is related to each beneficiary (other than a registered charity) under a trust who is or may (otherwise than by reason of the death of another beneficiary under the trust) be entitled to share in the income or capital of the trust,",
        def_links=["ITA-248-REGCHAR"],
    ),
    rule(
        "ITA-55-5-E-III", "55(5)(e)(iii)", "55", "definition", ACT,
        "For the purposes of s. 55, in the same determinations, (e)(iii) a trust and a person are deemed not to be related to each other unless they are deemed related by para. 55(3.2)(d) or subpara. 55(5)(e)(ii), or the person is a corporation controlled by the trust. Bilingual note: the English deems a trust and a person not to be related unless one of the listed deemings applies; the French reads « ne sont réputées être liées entre elles que si », which literally limits when they are deemed related rather than deeming them unrelated. Recorded, not resolved.",
        conditions=["the deeming does not apply where para. 55(3.2)(d) or subpara. 55(5)(e)(ii) deems them related, or the person is a corporation controlled by the trust"],
        overrides=[
            edge("deeming", "a trust and a person, as not related",
                 "a trust and a person shall be deemed not to be related to each other unless",
                 "deeming; the target is a subject matter."),
            edge("exception", "55(3.2)(d)",
                 "unless they are deemed by paragraph 55(3.2)(d) or subparagraph 55(5)(e)(ii) to be related to each other",
                 "the deemed relationships of para. 55(3.2)(d) and subpara. (e)(ii) survive the deeming; this edge names para. 55(3.2)(d), the next names subpara. (e)(ii)."),
            edge("exception", "55(5)(e)(ii)",
                 "unless they are deemed by paragraph 55(3.2)(d) or subparagraph 55(5)(e)(ii) to be related to each other"),
        ],
        quote="a trust and a person shall be deemed not to be related to each other unless they are deemed by paragraph 55(3.2)(d) or subparagraph 55(5)(e)(ii) to be related to each other or the person is a corporation that is controlled by the trust,",
    ),
    rule(
        "ITA-55-5-E-IV", "55(5)(e)(iv)", "55", "definition", ACT,
        "For the purposes of s. 55, in the same determinations, (e)(iv) the Act is read without reference to s. 251(3) and para. 251(5)(b). Those provisions are not encoded in this block (named gap).",
        overrides=[
            edge("exception", "251(3)",
                 "this Act shall be read without reference to subsection 251(3) and paragraph 251(5)(b);",
                 "a read-without: s. 251(3) (corporations related to the same corporation) does not apply in these determinations. Target outside the block."),
            edge("exception", "251(5)(b)",
                 "this Act shall be read without reference to subsection 251(3) and paragraph 251(5)(b);"),
        ],
        quote="this Act shall be read without reference to subsection 251(3) and paragraph 251(5)(b);",
    ),
    rule(
        "ITA-55-5-F-I", "55(5)(f)(i)", "55", "definition", ACT,
        "For the purposes of s. 55, unless s. 55(2.3) applies, if a corporation has received a dividend any portion of which is a taxable dividend (the “taxable part”), as part of a transaction, event or series, (f)(i) a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of (A) the taxable part and (B) the safe income on the share on which the dividend is received. Formula: lesser(taxablePart, safeIncome).",
        conditions=[
            "s. 55(2.3) does not apply",
            "the dividend is received as part of a transaction, event or series",
            "safeIncome is " + SAFE,
        ],
        overrides=[
            edge("exception", "55(2.3)(a)",
                 "unless subsection (2.3) applies",
                 "where s. 55(2.3) applies to a stock dividend, it governs instead; this edge names s. 55(2.3)(a), the next names (b). The same words carry the edges on ITA-55-5-F-II."),
            edge("exception", "55(2.3)(b)", "unless subsection (2.3) applies"),
            edge("deeming", "a portion of the dividend, as a separate taxable dividend equal to the safe-income part",
                 "a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of",
                 "subpara. (i) deeming; the target is a subject matter."),
        ],
        quote="a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of (A) the taxable part, and",
        formula=lesser(var("taxablePart"), var("safeIncome")),
        def_links=["ITA-248-TAXDIV", "ITA-248-DIVIDEND", "ITA-55-1-SIDT", "ITA-248-CG", "ITA-248-DISP"],
    ),
    rule(
        "ITA-55-5-F-II", "55(5)(f)(ii)", "55", "definition", ACT,
        "In the circumstances of para. 55(5)(f), (ii) the amount, if any, by which the taxable part exceeds the portion in subpara. (i) is deemed to be a separate taxable dividend. Formula: excess(taxablePart, lesser(taxablePart, safeIncome)), the “if any” floor kept.",
        conditions=[
            "s. 55(2.3) does not apply",
            "the dividend is received as part of a transaction, event or series",
        ],
        overrides=[
            edge("exception", "55(2.3)(a)", "unless subsection (2.3) applies"),
            edge("exception", "55(2.3)(b)", "unless subsection (2.3) applies"),
            edge("deeming", "the excess of the taxable part over the subpara. (i) portion, as a separate taxable dividend",
                 "the amount, if any, by which the taxable part exceeds the portion referred to in subparagraph (i) is deemed to be a separate taxable dividend.",
                 "subpara. (ii) deeming; the target is a subject matter."),
        ],
        quote="the amount, if any, by which the taxable part exceeds the portion referred to in subparagraph (i) is deemed to be a separate taxable dividend.",
        formula=excess(var("taxablePart"), lesser(var("taxablePart"), var("safeIncome"))),
        def_links=["ITA-55-5-F-I", "ITA-248-TAXDIV", "ITA-248-DIVIDEND"],
    ),
    # =====================================================================
    # s. 55(6)
    # =====================================================================
    rule(
        "ITA-55-6", "55(6)", "55", "definition", ACT,
        "A share (the “reorganization share”) is deemed, for the purposes of s. 116(6) and the definition “taxable Canadian property” in s. 248(1), to be listed on a designated stock exchange if (a) a dividend to which s. 55(2) does not apply because of para. 55(3)(b) is received in the course of a reorganization; (b) in contemplation of the reorganization (i) the reorganization share is issued to a taxpayer by a public corporation in exchange for another share of that corporation (the “old share”) owned by the taxpayer, and (ii) the taxpayer exchanges the reorganization share for a share of another public corporation (the “new share”) in an exchange that would be a permitted exchange if that definition were read without para. (a) and subpara. (b)(ii); (c) immediately before the exchange, the old share (i) is listed on a designated stock exchange and (ii) is not taxable Canadian property of the taxpayer; and (d) the new share is listed on a designated stock exchange. Section 116(6) is not encoded in this block (named gap). Bilingual note on para. (b)(ii): the English disregards para. (a) and subpara. (b)(ii) of the definition permitted exchange, the ownership alternative only, so the subpara. (b)(iii) value test still applies; the French definition numbers those two alternatives as clauses b)(ii)(A) and (B), and the French para. (b)(ii) disregards « son sous-alinéa b)(ii) » whole, both alternatives, leaving only b)(i). The French definition société déterminée b) disregards only « la division b)(ii)(A) », matching the English. The French s. 55(6) is wider than the English. Recorded, not resolved.",
        conditions=[
            "all of paras. (a) to (d) are met",
            "only for the purposes of s. 116(6) and the definition taxable Canadian property",
        ],
        overrides=[
            edge("deeming", "the reorganization share, as listed on a designated stock exchange",
                 "is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange if",
                 "deeming; the target is a subject matter."),
            edge("exception", "55(1)",
                 "if the definition permitted exchange were read without reference to paragraph (a) and subparagraph (b)(ii) of that definition",
                 "a read-without of the definition permitted exchange (ITA-55-1-PEX) for para. (b)(ii); see the bilingual note in the statement."),
        ],
        quote="is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange if",
        def_links=["ITA-248-TCP", "ITA-248-DSE", "ITA-248-PUBCORP", "ITA-55-1-PEX", "ITA-248-DIVIDEND", "ITA-248-PROP"],
    ),
]

COMBOS = [
    ("ITA-55-2.1", "55(2)", "subjectTo"),
    ("ITA-55-3-A", "55(2)", "exception"),
    ("ITA-55-3-B", "55(2)", "exception"),
    ("ITA-55-3.1-A", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-B", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-C", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-D", "55(3)(b)", "notwithstanding"),
    ("ITA-55-2.4", "55(2.3)(a)", "subjectTo"),
    ("ITA-55-5-F-I", "55(2.3)(a)", "exception"),
    ("ITA-55-3.2-C", "55(3.2)(d)", "subjectTo"),
    ("ITA-55-3.2-E", "55(3.2)(f)", "subjectTo"),
    ("ITA-55-5-E-III", "55(5)(e)(ii)", "exception"),
    ("ITA-55-3.02", "55(1)", "exception"),
]

EVALUATOR = r'''
/-- Whole dollars as an amount, for golden cases. -/
def d (n : Int) : Amount := Amount.ofInt n

/-- A rule's formula, or zero where the rule does not compute. -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))

/-- s. 54 exemption threshold: excess(A(a) + A(b), B), s. 257 floor. -/
def exemptionThreshold (costShares acbPartnerships b : Amount) : Amount :=
  evalExpr [("etCostShares", costShares), ("etAcbPartnerships", acbPartnerships),
            ("etB", b)] (ruleFormula rule_ITA_54_ET)

/-- s. 55(1) distribution: A x B/C, `ratio` is B/C as one exact amount. -/
def distributionShare (a ratio : Amount) : Amount :=
  evalExpr [("distA", a), ("distRatioBC", ratio)] (ruleFormula rule_ITA_55_1_DIST)

/-- s. 55(1) permitted exchange (b)(iii): (A x B/C) + D. -/
def permittedExchangeValue (a ratio dd : Amount) : Amount :=
  evalExpr [("peA", a), ("peRatioBC", ratio), ("peD", dd)] (ruleFormula rule_ITA_55_1_PEX)

/-- s. 55(2.2): the stock dividend amount, greater of the two. -/
def stockDividendAmount (pucIncrease fmvShares : Amount) : Amount :=
  evalExpr [("pucIncrease", pucIncrease), ("fmvStockDividendShares", fmvShares)]
    (ruleFormula rule_ITA_55_2_2)

/-- s. 55(2.3)(a): the separate taxable dividend up to safe income. -/
def stockDividendSafePart (amount safe : Amount) : Amount :=
  evalExpr [("stockDividendAmount", amount), ("safeIncome", safe)]
    (ruleFormula rule_ITA_55_2_3_A)

/-- s. 55(2.3)(b): safe income after the deemed reduction. -/
def safeIncomeAfterStockDividend (amount safe : Amount) : Amount :=
  evalExpr [("stockDividendAmount", amount), ("safeIncome", safe)]
    (ruleFormula rule_ITA_55_2_3_B)

/-- s. 55(2.5): the deemed pre-dividend value of the share. -/
def adjustedShareValue (fmvShare fmvDividend : Amount) : Amount :=
  evalExpr [("fmvShare", fmvShare), ("fmvDividend", fmvDividend)]
    (ruleFormula rule_ITA_55_2_5)

/-- s. 55(5)(b): income earned or realized, resident non-private
    corporation; the arguments follow subparas. (i) to (v). -/
def nonPrivateIncome (i cg tcg cl acl iii inc2000 a2000 b2000 incAfter aAfter bAfter : Amount) :
    Amount :=
  evalExpr [("incomeNoResearchDeduction", i), ("periodCapitalGains", cg),
            ("periodTaxableCapitalGains", tcg), ("periodCapitalLosses", cl),
            ("periodAllowableCapitalLosses", acl), ("priorSubparaIiiAmounts", iii),
            ("inclusions14b2000", inc2000), ("value20_4_2A_2000", a2000),
            ("value20_4_2B_2000", b2000), ("inclusions14bAfter2000", incAfter),
            ("value20_4_2A_after2000", aAfter), ("value20_4_2B_after2000", bAfter)]
    (ruleFormula rule_ITA_55_5_B)

/-- s. 55(5)(d): foreign affiliate income, lesser of the two. -/
def affiliateIncome (tfsb fmvShares : Amount) : Amount :=
  evalExpr [("taxFreeSurplusBalance", tfsb), ("fmvAffiliateShares", fmvShares)]
    (ruleFormula rule_ITA_55_5_D)

/-- s. 55(5)(f)(i): the safe-income separate dividend. -/
def safeIncomeDividend (taxablePart safe : Amount) : Amount :=
  evalExpr [("taxablePart", taxablePart), ("safeIncome", safe)]
    (ruleFormula rule_ITA_55_5_F_I)

/-- s. 55(5)(f)(ii): the excess separate dividend. -/
def excessDividend (taxablePart safe : Amount) : Amount :=
  evalExpr [("taxablePart", taxablePart), ("safeIncome", safe)]
    (ruleFormula rule_ITA_55_5_F_II)
'''

# Hand-worked fact patterns computed from the statutory text before
# drafting (tools/_cgd_drafts/golden.md, commit 60fc8b9, F1 to F5).
GOLDEN = [
    # F1: 55(5)(f) dividend split, safe income 30,000 and 150,000.
    ("golden_f1_safe_part",
     "amountEq (safeIncomeDividend (d 100000) (d 30000)) (d 30000) = true"),
    ("golden_f1_excess_part",
     "amountEq (excessDividend (d 100000) (d 30000)) (d 70000) = true"),
    ("golden_f1_variant_safe_part",
     "amountEq (safeIncomeDividend (d 100000) (d 150000)) (d 100000) = true"),
    ("golden_f1_variant_excess_part",
     "amountEq (excessDividend (d 100000) (d 150000)) (d 0) = true"),
    # F2: 55(2.2) stock dividend amount.
    ("golden_f2_stock_dividend_fmv",
     "amountEq (stockDividendAmount (d 10) (d 500000)) (d 500000) = true"),
    ("golden_f2_variant_stock_dividend_puc",
     "amountEq (stockDividendAmount (d 600000) (d 500000)) (d 600000) = true"),
    # F3: 55(5)(b)(ii) and (iv), income earned or realized.
    ("golden_f3_subpara_ii",
     "amountEq (nonPrivateIncome (d 0) (d 80000) (d 40000) (d 20000) (d 10000) (d 0) (d 0) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 30000) = true"),
    ("golden_f3_subpara_iv",
     "amountEq (nonPrivateIncome (d 0) (d 0) (d 0) (d 0) (d 0) (d 0) (d 9000) (d 2000) (d 1200) (d 0) (d 0) (d 0)) (d 3100) = true"),
    ("golden_f3_variant_subpara_iv_nil",
     "amountEq (nonPrivateIncome (d 0) (d 0) (d 0) (d 0) (d 0) (d 0) (d 9000) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 4500) = true"),
    # F4: 55(1) distribution, the pro rata amount.
    ("golden_f4_distribution_share",
     "amountEq (distributionShare (d 900000) ⟨1, 4⟩) (d 225000) = true"),
    # F5: s. 54 exemption threshold.
    ("golden_f5_exemption_threshold",
     "amountEq (exemptionThreshold (d 50000) (d 0) (d 20000)) (d 30000) = true"),
    # Added after drafting (not part of the set fixed before drafting),
    # after the adversarial review: points where a dropped floor changes
    # the value, which F1 to F5 and the boundary suite do not reach.
    # s. 55(2.5): dividend below the share's value, the excess is nil
    # (a bare subtraction would give 1,000).
    ("golden_p1_adjusted_share_value_floor",
     "amountEq (adjustedShareValue (d 5000) (d 1000)) (d 5000) = true"),
    # s. 55(5)(b)(ii): the losses excess exceeds the gains excess, so
    # (ii) is nil (a bare subtraction would give -15,000).
    ("golden_p2_subpara_ii_floor",
     "amountEq (nonPrivateIncome (d 0) (d 10000) (d 5000) (d 40000) (d 20000) (d 0) (d 0) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 0) = true"),
    # s. 54 exemption threshold: B above A, the s. 257 nil floor.
    ("golden_p3_exemption_threshold_floor",
     "amountEq (exemptionThreshold (d 10000) (d 0) (d 25000)) (d 0) = true"),
]

INTERACTIONS = [
    # 55(5)(f): the two separate dividends add back to the taxable part.
    ("combo_safe_and_excess_parts_sum_to_taxable_part",
     "amountEq (amountAdd (safeIncomeDividend (d 100000) (d 30000)) (excessDividend (d 100000) (d 30000))) (d 100000) = true"),
    # 55(2.3): the separate dividend plus the reduced safe income is the safe income.
    ("combo_stock_dividend_reduces_safe_income_exactly",
     "amountEq (amountAdd (stockDividendSafePart (d 40000) (d 25000)) (safeIncomeAfterStockDividend (d 40000) (d 25000))) (d 25000) = true"),
    # 55(2.5): where the dividend exceeds the share's value, the deemed value is the dividend's.
    ("combo_adjusted_share_value_lifts_to_dividend",
     "amountEq (adjustedShareValue (d 1000) (d 5000)) (d 5000) = true"),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lean_name(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "_")


def parse_rate(s):
    a, b = s.split("/")
    if "." in a:
        ip, fp = a.split(".")
        scale = 10 ** len(fp)
        return (int(ip) * scale + int(fp), int(b) * scale)
    return (int(a), int(b))


def parse_lit(s):
    if "/" in s:
        return parse_rate(s)
    return (int(s), 1)


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_lit(v)
        return f"Expr.lit ⟨{n}, {d}⟩"
    if k == "var":
        return f"Expr.var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rate(v[0])
        return f"Expr.rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f"Expr.{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_lit(v)
        except Exception:
            failures.append(f"{rid}: bad lit {v!r}")
    elif k == "var":
        if v not in VARS:
            failures.append(f"{rid}: undeclared variable {v!r}")
    elif k == "rate":
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed rate {v!r}")
            return
        try:
            parse_rate(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Income Tax Act (I-3.3): rules block ita-capital-gains-definitions, Capital gains: remaining definitions, s. 54.2 and s. 55",
        "-- (s. 54 in part: exemption threshold, flow-through share class of property, fresh-start date, specified property; s. 54.2; s. 55;",
        "-- closed over s. 248(1) in part, and over the definitions of ita-capital-gains-core, imported).",
        "import CaLaw.Rules",
        f"import {DEP_MODULE}",
        "",
        "set_option maxRecDepth 8192",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        "/-- This slice's own definition rules, and the definitions of the",
        "    dependency block ita-capital-gains-core that its rules link to. -/",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}] ++ {DEP_MODULE}.definitionIds",
        "",
    ]
    names = []
    for r in rules:
        name = lean_name(r["id"])
        names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        lines.append(f"    conditions := [{conds}],")
        if r["overrides"]:
            lines.append("    overrides := [")
            for o in r["overrides"]:
                lines.append(
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        if r["formula"] is not None:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
        else:
            lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for name, stmt in INTERACTIONS:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    formula_names = [lean_name(r["id"]) for r in rules if r["formula"] is not None]
    if formula_names:
        lines.append("namespace CaLaw.Rules")
        lines.append(f"export {NAMESPACE} ({' '.join(formula_names)})")
        lines.append("end CaLaw.Rules")
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    dep_rules = json.load(open(DEP_EXPORT, encoding="utf-8"))
    dep_definition_ids = {r["id"] for r in dep_rules if r["kind"] == "definition"}
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    clash = sorted(set(ids) & {r["id"] for r in dep_rules})
    if clash:
        failures.append(f"rule ids also used by the dependency block: {clash}")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    linkable = set(definition_ids) | dep_definition_ids
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in linkable:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule (this block or the dependency)")
        if len(r["defLinks"]) != len(set(r["defLinks"])):
            failures.append(f"{r['id']}: repeated defLink")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    dep_links = sorted({x for r in rules for x in r["defLinks"] if x in dep_definition_ids})
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {len(COMBOS)} combination theorems"
    )
    print(f"definition links into ita-capital-gains-core: {len(dep_links)} ({', '.join(dep_links)})")
    print("all quote, override-words and section checks pass")


if __name__ == "__main__":
    main()
