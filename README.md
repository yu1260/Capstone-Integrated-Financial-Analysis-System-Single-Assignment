OpenAI Codex assisted with the Python application, financial calculations, and validation record. The student makes the final analysis and decision. Education, not investment advice.

# Costco allocation review

## Start the app

[Submission manifest and evidence](docs/submission-manifest.md)

Install Git and Python 3.13 or 3.14. Open Terminal on macOS or PowerShell on Windows. Run the commands for your operating system one at a time.

### macOS

```sh
cd ~/Documents
git clone https://github.com/yu1260/Capstone-Integrated-Financial-Analysis-System-Single-Assignment.git
cd Capstone-Integrated-Financial-Analysis-System-Single-Assignment
git rev-parse HEAD
python3 --version
python3 -B app.py
```

### Windows PowerShell

```powershell
cd ~/Documents
git clone https://github.com/yu1260/Capstone-Integrated-Financial-Analysis-System-Single-Assignment.git
cd Capstone-Integrated-Financial-Analysis-System-Single-Assignment
git rev-parse HEAD
python --version
python -B app.py
```

Keep Terminal or PowerShell running. Open a browser and type or paste [http://127.0.0.1:8501](http://127.0.0.1:8501) into its address bar. The **Costco allocation review** page should show the December 1, 2026 market close of $1,077.06, the $184.67 maximum entry price, and a 0% recommended COST allocation. The portfolio comparison evaluates a hypothetical 5% allocation. To stop the app, return to the terminal and press Ctrl+C.

The app uses the Python standard library and the aligned price file included at `data/monthly-adjusted-prices.csv`. If that file is missing, run `python3 -B fetch_monthly_prices.py` on macOS or `python -B fetch_monthly_prices.py` on Windows from the cloned repository, then rerun the launch command.

The fetch requires internet access. The [data note](docs/portfolio-data-source.md) documents the original snapshot and the possibility of provider revisions.

The **Executive Overview** shows the recommendation, price and return comparisons, and AI filing-review status. In **Valuation**, select **5% growth sensitivity**, then select **Reset to 7% baseline** to restore the baseline. Expand the forecast to see how the growth assumption flows into cash. Select **Peer comparison** to see the BJ’s and Walmart valuation references in the app. **Portfolio comparison** shows both mixes and the results of each fixed-weight stress.

## Purdue GenAI Studio review

Create an API key in GenAI Studio under **Settings → Account → API Keys**. In the project's local `.env` file, paste the key after `GENAI_API_KEY=`, save, and restart the app. Git ignores this local file. The app also accepts a key set in the launching terminal:

```powershell
$env:GENAI_API_KEY = Read-Host 'Purdue GenAI Studio API key' -MaskInput
python -B app.py
```

Select **Run Purdue AI review**. The app sends the filing prompt to Purdue and checks that the returned source ID and quotation match the supplied excerpt. Review the interpretation against the filing yourself. The default model is `gpt-oss:120b`. If your account requires another model, set `GENAI_MODEL` to its exact model ID before starting the app. Each reviewer can use their own key. [Purdue API documentation](https://docs.rcac.purdue.edu/services/genai/api/)

If the API is unavailable, copy the exact prompt into a generative AI tool and paste the JSON response. Record the route, exact response, and analyst disposition. [Recorded manual review](docs/ai-filing-review.json)

## README-only cold run

An independent reviewer should use their own computer and follow this README without coaching. The decision screen works without an API key. The live Purdue review uses the reviewer's own key when available.

1. Start a timer, open the project folder, and follow **Start the app**.
2. Open the local URL and verify the **Costco allocation review** title and the December 1 market close, entry ceiling, and **0% COST** recommendation listed above.
3. Select **5% growth sensitivity** and verify the $167.34 entry ceiling and the unchanged 0% COST recommendation. Select **Reset to 7% baseline** and verify that the $184.67 ceiling returns.
4. Select **Peer comparison** and verify the implied Costco values of $464.92 from BJ’s and $968.42 from Walmart.
5. Record the results below. If something fails, keep the first attempt and record any fix and fresh attempt. If the browser shows an older version, stop the earlier server in its terminal with Ctrl+C, then launch the fresh checkout and reload the local URL. [Alina Mato’s cold run of the earlier model](docs/cold-run-log.md#independent-review--alina-mato)

| Record | Your result |
| --- | --- |
| Environment (OS and Python version) | |
| Git commit (`git rev-parse HEAD`) | |
| Exact command or commands | |
| Elapsed time to visible output | |
| First failure, if any | |
| What you did next | |
| Visible-output URL and result reached | |

## Evidence

- [DCF calculations](docs/costco-dcf-calculations.md)
- [December portfolio comparison](docs/december-portfolio-output.json)
- [Revised valuation and sensitivity](docs/revised-valuation.md)
- [Historical locked changed-input evidence](docs/locked-changed-input-output.json)
- [Stale quote test](docs/stale-quote-test.json)
- [Live Purdue review and analyst disposition](docs/purdue-api-run.md)
- [Evidence graph](docs/evidence-graph.csv)
