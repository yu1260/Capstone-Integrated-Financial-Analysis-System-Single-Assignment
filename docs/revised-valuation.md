# Revised Costco valuation

The decision cutoff remains December 1, 2026. The app uses the same operating forecasts and 0.75-year first discount period documented in the [historical worksheet](costco-dcf-calculations.md). The revision changes the discount-rate inputs and the per-share denominator. [Model settings](project-settings.json)

## Discount rate and diluted shares

| Input | Value | Basis |
| --- | ---: | --- |
| Risk-free rate | 4.18% | January 1, 2026 U.S. Treasury rate |
| Equity risk premium | 4.23% | January 1, 2026 U.S. implied premium using the Treasury rate |
| Levered beta proxy | 1.12 | January 2026 U.S. grocery and food retail sector |
| Pretax cost of debt proxy | 5.29% | January 2026 modeled sector borrowing rate |
| Tax rate | 24.7% | Costco FY2026 effective tax rate, used as a tax-shield proxy |
| Debt and finance leases | $7,575m | FY2026 carrying values used as financing claims and a market-value proxy |
| Market equity | $477,276.90m | December 1 price × 443.129349m common shares |
| Estimated diluted shares | 443.603349m | 443.129349m cover-page shares + 0.474m FY2026 incremental dilutive RSUs |

Cost of equity is `4.18% + 1.12 × 4.23% = 8.9176%`. Apply an approximately 1.56% debt weight and a 3.9834% after-tax debt cost to get **8.8405% WACC**. The January vintage is frozen for reproducibility. The sector inputs proxy for Costco’s beta and marginal borrowing rate, and the calculation uses carrying debt and lease values. Note 9 reports 444.427m weighted-average diluted shares for FY2026. The model uses the cover-page count with the filing’s incremental dilution as a point-in-time estimate. The cover-page count also estimates dividend payments to common shareholders. [Damodaran's January ERP](https://aswathdamodaran.blogspot.com/2026/01/data-update-2-for-2026-equities-get.html) · [Damodaran's sector cost of capital](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/wacc.html) · [Costco 10-K, cover page and Notes 4, 5 and 9](https://www.sec.gov/Archives/edgar/data/909832/000090983226000093/cost-20260830.htm)

## Decision and sensitivity

| Measure | 7% baseline | 5% sensitivity |
| --- | ---: | ---: |
| Enterprise value | $91,243.31m | $82,699.92m |
| Equity value | $91,024.03m | $82,480.64m |
| DCF value per share | $205.19 | $185.93 |
| Maximum entry price | $184.67 | $167.34 |
| Recommended COST allocation | 0% | 0% |

The revised baseline’s present value of terminal cash flows is $69,123.63m, or 75.76% of enterprise value. The 5% sensitivity lowers the displayed DCF by $19.26 and the entry ceiling by $17.33. Both entry ceilings are below the $1,077.06 market close. The 5% portfolio still passes its checks. This sensitivity uses the revised model. The student’s original prediction and Alina’s cold run relate to the earlier model. [Baseline output](revised-baseline-output.json) · [Sensitivity output](revised-sensitivity-output.json) · [Historical cold run](cold-run-log.md)

## Two-peer cross-check

Apply the [peer selection policy](peer-policy.md) to the audited financials available at the decision cutoff. Margins and multiples use unrounded inputs.

| Company | Fiscal year end | GAAP operating margin | Audited diluted EPS | December 1 close | Price / annual EPS | Peer-implied COST value |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Costco | August 30, 2026 | 3.85% | $20.76 | $1,077.06 | 51.88× | — |
| BJ’s | January 31, 2026 | 3.81% | $4.38 | $98.09 | 22.39× | $464.92 |
| Walmart | January 31, 2026 | 4.18% | $2.73 | $127.35 | 46.65× | $968.42 |

BJs uses $816.604m operating income on $21,457.274m revenue. Walmart uses $29,825m on $713,163m, and Costco uses $11,685m on $303,154m. The filing-period margins provide a check on Costco’s modeled economics. The peer prices capture different growth expectations and consolidated business mixes. Both references fall below the historical close and neither enters the DCF or overrides the decision rule. [BJ’s 10-K](https://www.sec.gov/Archives/edgar/data/1531152/000153115226000007/bj-20260131.htm) · [Walmart 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm) · [BJ’s close](https://chartexchange.com/symbol/nyse-bj/historical/) · [Walmart close](https://www.quiverquant.com/stock/WMT/historical-prices/)
