import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, proportion_confint

def perform_z_test(control_conversions, control_size, treatment_conversions, treatment_size, alpha=0.05):
    """
    Performs a Two-Sample Z-Test for Proportions.
    
    Returns:
    --------
    results : dict
        Contains p-value, z-statistic, and confidence intervals.
    """
    count = np.array([treatment_conversions, control_conversions])
    nobs = np.array([treatment_size, control_size])
    
    # 1. Run the Z-Test
    z_stat, p_val = proportions_ztest(count, nobs, alternative='two-sided')
    
    # 2. Calculate Confidence Intervals (95% by default)
    ci_low_con, ci_upp_con = proportion_confint(control_conversions, control_size, alpha=alpha)
    ci_low_treat, ci_upp_treat = proportion_confint(treatment_conversions, treatment_size, alpha=alpha)
    
    # 3. Calculate Lift
    control_rate = control_conversions / control_size
    treatment_rate = treatment_conversions / treatment_size
    relative_lift = (treatment_rate - control_rate) / control_rate
    
    return {
        'z_statistic': z_stat,
        'p_value': p_val,
        'control_rate': control_rate,
        'treatment_rate': treatment_rate,
        'relative_lift': relative_lift,
        'control_ci': (ci_low_con, ci_upp_con),
        'treatment_ci': (ci_low_treat, ci_upp_treat),
        'significant': p_val < alpha
    }

if __name__ == "__main__":
    # Mock result: Let's see if 3.6% is significantly better than 3.0%
    # based on our sample size of 13,887
    n = 13887
    res = perform_z_test(
        control_conversions=417,  # ~3.0%
        control_size=n,
        treatment_conversions=500, # ~3.6% (Our 20% lift target)
        treatment_size=n
    )
    
    print("--- STATISTICAL TEST RESULTS ---")
    print(f"Control Rate:   {res['control_rate']:.2%}")
    print(f"Treatment Rate: {res['treatment_rate']:.2%}")
    print(f"Relative Lift:  {res['relative_lift']:.2%}")
    print(f"P-Value:        {res['p_value']:.4f}")
    print(f"Significant:    {res['significant']}")

def analyze_actual_results(campaign_df, sales_df):
    """
    Joins the mailing list with actual sales to see who converted.
    
    Parameters:
    -----------
    campaign_df : pd.DataFrame (The list we sent to Marketing)
    sales_df : pd.DataFrame (New orders received during the test)
    """
    # 1. Left join to see which users from our test appear in the sales data
    merged = pd.merge(
        campaign_df, 
        sales_df[['customer_id', 'order_id']], 
        on='customer_id', 
        how='left'
    )
    
    # 2. If order_id is NOT null, they converted
    merged['converted'] = merged['order_id'].notnull().astype(int)
    
    # 3. Aggregate totals for the Z-Test
    stats = merged.groupby('ab_group')['converted'].agg(['sum', 'count']).rename(
        columns={'sum': 'conversions', 'count': 'total_users'}
    )
    
    return stats

from statsmodels.stats.proportion import confint_proportions_2indep

def get_lift_confidence_interval(con1, n1, con2, n2):
    # Calculate 95% CI for the difference between treatment and control
    ci_low, ci_upp = confint_proportions_2indep(con2, n2, con1, n1, method='wald')
    
    # Convert absolute difference to relative lift CI
    control_rate = con1 / n1
    rel_ci_low = ci_low / control_rate
    rel_ci_upp = ci_upp / control_rate
    
    return rel_ci_low, rel_ci_upp