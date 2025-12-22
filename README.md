# Mobile Game Analytics & Player Segmentation Study

This project presents a data-driven evaluation of a mobile game's performance, focusing on **Monetization Strategy (A/B Testing)** and **Player Behavioral Segmentation**. The goal is to derive actionable insights to improve retention and maximize Long-Term Value (LTV).

---

## Project Structure
- 'processor.py': Data loading, cleaning, and feature engineering.
- 'segmentation_models.py': Rule-based and K-Means clustering logic.
- 'segmentation_visualization.py': Plotting segment metrics.
- 'main_task1.ipynb': A/B Testing and revenue projections.
- 'main_task2.ipynb': Exploratory Data Analysis (EDA) and visualization.
- 'model.py': A/B Test simulation and revenue projection engine.
- 'visuals/': Contains all charts and analytical plots used in the report.

---

## Task 1: A/B Test Evaluation & Revenue Projection

In this task, I compared Variant A (Strong Early Retention) and Variant B (Strong Late Retention) across multiple operational scenarios.

### Analytical Findings (a-f)
* a) DAU Projection after 15 Days: Variant B leads in active users. Although Variant A is designed for early retention, Variant B's late-stage retention curve begins to outperform A by the mid-point of the month.
* b) Short-Term Revenue (Day 15): Variant A generates higher revenue in the initial 15-day window.
* c) Mid-Term Revenue (Day 30): The lead shifts to Variant B as the player base matures. While Variant A wins the first two weeks, Variant B’s superior late-term retention results in higher cumulative revenue by Day 30.
* d) Impact of a 10-Day Temporary Sale: The sale amplifies Variant B's revenue lead significantly, confirming its high compatibility with monetization events.
* e) New User Source Integration (Day 20): Even with shifted retention formulas for new sources, Variant B maintains the highest total revenue.
* f) Recommended Action: Prioritize Option 1 (Temporary 10-Day Sale). Based on the 180-day long-term revenue projection, the temporary sale is the superior strategic choice over adding a permanent new user source.
Increasing the purchase ratio by a 1% absolute margin (on a ~3.1% base) represents a 32% relative increase in conversion.
Immediate Revenue Buffer: This spike applied to the existing 20,000 daily installs creates a cumulative revenue buffer that is mathematically difficult for a new user source to overcome within the projected timeframe.
LTV Acceleration: The 180-day model confirms that the "Temporary Sale" scenario yields higher cumulative revenue for both variants compared to the "Permanent New Source" scenario.
### Revenue Projections
![180-Day Revenue Projection](visuals/task1_f.png)
---

## Task 2: User Segmentation & Behavioral Analysis

### 2.1 Methodology
* **Data Preprocessing:** Handled daily datasets, engineered "Seniority" (Days since install), and managed missing country data.
* **Churn Definition:** Classified users as "Early Churn" (leaving within 3 days) vs. "Loyal" (10+ days) to identify risk factors.
* **Whale Definition:** Top 5% highest paying users are classified as "Whale". The rest of the payers are "Minnow".
### 2.2 Dual Segmentation Approach

#### **A. Rule-Based Segmentation**
Categorized players based on Day 0 activity to identify onboarding success:
* **Hardcore:** Players with >=5 sessions or >30 mins playtime on day one.
* **Casual:** Engaged players with 2-4 sessions or 10-30 mins.
* **Bouncer:** Single-session users (High risk of immediate churn).
* **Late Starter:** Users who installed but had their first session after Day 0.

#### **B. Machine Learning (K-Means Clustering)**
Implemented an unsupervised learning model using `Scikit-Learn` to find natural behavioral clusters.
* **Features:** Session count, duration, victory/defeat counts, and IAP revenue.
* **Log Transformation:** Applied `np.log1p` to handle highly skewed monetization data, ensuring meaningful clusters.
* **Labels:** Clusters were mapped to **ML_Bouncer, ML_Casual, and ML_Hardcore** based on their engagement intensity "Late Starters" had their first session after Day 0.

### Segment Performance Analysis
![Segment Performance](visuals/ml_segment_performance.png)

