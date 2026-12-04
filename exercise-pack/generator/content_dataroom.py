"""Text of the fictional "Project Lighthouse" data room contracts.

Every party, person and address is invented. The documents exist to give a
learner realistic material for Mike's tabular review and chat features; the
issues planted in them are listed in the exercise guide's answer key.
"""

BW = "Brightwater Analytics, Inc., a Delaware corporation with its principal place of business at 400 Harbor Street, Suite 1200, Oakland, California 94607"

NORTHGATE = {
    "file": "DR-01_Master_Subscription_Agreement_Northgate_Health",
    "title": "MASTER SUBSCRIPTION AGREEMENT",
    "intro": [
        f"This Master Subscription Agreement (this \"Agreement\") is entered into as of March 1, 2024 (the \"Effective Date\") by and between {BW} (\"Provider\"), and Northgate Health Systems, Inc., a Minnesota nonprofit corporation with its principal place of business at 2200 Lakeshore Parkway, Minneapolis, Minnesota 55402 (\"Customer\").",
        "Provider operates a cloud-based analytics platform. Customer wishes to subscribe to that platform for use across its hospitals and clinics. The parties therefore agree as follows.",
    ],
    "sections": [
        ("1. Definitions", [
            "1.1 \"Platform\" means the Brightwater Insight Platform, including its dashboards, application programming interfaces and documentation, as updated by Provider from time to time.",
            "1.2 \"Customer Data\" means all data submitted to the Platform by or on behalf of Customer, including Protected Health Information as defined in 45 C.F.R. § 160.103.",
            "1.3 \"Change of Control\" means, with respect to a party, (a) the acquisition by any person or group of more than fifty percent (50%) of the voting securities of that party, (b) a merger or consolidation in which the holders of that party's voting securities immediately before the transaction hold less than a majority of the voting securities of the surviving entity, or (c) a sale of all or substantially all of that party's assets.",
            "1.4 \"Customer Competitor\" means any person that, directly or through one or more affiliates, owns or operates a hospital, a physician group of more than one hundred physicians, or a health insurance plan in the United States.",
        ]),
        ("2. Subscription", [
            "2.1 Grant. Subject to this Agreement, Provider grants Customer a non-exclusive right during the Term to access and use the Platform for Customer's internal business purposes.",
            "2.2 Order Forms. Order Form No. 1, attached as Exhibit A, sets the initial subscription at an annual fee of US$4,200,000, invoiced annually in advance and payable within forty-five (45) days of invoice.",
        ]),
        ("3. Term and Renewal", [
            "3.1 Initial Term. The initial term begins on the Effective Date and continues for three (3) years, through February 28, 2027 (the \"Initial Term\").",
            "3.2 Renewal. This Agreement renews automatically for successive periods of one (1) year each (each a \"Renewal Term\" and, with the Initial Term, the \"Term\") unless either party gives written notice of non-renewal at least ninety (90) days before the end of the then-current term.",
            "3.3 Renewal Pricing. Provider may increase fees for a Renewal Term by no more than three percent (3%) over the fees for the preceding twelve months.",
        ]),
        ("4. Fees; Most Favored Customer", [
            "4.1 Fees. Customer shall pay the fees stated in each Order Form. Fees are non-refundable except as expressly stated in this Agreement.",
            "4.2 Most Favored Customer. Provider represents and covenants that the fees charged to Customer are and will remain no less favorable than the fees Provider charges any other customer in the healthcare sector for a substantially similar scope of services at equal or lesser volume. If Provider offers more favorable fees to such a customer, Provider shall (a) extend those fees to Customer from the date they were first offered and (b) credit Customer the difference for the preceding twelve (12) months. Customer may audit Provider's compliance with this Section 4.2 once per calendar year through an independent accountant.",
        ]),
        ("5. Data Protection", [
            "5.1 Business Associate Agreement. The parties have entered into the Business Associate Agreement attached as Exhibit B, which is incorporated into this Agreement.",
            "5.2 Security. Provider shall maintain administrative, physical and technical safeguards no less protective than those described in Exhibit C and shall notify Customer of any Security Incident affecting Customer Data within forty-eight (48) hours of discovery.",
            "5.3 Location. Provider shall store and process Customer Data only within the United States.",
        ]),
        ("6. Warranties", [
            "6.1 Provider warrants that the Platform will perform materially in accordance with its documentation and will be available at least 99.5% of each calendar month, excluding scheduled maintenance.",
            "6.2 EXCEPT AS STATED IN THIS SECTION 6, PROVIDER DISCLAIMS ALL OTHER WARRANTIES, EXPRESS OR IMPLIED.",
        ]),
        ("7. Limitation of Liability", [
            "7.1 Cap. Subject to Section 7.2, each party's total liability arising out of or relating to this Agreement shall not exceed the fees paid or payable by Customer in the twelve (12) months preceding the event giving rise to the claim.",
            "7.2 Exclusions. The limitation in Section 7.1 and any exclusion of consequential damages do not apply to (a) Provider's breach of Section 5 (Data Protection) or of the Business Associate Agreement, (b) either party's indemnification obligations under Section 8, or (c) gross negligence or willful misconduct. Liability for the matters described in this Section 7.2 is unlimited.",
        ]),
        ("8. Indemnification", [
            "8.1 Provider shall defend and indemnify Customer against third-party claims that the Platform infringes any intellectual property right, and against all costs, fines and penalties (including the cost of breach notification and credit monitoring) arising from a Security Incident caused by Provider's breach of Section 5.",
        ]),
        ("9. Termination", [
            "9.1 For Cause. Either party may terminate this Agreement if the other party materially breaches it and fails to cure within thirty (30) days after written notice.",
            "9.2 Effect. On termination Provider shall make Customer Data available for export for sixty (60) days and shall then delete it.",
            "9.3 Change of Control. Provider shall notify Customer in writing within ten (10) days after any Change of Control of Provider. Customer may terminate this Agreement, without penalty, by written notice given within sixty (60) days after receipt of that notice, in which case Provider shall refund all prepaid fees for the period after the effective date of termination.",
        ]),
        ("10. Assignment", [
            "10.1 Neither party may assign this Agreement without the prior written consent of the other party, which shall not be unreasonably withheld. Either party may, without consent, assign this Agreement to a successor in a merger, acquisition or sale of all or substantially all of its assets, provided that Provider may not assign this Agreement, by operation of law or otherwise, to a Customer Competitor or to any affiliate of a Customer Competitor.",
        ]),
        ("11. Governing Law", [
            "11.1 This Agreement is governed by the laws of the State of New York, without regard to its conflict of laws rules. The state and federal courts located in New York County, New York have exclusive jurisdiction over any dispute.",
        ]),
        ("12. General", [
            "12.1 This Agreement, with its Exhibits and Order Forms, is the entire agreement of the parties on its subject matter. It may be amended only in a writing signed by both parties. Notices must be in writing and are effective on receipt.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
        ("NORTHGATE HEALTH SYSTEMS, INC.", "Margaret L. Thune", "Chief Information Officer"),
    ],
}

CASTELLAN = {
    "file": "DR-02_Master_Services_Agreement_Castellan_Logistics",
    "title": "MASTER SERVICES AGREEMENT",
    "intro": [
        f"This Master Services Agreement (this \"Agreement\") is made as of July 15, 2022 (the \"Effective Date\") between {BW} (\"Supplier\"), and Castellan Logistics Group LLC, an Illinois limited liability company with offices at 77 West Wacker Drive, Chicago, Illinois 60601 (\"Client\").",
    ],
    "sections": [
        ("1. Services", [
            "1.1 Supplier shall provide Client with access to its route-optimization and fleet-utilization analytics modules and the related implementation and support services described in Schedule A (the \"Services\").",
            "1.2 \"Affiliate\" means, with respect to a party, any entity that directly or indirectly controls, is controlled by, or is under common control with that party, where \"control\" means ownership of more than fifty percent (50%) of voting interests or the power to direct management.",
        ]),
        ("2. Term", [
            "2.1 This Agreement begins on the Effective Date and continues for five (5) years, through July 14, 2027 (the \"Term\"). The Term may be extended only by a written agreement signed by both parties. There is no automatic renewal.",
        ]),
        ("3. Fees", [
            "3.1 Client shall pay Supplier a fixed fee of US$150,000 per month, invoiced monthly in arrears and payable within thirty (30) days.",
            "3.2 On each anniversary of the Effective Date the monthly fee adjusts by the percentage change in the Consumer Price Index for All Urban Consumers over the preceding twelve months, not to exceed four percent (4%).",
        ]),
        ("4. Exclusivity", [
            "4.1 During the Term, Supplier shall not, and shall cause its Affiliates not to, directly or indirectly provide route-optimization or fleet-utilization analytics, or any product or service substantially similar to the Services, to any Restricted Carrier in North America.",
            "4.2 \"Restricted Carrier\" means each of Ironbridge Freight Lines, Kestrel Parcel Network, Dunmore Intermodal, Arrowhead Cartage and Blue Mesa Transport, and each of their respective Affiliates and successors.",
            "4.3 Supplier acknowledges that a breach of this Section 4 would cause Client irreparable harm and that Client is entitled to injunctive relief in addition to liquidated damages equal to twelve (12) months of fees.",
        ]),
        ("5. Service Levels", [
            "5.1 Supplier shall make the Services available 99.9% of each calendar month. For each full 0.1% below that level, Client receives a credit of five percent (5%) of the monthly fee, up to twenty-five percent (25%) in any month.",
        ]),
        ("6. Confidentiality", [
            "6.1 Each party shall hold the other's confidential information in confidence and use it only to perform this Agreement. These obligations survive for five (5) years after termination.",
        ]),
        ("7. Intellectual Property", [
            "7.1 Supplier owns the Services and all improvements to them. Client owns its data and grants Supplier a license to use it solely to provide the Services to Client.",
        ]),
        ("8. Limitation of Liability", [
            "8.1 Neither party is liable for indirect or consequential damages. Each party's total liability under this Agreement shall not exceed two (2) times the fees paid in the twelve (12) months before the claim arose. This Section 8.1 applies to all claims, including claims relating to data.",
        ]),
        ("9. Termination", [
            "9.1 Client may terminate this Agreement for convenience at any time on ninety (90) days' written notice. Supplier may not terminate for convenience.",
            "9.2 Either party may terminate for the other's uncured material breach on thirty (30) days' written notice.",
        ]),
        ("10. Governing Law", [
            "10.1 This Agreement is governed by the laws of the State of Illinois. The parties submit to the exclusive jurisdiction of the state and federal courts in Cook County, Illinois.",
        ]),
        ("11. Notices", [
            "11.1 Notices must be sent by nationally recognized courier to the addresses above, marked for the attention of the General Counsel.",
        ]),
        ("12. Assignment and Change of Control", [
            "12.1 Neither party may assign or transfer this Agreement, in whole or in part, without the prior written consent of the other party. Client may withhold its consent in its sole discretion.",
            "12.2 A change of control of Supplier, whether by merger, sale of equity, sale of assets or otherwise, is deemed an assignment of this Agreement that requires Client's prior written consent under Section 12.1. Any purported assignment without that consent is void and is a material breach that cannot be cured.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
        ("CASTELLAN LOGISTICS GROUP LLC", "Robert J. Wisniewski", "Senior Vice President, Operations"),
    ],
}

MERIDIAN = {
    "file": "DR-03_Exclusive_Reseller_Agreement_Meridian_Pacific",
    "title": "EXCLUSIVE RESELLER AGREEMENT",
    "intro": [
        f"This Exclusive Reseller Agreement (this \"Agreement\") is dated January 10, 2024 (the \"Effective Date\") and is made between {BW} (\"Brightwater\"), and Meridian Pacific Partners Pte. Ltd., a company incorporated in Singapore with its registered office at 18 Cross Street, #14-02, Singapore 048423 (\"Reseller\").",
    ],
    "sections": [
        ("1. Appointment", [
            "1.1 Brightwater appoints Reseller as its exclusive reseller of subscriptions to the Brightwater Insight Platform (the \"Products\") in Australia, New Zealand and Singapore (the \"Territory\").",
            "1.2 During the Term, Brightwater shall not sell Products directly to customers located in the Territory, and shall not appoint any other reseller, distributor or agent for the Territory.",
        ]),
        ("2. Term", [
            "2.1 This Agreement begins on the Effective Date and continues for four (4) years, through January 9, 2028. It then renews for successive periods of two (2) years unless either party gives notice of non-renewal at least one hundred eighty (180) days before the end of the then-current period.",
        ]),
        ("3. Pricing and Minimum Commitments", [
            "3.1 Reseller purchases Products at a discount of thirty-five percent (35%) from Brightwater's then-current list price.",
            "3.2 Reseller shall purchase Products with a net value of at least US$1,000,000 in the first contract year, US$1,500,000 in the second contract year and US$2,000,000 in each contract year after that.",
            "3.3 If Reseller fails to meet a minimum commitment, Brightwater's sole remedy is to convert Reseller's appointment to non-exclusive on sixty (60) days' notice.",
        ]),
        ("4. Reseller Obligations", [
            "4.1 Reseller shall market the Products, provide first-line support and comply with all applicable anti-corruption and export laws.",
        ]),
        ("5. Intellectual Property", [
            "5.1 Brightwater grants Reseller a non-exclusive license to use Brightwater's trademarks in the Territory solely to market the Products.",
        ]),
        ("6. Limitation of Liability", [
            "6.1 Each party's total liability under this Agreement is limited to the amounts paid by Reseller to Brightwater in the twelve (12) months before the claim arose.",
        ]),
        ("7. Termination", [
            "7.1 Either party may terminate for the other's uncured material breach on sixty (60) days' written notice.",
            "7.2 Brightwater may terminate this Agreement for convenience on twelve (12) months' written notice, provided that on the effective date of termination Brightwater pays Reseller a termination fee equal to Reseller's gross margin on Products for the eighteen (18) months preceding the notice.",
        ]),
        ("8. Assignment", [
            "8.1 Either party may assign this Agreement, on written notice and without the other party's consent, to an Affiliate or to a successor to all or substantially all of its business or assets, whether by merger, sale of shares, sale of assets or otherwise. A change of control of either party does not require the other party's consent and does not give rise to any right of termination.",
        ]),
        ("9. Governing Law and Disputes", [
            "9.1 This Agreement is governed by the laws of Singapore. Any dispute shall be finally resolved by arbitration administered by the Singapore International Arbitration Centre under its rules then in force. The seat of arbitration is Singapore and the language is English.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "Helena Voss", "Chief Revenue Officer"),
        ("MERIDIAN PACIFIC PARTNERS PTE. LTD.", "Adrian Lim Kok Seng", "Director"),
    ],
}

TESSELLATE = {
    "file": "DR-04_Data_License_Agreement_Tessellate_Data",
    "title": "DATA LICENSE AGREEMENT",
    "intro": [
        f"This Data License Agreement (this \"Agreement\") is entered into as of September 1, 2022 (the \"Effective Date\") between Tessellate Data Corporation, a Delaware corporation with offices at 1 Pine Hollow Road, Stamford, Connecticut 06901 (\"Licensor\"), and {BW} (\"Licensee\").",
    ],
    "sections": [
        ("1. License", [
            "1.1 \"Licensed Data\" means Licensor's U.S. Healthcare Claims Benchmark dataset and Licensor's North American Freight Lane Index, as updated monthly.",
            "1.2 Licensor grants Licensee a non-exclusive, non-transferable, non-sublicensable license during the Term to incorporate the Licensed Data into the Brightwater Insight Platform and to make aggregated outputs derived from it (\"Derived Outputs\") available to Licensee's customers.",
            "1.3 Licensee acknowledges that the Licensed Data is incorporated into the benchmarking and forecasting features of its platform and that those features cannot operate without it.",
        ]),
        ("2. Restrictions", [
            "2.1 Licensee shall not use the Licensed Data to create a dataset or index that competes with the Licensed Data, and shall not disclose row-level Licensed Data to any third party.",
        ]),
        ("3. Fees", [
            "3.1 Licensee shall pay an annual license fee of US$650,000 for the first contract year, payable in advance. The fee increases by eight percent (8%) on each anniversary of the Effective Date.",
        ]),
        ("4. Term", [
            "4.1 This Agreement begins on the Effective Date and expires on August 31, 2027 (the \"Term\"). This Agreement does not renew automatically. Any renewal requires a written agreement signed by both parties, and Licensor has no obligation to renew or to offer renewal on the same terms.",
        ]),
        ("5. Effect of Expiration or Termination", [
            "5.1 Within thirty (30) days after expiration or termination, Licensee shall cease all use of the Licensed Data and shall delete it from all systems, including from any statistical or machine-learning model trained on the Licensed Data, and shall certify the deletion in writing.",
        ]),
        ("6. Audit", [
            "6.1 Licensor may audit Licensee's use of the Licensed Data once per contract year on ten (10) business days' notice.",
        ]),
        ("7. Warranty Disclaimer", [
            "7.1 THE LICENSED DATA IS PROVIDED \"AS IS\". LICENSOR MAKES NO WARRANTY AS TO ITS ACCURACY OR COMPLETENESS.",
        ]),
        ("8. Limitation of Liability", [
            "8.1 Each party's total liability under this Agreement is limited to the fees paid in the twelve (12) months before the claim arose.",
        ]),
        ("9. Change of Control", [
            "9.1 Notice. Licensee shall give Licensor at least thirty (30) days' prior written notice of any Change of Control of Licensee. \"Change of Control\" means any transaction or series of transactions after which the persons who held a majority of Licensee's voting securities on the Effective Date no longer do so.",
            "9.2 Restricted Acquirer. This Agreement terminates automatically, without notice, on the closing of a Change of Control in which the acquirer is a Restricted Acquirer. \"Restricted Acquirer\" means any person that, itself or through any entity it controls or that is under common control with it (including any portfolio company of an investment fund), licenses, sells or distributes healthcare claims data or freight pricing data products.",
            "9.3 Other Acquirers. On any other Change of Control, Licensor may terminate this Agreement by notice given within forty-five (45) days after receiving notice under Section 9.1, unless the acquirer agrees in writing to be bound by this Agreement and Licensee pays Licensor a transfer fee equal to fifty percent (50%) of the annual license fee then in effect.",
        ]),
        ("10. Governing Law", [
            "10.1 This Agreement is governed by the laws of the State of Delaware. The parties submit to the exclusive jurisdiction of the state and federal courts located in Wilmington, Delaware.",
        ]),
    ],
    "signatures": [
        ("TESSELLATE DATA CORPORATION", "Jonas Feld", "General Counsel"),
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
    ],
}

LEASE = {
    "file": "DR-05_Office_Lease_400_Harbor_Street",
    "title": "OFFICE LEASE",
    "intro": [
        f"This Office Lease (this \"Lease\") is made as of November 18, 2021 between 400 Harbor Street Associates, LLC, a California limited liability company (\"Landlord\"), and {BW} (\"Tenant\").",
    ],
    "sections": [
        ("Article 1. Basic Lease Terms", [
            "1.1 Premises. Suite 1200 of the building at 400 Harbor Street, Oakland, California 94607, containing approximately 24,000 rentable square feet.",
            "1.2 Term. The term begins on February 1, 2022 (the \"Commencement Date\") and ends on January 31, 2029 (the \"Expiration Date\").",
            "1.3 Base Rent. US$78,500 per month for the first lease year, increasing by three percent (3%) on each anniversary of the Commencement Date.",
            "1.4 Security. Tenant shall deliver an irrevocable standby letter of credit in the amount of US$942,000, which Landlord may draw on any Event of Default.",
        ]),
        ("Article 2. Use", [
            "2.1 Tenant shall use the Premises only for general office use and for no other purpose.",
        ]),
        ("Article 3. Operating Expenses", [
            "3.1 Tenant shall pay its proportionate share (8.42%) of increases in building operating expenses and real estate taxes over the 2022 base year.",
        ]),
        ("Article 8. Option to Extend", [
            "8.1 Tenant has one option to extend the term for five (5) years at fair market rent, exercisable by written notice given at least twelve (12) months before the Expiration Date.",
            "8.2 The option is personal to the Tenant named in this Lease. It terminates on any assignment of this Lease other than a Permitted Transfer.",
        ]),
        ("Article 11. Assignment and Subletting", [
            "11.1 Consent Required. Tenant shall not assign this Lease or sublet any part of the Premises without Landlord's prior written consent, which Landlord shall not unreasonably withhold, condition or delay.",
            "11.2 Deemed Assignment. The transfer, in one transaction or a series of related transactions, of fifty percent (50%) or more of the voting stock or other ownership interests of Tenant is deemed an assignment of this Lease.",
            "11.3 Permitted Transfer. Landlord's consent is not required for an assignment, including a deemed assignment under Section 11.2, to an entity that acquires all or substantially all of Tenant's stock or assets, if (a) Tenant gives Landlord at least fifteen (15) days' prior written notice, and (b) the tangible net worth of the Tenant entity immediately after the transaction is not less than its tangible net worth on the date of this Lease (a \"Permitted Transfer\").",
            "11.4 Recapture. Within thirty (30) days after receiving a request for consent under Section 11.1, Landlord may elect to terminate this Lease as to the space that is the subject of the request.",
            "11.5 Transfer Premium. Tenant shall pay Landlord fifty percent (50%) of any rent or other consideration received in connection with an assignment or sublease in excess of the rent payable under this Lease.",
        ]),
        ("Article 14. Default", [
            "14.1 An \"Event of Default\" includes failure to pay rent within five (5) days after notice, and any assignment or subletting in violation of Article 11.",
        ]),
        ("Article 19. Governing Law", [
            "19.1 This Lease is governed by the laws of the State of California.",
        ]),
    ],
    "signatures": [
        ("400 HARBOR STREET ASSOCIATES, LLC", "Gregory A. Stanhope", "Managing Member"),
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
    ],
}

EMPLOYMENT = {
    "file": "DR-06_Executive_Employment_Agreement_CTO",
    "title": "EXECUTIVE EMPLOYMENT AGREEMENT",
    "intro": [
        "This Executive Employment Agreement (this \"Agreement\") is entered into as of April 1, 2021 (the \"Effective Date\") between Brightwater Analytics, Inc., a Delaware corporation (the \"Company\"), and Priya Raman, an individual residing in Berkeley, California (\"Executive\").",
    ],
    "sections": [
        ("1. Position and Duties", [
            "1.1 The Company employs Executive as its Chief Technology Officer, reporting directly to the Chief Executive Officer. Executive's principal place of work is the Company's headquarters in Oakland, California.",
        ]),
        ("2. Compensation", [
            "2.1 Base Salary. US$385,000 per year, reviewed annually.",
            "2.2 Bonus. Executive is eligible for an annual bonus with a target of forty percent (40%) of Base Salary.",
        ]),
        ("3. Equity", [
            "3.1 Option. The Company has granted Executive an option to purchase 600,000 shares of common stock, vesting over four (4) years with a one-year cliff.",
            "3.2 Acceleration. One hundred percent (100%) of Executive's then-unvested equity awards vest immediately before the closing of a Change in Control, whether or not Executive's employment continues after the closing.",
            "3.3 \"Change in Control\" means a sale of all or substantially all of the Company's assets, or a merger, consolidation or sale of stock after which the Company's stockholders immediately before the transaction own less than a majority of the voting power of the surviving or acquiring entity.",
        ]),
        ("4. Termination and Severance", [
            "4.1 If the Company terminates Executive's employment without Cause, or Executive resigns for Good Reason, the Company shall pay Executive twelve (12) months of Base Salary, her target bonus for the year of termination and twelve (12) months of COBRA premiums. If the termination occurs within twelve (12) months after a Change in Control, the salary and COBRA periods are eighteen (18) months.",
            "4.2 \"Good Reason\" means, without Executive's written consent: (a) a reduction of Base Salary by more than ten percent (10%); (b) relocation of Executive's principal place of work by more than thirty (30) miles; or (c) a material reduction of Executive's authority, duties or reporting line, which includes Executive ceasing, after a Change in Control, to report directly to the chief executive officer of the ultimate parent entity of the Company.",
            "4.3 Section 280G. Payments to Executive are subject to a \"best net\" cutback. The Company has no obligation to pay any tax gross-up.",
        ]),
        ("5. Confidentiality", [
            "5.1 Executive shall not use or disclose the Company's confidential information except in performing her duties.",
        ]),
        ("6. Inventions", [
            "6.1 Executive hereby assigns to the Company all right, title and interest in all inventions she conceives or reduces to practice during her employment that relate to the Company's business.",
            "6.2 This Section 6 does not apply to an invention that qualifies fully under California Labor Code Section 2870.",
        ]),
        ("7. Non-Solicitation", [
            "7.1 For twelve (12) months after her employment ends, Executive shall not solicit any employee or customer of the Company.",
        ]),
        ("8. Non-Competition", [
            "8.1 For twelve (12) months after her employment ends for any reason, Executive shall not, anywhere in the United States, be employed by, consult for or hold an interest in any business that develops or sells data analytics software for the healthcare or logistics industries.",
            "8.2 Executive agrees that the restriction in Section 8.1 is reasonable and necessary to protect the Company's legitimate business interests.",
        ]),
        ("9. Governing Law and Forum", [
            "9.1 This Agreement is governed by the laws of the State of Delaware, without regard to its conflict of laws rules. The Court of Chancery of the State of Delaware has exclusive jurisdiction over any dispute arising under this Agreement.",
            "9.2 Executive acknowledges that she has had the opportunity to consult with legal counsel of her choice before signing this Agreement.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
        ("EXECUTIVE", "Priya Raman", ""),
    ],
}

CREDIT = {
    "file": "DR-07_Loan_and_Security_Agreement_First_Keystone",
    "title": "LOAN AND SECURITY AGREEMENT",
    "intro": [
        "This Loan and Security Agreement (this \"Agreement\") is dated as of June 30, 2025 (the \"Closing Date\") between First Keystone Commercial Bank, a Pennsylvania state-chartered bank (\"Bank\"), and Brightwater Analytics, Inc., a Delaware corporation (\"Borrower\").",
    ],
    "sections": [
        ("1. The Revolving Line", [
            "1.1 Commitment. Bank shall make advances to Borrower from time to time in an aggregate outstanding amount not to exceed US$15,000,000 (the \"Revolving Commitment\"). On the Closing Date Bank made an initial advance of US$9,500,000.",
            "1.2 Maturity. All outstanding Obligations are due and payable on June 30, 2028 (the \"Maturity Date\").",
            "1.3 Interest. Advances bear interest at Term SOFR plus 3.25% per annum, with Term SOFR subject to a floor of 1.00%. Borrower shall pay an unused line fee of 0.35% per annum.",
        ]),
        ("2. Prepayment and Termination", [
            "2.1 Borrower may prepay advances at any time without premium. Borrower may terminate the Revolving Commitment on ten (10) business days' notice by paying all Obligations in full together with a termination fee equal to (a) two percent (2.0%) of the Revolving Commitment if termination occurs on or before June 30, 2026, (b) one percent (1.0%) of the Revolving Commitment if termination occurs after June 30, 2026 and on or before June 30, 2027, and (c) zero thereafter.",
        ]),
        ("3. Security", [
            "3.1 Borrower grants Bank a first-priority security interest in all of Borrower's present and future assets, including all intellectual property, accounts and deposit accounts.",
        ]),
        ("5. Financial Covenants", [
            "5.1 Liquidity. Borrower shall maintain unrestricted cash at Bank of at least US$5,000,000 at all times.",
            "5.2 Leverage. Borrower's ratio of total funded debt to trailing twelve-month EBITDA shall not exceed 3.50 to 1.00, tested quarterly.",
        ]),
        ("6. Negative Covenants", [
            "6.1 Without Bank's prior written consent, Borrower shall not: (a) incur any indebtedness other than Permitted Indebtedness; (b) grant any lien on its assets; (c) pay any dividend or repurchase any equity; (d) merge or consolidate with any person, or permit a Change in Control; or (e) dispose of any assets outside the ordinary course of business.",
            "6.2 \"Change in Control\" means any person or group becoming the beneficial owner of more than thirty-five percent (35%) of Borrower's voting stock, or a majority of Borrower's board of directors ceasing to be the directors in office on the Closing Date or their approved successors.",
        ]),
        ("8. Events of Default", [
            "8.1 Each of the following is an Event of Default: (a) Borrower fails to pay any Obligation when due; (b) Borrower breaches any covenant in Section 5 or Section 6; (c) a Change in Control occurs; or (d) Borrower becomes insolvent.",
            "8.2 On an Event of Default Bank may declare all Obligations immediately due and payable, terminate the Revolving Commitment and exercise all rights of a secured party.",
        ]),
        ("11. Governing Law", [
            "11.1 This Agreement is governed by the laws of the State of New York. EACH PARTY WAIVES ITS RIGHT TO A JURY TRIAL.",
        ]),
    ],
    "signatures": [
        ("FIRST KEYSTONE COMMERCIAL BANK", "Catherine D. Brandt", "Senior Vice President"),
        ("BRIGHTWATER ANALYTICS, INC.", "Marcus Ellery", "Chief Financial Officer"),
    ],
}

CONTRACTOR = {
    "file": "DR-08_Independent_Contractor_Agreement_Lindqvist_SCANNED",
    "title": "INDEPENDENT CONTRACTOR AGREEMENT",
    "intro": [
        "This Independent Contractor Agreement (this \"Agreement\") is made as of November 4, 2019 between Brightwater Analytics, Inc., a Delaware corporation (\"Company\"), and Tobias Lindqvist, an individual doing business as Lindqvist Quantitative, of 91 Alder Court, Portland, Oregon 97205 (\"Contractor\").",
    ],
    "sections": [
        ("1. Services", [
            "1.1 Contractor shall design and develop the lane-pricing forecasting engine and its feature pipeline for the Company's analytics platform, as further described in Statement of Work No. 1 (the \"Deliverables\").",
        ]),
        ("2. Fees", [
            "2.1 The Company shall pay Contractor US$18,000 per month, payable within fifteen (15) days of invoice.",
        ]),
        ("3. Independent Contractor", [
            "3.1 Contractor is an independent contractor and not an employee of the Company.",
        ]),
        ("4. Ownership of Work Product", [
            "4.1 Contractor agrees to assign to the Company, upon the Company's written request and after payment in full of all fees due under this Agreement, all right, title and interest in the Deliverables.",
            "4.2 Contractor Tools. Contractor retains all right, title and interest in its pre-existing software, libraries and methods, including the library known as LQ-Forecast, and all improvements to them (\"Contractor Tools\"). Contractor grants the Company a non-exclusive, non-transferable license to use the Contractor Tools solely as embedded in the Deliverables.",
            "4.3 Nothing in this Agreement restricts Contractor from using its general knowledge, skills and the Contractor Tools for other clients.",
        ]),
        ("5. Confidentiality", [
            "5.1 Contractor shall keep the Company's confidential information confidential for three (3) years after this Agreement ends.",
        ]),
        ("6. Term", [
            "6.1 This Agreement continues until terminated by either party on thirty (30) days' written notice.",
        ]),
        ("7. Governing Law", [
            "7.1 This Agreement is governed by the laws of the State of California.",
        ]),
    ],
    "signatures": [
        ("BRIGHTWATER ANALYTICS, INC.", "Daniel Okonkwo-Reyes", "Chief Executive Officer"),
        ("CONTRACTOR", "Tobias Lindqvist", "d/b/a Lindqvist Quantitative"),
    ],
}

DATAROOM = [NORTHGATE, CASTELLAN, MERIDIAN, TESSELLATE, LEASE, EMPLOYMENT, CREDIT, CONTRACTOR]
