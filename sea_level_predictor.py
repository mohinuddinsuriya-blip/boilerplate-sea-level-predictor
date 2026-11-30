import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    years = range(1880, 2051)
    slope, intercept, _, _, _ = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )
    plt.plot(years, intercept + slope * pd.Series(years))

    # Create second line of best fit
    recent_df = df[df["Year"] >= 2000]
    recent_years = range(2000, 2051)
    recent_slope, recent_intercept, _, _, _ = linregress(
        recent_df["Year"], recent_df["CSIRO Adjusted Sea Level"]
    )
    plt.plot(recent_years, recent_intercept + recent_slope * pd.Series(recent_years))

    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()