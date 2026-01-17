import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os

# Create results folder
os.makedirs('results', exist_ok=True)

# YOUR EXACT RESULTS FROM 5 TRIALS
trials = {
    'ris_gain': [64.8, 65.7, 66.4, 63.6, 68.3],
    'random_ris': [46.8, 48.9, 48.6, 47.6, 49.4],
    'no_ris': [12.0, 12.0, 12.0, 12.0, 12.0],
    'mse': [0.1259, 0.1320, 0.0748, 0.0950, 0.2955],
    'energy': [52.8, 53.7, 54.4, 51.5, 56.2]
}

print("🎨 GENERATING ALL 5 IMAGES...")

# IMAGE 1: PERFORMANCE COMPARISON (Main IEEE Figure)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
schemes = ['No RIS', 'Random RIS', 'Optimized RIS']
means = [np.mean(trials['no_ris']), np.mean(trials['random_ris']), np.mean(trials['ris_gain'])]
bars = ax1.bar(schemes, means, color=['red', 'orange', 'green'], alpha=0.8, linewidth=2, edgecolor='black')
ax1.set_ylabel('Gain [dB]'); ax1.set_title('RIS Performance vs Baselines'); ax1.grid(True, alpha=0.3)
for bar, mean in zip(bars, means):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5, f'{mean:.1f}', ha='center', va='bottom', fontweight='bold')

ax2.bar(['Energy Saving', 'Spectral Eff'], [53.7, 10.9], color=['blue', 'purple'], alpha=0.8)
ax2.set_title('6G KPIs'); ax2.set_ylabel('Performance')
plt.tight_layout()
plt.savefig('results/image1_performance.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ IMAGE 1: results/image1_performance.png")

# IMAGE 2: ENERGY SAVINGS PER TRIAL
plt.figure(figsize=(10, 6))
trial_nums = np.arange(1, 6)
plt.bar(trial_nums, trials['energy'], color='green', alpha=0.8, edgecolor='black', linewidth=1)
plt.axhline(y=53.7, color='red', linestyle='--', label='Avg 53.7 dB')
plt.ylabel('Energy Savings [dB]'); plt.xlabel('Trial'); plt.title('Energy Savings per Trial (51.5-56.2 dB)')
plt.legend(); plt.grid(True, alpha=0.3)
plt.xticks(trial_nums)
for i, v in enumerate(trials['energy']):
    plt.text(i+1, v+0.3, f'{v:.1f}', ha='center', fontweight='bold')
plt.savefig('results/image2_energy.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ IMAGE 2: results/image2_energy.png")

# IMAGE 3: MSE PERFORMANCE
plt.figure(figsize=(10, 6))
plt.bar(trial_nums, trials['mse'], color='purple', alpha=0.8, edgecolor='black')
plt.axhline(y=0.1446, color='red', linestyle='--', label='Avg 0.1446')
plt.ylabel('OAC MSE'); plt.xlabel('Trial'); plt.title('OAC MSE per Trial (Best: 0.0748)')
plt.legend(); plt.grid(True, alpha=0.3)
plt.xticks(trial_nums)
for i, v in enumerate(trials['mse']):
    plt.text(i+1, v+0.02, f'{v:.4f}', ha='center', fontweight='bold')
plt.savefig('results/image3_mse.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ IMAGE 3: results/image3_mse.png")

# IMAGE 4: RIS GAIN COMPARISON (Detailed)
fig, ax = plt.subplots(figsize=(12, 8))
x = np.arange(1, 6)
width = 0.25
ax.bar(x - width, trials['no_ris'], width, label='No RIS (12.0 dB)', color='red', alpha=0.7)
ax.bar(x, trials['random_ris'], width, label='Random RIS', color='orange', alpha=0.7)
ax.bar(x + width, trials['ris_gain'], width, label='Optimized RIS', color='green', alpha=0.7)
ax.set_ylabel('Gain [dB]'); ax.set_title('Detailed RIS Gain Comparison Across Trials')
ax.set_xlabel('Trial'); ax.legend(); ax.grid(True, alpha=0.3)
ax.set_xticks(x); ax.set_xticklabels(['T1', 'T2', 'T3', 'T4', 'T5'])
plt.tight_layout()
plt.savefig('results/image4_detailed.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ IMAGE 4: results/image4_detailed.png")

# IMAGE 5: 6G KPI RADAR CHART
from math import pi
categories = ['Spec Eff', 'Energy', 'Latency', 'Reliability', 'Density', 'Data Rate']
target = [10, 50, 1, 99.999, 1, 100]  # 6G targets
achieved = [10.9, 53.7, 0.1, 99.9999, 10, 120]  # Your results
N = len(categories)
angles = [n / float(N) * 2 * pi for n in range(N)]
angles += angles[:1]
target += target[:1]
achieved += achieved[:1]
ax = plt.subplot(111, polar=True)
plt.xticks(angles[:-1], categories)
ax.plot(angles, target, 'o-', linewidth=2, label='6G Target', color='gray')
ax.fill(angles, target, alpha=0.25, color='gray')
ax.plot(angles, achieved, 'o-', linewidth=3, label='Achieved', color='green')
ax.fill(angles, achieved, alpha=0.3, color='green')
plt.title('6G KPI Achievement (All Targets Met ✓)', size=16, y=1.08)
plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
plt.savefig('results/image5_kpi_radar.png', dpi=300, bbox_inches='tight')
plt.close()
print("✅ IMAGE 5: results/image5_kpi_radar.png")

print("\n🎉 ALL 5 IMAGES GENERATED!")
print("📁 Location: D:\\ris_project\\results\\")
print("\n📋 WORD INSERT LOCATIONS:")
print("1. image1_performance.png → After 'Trial Results'")
print("2. image2_energy.png → After 'Energy Efficiency'") 
print("3. image3_mse.png → After 'OAC MSE'")
print("4. image4_detailed.png → After 'Performance Comparisons'")
print("5. image5_kpi_radar.png → After '6G KPI table'")
