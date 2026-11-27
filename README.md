# Probabilistic AI Demos

Explore how observations change a prediction and how rewards change a policy in nine interactive browser demos.

I built these nine interactive simulations to help me understand probabilistic AI and reinforcement learning while I was studying them. I developed the simulations entirely with AI and shared them so other students could experiment with the same ideas and deepen their own understanding.

![Value iteration propagates the goal reward through a five-by-five grid over ten sweeps](assets/value-iteration.gif)

## Results at a glance

| Demo | Replay condition | Displayed result |
| --- | --- | ---: |
| Bayesian regression | Fit the two starting points | Slope 0.560 |
| Gaussian process | Add five seeded observations | Mean epistemic variance 0.626 |
| Variational inference | Take 60 updates | KL divergence 2.570 → 0.236 |
| Bayesian optimization | Take 15 UCB samples | Best observation 1.230 |
| Policy iteration | Step until the policy stabilizes | 7 improvements |
| Value iteration | Stop when maximum change falls below 0.0001 | 10 sweeps |

These are readings from the browser examples. The verification script opens each demo from the menu, supplies a fixed random stream for the replay and reads the displayed values. All 26 readings matched a production build of the original source in both production themes and in development. [Recorded readings](scripts/baseline.json) · [Replay instructions](scripts/README.md)

## Run locally

Use Node.js 22 or newer and npm. From the repository root, run these commands.

```sh
npm ci
npm run dev
```

Open the local address printed by Vite and choose a demo. The React app runs in the browser. It needs no account, backend, data files or model downloads. Observations and weights live in memory. Reopening a demo starts a fresh session.

For a production build and local preview, run the following.

```sh
npm run build
npm run preview
```

The build uses relative asset URLs and can be hosted under a repository subpath. The default theme uses a uniform background. Set `VITE_DEMO_THEME=original` before starting Vite or building to restore the individual demo backgrounds. [Application guide](src/README.md)

## The demos

### Bayesian linear regression

Add a point to the left plot. The right plot shows which intercepts and slopes are still plausible. With the two starting observations, the fitted line is *y = 0.251 + 0.560x*.

![Predictive bands beside the prior and posterior in weight space](assets/regression.png)

| Posterior slope standard deviation | Reading |
| --- | ---: |
| Prior (clear all points) | 1.000 |
| Two starting observations | 0.454 |

[Implementation](src/demos/bayesian_regression.jsx)

### Gaussian processes

Place observations along a curve and watch the uncertainty band tighten nearby. The explorer solves the kernel system by Cholesky decomposition on a 100-point prediction grid.

![Gaussian process posterior and uncertainty bands through five observed points](assets/gaussian-process.png)

| Five observations, default RBF kernel | Reading |
| --- | ---: |
| Mean epistemic variance | 0.626 |
| Observation noise variance | 0.050 |

[Implementation](src/demos/gp-visualization.jsx)

### Variational inference

Fit a single Gaussian to a two-component mixture. Each step uses a numerical gradient. The displayed evidence lower bound (ELBO) uses the demo’s fixed log evidence of 2.5.

![Target mixture, fitted Gaussian and histories of ELBO and KL divergence](assets/variational-inference.png)

| Approximate KL divergence, q to p | Reading |
| --- | ---: |
| Initial distribution | 2.570 |
| After 60 updates | 0.236 |

[Implementation](src/demos/variational-inference.jsx)

### Bayesian optimization

Choose the next noisy observation with an acquisition function. The default upper confidence bound (UCB) balances estimated value against uncertainty. After two or more samples, the demo uses a distance-weighted surrogate. The bandit tab includes a jittered-count heuristic for Thompson-style arm selection.

![Fifteen sequential evaluations with the best sampled point marked](assets/sequential.png)

| Objective on the interval [0, 6] | Reading |
| --- | ---: |
| Best of 15 seeded UCB observations | 1.230 at x = 0.80 |
| Best noiseless point on the 0.05 grid | 1.378 at x = 0.65 |

[Implementation](src/demos/bayesian-optimization.jsx) · [Acquisition curves](assets/acquisition.png) · [Bandit regret](assets/bandits.png)

### SARSA and Q-learning

