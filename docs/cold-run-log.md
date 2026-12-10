# README cold-run record

## Clean-copy preflight

| Field | Record |
| --- | --- |
| Environment | Windows, Python 3.13.15, temporary copy with the price snapshot and no API key |
| README command | `python -B app.py` |
| First failure | The server printed its startup URL. A separate test process timed out when connecting to port 8501 in the automation environment. |
| Response | Started the same HTTP handler from the clean copy in a same-process test. It returned HTTP 200 in 0.19 seconds including setup. |
| Visible output | Costco allocation review, December 1 market close of $1,077.06, entry ceiling of $213.35, and 0% COST. |
| Disposition | Clean-copy handler verified before independent review. |

## Independent review — Alina Mato

This review covered the earlier model. See the [revised valuation](revised-valuation.md) for the current app values.

| Field | Reviewer report |
| --- | --- |
| Date | December 9, 2026 |
| Environment | macOS, Python 3.14.7 |
| Git commit | Field left blank in the report |
| Time | 11:42 p.m. to 11:46 p.m. (4 minutes). Time zone unspecified. |
| First difficulty | Initially had difficulty opening the application in the browser after launching it in Terminal. |
| Resolution | Kept Terminal running and manually entered `http://127.0.0.1:8501/` into the browser. The app opened successfully. |
| Page title | Costco allocation review |
| 7% baseline | December 1, 2026 decision date, $1,077.06 market close, $213.35 maximum entry price, and 5% reported COST weight. |
| 5% locked test | $193.11 maximum entry price and 5% reported COST weight. |
| Usability | The valuation and portfolio charts were organized. The AI filing-review section looked clean and worked, according to the reviewer. The report provided no details about a live provider call. |
| README feedback | Easy to follow overall. Add separate macOS commands using `python3`, explain how to clone and enter the project directory, and tell readers to keep Terminal running when opening the local URL. |

### Commands as reported

```sh
cd ~/Documents
git clone https://github.com/yu1260/Capstone-Integrated-Financial-Analysis-System-Single-Assignment.git
cd Capstone-Integrated-Financial-Analysis-System-Single-Assignment
git rev-parse HEAD
cd "439 FINAL PROJECT"
python3 -B fetch_monthly_prices.py
python3 -B app.py
```

### Disposition

The reviewer reproduced both entry prices and opened the app independently. The reported 5% matches the hypothetical portfolio weight in both scenarios. The current model separately recommends 0% in both. The report does not establish which label the reviewer read or which commit ran. The reported nested directory step is preserved above. The current standalone repository places `app.py` at its root.

The README now provides separate macOS and Windows commands, the exact clone and folder steps, and browser instructions that keep the server running. The dashboard identifies the 5% trade as hypothetical next to the 0% recommendation. Future cold runs should record the commit and verify both allocation labels and the baseline reset.
