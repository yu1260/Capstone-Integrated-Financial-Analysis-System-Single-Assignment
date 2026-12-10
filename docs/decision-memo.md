I used OpenAI Codex to help build the Python app, check calculations, and draft this memo. I used Purdue GenAI Studio to challenge the membership-fee growth assumption against Costco's filing.

The analysis and decision are mine. This is for education, not investment advice.

# Decision memo · Costco allocation

**To:** Reserve portfolio committee  
**Decision cutoff:** December 1, 2026, at the regular U.S. equity market close

## Committee ask

**Keep the direct COST position at 0%.** Revisit a position of up to 5%, funded from VT, if the COST close is at or below the updated entry ceiling and the funded portfolio passes its mandate and fixed-weight stress checks. The December 1 close was **$1,077.06**. The revised DCF is **$205.19** per share, yielding a **$184.67** entry ceiling under the 90% rule. [Valuation and sources](revised-valuation.md) · [Revised baseline](revised-baseline-output.json)

**Defer approval of the system for decision use.** Alina Mato independently opened the earlier app and reproduced both entry prices. The revised model still needs an independent run. Before approval, review the sector discount-rate proxies and balance-sheet bridge, and assess the conclusion across a defensible valuation range. [Cold-run record](cold-run-log.md)

## Why the two checks reach different verdicts

| Mix | Weights | Estimated net annual return | Estimated annual volatility |
| --- | --- | ---: | ---: |
| Original ETF mix | 60% SGOV, 40% VT | 6.10% | 6.00% |
| Hypothetical COST mix | 60% SGOV, 35% VT, 5% COST | 6.60% | 5.94% |

Both mixes passed the base mandate. At fixed weights, the original fell below the 6% estimated net return floor after lowering VT's expected return by one percentage point and after raising the annual cost by 25 basis points in separate scenarios. The hypothetical mix passed those and the other two stresses. That establishes that the proposed funding can clear the modeled portfolio checks. The market price still exceeds the entry ceiling, so the direct position remains at zero. [December portfolio results](december-portfolio-output.json) · [Price data and method](portfolio-data-source.md)

## What would change the recommendation

The earlier locked test lowered annual membership-fee growth from **7% to 5%** while keeping other assumptions and the quote fixed. The DCF fell to **$214.56** and the entry ceiling to **$193.11**. The recommended weight stayed at **0%**, as predicted. The AI review identified a documented renewal risk. The filing does not quantify its effect on fee growth, so the 5% case remains a sensitivity. In the revised sensitivity, the entry ceiling falls to **$167.34** and the recommended allocation remains **0%**. [Historical locked test](locked-changed-input-output.json) · [Revised sensitivity](revised-sensitivity-output.json) · [Purdue AI review](purdue-api-run.md)

Refresh the filing, quote, and completed-month portfolio data when new evidence becomes available. Escalate disagreements in ticker, timing, or price convention. The app rejected a synthetic stale quote even when its price would have cleared the entry ceiling. Reconsider the position only when an eligible quote and refreshed portfolio results support it together. [Stale-quote test](stale-quote-test.json)

The revised DCF uses **8.84% WACC** and **2.5% terminal growth**. Discounted terminal value accounts for **75.76%** of enterprise value. The cash bridge is a partial roll-forward of reported balances. The portfolio figures are historical estimates, and the stress tests preserve fixed weights. [Revised DCF and peer cross-check](revised-valuation.md) · [Evidence graph](evidence-graph.csv)
