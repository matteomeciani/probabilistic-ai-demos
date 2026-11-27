"""Replay the README examples against a running production build."""
import argparse
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright


def replay(page, url, images):
    results = {}
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.route("https://fonts.**", lambda route: route.abort())

    def demo(name):
        page.goto(url)
        page.get_by_role("heading", name=name, exact=True).click()
        page.evaluate("""() => {
            let value = 17;
            Math.random = () => {
                value = (Math.imul(1664525, value) + 1013904223) >>> 0;
                return value / 4294967296;
            };
        }""")

    def click(name, count=1):
        button = page.get_by_role("button", name=re.compile(name))
        for _ in range(count):
            button.click()

    def reading(pattern):
        body = page.locator("body").inner_text()
        match = re.search(pattern, body, re.I)
        if not match:
            raise ValueError(f"Missing {pattern!r} on {page.title()}")
        return match.group(1)

    def capture(name):
        if images:
            page.mouse.move(0, 0)
            page.evaluate("window.scrollTo(0, 0)")
            page.screenshot(path=images / f"{name}.png", full_page=True,
                            animations="disabled")

    demo("Bayesian Linear Regression")
    results["regression"] = {
        "intercept": reading(r"w₀ \(intercept\):\s*([\d.]+)"),
        "slope": reading(r"w₁ \(slope\):\s*([\d.]+)"),
        "slope_sd": reading(r"σ\(w₁\):\s*([\d.]+)"),
    }
    capture("regression")
    click("Clear All")
    results["regression"]["empty_slope_sd"] = reading(r"σ\(w₁\):\s*([\d.]+)")

    demo("Gaussian Processes")
    click("Add Random Data")
    results["gp"] = {
        "observations": reading(r"(\d+)\nObservations"),
        "epistemic_variance": reading(r"([\d.]+)\nAvg Epistemic Var"),
        "noise_variance": reading(r"([\d.]+)\nAleatoric Var"),
    }
    capture("gaussian-process")

    demo("Variational Inference")
    kl_pattern = r"KL DIVERGENCE ↓\n([\d.]+)"
    results["vi"] = {"initial_kl": reading(kl_pattern)}
    click("Step", 60)
    results["vi"].update(final_kl=reading(kl_pattern),
                         final_elbo=reading(r"ELBO MAXIMIZATION ↑\n([-\d.]+)"))
    capture("variational-inference")

    demo("Bayesian Optimization")
    capture("acquisition")
    click("Sequential Optimization")
    click("Step", 15)
    results["optimization"] = {
        "best": reading(r"Best Value Found\n([-\d.]+)"),
        "location": reading(r"Best Location\nx = ([\d.]+)"),
    }
    capture("sequential")
    click("Multi-Armed Bandits")
    click("Pull Arm", 20)
    results["optimization"]["bandit_pulls"] = reading(r"Total Pulls\n(\d+)")
    capture("bandits")

    demo("RL Basics")
    click("Step", 3)
    capture("td-learning")
    click("Step")
    results["td_learning"] = {
        "episode": reading(r"Episode:\s*(\d+)"),
        "transitions_per_agent": reading(r"Step:\s*(\d+)"),
    }

    demo("Policy Iteration")
    step = page.get_by_role("button", name=re.compile("Step"))
    for _ in range(400):
        if step.is_disabled():
            break
        step.click()
    assert step.is_disabled(), "Policy iteration failed to stop"
    results["policy_iteration"] = {
        "improvements": reading(r"Iteration:\s*(\d+)"),
        "start_value": reading(r"START\n[↑→↓←]\n([-\d.]+)"),
    }
    capture("policy-iteration")

    demo("Value Iteration")
    step = page.get_by_role("button", name=re.compile("Step"))
    for sweep in range(40):
        if images:
            grid = page.get_by_text("0,0", exact=True).locator("../../..")
            grid.screenshot(path=images / f"frame-{sweep:02}.png", animations="disabled")
        if step.is_disabled():
            break
        step.click()
    assert step.is_disabled(), "Value iteration failed to stop"
    results["value_iteration"] = {
        "sweeps": reading(r"STATISTICS\nIteration\n(\d+)"),
        "max_delta": reading(r"Max Δ\n([\d.]+)"),
        "top_left": page.get_by_text("0,0", exact=True).locator("..").inner_text().splitlines()[0],
    }
    capture("value-iteration")

    demo("R-Max Algorithm")
    results["rmax"] = {"initial_unknown_q": reading(r"Q:\s*([\d.]+)")}
    click("One Step", 12)
    results["rmax"]["episode_reward"] = reading(r"(-?\d+)\nEp\. Reward")
    results["rmax"]["steps"] = reading(r"(\d+)\nTotal Steps")
    capture("rmax")

    demo("DQN: Deep Q-Network")
    click("Step", 4)
    results["dqn"] = {
        "target": reading(r"Target \(from θ⁻\)\ny = ([\d.]+)"),
        "prediction": reading(r"Prediction \(from θ\)\nQ = ([\d.]+)"),
        "squared_error": reading(r"TD Loss\nL = ([\d.]+)"),
    }
    capture("dqn")
    assert reading(r"REPLAY BUFFER \((\d+)/8\)") == "1"
    click("Step", 23)
    assert reading(r"REPLAY BUFFER \((\d+)/8\)") == "4"
    assert reading(r"θ = (\[[^\]]+\])") == reading(r"θ⁻ = (\[[^\]]+\])")
    click("Step", 30)
    assert reading(r"REPLAY BUFFER \((\d+)/8\)") == "8"
    click("Reset")
    assert reading(r"REPLAY BUFFER \((\d+)/8\)") == "0"
    if errors:
        raise RuntimeError("\n".join(errors))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", default="http://127.0.0.1:4173")
    parser.add_argument("--channel", help="Use an installed browser, e.g. chrome")
    parser.add_argument("--images", type=Path, help="Save full-page captures and grid frames")
    args = parser.parse_args()
    if args.images:
        args.images.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        page = browser.new_page(viewport={"width": 1280, "height": 960})
        results = replay(page, args.url, args.images)
        browser.close()
    print(json.dumps(results, indent=2, ensure_ascii=False))
    expected = json.loads(Path(__file__).with_name("baseline.json").read_text())
    if results != expected:
        raise SystemExit("Displayed results differ from the original build.")


if __name__ == "__main__":
    main()
