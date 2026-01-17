import numpy as np
import matplotlib.pyplot as plt
from channels import RIS_Channels

sim = RIS_Channels()
sim.generate_channels()
sim.optimize_ris()
gain_ris, gain_direct = sim.evaluate_gains()
sim.test_oac()

# Professional plot for your paper
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

ax1.bar(['No RIS', 'RIS Optimized'], [gain_direct, gain_ris], 
        color=['red', 'green'], alpha=0.7)
ax1.set_ylabel('Channel Gain')
ax1.set_title('RIS Performance Improvement')
ax1.ticklabel_format(style='scientific', axis='y')

power_ris = 1.0 / (gain_ris/gain_direct)
ax2.bar(['Baseline', 'RIS-OAC'], [1.0, power_ris], 
        color=['orange', 'blue'], alpha=0.7)
ax2.set_ylabel('Normalized Transmit Power (log)')
ax2.set_title('Energy Efficiency Gain')
ax2.set_yscale('log')

plt.tight_layout()
plt.savefig('results/project_results.png', dpi=300, bbox_inches='tight')
plt.show()
print(f"📊 SAVED: results/project_results.png")
print(f"🎯 RIS Gain: {20*np.log10(gain_ris/gain_direct):.1f} dB")
print(f"⚡ Energy Savings: {20*np.log10(1.0/power_ris):.1f} dB")
