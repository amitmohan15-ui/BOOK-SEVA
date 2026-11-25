"""
simulation.py - Compounding and Devotional Network Growth Engine
Calculates the growth of the 10-year commitment and voluntary 1-book or 2-book chain reaction.
Includes the exact 15 Devotees -> 10 Years -> 2-Book Chain Reaction benchmark (30,540 cumulative books).
"""
from dataclasses import dataclass
from typing import Dict, List, Tuple
import pandas as pd
import numpy as np


@dataclass
class SimulationParameters:
    initial_devotees: int = 15          # 15 Founding Devotees
    books_per_devotee_annual: int = 1   # 1 book annually per founding devotee
    commitment_years: int = 10          # 10-year pledge
    voluntary_rate: float = 0.35        # % of recipients who voluntarily sponsor next books (0.0 to 1.0)
    books_per_voluntary_sponsor: int = 2  # Each voluntary sponsor gifts 2 books (2-Book Chain Reaction)
    cycle_time_years: int = 1           # 1 year propagation cycle
    total_horizon_years: int = 10       # Projection horizon (e.g. 10 to 15 years)


def run_compounding_simulation(params: SimulationParameters) -> pd.DataFrame:
    """
    Simulates year-by-year distribution separating guaranteed commitment from voluntary chain compounding.
    Tracks cohorts across generation depths (Gen 1 = direct seeds, Gen 2 = second wave, etc.).
    
    Formula:
    Each year y <= commitment_years:
       Guaranteed seeds = initial_devotees * books_per_devotee_annual
    New voluntary books in year y = 
       (Total new books from year y - cycle_time) * voluntary_rate * books_per_voluntary_sponsor
    """
    years = list(range(1, params.total_horizon_years + 1))
    max_generations = params.total_horizon_years + 1
    
    # gen_matrix[year][gen] represents new books in generation gen in year year
    gen_matrix = np.zeros((params.total_horizon_years + 1, max_generations + 1))
    
    guaranteed_new = []
    voluntary_new = []
    annual_new = []
    
    for y in years:
        # 1. Guaranteed seeds from founding devotees
        if y <= params.commitment_years:
            seeds = params.initial_devotees * params.books_per_devotee_annual
        else:
            seeds = 0
        gen_matrix[y, 1] = seeds
        guaranteed_new.append(seeds)
        
        # 2. Voluntary onward distribution from previous cohort
        source_year = y - params.cycle_time_years
        year_voluntary = 0.0
        
        if source_year >= 1:
            for g in range(1, max_generations):
                cohort_count = gen_matrix[source_year, g]
                if cohort_count > 0:
                    onward = cohort_count * params.voluntary_rate * params.books_per_voluntary_sponsor
                    gen_matrix[y, g + 1] += onward
                    year_voluntary += onward
                    
        voluntary_new.append(round(year_voluntary, 1))
        annual_total = seeds + year_voluntary
        annual_new.append(round(annual_total, 1))

    cum_guaranteed = np.cumsum(guaranteed_new).tolist()
    cum_voluntary = np.cumsum(voluntary_new).tolist()
    cum_total = np.cumsum(annual_new).tolist()
    
    multipliers = [
        round(t / max(1, g_cum), 2)
        for t, g_cum in zip(cum_total, cum_guaranteed)
    ]
    
    df = pd.DataFrame({
        "Year": years,
        "Guaranteed_Commitment": guaranteed_new,
        "Voluntary_Onward": [round(v, 0) for v in voluntary_new],
        "Total_Annual_New": [round(a, 0) for a in annual_new],
        "Cumulative_Guaranteed": cum_guaranteed,
        "Cumulative_Voluntary": [round(v, 0) for v in cum_voluntary],
        "Cumulative_Total_Books": [round(c, 0) for c in cum_total],
        "Multiplier": multipliers
    })
    
    for g in range(1, min(7, max_generations)):
        df[f"Gen_{g}"] = [round(gen_matrix[y, g], 0) for y in years]
        
    return df


def get_theoretical_benchmark_table() -> pd.DataFrame:
    """
    Returns the exact mathematical projection for:
    15 Founding Devotees sponsoring 1 fresh book/year for 10 years,
    with 100% voluntary participation where every recipient sponsors 2 books in the following year.
    Matches the exact 30,540 cumulative books calculation.
    """
    params = SimulationParameters(
        initial_devotees=15,
        books_per_devotee_annual=1,
        commitment_years=10,
        voluntary_rate=1.0,
        books_per_voluntary_sponsor=2,
        cycle_time_years=1,
        total_horizon_years=10
    )
    df = run_compounding_simulation(params)
    
    benchmark_df = pd.DataFrame({
        "Year": df["Year"],
        "Founding Devotee Seeds": df["Guaranteed_Commitment"].astype(int),
        "Chain-Generated Books (2-Book Multiplier)": df["Voluntary_Onward"].astype(int),
        "New Books That Year": df["Total_Annual_New"].astype(int),
        "Cumulative Books Distributed": df["Cumulative_Total_Books"].astype(int),
        "Growth Multiplier": [f"{m:.1f}x" for m in df["Multiplier"]]
    })
    return benchmark_df


def get_scenario_comparison(
    devotees: int = 15,
    commitment_years: int = 10,
    horizon_years: int = 10
) -> pd.DataFrame:
    """
    Generates comparative outcomes across voluntary participation rates:
    - Humble Seed (15% Voluntary, 1 Book)
    - Moderate Awakening (35% Voluntary, 2 Books)
    - Inspiring Movement (50% Voluntary, 2 Books)
    - Full Devotional Forest (100% Ideal Benchmark, 2 Books)
    """
    scenarios = [
        ("Humble Seed (15% sponsor 1 book)", 0.15, 1),
        ("Moderate Awakening (35% sponsor 2 books)", 0.35, 2),
        ("Inspiring Movement (50% sponsor 2 books)", 0.50, 2),
        ("Spiritual Wave (75% sponsor 2 books)", 0.75, 2),
        ("Ideal Theoretical Movement (100% sponsor 2 books)", 1.00, 2),
    ]
    
    results = []
    for label, rate, books_per_sponsor in scenarios:
        p = SimulationParameters(
            initial_devotees=devotees,
            commitment_years=commitment_years,
            voluntary_rate=rate,
            books_per_voluntary_sponsor=books_per_sponsor,
            total_horizon_years=horizon_years
        )
        df = run_compounding_simulation(p)
        total_5 = int(df.loc[df["Year"] == min(5, horizon_years), "Cumulative_Total_Books"].values[0])
        total_10 = int(df.loc[df["Year"] == min(10, horizon_years), "Cumulative_Total_Books"].values[0])
        vol_total = int(df.loc[df["Year"] == min(10, horizon_years), "Cumulative_Voluntary"].values[0])
        mult = df.loc[df["Year"] == min(10, horizon_years), "Multiplier"].values[0]
        
        results.append({
            "Scenario": label,
            "Voluntary Rate": f"{int(rate * 100)}%",
            "Books per Sponsor": books_per_sponsor,
            "Total at Year 5": f"{total_5:,}",
            "Total at Year 10": f"{total_10:,}",
            "Voluntary Books Created": f"{vol_total:,}",
            "10-Yr Multiplier": f"{mult:.1f}x"
        })
        
    return pd.DataFrame(results)
