import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_test_results(results, output_path='outputs/experiment_results.png'):
    """
    Creates a bar chart comparing Control vs Treatment conversion rates.
    """
    # 1. Prepare Data
    plot_data = pd.DataFrame({
        'Group': ['Control', 'Treatment'],
        'Conversion Rate': [results['control_rate'], results['treatment_rate']],
        'Lower CI': [results['control_ci'][0], results['treatment_ci'][0]],
        'Upper CI': [results['control_ci'][1], results['treatment_ci'][1]]
    })
    
    # 2. Calculate Error Bars (Distance from rate to CI)
    plot_data['Error'] = plot_data['Upper CI'] - plot_data['Conversion Rate']

    # 3. Plot
    plt.figure(figsize=(10, 6))
    sns.set_style("whitegrid")
    
    barplot = sns.barplot(
        x='Group', 
        y='Conversion Rate', 
        data=plot_data, 
        palette=['#95a5a6', '#2ecc71'] # Gray for Control, Green for Treatment
    )
    
    # Add Error Bars (Confidence Intervals)
    plt.errorbar(
        x=[0, 1], 
        y=plot_data['Conversion Rate'], 
        yerr=plot_data['Error'], 
        fmt='none', 
        c='black', 
        capsize=10
    )

    # 4. Styling
    plt.title('A/B Test Results: Conversion Rate Comparison', fontsize=15, fontweight='bold')
    plt.ylabel('Conversion Rate (%)', fontsize=12)
    plt.ylim(0, max(plot_data['Upper CI']) * 1.2) # Give some space at the top
    
    # Add labels on top of bars
    for i, rate in enumerate(plot_data['Conversion Rate']):
        plt.text(i, rate + 0.002, f'{rate:.2%}', ha='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig(output_path)
    print(f"✅ Plot saved to {output_path}")
    return plt