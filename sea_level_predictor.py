from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data from file.
    df = pd.read_csv(Path(__file__).with_name('epa-sea-level.csv'))

    # Create scatter plot.
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level'],
        color='#4477aa',
        s=22,
        alpha=0.8,
        label='Observed sea level'
    )

    # Create first line of best fit using all available years.
    fit_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = np.arange(df['Year'].min(), 2051)
    levels_all = fit_all.slope * years_all + fit_all.intercept
    ax.plot(
        years_all, levels_all,
        color='#228833', linewidth=2,
        label='Linear trend: all years'
    )

    # Create second line of best fit using years from 2000 onward.
    df_recent = df[df['Year'] >= 2000]
    fit_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )
    years_recent = np.arange(2000, 2051)
    levels_recent = fit_recent.slope * years_recent + fit_recent.intercept
    ax.plot(
        years_recent, levels_recent,
        color='#cc6677', linewidth=2,
        label='Linear trend: 2000 onward'
    )

    # Add labels and title.
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.set_xticks(np.arange(1850, 2076, 25))
    ax.set_xlim(1870, 2060)
    ax.legend(loc='upper left')
    ax.grid(alpha=0.2)
    fig.tight_layout()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
