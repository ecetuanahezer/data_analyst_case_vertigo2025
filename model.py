import numpy as np
import pandas as pd


class ABTestModel:
    """
    A class to simulate A/B test variants performance based on
    retention, monetization, and user acquisition scenarios.
    """

    def __init__(
        self,
        name: str,
        installs_per_day: float,
        retention_data: dict,
        ecpm: float,
        purchase_ratio: float,
        ad_imp_per_dau: float,
    ):
        self.name = name
        self.installs = installs_per_day
        self.retention_data = retention_data
        self.ecpm = ecpm
        self.purchase_ratio = purchase_ratio
        self.ad_imp_per_dau = ad_imp_per_dau
        # Assumption for average in app purchase value in USD
        self.avg_iap_value = 5.0

    def get_retention_at_day(self, day: int, variant_type: str = "original") -> float:
        """
        Predicts retention rate for a specific day using either
        interpolation or predefined exponential decay formulas.
        Parameters:
        - day: int, the day number to predict retention for.
        - variant_type: str, 'original' or 'new_source' to select the retention model.
        Returns:
        - retention_rate: float, predicted retention rate on the specified day.
        """
        # Day 0 retention is always 100%
        if day == 0:
            return 1.0
        if variant_type == "original":
            # Extract days and rates for linear interpolation
            days = sorted(self.retention_data.keys())
            rates = [self.retention_data[d] for d in days]

            # Predict intermediate days by adding Day 0 (1.0) to the sequence
            return np.interp(day, [0] + days, [1.0] + rates)
        elif variant_type == "new_source":
            # Task E: Apply exponential decay formulas for the new user source
            if self.name == "Variant A":
                return 0.58 * np.exp(-0.12 * (day - 1))
            else:
                return 0.52 * np.exp(-0.10 * (day - 1))

    def run_simulation(
        self,
        total_days: int = 30,
        sale_start: int = None,
        sale_duration: int = 0,
        sale_boost: float = 0.0,
        new_source_start: int = None,
        original_source_volume: float = None,
        new_source_volume: float = None,
    ) -> pd.DataFrame:
        """
        Executes a cohort-based simulation to calculate DAU and revenue
        over time under various business scenarios.
        Parameters:
        - total_days: int, total days to simulate.
        - sale_start: int or None, day when a sale starts.
        - sale_duration: int, duration of the sale in days.
        - sale_boost: float, additional purchase ratio boost during the sale.
        - new_source_start: int or None, day when a new user acquisition source starts.
        - original_source_volume: float or None, daily installs from the original source after new source starts.
        - new_source_volume: float or None, daily installs from the new source after it starts
        Returns:
        - results: pd.DataFrame, daily DAU and revenue metrics over the simulation period.
        """
        results = []
        cumulative_revenue = 0
        # Determine installation volumes for original and new sources
        vol_original = (
            original_source_volume
            if original_source_volume is not None
            else self.installs
        )
        vol_new = new_source_volume if new_source_volume is not None else 0
        for t in range(1, total_days + 1):
            current_dau = 0
            # Step 1: Calculate DAU using Cohort Analysis
            # We iterate through all past days to see how many users are still active today
            for past_day in range(t):
                age = t - (past_day + 1)
                cohort_start_day = past_day + 1

                # Check if the cohort joined after the new user source was introduced
                if new_source_start and cohort_start_day >= new_source_start:
                    current_dau += vol_original * self.get_retention_at_day(
                        age, "original"
                    )
                    current_dau += vol_new * self.get_retention_at_day(
                        age, "new_source"
                    )
                else:
                    current_dau += self.installs * self.get_retention_at_day(
                        age, "original"
                    )

            # Step 2: Handle Sales Impact
            current_p_ratio = self.purchase_ratio
            if sale_start and sale_start <= t < (sale_start + sale_duration):
                current_p_ratio += sale_boost

            # Step 3: Financial Calculations
            # Ad Revenue = (DAU * impressions * eCPM) / 1000
            # IAP Revenue = DAU * % of buyers * average value per buyer
            daily_ad_rev = (current_dau * self.ad_imp_per_dau * self.ecpm) / 1000
            daily_iap_rev = current_dau * current_p_ratio * self.avg_iap_value
            daily_total_rev = daily_ad_rev + daily_iap_rev
            cumulative_revenue += daily_total_rev

            # Store daily snapshots
            results.append(
                {
                    "day": t,
                    "dau": current_dau,
                    "daily_revenue": daily_total_rev,
                    "cumulative_revenue": cumulative_revenue,
                }
            )

        return pd.DataFrame(results)
