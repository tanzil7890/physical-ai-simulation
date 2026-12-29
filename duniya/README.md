# Duniya | Compare policy decisions locally

[**Open Duniya on GitHub Pages ↗**](https://tanzil7890.github.io/physical-ai-simulation/)

[Download the offline app](https://github.com/tanzil7890/physical-ai-simulation/raw/refs/heads/main/duniya/Duniya.html) and open the downloaded HTML file in a browser. No installation, login or server. If GitHub shows the source, use Download raw file. The charts, experiments and company map are included in the file.

## Try a review in two minutes

1. Choose **SIMPLER** and two slots. Inspect the apple task and the can task. Switch to SimFoundry and then PolaRiS. The latter two share the same real measurements, so the history result stays fixed.
2. Under **Your data**, select **Use sample data without downloading files** and click **Lock picks**. Export the pending JSON to keep a copy before revealing the outcomes.
3. Click **Score run**. The example should retain eight hardware winners with simulation and seven with history. The lists differ on four tasks. Testing their union costs four additional slots. Set the cost of one independent candidate evaluation to estimate that difference.
4. Start another run. Use the same policy pool and budget to compare releases, then export the JSON log. Runs exist in memory until the tab closes or reloads. The file records selection times, policy IDs, scores and all completed decisions. It is an editable local file and gives no independent proof of timing.
5. Use **Battery forecasts** to change the cutoff and error band, **Lab economics** to vary supplier exposure, or **Market map** to search the 40 companies.

## File contract

To try a file upload, leave sample mode off. Use [predictions.csv](predictions.csv) to lock a shortlist, then import [outcomes.csv](outcomes.csv) to evaluate it.

One row per unique (group, task, policy). The group identifies a comparable robot or cohort. Use plain, unquoted CSV with the exact headers in the examples, decimal scores from 0 to 1 and 1–80 character identifiers starting with an ASCII letter or number. Subsequent characters may also include dots, hyphens and underscores. Higher scores rank first. Equal scores use ascending ID order. File limits are 5,000 data rows and 2 MB per import.

Supply an incumbent baseline score available at decision time. For a real trial, keep the measured results outside the app until the picks are locked. The example baseline uses other tasks retrospectively. Provide complete outcomes for every candidate. If the team only tests the selected candidates it cannot tell which winners were missed. The app refuses to make that comparison on incomplete records.

[Engine](engine.js) · [Interface](ui.js) · [Build](build.py) · [Tests](test.js)

Run `python3 duniya/build.py` from the repository root after a source change. Run `node duniya/test.js` to compare JavaScript with the checked-in outcomes and financial scenarios. The app scores imported experiments. It does not run robot physics, connect to equipment or certify any product.


## Publishing

GitHub Pages serves the `/docs` folder on `main`. Run `python3 duniya/build.py` and `python3 -B verify.py` from the root and commit the regenerated files with any source changes. The build writes the same HTML to `docs/index.html` and `duniya/Duniya.html`. Verification fails if they differ. The empty `docs/.nojekyll` file keeps the site static.
