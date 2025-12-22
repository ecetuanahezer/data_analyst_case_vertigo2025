import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

class Segmentator:
    def __init__(self, n_clusters=3):
        self.n_clusters = n_clusters
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=self.n_clusters, random_state=42, n_init=10)
        self.features = ['total_session_count', 'total_session_duration', 
                         'victory_count', 'defeat_count', 'iap_revenue']

    def apply_rule_based_segments(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply rule-based segmentation.
        Parameters:
        - df: DataFrame containing user data with 'seniority', 'total_session_count',
        'total_session_duration', and 'victory_count'.
        Returns:
        - DataFrame with an additional column 'rule_based_engagement_segment'.
        """
        day0_data = df[df['seniority'] == 0].copy()
        
        def classify(row):
            if row['total_session_count'] >= 5 or row['total_session_duration'] > 1800: 
                return 'Hardcore'
            elif row['total_session_count'] >= 2 or row['total_session_duration'] > 600:
                return 'Casual'
            else:
                return 'Bouncer'
        
        day0_data['rule_based_engagement_segment'] = day0_data.apply(classify, axis=1)
        segment_map = day0_data.set_index('user_id')['rule_based_engagement_segment'].to_dict()
        df['rule_based_engagement_segment'] = df['user_id'].map(segment_map).fillna('Late Starter')
        return df

    def apply_ml_segments(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply ML-based segmentation using KMeans clustering.
        Parameters:
        - df: DataFrame containing user data with relevant features.
        Returns:
        - DataFrame with an additional column 'ml_engagement_segment'."""
        day0_df = df[df['seniority'] == 0].copy()
        # If no Day 0 users, assign all to 'Late Starter'
        if day0_df.empty:
            df['ml_engagement_segment'] = 'Late Starter'
            return df
        data = day0_df[self.features].fillna(0)
        # apply log1p transformation and scaling
        scaled_data = self.scaler.fit_transform(np.log1p(data))
        day0_df['ml_cluster'] = self.kmeans.fit_predict(scaled_data)
        
        # renaming clusters based on average session duration
        cluster_order = day0_df.groupby('ml_cluster')['total_session_duration'].mean().sort_values().index        
        label_dict = {
            cluster_order[0]: 'ML_Bouncer',
            cluster_order[1]: 'ML_Casual',
            cluster_order[2]: 'ML_Hardcore'
        }
        day0_df['ml_engagement_segment'] = day0_df['ml_cluster'].map(label_dict)
        
        # Mapping
        segment_map = day0_df.set_index('user_id')['ml_engagement_segment'].to_dict()
        
        df['ml_engagement_segment'] = df['user_id'].map(segment_map).fillna('Late Starter')
        return df