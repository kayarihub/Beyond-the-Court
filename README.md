<div align="center">

# 🏀 BEYOND THE COURT
### Sports Business Intelligence & HBCU Fan Engagement

![Python](https://img.shields.io/badge/Python-17408B?style=for-the-badge)
![SQL](https://img.shields.io/badge/SQL-C9082A?style=for-the-badge)
![Analytics](https://img.shields.io/badge/Business_Intelligence-17408B?style=for-the-badge)

*Where basketball, business strategy and community impact intersect.*

</div>

## Executive overview

An independent portfolio project inspired by the NBA HBCU Fellowship. It explores how basketball organizations can use analytics to improve ticket revenue, forecast attendance and build meaningful collegiate partnerships.

> All game data and financial assumptions are synthetic. This project is not affiliated with the NBA and does not represent actual team financial performance.

## Project at a glance

| Scope | Value |
|---|---:|
| Simulated games | 205 |
| Markets | 5 |
| Forecast holdout games | 55 |
| Proposed pilot ticket volume | 1,000 |
| Illustrative pilot contribution | $23,000 |

## Interactive scenario dashboard

[Open dashboard source](dashboard.html) — download and open in a browser to adjust ticket volume, price and sponsorship assumptions. GitHub Pages hosting is not required for local use.

## Analytical approach

- **Python:** reproducible synthetic game generation and data preparation.
- **SQL:** market revenue, occupancy and demand segmentation.
- **Predictive analytics:** linear regression on weekend and premium-game indicators; compare holdout MAE against a mean-occupancy baseline.
- **Financial strategy:** incremental contribution and break-even sensitivity.
- **Community engagement:** proposed Atlanta HBCU College Night, including Clark Atlanta University.

## Pilot economics

| Component | Assumption |
|---|---:|
| Ticket revenue | $25,000 |
| Merchandise contribution | $8,000 |
| Sponsorship contribution | $10,000 |
| Incremental event costs | ($20,000) |
| Modeled net contribution | $23,000 |

Break-even: 304 incremental attendees with sponsorship secured. This is a scenario, not a forecast or realized result. Ticket displacement and additional costs require validation.

## Repository guide

| File | Purpose |
|---|---|
| [analysis.py](analysis.py) | Generate 205 synthetic games and SQLite database |
| [queries.sql](queries.sql) | Business KPI queries |
| [forecast.py](forecast.py) | Holdout forecast and baseline comparison |
| [dashboard.html](dashboard.html) | Interactive financial scenario calculator |
| [strategy.md](strategy.md) | HBCU pilot strategy and governance |

## Reproduce

```bash
pip install -r requirements.txt
python analysis.py
python forecast.py
```

The generated dataset is saved to data/games.csv. Forecast accuracy on synthetic data does not establish real-world predictive performance.

## Next steps

Validate assumptions with authorized ticketing data, measure student interest with opt-in research, test campaign incrementality, and expand the dashboard to incorporate observed market performance.

---

*Independent sports analytics portfolio | HBCU community impact | Business strategy*
