"""
Synthetic Data Generation Module

Purpose:
Create realistic datasets for the Decision Intelligence Platform.

The generated data will simulate common product scenarios:
- user behavior
- product engagement
- experimentation
- AI evaluation
- business outcomes

The goal is not production data simulation, but creating
controlled environments for statistical analysis and
product decision-making.
"""

import numpy as np
import pandas as pd


def generate_users(n_users=1000, random_seed=42):
    """
    Generate a synthetic user dataset.

    Parameters:
    n_users:
        Number of users to generate.

    random_seed:
        Ensures reproducible results.

    Returns:
        pandas DataFrame containing user information.
    """

    np.random.seed(random_seed)

    users = pd.DataFrame(
        {
            "user_id": range(1, n_users + 1),

            "country": np.random.choice(
                ["US", "UK", "France", "Germany", "Canada"],
                size=n_users
            ),

            "device_type": np.random.choice(
                ["mobile", "desktop", "tablet"],
                size=n_users,
                p=[0.6, 0.3, 0.1]
            ),

            "sessions": np.random.poisson(
                lam=8,
                size=n_users
            ),

            "engagement_score": np.random.normal(
                loc=50,
                scale=15,
                size=n_users
            ),

            "revenue": np.random.exponential(
                scale=50,
                size=n_users
            )
        }
    )

    # Retention probability is influenced by multiple factors.
    # This creates a more realistic business scenario.

    retention_probability = (
    0.05
    + 0.008 * users["engagement_score"]
    + 0.015 * users["sessions"]
    + 0.0005 * users["revenue"]
)

    retention_probability = retention_probability.clip(
        0,
        0.95
    )

    users["retained_30_days"] = (
        np.random.random(n_users)
        < retention_probability
    ).astype(int)

    return users


if __name__ == "__main__":

    users = generate_users()

    print(users.head())
    print("\nDataset Summary:")
    print(users.describe())