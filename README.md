# Enterprise QE Release Gate: Playwright (Python) + Grafana k6

Production-ready Quality Engineering framework unifying **UI E2E testing**, **API JSON-Schema contract validation**, and **automated SLA performance gates** inside a single GitHub Actions CI/CD pipeline.

## Architecture Highlights
- **UI & API Functional Layer:** Built with Python, `pytest`, and `Playwright` using Page Object Model (POM) and `APIRequestContext` schema validation.
- **Performance Engineering Gate:** Built with `Grafana k6` enforcing strict p95 latency (`<500ms`) and error-rate (`<1%`) thresholds before release promotion.
- **Shift-Left CI/CD Integration:** Automated GitHub Actions workflow blocks merges if functional tests fail or p95 latency regresses.

## Quick Start
```bash
# 1. Install Python dependencies & Playwright browser
pip install -r requirements.txt
playwright install chromium

# 2. Execute UI & API functional suite
pytest

# 3. Execute k6 performance gate (requires k6 installed locally)
k6 run performance/api_load_test.js