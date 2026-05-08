import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# Create outputs folder
# =========================

os.makedirs("outputs", exist_ok=True)

# =========================
# Load datasets
# =========================

fear_greed = pd.read_csv("fear_greed_index.csv")
trades = pd.read_csv("historical_data.csv", low_memory=False)

# =========================
# Normalize columns
# =========================

fear_greed.columns = [c.lower().strip() for c in fear_greed.columns]
trades.columns = [c.lower().strip() for c in trades.columns]

print("\nFear & Greed Columns:")
print(fear_greed.columns)

print("\nTrading Dataset Columns:")
print(trades.columns)

# =========================
# Date processing
# =========================

fear_greed['date'] = pd.to_datetime(fear_greed['date'])

# Handle timestamp column
timestamp_col = None

possible_cols = ['timestamp', 'time']

for col in possible_cols:
    if col in trades.columns:
        timestamp_col = col
        break

if timestamp_col is None:
    raise ValueError("No timestamp column found")

trades[timestamp_col] = pd.to_datetime(
    trades[timestamp_col],
    errors='coerce',
    unit='ms'
)

trades['date'] = trades[timestamp_col].dt.date
trades['date'] = pd.to_datetime(trades['date'])

# =========================
# Find PnL column
# =========================

pnl_col = None

for col in trades.columns:
    if 'pnl' in col:
        pnl_col = col
        break

if pnl_col is None:
    raise ValueError("PnL column not found")

print(f"\nUsing PnL column: {pnl_col}")

# =========================
# Clean PnL
# =========================

trades[pnl_col] = pd.to_numeric(
    trades[pnl_col],
    errors='coerce'
)

trades = trades.dropna(subset=[pnl_col])

# =========================
# Merge datasets
# =========================

merged = trades.merge(
    fear_greed,
    on='date',
    how='left'
)

print("\nMerged Dataset Shape:")
print(merged.shape)

# =========================
# Sentiment distribution
# =========================

print("\nSentiment Distribution:")
print(merged['classification'].value_counts())

# =========================
# PnL stats
# =========================

print("\nPnL Statistics:")
print(merged[pnl_col].describe())

# =========================
# PnL by sentiment
# =========================

sentiment_pnl = merged.groupby(
    'classification'
)[pnl_col].agg([
    'mean',
    'median',
    'sum',
    'count'
]).reset_index()

print("\nPnL by Sentiment:")
print(sentiment_pnl)

# =========================
# Visualization 1
# PnL distribution
# =========================

plt.figure(figsize=(12, 6))

sns.boxplot(
    data=merged,
    x='classification',
    y=pnl_col
)

plt.title("PnL Distribution by Market Sentiment")
plt.xticks(rotation=45)

plt.savefig("outputs/pnl_distribution.png")

plt.close()

# =========================
# Visualization 2
# Avg PnL
# =========================

plt.figure(figsize=(12, 6))

sns.barplot(
    data=sentiment_pnl,
    x='classification',
    y='mean'
)

plt.title("Average PnL by Sentiment")
plt.xticks(rotation=45)

plt.savefig("outputs/avg_pnl_by_sentiment.png")

plt.close()

# =========================
# Buy/Sell analysis
# =========================

side_col = None

for col in trades.columns:
    if 'side' in col:
        side_col = col
        break

if side_col:

    side_analysis = merged.groupby(
        ['classification', side_col]
    )[pnl_col].mean().reset_index()

    print("\nBuy/Sell Analysis:")
    print(side_analysis)

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=side_analysis,
        x='classification',
        y=pnl_col,
        hue=side_col
    )

    plt.title("Buy/Sell Profitability by Sentiment")

    plt.xticks(rotation=45)

    plt.savefig("outputs/buy_sell_analysis.png")

    plt.close()

# =========================
# Leverage analysis
# =========================

leverage_col = None

for col in trades.columns:
    if 'leverage' in col:
        leverage_col = col
        break

if leverage_col:

    merged[leverage_col] = pd.to_numeric(
        merged[leverage_col],
        errors='coerce'
    )

    plt.figure(figsize=(12, 6))

    sns.boxplot(
        data=merged,
        x='classification',
        y=leverage_col
    )

    plt.title("Leverage Usage by Sentiment")

    plt.xticks(rotation=45)

    plt.savefig("outputs/leverage_analysis.png")

    plt.close()

# =========================
# Top traders
# =========================

account_col = None

for col in trades.columns:
    if 'account' in col:
        account_col = col
        break

if account_col:

    trader_stats = merged.groupby(
        account_col
    )[pnl_col].agg([
        'sum',
        'mean',
        'count'
    ]).reset_index()

    trader_stats = trader_stats.sort_values(
        by='sum',
        ascending=False
    )

    print("\nTop Traders:")
    print(trader_stats.head(10))

# =========================
# Correlation heatmap
# =========================

numeric_df = merged.select_dtypes(include=np.number)

plt.figure(figsize=(12, 8))

sns.heatmap(
    numeric_df.corr(),
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.savefig("outputs/correlation_heatmap.png")

plt.close()

# =========================
# Save summary
# =========================

sentiment_pnl.to_csv(
    "outputs/sentiment_summary.csv",
    index=False
)

print("\nAnalysis Completed Successfully")
print("\nOutputs saved in outputs/ folder")