Step through the two temporal-difference updates side by side. One target uses a sampled next action and the other uses the highest next-action value. The SARSA illustration samples the behavior action again on the next turn.

![Side-by-side action values and highlighted updates for two agents](assets/td-learning.png)

| One update cycle | Reading |
| --- | ---: |
| Step-button presses | 4 |
| Completed transitions per agent | 1 |

[Implementation](src/demos/rl-visualization.jsx)

### Policy iteration

Alternate policy evaluation with greedy improvements on the 4 × 4 grid. The start value reflects this demo’s reward convention. Entering the goal pays +10 and the update also discounts its stored terminal value of +10.

![Stable policy with arrows around two pits and the goal](assets/policy-iteration.png)

| Default all-up policy, run until stable | Reading |
| --- | ---: |
| Policy improvements | 7 |
| Displayed value at the start | 10.81 |

[Implementation](src/demos/policy-iteration.jsx)

### Value iteration

A goal in the upper right changes the best move several squares away. Each sweep updates every free cell from the previous grid. Three walls block movement and an ordinary step costs 0.04.

![Converged grid values and greedy arrows after ten sweeps](assets/value-iteration.png)

| Default discount of 0.90, run until stopped | Reading |
| --- | ---: |
| Sweeps | 10 |
| Upper-left value | 0.52 |

[Implementation](src/demos/value-iteration.jsx)

### R-MAX exploration

Inspect how the agent treats an unvisited action. Its initial optimistic value is 100 / (1 − 0.9). After one visit, the action becomes known. The planner uses the grid’s transitions and performs one backup per step.

![Explored cells, current action estimates and running episode reward](assets/rmax.png)

| Starting from the upper-left cell | Reading |
| --- | ---: |
| Unknown action value | 1000.0 |
| Episode reward after 12 steps | −12 |

[Implementation](src/demos/rmax-visualization.jsx)

### Deep Q-network walkthrough

Follow a transition from replay to a squared-error calculation. The target, prediction and weight changes are simulated. There is no trained network or checkpoint. In this seed, (11.71 − 5.15)² gives the displayed loss.

![Replay entry, two six-weight diagrams and the loss calculation](assets/dqn.png)

| Fourth press of Step, seed 17 | Reading |
| --- | ---: |
| Illustrative target / prediction | 11.71 / 5.15 |
| Displayed squared error | 43.034 |

[Implementation](src/demos/dqn_visualization.jsx)

## What came from the project

Matteo Meciani is credited in the original launcher and Git history. The project contains the demo logic, interactive controls and visualizations. The original launcher describes the demonstrations as fully AI-generated. The source archive contains no separately identified course starter, assignment handout or report.

This edition consolidates the two sets of demo files, adds the browser replay and captures its figures. The optimization reference now evaluates the plotted objective on its grid. The original label read “≈ 1.34 at x ≈ 4.7.” The reported UCB observation is unchanged. [Demo guide](src/demos/README.md) · [Figure gallery](assets/README.md)

React renders the interface, Recharts draws the variational inference charts and Lucide supplies their control icons. The MIT license covers this project's own material to the extent its author holds the rights. Third-party components retain their own terms. [License](LICENSE) · [Third-party credits](THIRD_PARTY.md)

## References

- Rasmussen and Williams, *Gaussian Processes for Machine Learning*, chapters 2 and 4. [Book](https://gaussianprocess.org/gpml/chapters/)
- Blei, Kucukelbir and McAuliffe, *Variational Inference: A Review for Statisticians*. [Paper](https://arxiv.org/abs/1601.00670)
- Brochu, Cora and de Freitas, *A Tutorial on Bayesian Optimization of Expensive Cost Functions*. [Paper](https://arxiv.org/abs/1012.2599)
- Sutton and Barto, *Reinforcement Learning: An Introduction*, chapters 4 and 6. [Book](http://incompleteideas.net/book/the-book-2nd.html)
- Brafman and Tennenholtz, *R-MAX: A General Polynomial Time Algorithm for Near-Optimal Reinforcement Learning*. [Paper](https://www.jmlr.org/papers/v3/brafman02a.html)
- Mnih et al., *Playing Atari with Deep Reinforcement Learning*. [Paper](https://arxiv.org/abs/1312.5602)
