import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
def plot_segment_distribution(data: pd.DataFrame, segment_col: str):
    """
    Plots the distribution of users across different segments.
    Parameters:
    - data: DataFrame containing user data with segment information.
    - segment_col: Column name representing the segment (e.g., 'rule_based_engagement_segment' or 'ml_engagement_segment').
    """
    plt.figure(figsize=(20, 6))
    sns.countplot(data=data, x=segment_col, order=data[segment_col].value_counts().index, palette='viridis')
    plt.title(f'User Distribution by {segment_col}')
    plt.xlabel(segment_col)
    plt.ylabel('Number of Users')
    plt.xticks(rotation=45)
    plt.show()

def plot_segment_performance(data: pd.DataFrame, segment_col: str):
    """
    Plots Session Duration, Victory/Defeat counts, and Win Rate for given segments.
    Parameters:
    - data: DataFrame containing user data with performance metrics.
    - segment_col: Column name representing the segment (e.g., 'rule_based_engagement_segment' or 'ml_engagement_segment').
    """  
    stats = data.groupby(segment_col).agg({
        'total_session_duration': 'mean',
        'victory_count': 'mean',
        'defeat_count': 'mean'
    }).reset_index()
    stats['win_rate'] = stats['victory_count'] / (stats['victory_count'] + stats['defeat_count'])

    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    fig.suptitle(f'Performance Analysis', fontsize=16)

    # 1. Avg Session Duration
    sns.barplot(ax=axes[0], data=stats, x=segment_col, y='total_session_duration', palette='magma')
    axes[0].set_title('Avg Session Duration')

    # 2. Victory vs Defeat
    sns.barplot(ax=axes[1], data=stats, x=segment_col, y='victory_count', color='green', label='Victory')
    sns.barplot(ax=axes[1], data=stats, x=segment_col, y='defeat_count', color='red', alpha=0.5, label='Defeat')
    axes[1].set_title('Avg Victory vs Defeat')
    axes[1].legend()

    # 3. Win Rate
    sns.pointplot(ax=axes[2], data=stats, x=segment_col, y='win_rate', color='blue')
    axes[2].set_title('Win Rate %')
    axes[2].set_ylim(0, 1)

    plt.tight_layout()
    plt.show()

def plot_session_trends(data: pd.DataFrame, segment_col: str):
    """
    Plots the trend of average session length over seniority for each segment.
    Parameters:
    - data: DataFrame containing user data with 'seniority' and 'avg_session_length
        columns.    
    - segment_col: Column name representing the segment (e.g., 'rule_based_engagement_segment' or 'ml_engagement_segment').
    """
    plt.figure(figsize=(12, 6))
    
    filtered_data = data[data[segment_col] != 'Unknown']
    sns.lineplot(data=filtered_data, x='seniority', y='avg_session_length', 
                 hue=segment_col)
    
    plt.title(f'Session Length Trends by {segment_col}')
    plt.ylabel('Avg Session Length (Seconds)')
    plt.grid(True, alpha=0.3)
    plt.show()