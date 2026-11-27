# Figures

These PNGs show the running production build. Open a figure at its full resolution to read the axes, grid cells and controls.

![Portfolio preview with the final value iteration grid](social-preview.png)

| Demo | Captured state |
| --- | --- |
| [Bayesian linear regression](regression.png) | Two default observations |
| [Gaussian processes](gaussian-process.png) | Default kernel with five seeded observations |
| [Variational inference](variational-inference.png) | After 60 updates, 0.236 |
| [Bayesian optimization](sequential.png) | 15 UCB observations with the noiseless grid reference |
| [SARSA and Q-learning](td-learning.png) | Third press of Step, both updates displayed |
| [Policy iteration](policy-iteration.png) | Displayed value at the start, 10.81 |
| [Value iteration](value-iteration.png) | Upper-left value, 0.52 |
| [R-MAX exploration](rmax.png) | After 12 steps |
| [Deep Q-network walkthrough](dqn.png) | Fourth press of Step, squared error 43.034 |
| [Acquisition functions](acquisition.png) | UCB, EI and PI with the two default observations |
| [Multi-armed bandits](bandits.png) | Four arms after 20 seeded pulls |

The [hero GIF](value-iteration.gif) redraws all 25 displayed cells at initialization and after each of ten value iteration sweeps. It uses the values and arrows read from the app. The [1280 × 640 social preview](social-preview.png) uses the final frame.

The screenshots are cropped browser exports. The original project contains no PDF figures. Use the verification script’s `--images` option to capture the full pages and the original grid frames. [Capture instructions](../scripts/README.md) · [Demo code](../src/demos/README.md) · [Credits](../THIRD_PARTY.md)
