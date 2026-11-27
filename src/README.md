# Running the application

The menu opens nine standalone React components. Each demo owns its observations, controls and simulation state.

![Gaussian process explorer after five observations](../assets/gaussian-process.png)

| Entry point | Responsibility |
| --- | --- |
| [main.jsx](main.jsx) | Mount React, load the stylesheet and select the background theme |
| [App.jsx](App.jsx) | List the nine demos and return to the menu |
| [index.css](index.css) | Apply Tailwind and the six alternate backgrounds |
| [demos](demos/README.md) | Run the four probabilistic AI examples and five reinforcement learning examples |

## Start a session

From the repository root, run `npm ci` followed by `npm run dev`. Open the address printed by Vite. Choose **Gaussian Processes**, then **Add Random Data**. The plot gains five observations. The observation noise variance stays at 0.050, while the mean epistemic variance depends on their positions.

Three of the nine archived component pairs were identical. The other six had different backgrounds. Both looks now use the same computation and controls. To start with the individual backgrounds on macOS or Linux, run `VITE_DEMO_THEME=original npm run dev`. For a static build, set the same variable when running `npm run build`.

The launcher credits Matteo Meciani and discloses the original demos’ AI authorship. All example data is generated in the browser or entered interactively. [Demo guide](demos/README.md) · [Results and references](../README.md) · [Third-party credits](../THIRD_PARTY.md)
