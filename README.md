# AI Trading Sentiment Analysis

Analysis of trader profitability and behavior using:

- Bitcoin Fear & Greed Index
- Hyperliquid Historical Trading Data

This project explores how market sentiment impacts trader performance, profitability, and trading behavior.

---

# Objective

The goal of this analysis is to:

- Understand the relationship between market sentiment and trader profitability.
- Analyze BUY vs SELL performance during different sentiment phases.
- Explore behavioral patterns in volatile market conditions.
- Generate actionable insights for sentiment-aware trading strategies.

---

# Dataset Overview

## 1. Fear & Greed Dataset

Columns:
- timestamp
- value
- classification
- date

Sentiment categories:
- Fear
- Greed
- Neutral
- Extreme Greed

---

## 2. Hyperliquid Historical Trading Dataset

Columns include:
- account
- coin
- execution price
- size tokens
- size usd
- side
- closed pnl
- fee
- timestamp
- order id
- trade id

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

# Installation

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

---

# Run the Project

```bash
python analysis.py
```

---

# Dataset Statistics

## Merged Dataset

- Total Rows: **211,224**
- Features: **20 columns**

---

## Sentiment Distribution

| Sentiment | Count |
|---|---|
| Fear | 133,871 |
| Greed | 36,289 |
| Neutral | 7,141 |
| Extreme Greed | 6,962 |

---

## PnL Statistics

| Metric | Value |
|---|---|
| Mean PnL | 48.75 |
| Std Dev | 919.16 |
| Minimum | -117,990 |
| Maximum | 135,329 |

---

# Key Findings

## Average PnL by Sentiment

| Sentiment | Average PnL |
|---|---|
| Greed | 87.89 |
| Fear | 50.04 |
| Extreme Greed | 25.41 |
| Neutral | 22.22 |

### Insight

- Traders achieved the highest profitability during **Greed** market phases.
- Neutral periods showed the lowest trading profitability.
- Fear markets still produced strong average PnL due to higher volatility.

---

## BUY vs SELL Analysis

| Sentiment | BUY Avg PnL | SELL Avg PnL |
|---|---|---|
| Fear | 58.07 | 42.22 |
| Greed | 12.49 | 143.61 |
| Neutral | 15.64 | 28.57 |
| Extreme Greed | 25.57 | 25.26 |

### Insight

- SELL trades significantly outperformed BUY trades during Greed phases.
- BUY trades performed better during Fear markets.
- This suggests potential mean-reversion opportunities during Fear periods.

---

## Top Traders

Top-performing traders generated profits above:

- **$2.14M**
- **$1.60M**
- **$940K**

This indicates:
- strong trader concentration
- high performance variance
- existence of consistently profitable accounts

---

# Generated Visualizations

## 1. PnL Distribution by Market Sentiment

![PnL Distribution](outputs/pnl_distribution.png)

### Observation

- Fear markets showed extremely high volatility.
- Large outliers indicate aggressive leveraged trading behavior.

---

## 2. Average PnL by Sentiment

![Average PnL](outputs/avg_pnl_by_sentiment.png)

### Observation

- Greed periods generated the highest average profitability.
- Extreme Greed showed diminishing returns.

---

## 3. BUY vs SELL Profitability

![Buy Sell Analysis](outputs/buy_sell_analysis.png)

### Observation

- SELL trades dominated profitability during Greed phases.
- Traders likely benefited from short-term reversals after excessive optimism.

---

## 4. Correlation Heatmap

![Correlation Heatmap](outputs/correlation_heatmap.png)

### Observation

- Strong correlation between:
  - fee and trade size
  - timestamp and order activity
- Weak direct correlation between most features and PnL, indicating highly nonlinear market behavior.

---

# Outputs

Generated automatically inside:

```bash
outputs/
```

Files:
- pnl_distribution.png
- avg_pnl_by_sentiment.png
- buy_sell_analysis.png
- correlation_heatmap.png
- sentiment_summary.csv

---

# Future Improvements

Potential AI/ML extensions:

- Sentiment-aware trading models
- Profitability prediction using Random Forest/XGBoost
- Reinforcement learning for dynamic leverage control
- Time-series forecasting using sentiment signals
- Trader clustering and anomaly detection

---

# Conclusion

This analysis demonstrates that:

- Market sentiment strongly influences trader profitability.
- Greed phases produce the highest average profits.
- Fear periods exhibit higher volatility and trading dispersion.
- BUY and SELL strategies behave differently across sentiment cycles.

The findings suggest that integrating sentiment indicators into algorithmic trading systems could improve decision-making and risk management.

---

# Author

Arpit Jain
