# Creative Practice with AI · DDA500 Fall 2026

[Open the lecture notes](notes/index.html) for seven lectures, a studio guide, final-project requirements, and a reading guide. The [original portfolio demo](portfolio/index.html) contains lecture media samples and downloadable packs.

Edit the Markdown files in [notes/content/](notes/content/). Both editions are static and can be opened directly or served with a local web server.

```sh
python3 portfolio/build.py
python3 -m notes.build
python3 scripts/check_portfolio.py
python3 -m http.server 8000 --bind 127.0.0.1
```

GitHub Pages rebuilds and verifies the site after each push to `main`. The workflow stages only `index.html`, `portfolio/`, `assignments/`, and `notes/`. The private course source collection is kept locally in `.course-sources/`.

The portfolio demo was adapted from [languel/portfolio-cpai](https://github.com/languel/portfolio-cpai) at commit `2ae3ae0`.
