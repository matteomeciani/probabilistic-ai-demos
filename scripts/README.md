# Replaying the results

The browser check visits the nine demos, clicks their controls and compares the displayed numbers with a baseline captured from the original source.

![Variational distribution and optimization history after 60 updates](../assets/variational-inference.png)

| Check | Recorded value |
| --- | ---: |
| Demos exercised | 9 |
| Displayed readings compared | 26 |
| Replay seed reset after opening each demo | 17 |
| Browser viewport | 1280 × 960 |

## Run the check

From the repository root, build and serve the production app in one terminal.

```sh
npm ci
npm run build
npm run preview -- --host 127.0.0.1 --port 4173 --strictPort
```

In a second terminal, install the verification dependency and its browser, then run the replay.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/verify.py
```

To use an installed Chrome, pass `--channel chrome`. Pass the preview URL as the first argument when serving under a subpath. Add `--images release-assets/captures` to save eleven full-page PNGs and eleven grid frames in an ignored folder. The verifier prints the readings and exits with a failure if they differ or a page throws an exception.

## Baseline and scope

The baseline came from a fresh production build of the original `src/` tree at revision `1d44bd6`, using its original lockfile. The same interactions ran against both themes of the portfolio build under URL subpaths. Tests used headless Chrome, Python Playwright and the numbers displayed at the app’s own precision. Random numbers for the measured interactions came from a seeded browser generator. Unseeded interactive runs can produce different samples.

The release copy corrects the old hardcoded optimization reference. Reading the revised display gave **1.378 at x = 0.65**, independently checked by evaluating the noiseless objective on the same 0.05 grid. The original label was **approximately 1.34 at x approximately 4.7**. The measured UCB result matched between builds.

Development mode exposed a second difference in the original app. With seed 17, its fourth DQN step produced a target of 5.66, a prediction of 7.38 and a squared error of 2.958. The original production result was 43.034. React Strict Mode re-invoked a state updater that also generated random values and enqueued other updates. Moving those operations into the phase handler made the portfolio development and production results agree at 43.034. Both production themes and the default development build now match all 26 original production readings. The replay also checks one buffer insertion per cycle, target-weight sync after four cycles, the eight-entry capacity and reset.

The project stores all model state in the browser. There are no checkpoint files, persisted training logs, datasets or report metrics to reload. Python is needed only for this verification script. [Baseline data](baseline.json) · [Replay script](verify.py) · [Demo results](../README.md#results-at-a-glance)

## Source audit

| Item in the original checkout | Disposition in the portfolio copy |
| --- | --- |
| `src/demos/` and `source/` | Nine pairs checked. Three were byte-identical. Six differed only in background styling. One component per demo now supports both appearances. |
| `node_modules/` (123 MiB on disk) and `dist/` (632 KiB) | Rebuilt from the lockfile. Neither directory is included. |
| Repository history, Vite caches and macOS metadata | Excluded. The new folder has its own empty Git history. |
| Paths and font requests | Removed the missing root-relative favicon and remote font imports. Build assets use relative URLs. No user-home or cluster paths were found in the demo sources. |
| External inputs and releases | The app has no file-input format, data dependency or pretrained weights. A source release needs no additional attachments. |

Vite reports a bundle-size warning and an outdated browser-target database. The final production entry is about 609 kB before gzip. Rendering and replay checks passed.
