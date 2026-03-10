# -*- coding: utf-8 -*-
"""
Created on Tue Mar 10 15:29:08 2026

@author: Admin
"""


import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    
    # 1. Import data
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # 3. First line of best fit (1880 → 2050)
    result = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])

    years = np.arange(df['Year'].min(), 2051)
    line = result.slope * years + result.intercept

    plt.plot(years, line, 'r')

    # 4. Second line of best fit (2000 → latest)
    df_recent = df[df['Year'] >= 2000]

    result_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])

    years_recent = np.arange(2000, 2051)
    line_recent = result_recent.slope * years_recent + result_recent.intercept

    plt.plot(years_recent, line_recent, 'green')

    # 5. Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # 6. Save figure
    plt.savefig("sea_level_plot.png")

    return plt.gca()