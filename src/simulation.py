import pandas as pd
import numpy as np
from src.randomization import create_stratified_split
from src.statistical_tests import perform_z_test
from src.business_logic import calculate_campaign_economics

def run_experiment_simulation(n_customers=50000, true_lift=0.25):
    """
    Simulates a full end-to-end A/B test.
    
    Parameters:
    -----------
    n_customers : int
        Size of the simulated database
    true_lift : float
        The REAL effect of our discount (hidden from the analyzer)
    """
    # 1. Generate Synthetic Data
    np.random.seed(42)
    data = pd.DataFrame({
        'user_id': range(n_customers),
        'segment': np.random.choice(['High', 'Medium', 'Low'], n_customers, p=[0.1, 0.3, 0.6]),
        'avg_spend': np.random.normal(120, 30, n_customers)
    })

    # 2. Assign Groups (using our 13,887 sample size)
    sample_size = 13887
    experiment_df = create_stratified_split(data, 'segment', sample_size)
    
    # 3. Simulate Conversions
    # Baseline is 3.0%. Treatment gets (3.0% * (1 + true_lift))
    baseline = 0.03
    treatment_rate = baseline * (1 + true_lift)
    
    def simulate_conversion(row):
        rate = treatment_rate if row['ab_group'] == 'treatment' else baseline
        return np.random.binomial(1, rate)

    experiment_df['converted'] = experiment_df.apply(simulate_conversion, axis=1)

    # 4. Run Analysis
    conversions = experiment_df.groupby('ab_group')['converted'].agg(['sum', 'count'])
    
    results = perform_z_test(
        control_conversions=conversions.loc['control', 'sum'],
        control_size=conversions.loc['control', 'count'],
        treatment_conversions=conversions.loc['treatment', 'sum'],
        treatment_size=conversions.loc['treatment', 'count']
    )
    
    # 5. Financials
    economics = calculate_campaign_economics(
        n_treatment=sample_size,
        lift_rate=results['treatment_rate'] - results['control_rate'],
        avg_order_value=experiment_df['avg_spend'].mean()
    )
    
    return results, economics

if __name__ == "__main__":
    res, econ = run_experiment_simulation()
    print(f"--- SIMULATION COMPLETE ---")
    print(f"Significant: {res['significant']} (p={res['p_value']:.4f})")
    print(f"Observed Lift: {res['relative_lift']:.2%}")
    print(f"Net Profit: ${econ['net_profit']:,.2f}")