---
## Core Observations
* Day 0 Churn Impact: Approximately 23% of users churn on their first day, indicating that the first 24 hours are the most critical period for retention.
* Monetization vs. Skill: There is a low correlation of 0.17 between IAP Revenue and Victory Count, proving that the game maintains a skill-based balance rather than a "Pay-to-Win" model.
* Platform Revenue Divide: iOS is the primary revenue driver with a Total ARPU of 0.24, which is 2.6x higher than the Android ARPU of 0.09.
* The "Whale" Factor: High-spending players (Whales) exhibit extreme loyalty, staying in the game for an average of 260 days—nearly 2x longer than Non-Payers (132 days).
* Playtime Intensity: Whales accumulate a total session duration of 149482s, which is 33x more playtime than the average Non-Payer (4,483s).
* Success Breeds Loyalty: Players who remain active for 10+ days (Loyal) achieve significantly more success on Day 0 (4.6 victories) compared to early-churners (2.4 victories).
* Late Starter Value: Users who engage after Day 0 (Late Starters) generate an IAP Revenue of 0.159, outperforming Day 0 Bouncers (0.012) and rivaling Hardcore players in spending potential.

## Key Insights 

By utilizing **K-Means Clustering** as the primary segmentation engine, the analysis identified distinct behavioral patterns that directly correlate with the game's commercial health.

### 1. Late Starters: The "Hidden" Potential
The ML model identified **Late Starters** as a unique high-potential group despite their slow start.
* **Finding**: Late Starters exhibit an **IAP Revenue (0.159)** that rivals the Hardcore segment, yet they struggle with the **lowest Win Rate (59%)**.
* **Recommendation**: Tailor the onboarding flow for users who return after a 24h+ break. Making the initial return experience more forgiving could maximize the conversion of these valuable late bloomers.

### 2. The Power of "Loyal" Engagement & The Churn Gap
Comparing early-churn users with loyal players reveals a stark difference in Day 0 performance.
* **Finding**: Loyal users (10+ days) start their journey with significantly higher intensity. On Day 0, they achieve an average of **4.6 victories** and **1882s of playtime**, compared to only **2.4 victories** and **974s** for early-churners.
* **Churn Pattern**: 23% of users churn on Day 0, emphasizing the critical importance of the First-Time User Experience (FTUE).
* **Recommendation**: Implement a progression milestone within the first 1000 seconds of play to bridge the gap for potential churners.

### Churn & Player Retention
![Churn Distribution](visuals/churn_day_dist.png)

### 3. Platform-Specific Monetization Strategy
There is a clear divide in how iOS and Android users contribute to the economy.
* **Finding**: **iOS** is the premium revenue driver with a **Total ARPU of 0.24**, more than double that of **Android (0.09)**. While iOS dominates IAP, Android users show lower but consistent engagement.
* **Recommendation**: Optimize "User Acquisition" (UA) budgets toward iOS for high-ROAS (Return on Ad Spend) campaigns. Conversely, utilize Android for high-volume growth and focus on ad-heavy monetization strategies.

### 4. Monetization Balance (Skill over Spending)
* **Finding**: The correlation between IAP Revenue and Victory Count is notably low at **0.17**.
* **Insight**: This confirms a healthy game ecosystem where spending money does not guarantee success. The scatter plot shows numerous high-skill players achieving top-tier victory counts without significant spending.
* **Recommendation**: Continue protecting this balance. Monetization should focus on "Time-Savers" or "Convenience" rather than direct power-ups, as the current player base clearly values a skill-based competitive loop.

### 5. "Whale" Resilience and Long-Term Value (LTV)
The data proves a massive synergy between spending and long-term engagement.
* **Finding**: **Whales** (Top 5% payers) stay in the game for an average of **260 days** and achieve over **240 victories**, compared to **Non-Payers** who stay for **132 days** with only **5.8 victories**.
* **Engagement Anchor**: Whales engage in total session durations of **149482s**, nearly **33x more** than non-payers (4483s).
* **Recommendation**: Financial investment serves as a massive retention anchor. Testing low-friction "Micro-transactions" early on can convert users into payers, significantly increasing their emotional and temporal investment.

### Whale Resilience
![Whale vs Non-payers](visuals/whale_vs_nonpayer.png)


---

## Tech Stack
* **Language:** Python 3.13.5
* **Libraries:** Pandas, NumPy, Scikit-Learn, Matplotlib, Seaborn
* **Tools:** Jupyter Notebook, Git

---