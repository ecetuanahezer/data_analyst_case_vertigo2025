import pandas as pd
import glob
import os

class DataProcessor:
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
    def load_data(self)-> pd.DataFrame:
        """Loads all CSV.GZ files from the specified directory into a single DataFrame.
        Returns:
        - Combined DataFrame containing data from all files.
        """
        all_files = glob.glob(os.path.join(self.data_path, "*.csv.gz"))
        print(f"Total files found: {len(all_files)}")
        df_list = []
        for f in all_files:
            print(f"Loading file: {f}")
            try:
                temp_file = pd.read_csv(f)
                df_list.append(temp_file)
            except Exception as e:
                print(f"Error reading {f}: {e}")
        self.df = pd.concat(df_list, ignore_index=True)
        print(f"Successfully loaded {len(df_list)} files.")
        
        return self.df

    def preprocess_data(self)-> pd.DataFrame:
        """Preprocesses the loaded DataFrame by handling missing values and creating new features.
        Returns:
        - Preprocessed DataFrame with additional features.
        """
        if self.df is None:
            raise ValueError("Data not loaded. Please run load_data() first.")
        
        # Transform date columns to datetime
        self.df['install_date'] = pd.to_datetime(self.df['install_date'], errors='coerce')
        self.df['event_date'] = pd.to_datetime(self.df['event_date'], errors='coerce')
        # Fill missing country values
        self.df['country'] = self.df['country'].fillna('Unknown')
        # Calculate seniority in days and average session length
        self.df['seniority'] = (self.df['event_date'] - self.df['install_date']).dt.days
        self.df['avg_session_length'] = self.df['total_session_duration'] / self.df['total_session_count'].replace(0, 1)
        return self.df

    def get_segment_metrics(self, segment_column: str ='engagement_segment')-> pd.DataFrame:
        """
        Aggregates performance metrics (Win Rate, Revenue, Duration) by segment.
        Parameters:
        - segment_column: Column name representing the segment (default is 'engagement_segment').
        Returns:
        - DataFrame with aggregated metrics per segment.
        """
        stats = self.df.groupby(segment_column).agg({
            'total_session_duration': 'mean',
            'total_session_count': 'mean',
            'victory_count': 'mean',
            'defeat_count': 'mean',
            'iap_revenue': 'mean',
            'ad_revenue': 'mean'
        }).reset_index()
        
        stats['win_rate'] = stats['victory_count'] / (stats['victory_count'] + stats['defeat_count'])
        stats['duration_per_session'] = stats['total_session_duration'] / stats['total_session_count']
        stats['user_count'] = self.df[segment_column].value_counts().values
        return stats