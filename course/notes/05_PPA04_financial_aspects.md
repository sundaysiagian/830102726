# 05 — PPA_04 Financial Aspects (EL4090 W4: Cost Planning & Business Model) — digest for B200

Source: `PPT Edunex\1773751612911_EL4090_PPA_04_FinancialAspects-benirio.pdf` (27 slides, Mar-26; read in full via `pdftotext -layout`; CVCA diagram slides 21 and 24 viewed). Slide numbers = footer numbers.

**Bottom line for B200:** this lecture belongs to **B100-C (Cost Planning & Preliminary Business Model)**, not B200. It gives no rule that cost figures must appear in the B200 specification table. It matters to B200 in only two ways: (a) *Economics* is one of the three mandatory engineering aspects (PPA01 s.10), and (b) a budget/cost ceiling is a legitimate constraint or economic characteristic if B100 already states it (PPA03a s.11 "Economic: total parts and manufacturing costs cannot exceed $500 per unit").

## 1. Content

**Purpose (s.3):** "A great design is useless if it's unaffordable or unsustainable." Market Planning = Cost Estimation, Financial Analysis (pricing), Business Model selection.

**Cost categories (s.5–7).**
- NRE / development cost ("fixed"): one-time R&D, specialized software, initial prototypes, patent filing. Product cost / COGS ("variable"): BOM, assembly labor, packaging, per unit. Example: monitoring node — NRE = 6 months of coding and hardware testing; product cost = Rp2,000,000 per node (s.5).
- Direct vs indirect (overhead) costs: utilities, rent, administration, depreciation, maintenance (s.6; refers to Dieter & Schmidt "Engineering Design" Chap. 16 — relevant to the Dieter reading step).
- Capstone "execution costs": BOM components, installation, Activity-Based Costing (e.g., 5 h soldering × rate), overhead share (s.7).

**BOM (s.8–9).** Bottom-up estimating "most accurate for Capstone"; also analogous and parametric; run "What if" scenarios (price doubles, shipping 4 weeks) with mitigation (alternative components, early stock of long-lead items). BOM is "the source of truth for the project's physical costs", recommended as a spreadsheet. Table format: Category | Item | Specification/Model | Source/Supplier | Qty | Unit Price | Total | Lead Time; SUBTOTAL; **CONTINGENCY (15%)** "buffer for failure/shipping"; TOTAL BOM (example Rp515.000 → Rp592.250).

**ABC (s.10).** Activities × cost driver × unit cost (hardware prototyping Rp100k/h, 3D printing Rp200k/h, cloud Rp50k/month, field calibration Rp300k/visit). Note: the "Rp. 60 (3 visits)" total on s.10 is a typo (3 × Rp300k = Rp900k).

**Pricing & profitability (s.12).** COGS = BOM + ABC (labor/energy) + installation (installation may be removed if unnecessary); Gross profit = selling price − COGS; gross margin % = gross profit/selling price × 100. Price must consider market price, competitors, willingness to pay. Example: COGS Rp5,000,000, price Rp7,500,000, profit Rp2,500,000/unit.

**Break-even (s.13–14).** BEP(units) = (NRE + fixed overhead)/(selling price − COGS); example Rp90,000,000 / Rp2,500,000 = 36 units ("sale number 37 is where the project finally becomes profitable").

**NPV (s.15–16).** NPV = −Initial investment + Σ cash flow_t/(1+r)^t; positive NPV worth undertaking. Example: −90,000,000 + 3 × 30,000,000 discounted at 4,75% (BI rate) = −7,918,337 (negative → not yet attractive).

**Business model / CVCA (s.18–25).** Customer Value Chain Analysis maps stakeholders and flows ($ money, ! information, P product, S service); 5 steps: define model → identify stakeholders (users, payers, regulators, partners) → map relationships → label flows → analyze critical customers (s.20–24). Takeaways (s.25): the user is not always the customer; CVCA insights must feed the problem statement; design for the system. Sales model B2B vs B2C (s.26).

## 2. Assessment criteria / mistakes
None stated explicitly. Implied expectations: itemised BOM with supplier and lead time; contingency; BEP and NPV with explicit assumptions; pricing justified against competitors; CVCA with identified critical customer.

## 3. Links
B100-C holds all of this (B100 already has cost plan ≈ Rp1,11 juta vs cap Rp1,5 juta, and break-even 36,38 MWh/yr). B300-B uses BOM-level cost when selecting components. B200 needs only the *constraint/economic characteristic*, not the calculations.

## Implications for Bennaya's B200 (LNG Control)

1. **No BEP/NPV/BOM tables in B200.** They are B100-C content; repeating them would waste the ≤6-page budget. At most one sentence in 1.1 or 2.1 referencing B100 for cost analysis.
2. **Economics aspect must still be visible in the spec set.** Cover it with (i) the energy-per-ton performance spec (SP1: energy per ton gap ≤2% vs best optimum — the direct economic benefit of the controller) and (ii) the project cost constraint: prototype cash cost ≤ Rp1,5 juta (B100 constraint; planned Rp1,11 juta). Phrase the budget as a *constraint* in 2.1 (PPA03a s.9) — it is allowed to be non-abstract — or as a verifiable economic spec ("total biaya prototipe ≤ Rp1.500.000", verified by BOM/recap of receipts). Keep it consistent with B100's numbers.
3. **Cost-benefit spec only if B100 supports it:** the objective function J = p_W·W_el − (p_LNG − p_feed)·E_LNG (from the Risvan response note) is a B100/B300 modelling matter; do not add price values to B200 specs unless confirmed — mark `[PERLU KONFIRMASI]`.
4. **Manufacturability aspect (mandatory) is adjacent:** a spec such as "prototipe dapat dibangun dan diintegrasikan dengan komponen yang tersedia dalam anggaran dan waktu proyek" should be verifiable by BOM/schedule; consider as constraint rather than abstract spec.
5. **Contingency and what-if (s.8–9):** if the B200 text mentions cost, use the course's 15% contingency convention consistently with B100's budget.
6. **Terminology to match:** NRE, COGS, BOM, BEP, NPV only if they appear in B200 — otherwise omit them from section 1.4 (abbreviation list).
