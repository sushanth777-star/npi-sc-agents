"""
Synthetic BOM (Bill of Materials) Data Generator

Generates realistic NPI component data for testing and development.
Uses synthetic data only — no proprietary ASML or Whirlpool data.
"""

import pandas as pd
import numpy as np
from typing import Optional


def generate_bom_data(n_components: int = 100, seed: Optional[int] = 42) -> pd.DataFrame:
    """
    Generate a synthetic BOM dataset with realistic NPI characteristics.

    Parameters
    ----------
    n_components : int
        Number of components to generate (default: 100)
    seed : int, optional
        Random seed for reproducibility

    Returns
    -------
    pd.DataFrame
        DataFrame with columns:
        - component_id: Unique identifier
        - component_name: Descriptive name
        - category: Component category (mechanical, electrical, optical, etc.)
        - supplier_lead_time_weeks: Supplier quoted lead time
        - unit_cost_eur: Cost per unit in EUR
        - annual_volume: Expected annual demand
        - supplier_count: Number of qualified suppliers
        - design_maturity: Design maturity score (0-1)
        - historical_lead_time_weeks: Actual observed lead time
    """
    rng = np.random.default_rng(seed)

    categories = ["mechanical", "electrical", "optical", "semiconductor", "passive", "connector", "packaging"]
    category_weights = [0.2, 0.25, 0.1, 0.15, 0.15, 0.1, 0.05]

    # Generate base data
    component_categories = rng.choice(categories, size=n_components, p=category_weights)

    # Lead times vary by category (semiconductor = longest)
    base_lead_times = {
        "mechanical": (4, 12),
        "electrical": (6, 16),
        "optical": (8, 26),
        "semiconductor": (12, 52),
        "passive": (2, 8),
        "connector": (4, 10),
        "packaging": (2, 6),
    }

    supplier_lead_times = []
    historical_lead_times = []
    unit_costs = []

    for cat in component_categories:
        low, high = base_lead_times[cat]
        quoted = rng.integers(low, high + 1)
        # Actual lead time has variance — sometimes longer than quoted
        actual = quoted + rng.integers(-2, 8)
        actual = max(1, actual)
        supplier_lead_times.append(quoted)
        historical_lead_times.append(actual)

        # Cost scales roughly with lead time complexity
        base_cost = quoted * rng.uniform(5, 50)
        unit_costs.append(round(base_cost, 2))

    data = pd.DataFrame({
        "component_id": [f"CMP-{i:04d}" for i in range(n_components)],
        "component_name": [f"{cat.title()} Component {i}" for i, cat in enumerate(component_categories)],
        "category": component_categories,
        "supplier_lead_time_weeks": supplier_lead_times,
        "unit_cost_eur": unit_costs,
        "annual_volume": rng.integers(10, 10000, size=n_components),
        "supplier_count": rng.integers(1, 5, size=n_components),
        "design_maturity": np.round(rng.uniform(0.1, 1.0, size=n_components), 2),
        "historical_lead_time_weeks": historical_lead_times,
    })

    return data


if __name__ == "__main__":
    df = generate_bom_data()
    print(f"Generated {len(df)} components")
    print(f"\nSample data:")
    print(df.head(10).to_string(index=False))
    print(f"\nLead time stats:")
    print(df["historical_lead_time_weeks"].describe())
