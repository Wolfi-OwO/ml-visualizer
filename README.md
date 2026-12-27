<p align="center"><img src=".github/brand/cover.png" alt="ml-visualizer" width="100%"></p>

<div align="center">

# <img src=".github/brand/icon.svg" width="32" height="32" alt=""> ML Visualizer

**Four classical machine learning algorithms, explained by watching them run.**
A Streamlit app where every plot is live: drag a slider and the gradient descent step, the perceptron weight or the KNN classification recomputes in front of you.

[![pipeline status](https://gitlab.com/WoofiOwO/ml-visualizer/badges/main/pipeline.svg)](https://gitlab.com/WoofiOwO/ml-visualizer/-/commits/main)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
![Visitors](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/Wolfi-OwO/Wolfi-OwO/main/traffic/badges/ml-visualizer.json)

![Python](https://img.shields.io/badge/Python-3.13-3776ab?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-ff4b4b?logo=streamlit&logoColor=white)

</div>

![ML Visualizer — starting the gradient descent animation and watching the step marker roll down the curve](docs/demo/ml-visualizer-demo.gif)

<div align="center"><sub>Starting the Gradient Descent animation and watching it step down the curve.<br/>Also available as <a href="docs/demo/ml-visualizer-demo.mp4">full-resolution video</a> (60 fps).</sub></div>

## Features

### Home

![ML Visualizer homepage — links to the four algorithm pages with a short explanation of each](docs/screenshots/homepage.png)

- Landing page (in German, like the rest of the app) that explains in three short paragraphs what each of the four pages does and where it gets interesting to poke at — an unreasonable learning rate, a `k` larger than half the point cloud.

### Gradient Descent

![Gradient Descent Visualizer — a parabola with the current step marked, sliders for start value, learning rate and iteration count](docs/screenshots/gradient-descent.png)

- Minimizes `f(x) = 0.5x²` from a configurable start value, learning rate and iteration count, either step-by-step or animated with Start/Stop.
- The step history is memoized with `st.cache_data`, so replaying the same parameters (e.g. after switching tabs and back) does not recompute it.

### Perceptron

![Perceptron page — a single neuron diagram with live weight, bias and output values, trained on the AND truth table](docs/screenshots/perceptron.png)

- A single neuron with two inputs, trained on the AND truth table, with the diagram, current weights, bias and epoch stepping through training live.
- Learning rate, epoch count and the random seed used to initialize the weights are all adjustable, so a run is reproducible.

### KNN Visualizer

![K-Nearest Neighbors page — a scatter plot of two labeled point clusters and unclassified points to be labeled](docs/screenshots/knn-visualizer.png)

- Add points by hand or start from a seeded two-cluster point cloud, pick `k`, and classify — unlabeled points take the majority class of their `k` nearest neighbors.

### Neural Network

![Neuronales Netz page — a 2-2-1 network diagram with per-neuron weights, activations, loss and accuracy for the AND function](docs/screenshots/neural-network.png)

- The same AND function as the perceptron page, this time with a hidden layer and backpropagation, showing every weight, the hidden-layer activations and the loss/accuracy curve per epoch.
- Snapshots per training epoch let you scrub back through a run instead of only ever seeing the final weights.

## Why it is built this way

- Every algorithm lives on its own `st.Page` (`src/views/*.py`) registered in `src/app.py` — no shared page router to keep in sync, and a page can be added or removed without touching the others.
- Random seeds (perceptron init, the KNN starting cloud, the neural net's weight init) are fixed by default rather than reseeded per run, so a demo is reproducible instead of a different plot on every reload.
- The app runs on a Contabo VPS behind the shared Caddy reverse proxy, as two blue/green container slots, so a deploy only switches traffic once the new container reports healthy. Everything the VPS needs is versioned in `infrastructure/vps/`.

## Tech stack

| Layer         | Tech                                                     |
| ------------- | --------------------------------------------------------- |
| Application   | Python 3.13, Streamlit, NumPy, Pandas, Altair, Plotly     |
| Testing       | pytest, pytest-cov                                        |
| Code quality  | Ruff, Black, pre-commit                                   |
| Container     | Docker (multi-stage build), Docker Compose                |
| CI/CD         | GitLab CI                                                  |
| Hosting       | Contabo VPS (Docker Compose, Caddy), GitLab Container Registry |

## Getting started

```bash
uv venv --python 3.13 --seed .venv   # same Python as the Docker image
source .venv/bin/activate
pip install -r requirements.txt
streamlit run src/server.py
```

Visit <http://localhost:8501>.

Or with Docker:

```bash
docker compose -f docker/docker-compose.dev.yml up
```

Run the tests:

```bash
pip install -r requirements.txt
pytest src/tests/ -v --cov=src
```

## Project structure

```text
.
├── src/                          # Application source
│   ├── app.py                    # Entry point — registers the pages, renders the footer
│   ├── server.py                 # Start file — sends /de/... addresses to the right page and language
│   ├── views/                    # One file per algorithm (homepage, gradient-descent, perceptron, knn-visualize, neuronal-net)
│   ├── utils/                    # Config, versioning, theme colors, neural-network math
│   ├── styles/                   # Page CSS
│   └── tests/                    # pytest suite (pages, algorithms, utils, integration)
├── docker/                       # Per-environment Compose files and the dev Dockerfile
├── infrastructure/vps/            # VPS side of the deploy: compose file, deploy.sh, Caddy block, preview config
├── landing/                       # Assets and scripts of the static marketing page
├── landing_src/                   # Page templates and translations; build.py renders every language
├── organizational/                # Project-management notes (test plans, GitLab API scratch requests)
├── Dockerfile                     # Production image
├── .gitlab-ci.yml                 # Pipeline: validate → lint → test → security → build → deploy → release
└── requirements.txt
```

## CI/CD

`.gitlab-ci.yml` runs `validate → lint → test → security → build → deploy:review → deploy:production → release → pages`. Every merge request builds an image into the GitLab registry and can start a throwaway preview container on the VPS (manual `deploy-review` job, removed when the MR is merged or closed). A `v*` tag builds the release image; the manual `deploy-production` job then SSHes into the VPS, starts the idle slot, waits for Streamlit's health endpoint, flips Caddy to it and removes the old slot. A failed health check leaves the live slot untouched. GitLab's SAST and dependency-scanning templates run in the security stage. Setup and operations are in [`infrastructure/vps/README.md`](infrastructure/vps/README.md).

## License

MIT, see [LICENSE](./LICENSE).

## Languages

The app and the landing page come in English, German, French, Spanish and Italian.

- App: the menu in the top bar, or `?lang=de` in the address. Strings are in `src/utils/i18n.py`, long explanations in `src/utils/explanations/`.
- Landing page: English at `/`, the others under `/de/`, `/fr/`, `/es/`, `/it/`. Edit the German text in `landing_src/pages/` and the matching lines in `landing_src/i18n/*.tsv`, then run `python3 landing_src/build.py public`. The build stops when a translation is missing.
