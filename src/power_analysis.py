"""
Power Analysis Module
=====================
Calculate required sample sizes and generate power curves for A/B tests.

Key Functions:
--------------
- calculate_sample_size: Determine required sample size per group
- generate_power_curve: Create data for power vs. effect size visualization
- plot_power_curve: Visualize detection probability
"""

import numpy as np
import matplotlib.pyplot as plt
import statsmodels.stats.api as sms
from statsmodels.stats.power import NormalIndPower


def calculate_sample_size(baseline, target_lift, power=0.80, alpha=0.05, verbose=True):
    """
    Calculate required sample size per group for proportions test
    
    Parameters:
    -----------
    baseline : float
        Current/control conversion rate (e.g., 0.03 for 3%)
    target_lift : float
        Minimum detectable effect as relative increase (e.g., 0.20 for 20% lift)
    power : float, default=0.80
        Desired statistical power (probability of detecting effect if it exists)
        Typical values: 0.80 (standard) or 0.90 (conservative)
    alpha : float, default=0.05
        Significance level (Type I error rate / false positive rate)
    verbose : bool, default=True
        Print detailed calculation steps
        
    Returns:
    --------
    required_n : int
        Required sample size per group (multiply by 2 for total)
        
    Example:
    --------
    >>> n = calculate_sample_size(baseline=0.03, target_lift=0.20)
    >>> print(f"Need {n:,} users per group")
    Need 13,887 users per group
    
    Notes:
    ------
    - Uses Normal approximation for proportions (appropriate for large samples)
    - Effect size calculated using Cohen's h
    - Assumes equal sample sizes in both groups (ratio=1.0)
    """
    # Calculate target conversion rate
    target_rate = baseline * (1 + target_lift)
    
    # Calculate effect size (Cohen's h for proportions)
    # h = 2 * arcsin(sqrt(p1)) - 2 * arcsin(sqrt(p2))
    effect_size = abs(sms.proportion_effectsize(baseline, target_rate))
    
    # Calculate required sample size
    analysis = NormalIndPower()
    required_n = analysis.solve_power(
        effect_size=effect_size,
        power=power,
        alpha=alpha,
        ratio=1.0,  # Equal sample sizes
        alternative='two-sided'
    )
    
    # Round up to nearest integer
    required_n = int(np.ceil(required_n))
    
    if verbose:
        print("=" * 70)
        print("POWER ANALYSIS RESULTS")
        print("=" * 70)
        print(f"Baseline Conversion Rate:        {baseline:.2%}")
        print(f"Target Conversion Rate:          {target_rate:.2%}")
        print(f"Minimum Detectable Effect (MDE): {target_lift:.0%} relative lift")
        print(f"Absolute Lift:                   {target_rate - baseline:.2%}")
        print("-" * 70)
        print(f"Effect Size (Cohen's h):         {effect_size:.4f}")
        print(f"Desired Power:                   {power:.0%}")
        print(f"Significance Level (α):          {alpha}")
        print("-" * 70)
        print(f"Required Sample Size (per group): {required_n:,}")
        print(f"Total Sample Size:                {required_n * 2:,}")
        print("=" * 70)
    
    return required_n


def generate_power_curve(baseline, n_per_group, lift_range=(0.05, 0.50), 
                         n_points=50, alpha=0.05):
    """
    Generate power curve data showing detection probability vs. effect size
    
    Parameters:
    -----------
    baseline : float
        Baseline conversion rate
    n_per_group : int
        Fixed sample size per group
    lift_range : tuple, default=(0.05, 0.50)
        Range of lifts to evaluate (min_lift, max_lift)
    n_points : int, default=50
        Number of points to calculate along curve
    alpha : float, default=0.05
        Significance level
        
    Returns:
    --------
    lifts : ndarray
        Array of relative lifts evaluated
    powers : ndarray
        Corresponding detection probabilities (power)
        
    Example:
    --------
    >>> lifts, powers = generate_power_curve(baseline=0.03, n_per_group=13887)
    >>> plt.plot(lifts * 100, powers)
    >>> plt.xlabel('Relative Lift (%)')
    >>> plt.ylabel('Power (Detection Probability)')
    >>> plt.show()
    """
    # Generate range of lifts to evaluate
    lifts = np.linspace(lift_range[0], lift_range[1], n_points)
    powers = []
    
    analysis = NormalIndPower()
    
    for lift in lifts:
        # Calculate target rate for this lift
        target_rate = baseline * (1 + lift)
        
        # Calculate effect size
        effect_size = sms.proportion_effectsize(baseline, target_rate)
        
        # Calculate power for given sample size
        power = analysis.solve_power(
            effect_size=effect_size,
            nobs1=n_per_group,
            alpha=alpha,
            ratio=1.0,
            alternative='two-sided'
        )
        
        # Cap at 1.0 (power can't exceed 100%)
        powers.append(min(power, 1.0))
    
    return lifts, np.array(powers)


def plot_sample_size_sensitivity(baseline, target_lift_range=(0.10, 0.40), 
                                  power=0.80, alpha=0.05, save_path=None):
    """
    Plot how required sample size changes with different target lifts
    
    Shows trade-off: detecting smaller effects requires more data
    
    Parameters:
    -----------
    baseline : float
        Baseline conversion rate
    target_lift_range : tuple, default=(0.10, 0.40)
        Range of lifts to evaluate
    power : float, default=0.80
        Desired power
    alpha : float, default=0.05
        Significance level
    save_path : str, optional
        If provided, save figure to this path
        
    Returns:
    --------
    fig : matplotlib.figure.Figure
        Figure object
    """
    lifts = np.linspace(target_lift_range[0], target_lift_range[1], 30)
    sample_sizes = []
    
    analysis = NormalIndPower()
    
    for lift in lifts:
        target_rate = baseline * (1 + lift)
        effect_size = sms.proportion_effectsize(baseline, target_rate)
        n = analysis.solve_power(effect_size, power=power, alpha=alpha, ratio=1.0)
        sample_sizes.append(int(np.ceil(n)))
    
    # Create plot
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(lifts * 100, sample_sizes, linewidth=2.5, color='#1976D2', marker='o')
    ax.fill_between(lifts * 100, 0, sample_sizes, alpha=0.2, color='#1976D2')
    
    # Styling
    ax.set_xlabel('Minimum Detectable Effect (% Relative Lift)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Required Sample Size (per group)', fontsize=12, fontweight='bold')
    ax.set_title('Sample Size vs. Minimum Detectable Effect', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add annotation
    ax.text(0.5, 0.95, 
            f'Baseline: {baseline:.1%} | Power: {power:.0%} | α: {alpha}',
            transform=ax.transAxes, ha='center', va='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
            fontsize=10)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Plot saved to {save_path}")
    
    return fig


# Example usage (only runs if script is executed directly)
if __name__ == "__main__":
    print("\n" + "="*70)
    print("POWER ANALYSIS EXAMPLE")
    print("="*70 + "\n")
    
    # Calculate sample size for 20% lift detection
    n_required = calculate_sample_size(
        baseline=0.03,
        target_lift=0.20,
        power=0.80,
        alpha=0.05
    )
    
    print("\n" + "="*70)
    print("GENERATING SAMPLE SIZE SENSITIVITY CURVE")
    print("="*70 + "\n")
    
    # Create sensitivity plot
    fig = plot_sample_size_sensitivity(
        baseline=0.03,
        target_lift_range=(0.10, 0.40),
        save_path='outputs/sample_size_sensitivity.png'
    )
    plt.show()