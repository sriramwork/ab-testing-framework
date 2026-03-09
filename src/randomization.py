import pandas as pd
import numpy as np

def create_stratified_split(df, group_col, sample_size, random_state=42):
    """
    Creates a balanced A/B split based on a specific category (strata).
    
    Parameters:
    -----------
    df : pd.DataFrame
        The pool of available customers
    group_col : str
        The column to balance on (e.g., 'customer_segment')
    sample_size : int
        Number of users needed PER GROUP (from our Power Analysis)
    """
    
    # Ensure we have enough data
    total_needed = sample_size * 2
    if len(df) < total_needed:
        raise ValueError(f"Not enough users! Need {total_needed}, but only have {len(df)}")

    # 1. Shuffle the data
    df_shuffled = df.sample(frac=1, random_state=random_state).reset_index(drop=True)
    
    # 2. Perform Stratified Sampling for the whole experiment pool
    # This ensures our 28k users represent the whole population
    from sklearn.model_selection import train_test_split
    
    experiment_pool, _ = train_test_split(
        df_shuffled,
        train_size=total_needed,
        stratify=df_shuffled[group_col],
        random_state=random_state
    )
    
    # 3. Split the pool into Control and Treatment (also stratified)
    control_group, treatment_group = train_test_split(
        experiment_pool,
        test_size=0.5,
        stratify=experiment_pool[group_col],
        random_state=random_state
    )
    
    # 4. Add labels
    control_group = control_group.copy()
    treatment_group = treatment_group.copy()
    control_group['ab_group'] = 'control'
    treatment_group['ab_group'] = 'treatment'
    
    return pd.concat([control_group, treatment_group])

if __name__ == "__main__":
    # Quick Simulation to test it
    print("Simulating customer database...")
    data = pd.DataFrame({
        'user_id': range(50000),
        'segment': np.random.choice(['High-Value', 'Medium-Value', 'Low-Value'], 50000, p=[0.1, 0.3, 0.6])
    })
    
    allocated_df = create_stratified_split(data, 'segment', 13887)
    
    print("\nAllocation Check:")
    print(allocated_df.groupby(['ab_group', 'segment']).size().unstack())