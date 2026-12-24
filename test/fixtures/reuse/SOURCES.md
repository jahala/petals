# Reuse fixtures

A brand (plotplot v1.11.0 plus two component contracts) and one page. `src/page.html` uses the button and the checkbox from their homes once each, and rebuilds each once with a raw element. tests/reuse.spec.sh judges it, and builds a project of its own for components with more than one home.
