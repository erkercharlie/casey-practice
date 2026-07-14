CASES = [
    {
        "id": "supermart-profitability",
        "title": "SuperMart",
        "client": "SuperMart",
        "situation": (
            "SuperMart is a mid-sized US grocery chain operating 320 stores across the Midwest. "
            "Over the past two years, operating profit has declined 40%, from $800M to $480M, despite revenue remaining roughly flat at $8.2B. "
            "The CEO has engaged BCG to diagnose the root cause and develop a path back to profitability."
        ),
        "duration_minutes": 27,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "SuperMart's operating profit declined 40% over two years while revenue stayed roughly flat. "
                    "Which of the following best describes the type of problem this most likely is?"
                ),
                "exhibit": None,
                "options": [
                    "A revenue problem — SuperMart is losing customers to competitors",
                    "A cost problem — expenses are growing faster than revenue",
                    "A mixed problem — both revenue quality and cost structure have deteriorated",
                    "A capital allocation problem — SuperMart is over-investing in low-return stores"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. Flat revenue with a 40% profit decline indicates margin compression, which can stem from revenue mix shifts "
                    "(e.g., lower-margin products growing) and/or cost inflation. Both factors are typically at play in this type of scenario, "
                    "making it a mixed profitability problem."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "mcq",
                "prompt": (
                    "Review the P&L summary. Between 2022 and 2024, which revenue segment declined the most in absolute dollars?"
                ),
                "exhibit": {
                    "title": "Exhibit 1 — P&L Summary ($M)",
                    "content": (
                        "                   2022      2023      2024\n"
                        "Revenue            8,400     8,250     8,200\n"
                        "  Fresh/Produce    2,100     1,900     1,750\n"
                        "  Grocery/CPG      4,200     4,350     4,450\n"
                        "  Private Label      840       825       820\n"
                        "  Other (fuel/rx)  1,260     1,175     1,180\n"
                        "\n"
                        "COGS               5,880     5,940     6,068\n"
                        "Gross Profit       2,520     2,310     2,132\n"
                        "Gross Margin       30.0%     28.0%     26.0%\n"
                        "\n"
                        "SG&A               1,050     1,100     1,140\n"
                        "D&A                  420       410       400\n"
                        "Other Opex           250       280       312\n"
                        "Operating Profit     800       520       280\n"
                        "Op. Margin           9.5%      6.3%      3.4%"
                    ),
                },
                "options": [
                    "Grocery/CPG",
                    "Other (fuel/rx)",
                    "Private Label",
                    "Fresh/Produce"
                ],
                "correct_index": 3,
                "explanation": (
                    "Correct. Fresh/Produce fell from $2,100M to $1,750M — a $350M decline — the largest absolute drop of any segment. "
                    "Meanwhile Grocery/CPG grew $250M and Private Label and Other each declined modestly."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "short",
                "prompt": (
                    "Review the Fresh Department data below. Identify the two most significant drivers of profit deterioration in this segment "
                    "and explain the business implication of each."
                ),
                "char_limit": 600,
                "exhibit": {
                    "title": "Exhibit 2 — Fresh Department Deep Dive",
                    "content": (
                        "Volume decline (units sold):         -12%\n"
                        "Average selling price change:        +3%\n"
                        "Net revenue change:                  -9%\n"
                        "\n"
                        "Shrink (spoilage/waste) as % of Fresh Revenue:\n"
                        "  2022:   8.5%\n"
                        "  2023:  10.2%\n"
                        "  2024:  13.1%\n"
                        "\n"
                        "Customer satisfaction — Fresh Dept (1–10):\n"
                        "  SuperMart:    6.1  (was 7.8 in 2022)\n"
                        "  Competitor A: 8.4\n"
                        "  Competitor B: 7.9"
                    ),
                },
                "rubric": (
                    "Strong answers identify: (1) Volume decline of 12% — customers are actively choosing competitors for fresh goods, "
                    "supported by the satisfaction score collapse from 7.8 to 6.1 (vs competitors at 8.4). Implication: structural share loss, "
                    "not a pricing issue. (2) Shrink rate rising from 8.5% to 13.1% — a 4.6 point increase on a ~$1.75B base equals roughly "
                    "$80M in additional spoilage cost. Implication: operational failure in the fresh supply chain (ordering, cold chain, shelf management). "
                    "Strong answers quantify the shrink impact and note that satisfaction and volume loss are linked (poor quality → fewer customers → more unsold inventory → more shrink)."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "Using the cost benchmarking data, which cost category represents SuperMart's largest gap versus best-in-class, "
                    "measured in percentage points of revenue?"
                ),
                "exhibit": {
                    "title": "Exhibit 3 — Cost Benchmarking (% of Revenue)",
                    "content": (
                        "                  SuperMart   Peer Avg   Best-in-Class\n"
                        "COGS               74.0%       71.5%         68.0%\n"
                        "Labor (in SG&A)    10.2%        9.1%          8.3%\n"
                        "Logistics           3.8%        3.1%          2.6%\n"
                        "Store Occupancy     4.1%        4.0%          3.8%\n"
                        "Marketing           1.4%        1.5%          1.2%\n"
                    ),
                },
                "options": [
                    "Labor — 1.9 point gap vs best-in-class",
                    "COGS — 6.0 point gap vs best-in-class",
                    "Logistics — 1.2 point gap vs best-in-class",
                    "Store Occupancy — 0.3 point gap vs best-in-class"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. COGS at 74.0% versus best-in-class at 68.0% is a 6 percentage point gap — by far the largest. "
                    "On $8.2B of revenue, each percentage point of COGS equals $82M, making this gap worth approximately $490M annually. "
                    "This is the single largest addressable cost lever."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "The competitor data shows Aldi/Lidl gained 6 market share points while SuperMart lost 4. "
                    "What is the most strategically significant implication of this for SuperMart?"
                ),
                "exhibit": {
                    "title": "Exhibit 4 — Market Share & Competitor Context",
                    "content": (
                        "Market share shift (Midwest grocery, 2022→2024):\n"
                        "  SuperMart:   22% → 18%   (-4 pts)\n"
                        "  Aldi/Lidl:    8% → 14%   (+6 pts)\n"
                        "  Kroger:      25% → 25%   (flat)\n"
                        "  Walmart:     30% → 30%   (flat)\n"
                        "  Other:       15% → 13%   (-2 pts)\n"
                        "\n"
                        "Aldi/Lidl value proposition:\n"
                        "  ~30% lower prices, ~2,000 SKUs vs SuperMart's 35,000,\n"
                        "  15,000 sq ft format vs SuperMart's 45,000 sq ft"
                    ),
                },
                "options": [
                    "SuperMart should immediately cut prices by 30% to match Aldi/Lidl",
                    "SuperMart is losing value-seeking customers to a fundamentally different format, requiring a strategic response beyond price cuts",
                    "SuperMart should acquire Aldi/Lidl to consolidate the market",
                    "The share loss is temporary and will reverse as the economy improves"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Aldi/Lidl's model (limited SKU, small format, private label focus) is structurally different from SuperMart's. "
                    "A simple price cut would destroy margin without addressing the format and assortment differences. "
                    "SuperMart must decide whether to compete on value differently — e.g., private label expansion — "
                    "or double down on service/fresh quality where discounters are weak."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "Based on your analysis, what is your recommendation to SuperMart's CEO? "
                    "Be specific: identify the top two to three priorities, explain why each will restore profitability, "
                    "and note any key risks."
                ),
                "char_limit": 700,
                "exhibit": None,
                "rubric": (
                    "Strong recommendations include: (1) Fix the Fresh department — address shrink (targeting a return to ~8.5% from 13.1%) "
                    "through cold chain investment and staff retraining, and rebuild customer satisfaction scores. This recovers ~$80M in shrink cost "
                    "and arrests volume decline. (2) Renegotiate supplier contracts to close the 6pt COGS gap — even closing half would yield ~$245M. "
                    "Prioritize top SKUs by spend. (3) Expand private label to compete with Aldi/Lidl on value without a full price war. "
                    "Risks to note: fresh turnaround takes 12-18 months; COGS renegotiation requires leverage (volume commitments); "
                    "price war with discounters would be value-destructive. Strong answers lead with the recommendation ('SuperMart should...'), "
                    "quantify the impact where possible, and acknowledge tradeoffs."
                ),
            },
        ],
    },
    {
        "id": "meditech-market-entry",
        "title": "MediTech",
        "client": "MediTech",
        "situation": (
            "MediTech is a leading US medical diagnostic equipment manufacturer with $4B in annual revenue and a 22% EBITDA margin. "
            "They currently generate $200M in software revenue from device-adjacent analytics tools. "
            "The CEO is evaluating whether to enter the broader hospital software (EHR and clinical workflow) market, "
            "estimated at $15B annually in the US. BCG has been engaged to advise on this decision."
        ),
        "duration_minutes": 27,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "Before evaluating whether MediTech should enter the hospital software market, "
                    "which of the following questions is most critical to answer first?"
                ),
                "exhibit": None,
                "options": [
                    "What is the current market growth rate for hospital EHR software?",
                    "Does MediTech have the capabilities and competitive differentiation to win in this market?",
                    "How large is Epic Systems' current market share?",
                    "What is MediTech's current software revenue as a percentage of total revenue?"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Market attractiveness data (size, growth, competition) is only useful after establishing whether MediTech can "
                    "actually compete. A large, growing market is irrelevant if the company lacks the capabilities to win. "
                    "Capability fit is the threshold question in any market entry analysis."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "mcq",
                "prompt": (
                    "Based on the market data, which factor most limits the attractiveness of the hospital EHR software market for a new entrant like MediTech?"
                ),
                "exhibit": {
                    "title": "Exhibit 1 — US Hospital Software Market",
                    "content": (
                        "Market Size & Growth:\n"
                        "  2024 market size:      $14.8B\n"
                        "  5-year CAGR:            7.2%\n"
                        "  2029 projected:        $21.0B\n"
                        "\n"
                        "Market Structure:\n"
                        "  Epic Systems:           38% share\n"
                        "  Oracle Health (Cerner): 24% share\n"
                        "  Meditech (existing EHR): 10% share\n"
                        "  Allscripts:              7% share\n"
                        "  Other / fragmented:     21% share\n"
                        "\n"
                        "Top hospital CIO buying criteria:\n"
                        "  1. Integration with existing systems\n"
                        "  2. Total cost of ownership\n"
                        "  3. Regulatory compliance / uptime\n"
                        "  4. Vendor support quality\n"
                        "  5. AI/analytics capabilities"
                    ),
                },
                "options": [
                    "The market is too small to justify investment",
                    "Growth is too slow to attract new entrants",
                    "Epic and Oracle control 62% of the market and switching costs are extremely high",
                    "Hospitals prioritize AI capabilities, which MediTech lacks entirely"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. Epic and Oracle together control 62% of the market, and the #1 buying criterion is integration with existing systems — "
                    "meaning hospitals are deeply locked in. EHR switching is a multi-year, hundreds-of-millions-of-dollar undertaking for hospitals. "
                    "This structural concentration and high switching cost is the primary barrier for any new entrant."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "short",
                "prompt": (
                    "Review MediTech's capability assessment. What are MediTech's two strongest advantages "
                    "for entering this market, and what is the single most critical gap that must be addressed?"
                ),
                "char_limit": 550,
                "exhibit": {
                    "title": "Exhibit 2 — MediTech Capability Assessment",
                    "content": (
                        "Strengths:\n"
                        "  - 2,400+ hospital relationships (via device sales)\n"
                        "  - $200M existing analytics software revenue\n"
                        "  - Deep clinical workflow knowledge\n"
                        "  - Strong regulatory/compliance expertise\n"
                        "  - Trusted brand in clinical settings\n"
                        "\n"
                        "Gaps vs. EHR leaders:\n"
                        "  - No full EHR platform (build or acquire required)\n"
                        "  - Limited software engineering talent (400 vs Epic's 10,000+)\n"
                        "  - No hospital IT sales force (device reps ≠ software reps)\n"
                        "  - No interoperability certifications for EHR\n"
                        "\n"
                        "Build vs. Buy estimate:\n"
                        "  Build:   $1.2–1.8B investment, 5–7 years to compete\n"
                        "  Acquire: $2–4B for a mid-tier EHR player"
                    ),
                },
                "rubric": (
                    "Top strengths: (1) 2,400 hospital relationships — the single most valuable asset, as distribution is the hardest thing to build in healthcare. "
                    "(2) Existing clinical/regulatory expertise and $200M software track record — reduces credibility risk. "
                    "Most critical gap: No EHR platform (and the 25x software talent gap to build one). The build path takes 5-7 years — too slow. "
                    "Strong answers note this gap cannot be closed organically and frame acquire vs. partner as the key strategic choice. "
                    "Weak answers list all gaps without prioritizing or connecting them to strategy."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "MediTech is evaluating two entry options. Based on the financial data, which option delivers a better risk-adjusted return?"
                ),
                "exhibit": {
                    "title": "Exhibit 3 — Entry Option Financials",
                    "content": (
                        "Option A: Acquire Allscripts (~$2.5B deal)\n"
                        "  Acquired revenue (Y1):         $1.0B\n"
                        "  Revenue with synergies (Y5):   $1.65B\n"
                        "  EBITDA margin (Y5):            21%\n"
                        "  Payback period:                8–9 years\n"
                        "  IRR (base / upside):           11% / 15%\n"
                        "  Key synergy assumption: cross-sell to\n"
                        "  MediTech's 2,400 hospitals drives +$350M by Y5\n"
                        "\n"
                        "Option B: Deep integration partnership with Epic\n"
                        "  Structure: MediTech analytics embedded in Epic\n"
                        "  Revenue uplift by Y3:          +$80M/yr\n"
                        "  Investment required:           $150M over 3 years\n"
                        "  Estimated IRR:                 ~53%\n"
                        "  Risk: Epic may decline or impose unfavorable terms"
                    ),
                },
                "options": [
                    "Option A — the acquisition delivers more total revenue",
                    "Option B — 53% IRR on $150M far exceeds Option A's 11% IRR on $2.5B",
                    "Option A — acquiring Allscripts eliminates competitive risk from Epic",
                    "Both options are equivalent; the choice depends on management preference"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Option B delivers an estimated 53% IRR on $150M of investment versus 11% IRR on $2.5B for Option A. "
                    "Even accounting for the risk that Epic declines to partner, Option B's risk-adjusted return is superior. "
                    "Option A requires $2.5B, an 8-9 year payback, and successful execution of a complex acquisition — all significant risks."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "A colleague argues: 'MediTech should build an EHR from scratch — it's the only way to own the full value chain.' "
                    "Which response best challenges this view?"
                ),
                "exhibit": None,
                "options": [
                    "Building from scratch is always inferior to acquiring because acquisitions are faster",
                    "The build path takes 5–7 years and $1.2–1.8B, by which time Epic and Oracle will have further entrenched their positions — MediTech would be competing against a moving target with a significant talent deficit",
                    "MediTech's brand is not strong enough to attract hospital software buyers",
                    "The EHR market is already declining due to AI, making investment inadvisable"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. The core flaw in the 'build' argument is the time and talent gap: 5-7 years to reach competitiveness while Epic "
                    "continues to invest and deepen switching costs. MediTech would also need to hire thousands of software engineers into a "
                    "highly competitive talent market. The opportunity cost of capital and management attention makes the build path untenable."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "What is your recommendation to MediTech's CEO? Should they enter the hospital software market, "
                    "and if so, how and in what sequence? Identify the one assumption your recommendation is most dependent on."
                ),
                "char_limit": 700,
                "exhibit": None,
                "rubric": (
                    "Strong answers: Recommend against full EHR market entry now, but recommend a two-phase approach: "
                    "(1) Immediately pursue deep integration partnerships with Epic and/or Oracle ($150M, ~53% IRR) — leverages MediTech's "
                    "2,400 relationships to unlock analytics revenue with low capital at risk. "
                    "(2) Use the next 3 years to build software engineering capability and monitor Allscripts / other acquisition targets, "
                    "with a decision gate in 2027-2028. Key assumption the recommendation depends on: Epic's willingness to partner "
                    "(if Epic declines, the partnership path fails and acquisition becomes more attractive). "
                    "Weak answers recommend the acquisition without addressing the 11% IRR, or recommend building without addressing the timeline."
                ),
            },
        ],
    },
    {
        "id": "fastfreight-cost",
        "title": "FastFreight",
        "client": "FastFreight",
        "situation": (
            "FastFreight is a US regional freight and last-mile delivery company with $2.1B in annual revenue. "
            "Over the past three years, costs have grown at 9% per year while revenue grew only 4%, "
            "compressing operating margins from 14% to 6%. "
            "The COO has tasked BCG with identifying $150M in sustainable cost reductions within 18 months "
            "without compromising service quality."
        ),
        "duration_minutes": 27,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "FastFreight needs to find $150M in cost savings from a $1.974B cost base. "
                    "Based on the data, which cost category should be analyzed first?"
                ),
                "exhibit": {
                    "title": "Exhibit 1 — Cost Structure",
                    "content": (
                        "Cost Category             $ Amount   % of Costs   3yr CAGR\n"
                        "Driver labor               $710M       36.0%        +11%\n"
                        "Warehouse/ops labor        $290M       14.7%         +7%\n"
                        "Fuel                       $380M       19.3%         +8%\n"
                        "Vehicle maintenance        $180M        9.1%        +12%\n"
                        "Depreciation/fleet         $160M        8.1%         +5%\n"
                        "Technology/systems          $95M        4.8%        +15%\n"
                        "Facilities/rent             $89M        4.5%         +4%\n"
                        "Other                       $70M        3.5%         +3%\n"
                        "Total                    $1,974M      100.0%         +9%"
                    ),
                },
                "options": [
                    "Technology/systems — fastest CAGR at 15%",
                    "Fuel — second-largest cost and energy prices are controllable",
                    "Driver labor — largest cost at 36% with the highest absolute dollar growth",
                    "Facilities/rent — lowest CAGR, most stable and easiest to address"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. Driver labor at $710M (36% of costs, +11% CAGR) is the largest cost category and the fastest-growing in absolute "
                    "dollar terms. It's the natural starting point in any cost reduction effort — the largest buckets have the greatest savings potential. "
                    "Technology's CAGR of 15% is notable but on a much smaller $95M base."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "short",
                "prompt": (
                    "The productivity benchmarking shows FastFreight significantly underperforms peers. "
                    "Identify the two metrics with the largest performance gaps and explain what is likely causing them."
                ),
                "char_limit": 600,
                "exhibit": {
                    "title": "Exhibit 2 — Driver Productivity Benchmarking",
                    "content": (
                        "Metric                   FastFreight   Peer Avg   Best-in-Class\n"
                        "Stops per driver/day          18.2       22.5         26.1\n"
                        "Miles per gallon (fleet)       8.1        9.4         11.2\n"
                        "Vehicle utilization           71%         82%          89%\n"
                        "On-time delivery rate         91%         94%          97%\n"
                        "Driver turnover (annual)      38%         28%          19%\n"
                        "\n"
                        "Note: FastFreight's route optimization software\n"
                        "is 6 years old. Competitors use AI-based dynamic routing."
                    ),
                },
                "rubric": (
                    "Top gaps: (1) Stops per driver/day: 18.2 vs 26.1 best-in-class — a 30% productivity gap. On 710M in driver labor, "
                    "closing even half this gap could save $100M+. Root cause: 6-year-old routing software. AI dynamic routing allows real-time "
                    "stop resequencing; FastFreight is using static routes. (2) Driver turnover: 38% vs 19% best-in-class. "
                    "Turnover drives hidden costs: recruiting, onboarding, productivity ramp (new drivers do fewer stops). "
                    "On ~15,000 drivers at $47K average salary, 19 extra turns per 100 drivers = significant cost. "
                    "Strong answers quantify or estimate the impact of each gap. MPG is also a valid choice (8.1 vs 11.2 = 38% gap, "
                    "fuel is $380M cost)."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "mcq",
                "prompt": (
                    "FastFreight's maintenance costs are $180M annually and growing at 12%. "
                    "What is the primary driver of this cost inflation?"
                ),
                "exhibit": {
                    "title": "Exhibit 3 — Fleet Maintenance Analysis",
                    "content": (
                        "Fleet Age Distribution & Maintenance Cost:\n"
                        "  <3 years old:    15%  →  $8,200/vehicle/yr\n"
                        "  3–6 years old:   28%  →  $14,500/vehicle/yr\n"
                        "  6–10 years old:  35%  →  $23,800/vehicle/yr\n"
                        "  >10 years old:   22%  →  $38,600/vehicle/yr\n"
                        "\n"
                        "Current fleet average age:      7.2 years\n"
                        "Industry recommended refresh:   5–6 years\n"
                        "\n"
                        "Unplanned downtime:\n"
                        "  FastFreight:   142 hrs/vehicle/yr\n"
                        "  Peer average:   68 hrs/vehicle/yr\n"
                        "  Lost revenue per downtime hr: ~$340"
                    ),
                },
                "options": [
                    "Parts inflation — supplier prices for truck components have increased industry-wide",
                    "An aging fleet operating well past the recommended refresh cycle, with the oldest 22% costing nearly 5x newer vehicles",
                    "Insufficient maintenance staff, causing small issues to become expensive repairs",
                    "FastFreight operates in harsh weather conditions that accelerate vehicle wear"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. The fleet average age of 7.2 years exceeds the 5-6 year recommended refresh cycle, and the cost data shows "
                    "a near-exponential relationship: vehicles over 10 years old cost $38,600/yr vs $8,200 for new vehicles — a 4.7x difference. "
                    "The 22% of fleet over 10 years old is disproportionately driving maintenance inflation. Refreshing these would also reduce "
                    "unplanned downtime (142 hrs vs 68 peer average), recovering ~$25M in lost revenue annually."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "FastFreight must hit $150M in savings within 18 months. "
                    "Based on the initiative sizing, which combination best achieves the target on time?"
                ),
                "exhibit": {
                    "title": "Exhibit 4 — Savings Initiative Sizing",
                    "content": (
                        "Initiative                         Savings Range   Timeline\n"
                        "AI route optimization               $55–70M         6–9 mo\n"
                        "Driver retention program            $25–35M        12–18 mo\n"
                        "Fleet refresh (oldest 22%)          $30–45M        12–18 mo\n"
                        "Fuel hedging + EV pilot             $15–20M         9–12 mo\n"
                        "Warehouse automation (3 sites)      $20–28M        12–18 mo\n"
                        "Procurement renegotiation           $10–15M         3–6 mo\n"
                        "\n"
                        "Note: AI routing and fleet refresh have interdependencies —\n"
                        "optimal routing requires reliable vehicles."
                    ),
                },
                "options": [
                    "Warehouse automation + fuel hedging + procurement — all have lower risk and execution complexity",
                    "AI routing + driver retention + fleet refresh — the three highest-impact initiatives, totaling $110–150M within 18 months",
                    "AI routing + procurement alone — fastest to implement, lower execution risk",
                    "All six initiatives simultaneously to maximize total savings"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. AI routing ($55-70M) + driver retention ($25-35M) + fleet refresh ($30-45M) = $110-150M, hitting the target. "
                    "Adding procurement ($10-15M) creates a comfortable buffer. Running all six simultaneously risks execution overload "
                    "and management bandwidth. AI routing + procurement alone ($65-85M) falls short of the $150M target."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "FastFreight's CFO pushes back: 'Fleet refresh requires significant upfront capex — we should defer it and focus on software first.' "
                    "What is the strongest counter-argument?"
                ),
                "exhibit": None,
                "options": [
                    "Fleet refresh always has a better ROI than software investment in logistics",
                    "Deferring fleet refresh perpetuates $38,600/vehicle/yr maintenance costs on the oldest 22% and 142 hours of annual downtime per vehicle — the savings from refreshing likely outweigh the capex cost within 2–3 years",
                    "FastFreight's competitors all have newer fleets, so deferral would worsen competitive position",
                    "The CFO is correct — fleet refresh should be deferred until software savings are confirmed"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. The maintenance cost data shows vehicles over 10 years cost $38,600/yr vs $8,200 for new — a $30,400 annual saving per vehicle. "
                    "On 8,400 × 22% = ~1,850 vehicles, that's $56M in annual maintenance savings alone, plus ~$25M in downtime recovery. "
                    "A new truck costs roughly $150-180K, implying a 2-3 year payback. The CFO's concern is valid (capex) but the math "
                    "supports fleet refresh as a high-ROI investment, not a deferral candidate."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "Summarize your recommendation to FastFreight's COO. Specify which three initiatives to prioritize, "
                    "the expected savings, the implementation sequence, and one key risk to manage."
                ),
                "char_limit": 650,
                "exhibit": None,
                "rubric": (
                    "Strong answers: (1) Prioritize AI route optimization first (6-9 months, $55-70M) — highest ROI, fastest payback, no capex. "
                    "(2) Launch driver retention program in parallel (12-18 months, $25-35M) — reduces the 38% turnover rate, compounding "
                    "productivity gains from better routing. (3) Begin fleet refresh process immediately for the oldest 22% (12-18 months, $30-45M). "
                    "Add procurement renegotiation as a quick win (3-6 months, $10-15M) to ensure the $150M target is exceeded. "
                    "Total: $120-165M. Key risk: AI routing ROI depends on vehicle reliability — if fleet refresh is delayed, routing "
                    "efficiency gains will be undermined by downtime. Sequence matters: don't fully depend on routing savings until "
                    "the oldest vehicles are refreshed. Strong answers note this interdependency and sequence accordingly."
                ),
            },
        ],
    },
    {
        "id": "greenpower-growth",
        "title": "GreenPower",
        "client": "GreenPower",
        "situation": (
            "GreenPower is a US renewable energy company with $1.8B in revenue, primarily from utility-scale solar (60%) and wind (30%), "
            "with a small battery storage segment (10%). Their EBITDA margin is 28%. "
            "The CEO has publicly committed to doubling revenue to $3.6B within 5 years. "
            "Organic growth in existing segments is expected to add only $600M — leaving a $1.2B gap to close. "
            "BCG has been asked to identify and evaluate pathways to close this gap."
        ),
        "duration_minutes": 27,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "GreenPower must close a $1.2B revenue gap. Before evaluating specific options, "
                    "which framework best structures the approach to this growth strategy problem?"
                ),
                "exhibit": None,
                "options": [
                    "Porter's Five Forces — assess the competitive intensity in each renewable segment",
                    "An Ansoff Matrix lens — evaluate growth via existing vs. new products and existing vs. new markets/geographies",
                    "A DCF model for each growth option to identify the highest NPV path",
                    "A SWOT analysis of GreenPower's current position"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. The Ansoff Matrix (market penetration, market development, product development, diversification) directly maps to "
                    "growth strategy questions: should GreenPower grow in existing markets (gain share in solar/wind), enter new geographies "
                    "(international), add new products (storage, hydrogen), or diversify? This framework organizes the option space efficiently. "
                    "DCF is a valuation tool, not a structuring framework. Porter's Five Forces analyzes industry attractiveness, not growth options."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "mcq",
                "prompt": (
                    "Review the market opportunity data. Which two segments offer the best combination of market size and growth rate for GreenPower?"
                ),
                "exhibit": {
                    "title": "Exhibit 1 — US Renewable Energy Market Landscape",
                    "content": (
                        "Segment                  Market Size   GreenPower   5yr CAGR\n"
                        "                         (2024, US)    Share\n"
                        "Utility Solar              $42B           3%           +9%\n"
                        "Onshore Wind               $28B           2%           +6%\n"
                        "Offshore Wind               $8B           0%          +22%\n"
                        "C&I Solar (distributed)    $18B           1%          +14%\n"
                        "Battery Storage (grid)     $12B           2%          +31%\n"
                        "Green Hydrogen              $3B            0%          +45%\n"
                        "EV Charging Infrastructure  $9B            0%          +28%\n"
                        "\n"
                        "Note: International markets (EU, APAC) add ~40% to US figures."
                    ),
                },
                "options": [
                    "Green Hydrogen and EV Charging — highest CAGRs at 45% and 28%",
                    "Battery Storage and C&I Solar — strong CAGRs (31% and 14%) on meaningful market sizes ($12B and $18B)",
                    "Utility Solar and Onshore Wind — largest markets where GreenPower already has presence",
                    "Offshore Wind and Green Hydrogen — both high growth with no current GreenPower presence"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Battery Storage ($12B, 31% CAGR) and C&I Solar ($18B, 14% CAGR) offer the best combination of meaningful market "
                    "scale and high growth. Green Hydrogen is high-growth but at $3B is too small to close a $1.2B gap. "
                    "Utility Solar and Wind are large but slower-growing (6-9%) — share gains there are possible but less scalable. "
                    "Offshore Wind has high growth but GreenPower has no capabilities and it's a capital-intensive entry."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "short",
                "prompt": (
                    "GreenPower has $1.3B of deployable capital. Review the four entry options. "
                    "Which two options would you recommend pursuing, and why? Show that the combination closes the $1.2B gap."
                ),
                "char_limit": 650,
                "exhibit": {
                    "title": "Exhibit 2 — Growth Option Analysis",
                    "content": (
                        "Option A: Expand C&I Solar (organic build)\n"
                        "  Investment:      $400M capex over 5 years\n"
                        "  Revenue by Y5:   +$500M\n"
                        "  EBITDA margin:   24%  (vs 28% current)\n"
                        "  Fit: High — uses existing project dev capabilities\n"
                        "\n"
                        "Option B: Enter Offshore Wind (JV)\n"
                        "  Investment:      $800M–1.2B\n"
                        "  Revenue by Y5:   +$400M  (limited early projects)\n"
                        "  EBITDA margin:   32% at maturity\n"
                        "  Fit: Medium — needs new marine/construction expertise\n"
                        "\n"
                        "Option C: Scale Battery Storage (acquire)\n"
                        "  Investment:      $600M acquisition\n"
                        "  Revenue by Y5:   +$350M\n"
                        "  EBITDA margin:   22% currently, improving\n"
                        "  Fit: High — storage complements all segments\n"
                        "\n"
                        "Option D: International Expansion (EU solar)\n"
                        "  Investment:      $300M (greenfield + local partner)\n"
                        "  Revenue by Y5:   +$280M\n"
                        "  EBITDA margin:   26%\n"
                        "  Fit: Medium — regulatory/political complexity"
                    ),
                },
                "rubric": (
                    "Strong answers select Options A + C: C&I Solar ($400M, +$500M rev) + Battery Storage ($600M, +$350M rev) = $1.0B investment, "
                    "+$850M new revenue. Combined with organic growth (+$600M), total = +$1.45B, exceeding the $1.2B gap. "
                    "Total investment $1.0B is within the $1.3B capital envelope. Both have high strategic fit — C&I Solar uses existing "
                    "project development skills, Storage complements all segments and benefits from same grid relationships. "
                    "Option B (Offshore) has the best margin at maturity but is too capital-intensive ($800M-1.2B alone) and revenue ramp is slow. "
                    "Option D adds only $280M — not enough on its own. Strong answers explicitly show the math closing the gap and note "
                    "the capital constraint as a binding filter."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "GreenPower's CFO notes that pursuing C&I Solar will reduce the blended EBITDA margin from 28% to approximately 26%. "
                    "Which response best addresses this concern?"
                ),
                "exhibit": None,
                "options": [
                    "The CFO is right — GreenPower should avoid margin-dilutive growth and only pursue options above 28% EBITDA",
                    "C&I Solar's 24% margin is acceptable because the absolute EBITDA contribution is additive, and the 2pt blended margin dilution is modest relative to the $500M revenue gain and strategic value of diversification",
                    "Margin dilution always signals a poor investment — GreenPower should renegotiate C&I Solar economics before proceeding",
                    "GreenPower should pursue Offshore Wind instead, which has a 32% margin at maturity"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Margin percentage can be misleading — what matters is absolute EBITDA creation and strategic value. "
                    "C&I Solar at 24% EBITDA on $500M new revenue generates $120M in new EBITDA. The blended margin dilution of ~2 points "
                    "is a reasonable trade-off for $500M in new revenue and portfolio diversification. "
                    "Offshore Wind's 32% margin is attractive but only at maturity, requires $800M-1.2B capex, and delivers only $400M by Y5."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "GreenPower's board asks about the biggest risk in the recommended strategy. What is the most significant single risk?"
                ),
                "exhibit": None,
                "options": [
                    "Renewable energy policy could reverse under a new administration, reducing demand",
                    "The battery storage acquisition may fail to integrate successfully, and C&I Solar requires building a new direct B2B sales capability that GreenPower currently lacks",
                    "Competitors will copy GreenPower's strategy and erode margins",
                    "International expansion was not included in the recommendation, limiting long-term growth"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. These are the two execution risks most directly tied to the recommendation: "
                    "(1) M&A integration failure is one of the leading causes of value destruction in acquisitions — battery storage is technically complex; "
                    "(2) C&I Solar requires a B2B direct sales team that GreenPower has never built (current customers are utilities, not commercial businesses). "
                    "Policy risk is real but industry-wide and not unique to GreenPower's strategy. Competitor risk is generic."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "Deliver your final recommendation to GreenPower's CEO. Specify which options to pursue, "
                    "the expected revenue impact, investment required, and the single most important condition "
                    "that must be true for your strategy to succeed."
                ),
                "char_limit": 650,
                "exhibit": None,
                "rubric": (
                    "Strong answers: Recommend A + C (C&I Solar + Battery Storage Acquisition). "
                    "Revenue: organic $600M + C&I $500M + Storage $350M = $1.45B new revenue, exceeding the $1.2B target. "
                    "Investment: $1.0B ($400M + $600M), within the $1.3B capital capacity. "
                    "Suggest monitoring Offshore Wind (Option B) for a Y3 entry decision gate once core businesses are established. "
                    "Most important condition: successful integration of the battery storage acquisition — the entire storage revenue stream "
                    "depends on retaining management, customers, and technical talent post-acquisition. "
                    "Strong answers lead with the decision ('GreenPower should pursue...'), show the math, and give a crisp single condition "
                    "rather than listing many risks. Weak answers list all risks without prioritizing or don't show that the gap is closed."
                ),
            },
        ],
    },
    {
        "id": "urbanbox-market-sizing",
        "title": "UrbanBox",
        "client": "UrbanBox",
        "situation": (
            "UrbanBox is a startup that installs smart parcel lockers in urban apartment buildings. "
            "Before their Series B fundraise, their investors want to understand the total addressable market (TAM). "
            "BCG has been asked to size the TAM for smart parcel lockers in US urban apartment buildings, "
            "measured in annual revenue. UrbanBox earns revenue through an annual subscription per locker unit "
            "and a per-delivery fee."
        ),
        "duration_minutes": 22,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "To size the TAM for smart parcel lockers in US urban apartments, "
                    "which approach is most appropriate?"
                ),
                "exhibit": None,
                "options": [
                    "Top-down: start with total US e-commerce spend and work down to locker revenue",
                    "Bottom-up: estimate the number of eligible apartment buildings, size per building, and multiply by revenue per unit",
                    "Comparable market: find a country where lockers are already deployed and extrapolate to the US",
                    "Revenue-based: take UrbanBox's current revenue and project forward at market growth rate"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. A bottom-up approach builds from fundamentals: how many buildings, how many locker units per building, "
                    "and what revenue per unit. This is more defensible than top-down extrapolation because each assumption is independently "
                    "checkable. Comparable market analysis would work as a sanity check but not as the primary method. "
                    "Using UrbanBox's own revenue to size the market is circular."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "short",
                "prompt": (
                    "Using the population and housing data below, walk through the calculation to estimate "
                    "the number of multi-family apartment buildings in US urban areas. Show your work step by step."
                ),
                "char_limit": 550,
                "exhibit": {
                    "title": "Exhibit 1 — US Housing & Urban Population Data",
                    "content": (
                        "US Population:                    335M\n"
                        "Urban population share:            83%   →  ~278M urban residents\n"
                        "Average household size:           2.53 persons\n"
                        "Urban households:                 ~110M\n"
                        "\n"
                        "Tenure split (urban):\n"
                        "  Renters:                        ~45%  →  ~50M renter households\n"
                        "  Homeowners:                     ~55%\n"
                        "\n"
                        "Renter housing type:\n"
                        "  Multi-family apartment bldgs:   ~75%  →  ~37.5M households in apts\n"
                        "  Single-family rentals:          ~25%\n"
                        "\n"
                        "Average multi-family building size:  ~24 units"
                    ),
                },
                "rubric": (
                    "Strong answers show clear step-by-step logic: "
                    "335M people ÷ 2.53 = ~132M households → 83% urban = ~110M urban households → "
                    "45% renters = ~50M renter households → 75% in multi-family = ~37.5M apartment households → "
                    "÷ 24 units/building = ~1.56M apartment buildings. "
                    "Strong answers also note where they are rounding and flag the average building size as a key assumption. "
                    "Acceptable answers may differ by 10-15% from rounding — what matters is the logical chain, not the exact number."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "mcq",
                "prompt": (
                    "Using the locker economics data and your estimate of ~1.56M buildings, "
                    "what is the approximate total annual subscription revenue TAM?"
                ),
                "exhibit": {
                    "title": "Exhibit 2 — Locker Economics",
                    "content": (
                        "Locker sizing rule:\n"
                        "  1 locker unit per 6–8 apartment units (use 7 as midpoint)\n"
                        "\n"
                        "UrbanBox pricing:\n"
                        "  Annual subscription:  $1,200 per locker unit per year\n"
                        "  Per-delivery fee:     $0.35 per package processed\n"
                        "\n"
                        "Average deliveries per urban apartment household per month:  6.5\n"
                        "Share of deliveries suitable for locker use:                ~65%"
                    ),
                },
                "options": [
                    "~$800M — only counting buildings with 50+ units where economics are viable",
                    "~$3.2B — subscription revenue only, all 1.56M buildings",
                    "~$6.5B — subscription plus per-delivery fees across all buildings",
                    "~$320M — only urban core city buildings, excluding suburbs"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. 1.56M buildings × 24 units/building = 37.5M apartment units. "
                    "37.5M ÷ 7 units per locker = ~5.4M locker units. "
                    "5.4M × $1,200/yr = ~$6.5B subscription TAM. "
                    "However, 'realistic' TAM filters for buildings where economics are viable (typically 50+ units), "
                    "which narrows to ~900K buildings → ~3.1M units → ~$3.7B. The $3.2B answer is the closest to this realistic figure. "
                    "Adding per-delivery fees (~$1.8B) brings total TAM to ~$5-6B."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "UrbanBox's CEO states: 'Our TAM is $7.5B.' An investor pushes back that the realistic addressable market is much smaller. "
                    "Which factor most justifiably narrows the TAM?"
                ),
                "exhibit": None,
                "options": [
                    "UrbanBox's pricing is too high — many buildings cannot afford $1,200/unit/year",
                    "Many smaller buildings (under 10 units) lack the delivery volume to justify a locker installation, and landlord adoption requires active buy-in",
                    "E-commerce growth is slowing, reducing future delivery volumes",
                    "Amazon Hub lockers are already installed in most urban apartment buildings"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Two factors compress the realistic TAM from theoretical maximum: "
                    "(1) Small buildings (under 10-20 units) don't generate enough delivery volume to make a locker economically worthwhile for the landlord — "
                    "this alone cuts the addressable pool significantly; "
                    "(2) Adoption requires the landlord/building manager to agree to installation — it's a B2B sale with a long sales cycle and real friction. "
                    "These structural factors mean the realistic SAM (serviceable addressable market) is likely $4-6B, not the theoretical $7.5B."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "UrbanBox's investors want to understand if a 2% market share target by Year 5 is credible for a Series B startup. "
                    "Based on a realistic TAM of $6B, what does 2% share equal, and is it a reasonable target?"
                ),
                "exhibit": None,
                "options": [
                    "$12M — reasonable for an early-stage startup but unlikely to support a Series B valuation",
                    "$60M — aggressive but possible for a well-funded startup with strong unit economics",
                    "$120M — achievable given the fragmented market, high delivery volume tailwinds, and no dominant player below the Amazon/Parcel Pending tier",
                    "$600M — too ambitious; 2% of a $6B market requires enterprise-scale distribution"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. 2% × $6B = $120M. This is credible for a Series B startup in a fragmented, high-growth market: "
                    "it requires installing in roughly 75,000-90,000 buildings over 5 years (assuming $1,200-1,500 annual revenue per building), "
                    "which is achievable with a strong regional rollout and property management company partnerships. "
                    "The market has no dominant sub-enterprise player, and delivery volumes are structurally increasing."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "Summarize your market sizing for UrbanBox's investors. State the TAM, the realistic addressable market, "
                    "your two key assumptions, and one significant competitive threat to flag."
                ),
                "char_limit": 600,
                "exhibit": None,
                "rubric": (
                    "Strong answers: TAM ~$6-7.5B (subscription + per-delivery), realistic SAM ~$4-6B (filtering for viable building size "
                    "and realistic adoption rates). Two key assumptions: (1) 1 locker per 7 units — if delivery volumes are lower, "
                    "fewer lockers are needed and TAM shrinks; (2) landlord adoption rate — a low adoption rate is the primary market risk. "
                    "Competitive threat: Amazon Hub Lockers (Amazon offers free installations for their own package routing, creating "
                    "a direct, better-funded competitor with a captive delivery volume advantage). "
                    "Strong answers state the TAM with appropriate uncertainty ('approximately $5-7B'), explain what drives the range, "
                    "and give the investor a clear picture of the business opportunity and key risks. Weak answers give only a single number "
                    "without explaining assumptions or noting competitive risk."
                ),
            },
        ],
    },
    {
        "id": "luxhotel-strategy",
        "title": "LuxHotel",
        "client": "LuxHotel Group",
        "situation": (
            "LuxHotel Group operates 85 luxury hotel properties across the US with pre-pandemic revenue of $3.4B. "
            "While overall occupancy has recovered to 78% (versus 82% pre-pandemic), RevPAR remains 12% below 2019 levels "
            "and operating profit is 35% below pre-pandemic peaks. "
            "The CEO has engaged BCG to develop a strategy to return to — and surpass — 2019 profitability within three years."
        ),
        "duration_minutes": 27,
        "questions": [
            {
                "id": "q1",
                "number": 1,
                "type": "mcq",
                "prompt": (
                    "LuxHotel's operating profit is 35% below 2019 despite revenue recovering to 91% of pre-pandemic levels. "
                    "What does this tell you about the nature of the profitability problem?"
                ),
                "exhibit": None,
                "options": [
                    "It is primarily a revenue problem — getting occupancy back to 82% will solve most of the profit gap",
                    "It is primarily a cost problem — costs have increased structurally since 2019",
                    "It is a dual problem — both a revenue shortfall and structural cost inflation, making the margin gap larger than revenue recovery alone can fix",
                    "It is a mix problem — lower-margin business segments now make up a greater share of revenue"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. If it were purely a revenue problem, recovering 91% of revenue would have recovered roughly 91% of profit — "
                    "but profit is only 65% of 2019 levels. The remaining gap must be cost-driven. "
                    "Recovering to full 2019 revenue is necessary but not sufficient — costs must also be addressed."
                ),
            },
            {
                "id": "q2",
                "number": 2,
                "type": "short",
                "prompt": (
                    "Review the segment analysis. Which guest segment is the primary driver of RevPAR underperformance, "
                    "and what structural change makes this difficult to reverse quickly?"
                ),
                "char_limit": 500,
                "exhibit": {
                    "title": "Exhibit 1 — Revenue & Segment Analysis vs. 2019",
                    "content": (
                        "Segment          2019 Rev   2024 Rev   Recovery   ADR Change\n"
                        "Business Travel   $1.53B     $1.12B       73%        -8%\n"
                        "Leisure           $1.36B     $1.55B      114%       +22%\n"
                        "Group/Events       $0.51B     $0.43B       84%        -5%\n"
                        "Total             $3.40B     $3.10B       91%        +4% blended\n"
                        "\n"
                        "Business travel weekday occupancy: 61%  (was 79% in 2019)\n"
                        "Leisure weekend occupancy:         94%  (was 88% in 2019)\n"
                        "\n"
                        "Industry data: corporate travel budgets are 22% below 2019 levels"
                    ),
                },
                "rubric": (
                    "Business travel is the primary problem: $1.53B → $1.12B = a $410M revenue gap (vs leisure which is $190M above 2019). "
                    "Weekday occupancy at 61% vs 79% pre-pandemic is the specific metric. "
                    "Structural challenge: corporate travel budgets are 22% below 2019 industry-wide — this is not a LuxHotel-specific issue "
                    "but a permanent shift driven by the normalization of video conferencing and hybrid work. "
                    "Strong answers note this distinction (cyclical recovery vs structural shift) and imply that waiting for business travel "
                    "to 'recover' is not a reliable strategy — LuxHotel needs to replace this demand with other customer types (e.g., bleisure)."
                ),
            },
            {
                "id": "q3",
                "number": 3,
                "type": "mcq",
                "prompt": (
                    "The cost structure shows labor has grown as a percentage of revenue from 35% to 39%. "
                    "What is the primary driver of this increase?"
                ),
                "exhibit": {
                    "title": "Exhibit 2 — Cost Structure vs. 2019",
                    "content": (
                        "                    2019       2024      Change\n"
                        "Revenue             $3.40B    $3.10B       -9%\n"
                        "Labor               $1.19B    $1.21B       +2%\n"
                        "  as % of revenue    35.0%     39.0%    +4 pts\n"
                        "F&B & amenities      $0.44B    $0.40B       -9%\n"
                        "Property costs       $0.41B    $0.43B       +5%\n"
                        "Marketing            $0.17B    $0.19B      +12%\n"
                        "Corp/Tech overhead   $0.20B    $0.25B      +25%\n"
                        "Total costs          $2.41B    $2.48B       +3%\n"
                        "\n"
                        "EBITDA               $0.99B    $0.62B      -37%\n"
                        "EBITDA margin        29.1%     20.0%    -9.1 pts\n"
                        "\n"
                        "Labor inflation: +18% per employee since 2019"
                    ),
                },
                "options": [
                    "LuxHotel hired significantly more employees since 2019",
                    "Revenue declined while labor costs stayed nearly flat in absolute dollars — the margin increase is a denominator effect, compounded by 18% wage inflation",
                    "LuxHotel added new service lines requiring specialized labor",
                    "Union contracts locked in pre-pandemic staffing levels that cannot be reduced"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Labor costs only increased $20M in absolute terms (+2%), but revenue fell $300M (-9%). "
                    "The ratio worsened because the denominator (revenue) fell while costs stayed fixed — a classic operating leverage problem. "
                    "Compounding this: per-employee wages rose 18%, meaning LuxHotel likely employs fewer people but pays each more. "
                    "This means labor cost relief requires either revenue recovery or a structural reduction in the number of labor hours per room."
                ),
            },
            {
                "id": "q4",
                "number": 4,
                "type": "mcq",
                "prompt": (
                    "LuxHotel's head of operations proposes cutting labor by 15% to restore margins. "
                    "What is the most important risk of this approach in a luxury hotel context?"
                ),
                "exhibit": None,
                "options": [
                    "It will trigger union action and legal challenges",
                    "Labor cuts in luxury hospitality directly degrade service quality — peers who cut aggressively in 2021 saw guest satisfaction drop 12 points, risking the ADR premium that justifies the luxury positioning",
                    "It will cause short-term margin improvement but long-term revenue decline",
                    "Regulators have restricted workforce reductions in the hospitality sector"
                ],
                "correct_index": 1,
                "explanation": (
                    "Correct. Luxury hotel revenue depends on premium ADR, which is justified by superior service. "
                    "Cutting service staff undermines the guest experience, which erodes the brand premium and ultimately reduces "
                    "room rates and occupancy — destroying more revenue than the labor savings create. "
                    "Industry data shows peers who cut 2021 labor aggressively saw 12-point satisfaction declines. "
                    "The correct approach is to improve labor productivity (e.g., smarter scheduling, task automation) not headcount reduction."
                ),
            },
            {
                "id": "q5",
                "number": 5,
                "type": "mcq",
                "prompt": (
                    "LuxHotel's revenue enhancement initiatives could deliver up to $410M. "
                    "Which initiative should be implemented first, and why?"
                ),
                "exhibit": {
                    "title": "Exhibit 3 — Revenue Enhancement Options",
                    "content": (
                        "Initiative                        Est. Rev Uplift   Timeline\n"
                        "Weekday occupancy program              +$180M        12–18 mo\n"
                        "  (target 'bleisure' / remote workers)\n"
                        "AI dynamic pricing optimization         +$95M         6–9 mo\n"
                        "Group/Events recovery                   +$75M        12–24 mo\n"
                        "Ancillary revenue (spa, F&B, pkgs)      +$60M         9–12 mo\n"
                        "\n"
                        "To match 2019 profitability, need:\n"
                        "  Revenue increase of at least $300M\n"
                        "  AND cost reduction of ~$150M (given wage inflation)"
                    ),
                },
                "options": [
                    "Weekday occupancy program — largest revenue opportunity at $180M",
                    "Group/Events recovery — builds on LuxHotel's existing conference facilities",
                    "AI dynamic pricing — fastest to implement (6-9 months), no new capabilities required, immediate RevPAR improvement",
                    "Ancillary revenue — highest margin expansion with lowest execution risk"
                ],
                "correct_index": 2,
                "explanation": (
                    "Correct. AI dynamic pricing should go first: it can be implemented in 6-9 months with existing data, "
                    "no new customer segments or capabilities are required, and it delivers $95M in RevPAR improvement faster than any other initiative. "
                    "The weekday occupancy program delivers more revenue ($180M) but requires developing new customer segments and packages — "
                    "a longer sales cycle. Quick wins that improve RevPAR immediately build momentum and demonstrate results to stakeholders."
                ),
            },
            {
                "id": "q6",
                "number": 6,
                "type": "short",
                "prompt": (
                    "Deliver your three-year strategy recommendation to LuxHotel's CEO. "
                    "Sequence the key initiatives across Year 1, Year 2, and Year 3, "
                    "and explain how the strategy returns profitability to 2019 levels. "
                    "Note one initiative you would NOT pursue and why."
                ),
                "char_limit": 700,
                "exhibit": None,
                "rubric": (
                    "Strong answers sequence initiatives: "
                    "Year 1 — Quick wins: deploy AI pricing (+$95M RevPAR) and begin bleisure weekday program (+$70M of $180M in Y1); "
                    "renegotiate procurement (-$20-30M in cost). "
                    "Year 2 — Structural improvements: flexible labor scheduling model (not headcount cuts) to address wage inflation; "
                    "tech consolidation (-$25-30M). Launch ancillary revenue program. "
                    "Year 3 — Portfolio optimization: exit 8-10 underperforming properties, reinvest in top leisure assets. "
                    "Math: $95M pricing + $180M weekday + $60M ancillary = $335M revenue recovery. "
                    "Labor productivity + procurement + tech = ~$100-150M cost improvement. Together returns to 2019 EBITDA. "
                    "Initiative NOT to pursue: 15% labor headcount cuts — in luxury, service quality is the product. "
                    "Productivity improvement yes; blunt headcount reduction no. "
                    "Strong answers show the path to the $300M+ revenue target and explain why the labor approach is calibrated, not reckless."
                ),
            },
        ],
    },
]
