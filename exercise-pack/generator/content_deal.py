"""Text of the fictional "Project Lighthouse" deal documents.

Every party and person is invented. The draft NDA and the draft research memo
contain deliberate problems for the learner to find; the exercise guide's
answer key lists them.
"""

HALVORSEN = "Halvorsen Ridge Capital Partners, L.P., a Delaware limited partnership with offices at 610 Lexington Avenue, New York, New York 10022"
BRIGHTWATER = "Brightwater Analytics, Inc., a Delaware corporation with its principal place of business at 400 Harbor Street, Suite 1200, Oakland, California 94607"

NDA = {
    "file": "01_Mutual_NDA_Brightwater_draft",
    "title": "MUTUAL NONDISCLOSURE AGREEMENT",
    "draft": "DRAFT OF OCTOBER 12, 2026, PREPARED BY COUNSEL TO BRIGHTWATER ANALYTICS, INC.",
    "intro": [
        f"This Mutual Nondisclosure Agreement (this \"Agreement\") is entered into as of October 12, 2026 between {BRIGHTWATER} (the \"Company\"), and {HALVORSEN} (\"Recipient\").",
        "Recipient has asked to receive certain information about the Company in order to evaluate a possible negotiated acquisition of the Company (the \"Transaction\"). As a condition of receiving that information, Recipient agrees as follows.",
    ],
    "sections": [
        ("1. Confidential Information", [
            "1.1 \"Confidential Information\" means all information concerning the Company or its business that the Company or its Representatives furnish to Recipient or its Representatives, whether before or after the date of this Agreement, whether oral, written or electronic, and whether or not marked as confidential, together with all notes, analyses, compilations, forecasts and other materials prepared by Recipient or its Representatives that contain or reflect that information.",
            "1.2 Confidential Information does not include information that (a) is or becomes generally available to the public other than as a result of a disclosure by Recipient or its Representatives, or (b) was known to Recipient before its disclosure by the Company, as shown by Recipient's written records.",
        ]),
        ("2. Representatives", [
            "2.1 \"Representatives\" means the directors, officers, employees and outside legal counsel of Recipient who need to know the Confidential Information to evaluate the Transaction. Representatives do not include any actual or potential source of debt or equity financing, any limited partner or co-investor, or any portfolio company of Recipient or of any fund affiliated with Recipient, unless the Company has consented in writing in advance to each such person.",
            "2.2 Recipient is liable for any breach of this Agreement by any of its Representatives.",
        ]),
        ("3. Use and Non-Disclosure", [
            "3.1 Recipient shall keep the Confidential Information strictly confidential, shall use it solely to evaluate the Transaction, and shall not disclose it to any person other than its Representatives.",
            "3.2 Recipient shall not disclose to any person that the Confidential Information has been made available, that discussions are taking place, or any of the terms of the Transaction.",
        ]),
        ("4. Compelled Disclosure", [
            "4.1 If Recipient is requested or required by law or legal process to disclose any Confidential Information, Recipient shall give the Company prompt written notice so that the Company may seek a protective order, and shall disclose only the portion that its counsel advises in writing is legally required.",
        ]),
        ("5. Return and Destruction", [
            "5.1 Within five (5) days after the Company's request, Recipient shall return or destroy all Confidential Information, including all materials described in Section 1.1 that Recipient or its Representatives prepared, and an officer of Recipient shall certify in writing that it has done so. Recipient may not retain any copy for any purpose.",
        ]),
        ("6. Non-Solicitation", [
            "6.1 For thirty-six (36) months after the date of this Agreement, Recipient shall not, and shall cause its affiliates (including each portfolio company of any fund managed or advised by Recipient or its affiliates) not to, directly or indirectly solicit for employment or hire any employee of the Company.",
        ]),
        ("7. No Contact", [
            "7.1 Recipient shall not, and shall cause its affiliates not to, contact any customer, supplier, lender, landlord or employee of the Company for any purpose without the Company's prior written consent.",
        ]),
        ("8. Term", [
            "8.1 Recipient's obligations under this Agreement continue for seven (7) years after the date of this Agreement, and continue indefinitely for any Confidential Information that is a trade secret.",
        ]),
        ("9. Remedies", [
            "9.1 Recipient agrees that money damages would not be a sufficient remedy for a breach of this Agreement and that the Company is entitled to specific performance and injunctive relief without proof of actual damages and without posting a bond.",
            "9.2 Recipient shall indemnify the Company and its Representatives against all losses, damages and expenses, including attorneys' fees, arising out of any breach or alleged breach of this Agreement by Recipient or its Representatives.",
        ]),
        ("10. No Obligation; No Warranty", [
            "10.1 Neither party is obligated to enter into the Transaction. The Company makes no representation or warranty as to the accuracy or completeness of the Confidential Information.",
        ]),
        ("11. Governing Law; Forum", [
            "11.1 This Agreement is governed by the laws of the State of California. The state and federal courts located in Alameda County, California have exclusive jurisdiction over any dispute arising out of this Agreement.",
        ]),
        ("12. General", [
            "12.1 The Company may assign this Agreement to any person that acquires the Company or its business. Recipient may not assign this Agreement. This Agreement is the entire agreement of the parties on its subject matter and may be amended only in a writing signed by both parties.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "", ""),
        ("HALVORSEN RIDGE CAPITAL PARTNERS, L.P.", "", ""),
    ],
    "unsigned": True,
}

# Rows: issue, standard position, fallback, unacceptable, guidance.
PLAYBOOK = {
    "file": "02_Halvorsen_NDA_Playbook",
    "title": "Halvorsen Ridge Capital Partners",
    "subtitle": "Negotiation Playbook: Confidentiality Agreements Received From Sellers",
    "intro": [
        "This playbook sets the positions Halvorsen Ridge Capital Partners, L.P. (\"Halvorsen\", \"we\") takes when a seller or its banker sends a confidentiality agreement for a proposed acquisition. Halvorsen is always the party receiving information. The playbook applies to agreements governed by United States law.",
        "Each rule states our standard position, the fallback a deal team may accept without approval, and the position that is unacceptable and must be escalated to the General Counsel before signing.",
    ],
    "rules": [
        ("Mutuality",
         "If the agreement is titled or described as mutual, obligations must bind both parties wherever Halvorsen also discloses information (for example, its fund terms or financing plans).",
         "A one-way agreement is acceptable if the title and recitals say so plainly and Halvorsen will not disclose anything confidential.",
         "An agreement called mutual under which only Halvorsen has obligations.",
         "Retitle the agreement or make the operative clauses reciprocal. Do not leave the mismatch."),
        ("Definition of Confidential Information: exclusions",
         "All four customary exclusions must appear: (1) publicly available other than through our breach; (2) already known to us; (3) independently developed without use of the information; (4) received from a third party not known to be bound by confidentiality.",
         "Exclusions (1) to (4) with a requirement that we prove (2) and (3) by written records.",
         "Any draft missing the independent-development or third-party-source exclusion.",
         "We see many businesses in the same sector. Without these exclusions, information we already hold or later develop could be claimed by the seller."),
        ("Representatives",
         "Representatives must include affiliates, directors, officers, employees, partners, legal and financial advisers, accountants, consultants, and actual or potential sources of debt and equity financing, without seller consent.",
         "Financing sources and co-investors included, subject to prior notice to (but not consent of) the seller.",
         "Excluding financing sources, or requiring seller consent for each one.",
         "We cannot finance a transaction without sharing information with lenders."),
        ("Portfolio companies",
         "A portfolio company is not bound by, and is not deemed to have received, Confidential Information merely because a Halvorsen professional sits on its board, unless Confidential Information is actually provided to it.",
         "Portfolio companies bound only if they actually receive Confidential Information from us.",
         "Any clause that binds all portfolio companies, or that makes them subject to the non-solicitation or no-contact covenants, regardless of whether they receive information.",
         "Halvorsen funds hold over forty portfolio companies. We cannot police their hiring or commercial dealings."),
        ("Term",
         "Obligations end two (2) years after the date of the agreement.",
         "Three (3) years. Trade secrets may be protected for as long as they remain trade secrets, provided they are identified in writing as trade secrets when disclosed.",
         "Any term over three (3) years, or an indefinite term for information not identified as a trade secret.",
         "Shorter terms are market for sponsor-side confidentiality agreements."),
        ("Return and destruction",
         "We may destroy rather than return, at our election. We may retain copies required by law, regulation or bona fide internal compliance policy, and copies held on routine electronic backup, in each case subject to continuing confidentiality.",
         "Destruction certified by email from an authorized person rather than by an officer's certificate.",
         "No retention right of any kind, or a deadline shorter than ten (10) business days.",
         "As a registered investment adviser we are required to keep certain records."),
        ("Non-solicitation of employees",
         "Limited to twelve (12) months, to senior employees we first met through the transaction, and binding only on Halvorsen and Representatives who received information. General solicitations not targeted at the Company, and hiring anyone who responds to them or who was terminated by the Company, are permitted.",
         "Eighteen (18) months, with the same carve-outs. A no-hire is acceptable only for officers at vice president level and above.",
         "Any period over eighteen (18) months, any restriction without a general-solicitation carve-out, or any restriction on hiring by portfolio companies.",
         "See also the Portfolio companies rule."),
        ("No contact with customers, suppliers and employees",
         "The restriction covers contact about the Transaction only. Contacts in the ordinary course of business unrelated to the Transaction are permitted, including by portfolio companies.",
         "Contact about the Company or the Transaction is restricted; ordinary-course contact is expressly carved out.",
         "A restriction on contact \"for any purpose\".",
         "Our portfolio companies may already buy from or sell to the seller's customers and suppliers."),
        ("Remedies",
         "Each side may seek equitable relief. No indemnity. No waiver of the bond requirement. In any litigation the non-prevailing party, as finally determined by a court, pays the other side's reasonable legal fees.",
         "Acknowledgment that equitable relief may be available, with a waiver of any requirement to prove actual damages.",
         "Any indemnity, any fee-shifting that runs one way only, or liability for an \"alleged\" breach.",
         "An indemnity for alleged breach means we pay the seller's costs even when we win."),
        ("Liability for Representatives",
         "We are responsible for breaches by our Representatives only where the Representative has not signed its own confidentiality undertaking with the seller.",
         "We are responsible for breaches by Representatives who are our own directors, officers and employees.",
         "Unlimited responsibility for breaches by lenders or advisers who have signed their own undertaking.",
         ""),
        ("Governing law and forum",
         "Delaware or New York law, with the courts of that state.",
         "The law and courts of the state where the seller is headquartered, if the seller insists, but never with exclusive jurisdiction in a county-level state court only.",
         "Non-United States law, or mandatory arbitration.",
         "Escalate California law drafts to the General Counsel for a view on the non-solicitation covenant, which California courts may refuse to enforce."),
        ("Assignment",
         "Neither party may assign without the other's consent, except that the seller may assign its rights to the ultimate purchaser of the business.",
         "Seller may assign freely; we may assign to an affiliated fund.",
         "",
         ""),
    ],
}

LOI = {
    "file": "03_Letter_of_Intent_Project_Lighthouse",
    "title": "HALVORSEN RIDGE CAPITAL PARTNERS, L.P.",
    "letter": True,
    "intro": [
        "November 20, 2026",
        "STRICTLY CONFIDENTIAL",
        "Board of Directors\nBrightwater Analytics, Inc.\n400 Harbor Street, Suite 1200\nOakland, California 94607",
        "Re: Project Lighthouse: Non-Binding Letter of Intent",
        "Ladies and Gentlemen:",
        "Halvorsen Ridge Capital Partners, L.P., on behalf of one or more funds it manages (\"Halvorsen\" or \"we\"), is pleased to submit this letter of intent for the acquisition of one hundred percent of the outstanding equity of Brightwater Analytics, Inc. (the \"Company\").",
    ],
    "sections": [
        ("1. Purchase Price", [
            "We propose to acquire the Company at an enterprise value of US$310,000,000, on a cash-free and debt-free basis and assuming a normalized level of net working capital at closing. The purchase price would be paid in cash at closing, subject to the rollover described in Section 3.",
        ]),
        ("2. Financing", [
            "We expect to fund the purchase price with equity from Halvorsen Ridge Capital Fund VI, L.P. and committed debt financing. Our proposal is not subject to a financing condition.",
        ]),
        ("3. Management", [
            "We expect the Chief Executive Officer and the Chief Technology Officer to enter into new employment and retention agreements effective at closing, and we expect the senior management team to reinvest between fifteen and twenty percent of their after-tax proceeds.",
        ]),
        ("4. Representations and Indemnity", [
            "We expect to obtain a buyer-side representations and warranties insurance policy. Recourse against the sellers would be limited to an escrow equal to one-half of one percent (0.5%) of enterprise value, being US$1,550,000, except in the case of fraud.",
        ]),
        ("5. Conditions", [
            "The definitive agreement would contain customary closing conditions, including: (a) receipt of all consents required from counterparties to Material Contracts as a result of the transaction; (b) repayment in full at closing of the Company's credit facility with First Keystone Commercial Bank and release of all related liens; (c) the retention agreements described in Section 3 being in effect; (d) completion of confirmatory due diligence, including confirmation that the Company owns or has sufficient rights to all intellectual property used in its platform; and (e) expiration of any waiting period under the Hart-Scott-Rodino Act.",
            "\"Material Contracts\" means each contract of the Company involving annual payments of more than US$1,000,000, each contract with a licensor of data or software incorporated into the Company's platform, and each real property lease.",
        ]),
        ("6. Timing", [
            "We are prepared to sign a definitive agreement by January 15, 2027 and to close on or before March 31, 2027.",
        ]),
        ("7. Exclusivity", [
            "From the date the Company countersigns this letter until 11:59 p.m. Eastern time on the forty-fifth (45th) day after that date (the \"Exclusivity Period\"), the Company shall not, and shall cause its directors, officers, advisers and stockholders not to, solicit, encourage or engage in discussions regarding any acquisition of the Company or any material part of its equity or assets by any person other than Halvorsen. The Exclusivity Period extends automatically by fifteen (15) days if Halvorsen is then continuing to work in good faith toward a definitive agreement on the price stated in Section 1.",
        ]),
        ("8. Expenses", [
            "Each party bears its own expenses.",
        ]),
        ("9. Binding Effect", [
            "This letter states our intentions only and, except for Sections 7, 8, 9 and 10, does not create any legally binding obligation. Sections 7, 8, 9 and 10 are legally binding on countersignature.",
        ]),
        ("10. Governing Law", [
            "This letter is governed by the laws of the State of Delaware.",
        ]),
    ],
    "closing": "Very truly yours,",
    "signatures": [
        ("HALVORSEN RIDGE CAPITAL PARTNERS, L.P.", "Ingrid Halvorsen-Pryce", "Managing Partner"),
        ("Accepted and agreed on November 20, 2026:\nBRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
    ],
}

MEMO = {
    "file": "04_Research_Memo_NonCompete_draft",
    "title": "MEMORANDUM",
    "draft": "PRIVILEGED AND CONFIDENTIAL. ATTORNEY WORK PRODUCT. DRAFT, NOT REVIEWED.",
    "memo_head": [
        ("TO", "E. Marchetti, Partner"),
        ("FROM", "J. Alder, Associate"),
        ("DATE", "December 1, 2026"),
        ("RE", "Project Lighthouse: enforceability of the CTO's non-competition covenant and Delaware forum clause"),
    ],
    "sections": [
        ("Question Presented", [
            "Brightwater's Chief Technology Officer, Priya Raman, lives and works in California. Her Executive Employment Agreement contains a 24-month post-employment non-competition covenant, a Delaware choice-of-law clause and an exclusive Delaware forum clause. Halvorsen wants to know whether it can rely on the covenant to keep Ms. Raman from joining a competitor after closing.",
        ]),
        ("Short Answer", [
            "Probably yes. Although California disfavors non-competition covenants, the Delaware choice-of-law and forum clauses should carry the day, and recent federal rulemaking does not change the analysis for a senior executive.",
        ]),
        ("Discussion", [
            "1. California law. California Business and Professions Code section 16600 provides that every contract by which anyone is restrained from engaging in a lawful profession, trade or business is to that extent void. In Edwards v. Arthur Andersen LLP, 44 Cal. 4th 937 (2008), the California Supreme Court adopted the \"narrow restraint\" exception, under which a covenant is enforceable if it leaves a substantial portion of the market open to the employee. Ms. Raman's covenant is limited to healthcare and logistics analytics and so should qualify as a narrow restraint.",
            "2. Choice of law. California courts have refused to apply another state's law to enforce a non-competition covenant against a California-based employee. Application Group, Inc. v. Hunter Group, Inc., 61 Cal. App. 4th 881 (1998). Since January 1, 2024, Business and Professions Code section 16600.5 has provided that a void covenant is unenforceable regardless of where and when the contract was signed. California Labor Code section 925 also allows an employee who primarily resides and works in California to void a clause that would require her to litigate outside California or deprive her of California law, unless she was individually represented by counsel in negotiating the clause. Section 9.2 of the Agreement recites that Ms. Raman was represented by counsel, so section 925 does not apply.",
            "3. Delaware law. Delaware courts enforce Delaware choice-of-law clauses in executive agreements even against California residents. In Hartwell Dynamics, Inc. v. Sorensen, 214 A.3d 1107 (Del. Ch. 2019), the Court of Chancery enforced a twelve-month non-competition covenant against a California-resident chief technology officer on exactly that basis. Delaware courts do review covenants for reasonableness. See Kodiak Building Partners, LLC v. Adams, 2022 WL 5240507 (Del. Ch. Oct. 6, 2022) (declining to enforce an overbroad covenant given in a sale of a business); Sunder Energy, LLC v. Jackson, 305 A.3d 723 (Del. Ch. 2023) (declining to blue-pencil an overbroad covenant). The Court of Chancery's decision in Ainslie v. Cantor Fitzgerald, L.P., 2023 WL 106924 (Del. Ch. Jan. 4, 2023), which struck down forfeiture-for-competition provisions in a partnership agreement as unreasonable restraints of trade, remains the leading authority and suggests that conditioning Ms. Raman's severance on non-competition would also fail.",
            "4. Federal law. The Federal Trade Commission's Non-Compete Clause Rule, 16 C.F.R. Part 910, took effect on September 4, 2024 and bans most non-competition covenants nationwide. It contains an exception for existing covenants with \"senior executives\", which would cover Ms. Raman.",
        ]),
        ("Conclusion", [
            "Halvorsen can rely on the covenant. No change to the employment agreement is needed before closing.",
        ]),
    ],
}

# Customer, sector, ARR in USD, contract end, in data room.
REVENUE = [
    ("Northgate Health Systems, Inc.", "Healthcare", 4200000, "2027-02-28", "Yes (DR-01)"),
    ("Castellan Logistics Group LLC", "Logistics", 1800000, "2027-07-14", "Yes (DR-02)"),
    ("Meridian Pacific Partners Pte. Ltd. (reseller)", "Channel", 1650000, "2028-01-09", "Yes (DR-03)"),
    ("Pinecrest Regional Medical Center", "Healthcare", 1450000, "2027-09-30", "No"),
    ("Saddleback Freight Cooperative", "Logistics", 1200000, "2028-03-31", "No"),
    ("Juniper Valley Health Alliance", "Healthcare", 1150000, "2027-06-30", "No"),
    ("Cobalt Ridge Carriers", "Logistics", 980000, "2027-12-31", "No"),
    ("Lakemont Physicians Network", "Healthcare", 870000, "2028-05-31", "No"),
    ("Thornbury Cold Chain", "Logistics", 760000, "2027-04-30", "No"),
    ("All other customers (112 accounts)", "Mixed", 7540000, "Various", "No"),
]
