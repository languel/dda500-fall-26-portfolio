# Creative Practice with AI · DDA500 Fall 2026

A local portfolio demo for seven lectures. Open [the gallery](portfolio/index.html) directly in a browser, or serve the project with `python3 -m http.server 8000 --bind 127.0.0.1` and visit `http://localhost:8000/portfolio/`.

The sample packs are in [assignments/](assignments/). Each `lecture1` through `lecture7` folder contains its images, lecture content, and a Markdown list of references and image credits. Both lectures originally labeled W04 retain that label on their detail pages.

Run `python3 portfolio/build.py` to regenerate the static pages and ZIPs, then run `python3 scripts/check_portfolio.py` to verify the links and packaged files.

Adapted from [languel/portfolio-cpai](https://github.com/languel/portfolio-cpai) at commit `2ae3ae0`.
