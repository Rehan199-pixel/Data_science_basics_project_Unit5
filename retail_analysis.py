"""Reproducible synthetic retail analysis; see retail_insights.ipynb for the report."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

LOCATIONS = ('North', 'South', 'East', 'West')
REQUIRED_COLUMNS = ('Day', 'Daily Revenue', 'Number of Customers',
                    'Revenue per Customer', 'Store Location')


def generate_data(seed=42, days=30):
    """Generate one location-tagged synthetic observation per day."""
    if isinstance(days, bool) or not isinstance(days, int) or days < 1:
        raise ValueError('days must be a positive integer')
    # A locally seeded generator is reproducible without changing global RNG state.
    rng = np.random.default_rng(seed)
    daily_revenue = np.maximum(rng.normal(loc=5000, scale=1000, size=days), 0).round(2)
    customers = np.maximum(rng.poisson(lam=100, size=days), 1)
    revenue_per_customer = daily_revenue / customers  # Vectorized NumPy arithmetic.
    return pd.DataFrame({
        'Day': np.arange(1, days + 1),
        'Daily Revenue': daily_revenue,
        'Number of Customers': customers,
        'Revenue per Customer': revenue_per_customer,
        'Store Location': rng.choice(LOCATIONS, size=days),
    })


def validate_data(data):
    missing = set(REQUIRED_COLUMNS).difference(data.columns)
    if missing:
        raise ValueError(f'Missing columns: {sorted(missing)}')
    if data.empty or data[list(REQUIRED_COLUMNS)].isna().any().any():
        raise ValueError('Data must be nonempty with no missing required values')
    numeric = data[list(REQUIRED_COLUMNS[:4])]
    if any(not pd.api.types.is_numeric_dtype(numeric[col]) for col in numeric):
        raise ValueError('Day, revenue, customer count, and ratio must be numeric')
    if not np.isfinite(numeric.to_numpy(dtype=float)).all():
        raise ValueError('Numeric values must be finite')
    if (data['Daily Revenue'] < 0).any() or (data['Number of Customers'] <= 0).any():
        raise ValueError('Revenue must be nonnegative and customers positive')
    if (data['Number of Customers'] % 1 != 0).any():
        raise ValueError('Customer counts must be whole numbers')
    if (data['Day'] < 1).any() or (data['Day'] % 1 != 0).any() or data['Day'].duplicated().any():
        raise ValueError('Day values must be unique positive integers')
    if not data['Store Location'].isin(LOCATIONS).all():
        raise ValueError('Unknown store location')
    if not np.allclose(data['Revenue per Customer'], data['Daily Revenue'] / data['Number of Customers']):
        raise ValueError('Revenue per Customer must equal revenue / customers')


def summarize(data):
    validate_data(data)
    revenue = data['Daily Revenue']
    stats = pd.Series({'Mean': revenue.mean(), 'Median': revenue.median(),
                       'Standard deviation (sample)': revenue.std(ddof=1)})
    totals = data.groupby('Store Location')['Daily Revenue'].sum().reindex(LOCATIONS, fill_value=0)
    return stats, totals


def foundational_figure(data):
    _, totals = summarize(data)
    sns.set_theme(style='whitegrid')
    figure, axes = plt.subplots(1, 2, figsize=(13, 4.5))
    ordered = data.sort_values('Day')
    axes[0].plot(ordered['Day'], ordered['Daily Revenue'], marker='o', color='#167d8d')
    axes[0].set(title='Daily Revenue', xlabel='Day', ylabel='Revenue (synthetic currency units)')
    axes[0].grid(True, alpha=0.35)
    axes[1].bar(totals.index, totals.values, color=['#167d8d', '#53ad99', '#edac54', '#cf6c62'])
    axes[1].set(title='Total Revenue by Store Location', xlabel='Store Location', ylabel='Total revenue (units)')
    figure.tight_layout()
    return figure


def statistical_figures(data):
    validate_data(data)
    sns.set_theme(style='whitegrid')
    regression, ax = plt.subplots(figsize=(7, 4.5))
    # No bootstrap interval: this is a small, simulated independent dataset.
    sns.regplot(data=data, x='Number of Customers', y='Daily Revenue', ax=ax,
                ci=None, scatter_kws={'alpha': 0.75}, line_kws={'color': '#cf6c62'})
    ax.set(title='Customers vs Revenue (Synthetic Data)', ylabel='Daily Revenue (units)')
    regression.tight_layout()
    boxplot, ax = plt.subplots(figsize=(7, 4.5))
    sns.boxplot(data=data, x='Store Location', y='Revenue per Customer', order=LOCATIONS,
                color='#76b6bf', ax=ax)
    ax.set(title='Revenue per Customer by Location', ylabel='Revenue per Customer (units)')
    boxplot.tight_layout()
    return regression, boxplot


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=Path('outputs'))
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args(argv)
    data = generate_data(args.seed)
    stats, totals = summarize(data)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    data.to_csv(args.output_dir / 'retail_data.csv', index=False)
    stats.to_csv(args.output_dir / 'revenue_statistics.csv', header=['Value'])
    totals.to_csv(args.output_dir / 'location_totals.csv')
    figures = (foundational_figure(data), *statistical_figures(data))
    for name, figure in zip(('revenue_overview', 'customers_regression', 'revenue_per_customer'), figures):
        figure.savefig(args.output_dir / f'{name}.png', dpi=150, bbox_inches='tight')
        plt.close(figure)
    print('Daily Revenue statistics:\n', stats.round(2).to_string())
    print('\nTotal revenue by location:\n', totals.round(2).to_string())
    print(f'\nSaved CSV files and three charts to {args.output_dir.resolve()}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
