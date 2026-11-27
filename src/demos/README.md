# Inside the demos

Each component pairs an update rule with a control you can step by hand. Run `npm ci` and `npm run dev` from the repository root, then select a title from the menu.

![Ten Bellman sweeps on the five-by-five grid](../../assets/value-iteration.gif)

| Component | What to try | What to look for |
| --- | --- | --- |
| [Linear regression](bayesian_regression.jsx) | Compare the two starting observations with **Clear All** | Slope standard deviation changes from 0.454 to 1.000 |
| [Gaussian processes](gp-visualization.jsx) | Add five random points with the default kernel | Mean epistemic variance is 0.626 in the seeded replay |
| [Variational inference](variational-inference.jsx) | Step to iteration 60 | The fitted Gaussian reaches a KL divergence of 0.236 |
| [Bayesian optimization](bayesian-optimization.jsx) | Open **Sequential Optimization** and take 15 UCB steps | The seeded run finds 1.230 at x = 0.80 |
| [SARSA and Q-learning](rl-visualization.jsx) | Press **Step** four times | Both agents finish one transition |
| [Policy iteration](policy-iteration.jsx) | Step until the policy stops changing | Seven improvement passes produce a start value of 10.81 |
| [Value iteration](value-iteration.jsx) | Keep the discount at 0.90 and press **Run** | The tenth sweep has zero change to six decimal places |
| [R-MAX](rmax-visualization.jsx) | Inspect an unvisited action and take 12 steps | Its initial optimistic value is 1000.0. Episode reward reaches −12 |
| [DQN](dqn_visualization.jsx) | Step from collection through the loss calculation | In the replay, (11.71 − 5.15)² rounds to 43.034 |

## Interpreting the displays

The GP explorer uses a Cholesky solve. The separate optimization demo switches to a kernel-weighted mean and a distance-based uncertainty estimate for multiple observations. Its acquisition plot multiplies expected improvement by five and probability of improvement by three for display. The bandit tab samples Bernoulli outcomes and uses jittered win/loss counts for its Thompson-style option.

The variational demo integrates KL numerically on a finite interval and uses 2.5 as its log-evidence constant. Its percentage indicator is a display heuristic. The policy iteration demo includes terminal rewards in both the incoming reward and the stored terminal value. Each gridworld defines its own rewards.

The SARSA panel illustrates a sampled bootstrap target and draws a fresh behavior action on the next turn. R-MAX uses known grid transitions and one planning sweep per interaction. The DQN diagram chooses an illustrative target and prediction, computes their squared difference and perturbs six display weights. Its replay buffer holds eight transitions.

The project’s original launcher describes these demos as fully AI-generated. The figures and browser replays in this edition document what the code actually produces. [Figures](../../assets/README.md) · [Reproduction](../../scripts/README.md) · [Algorithm references](../../README.md#references)
