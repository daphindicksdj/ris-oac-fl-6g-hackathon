import numpy as np
import pandas as pd
from channels import RIS_Channels
import json
from datetime import datetime
import os

os.makedirs('results', exist_ok=True)
results = []

for trial in range(10):
    sim = RIS_Channels()
    sim.generate_channels()
    sim.optimize_ris()
    gain_ris, gain_direct = sim.evaluate_gains()
    
    local_grads = [np.random.randn(sim.N) + 1j*np.random.randn(sim.N) for _ in range(sim.K)]
    true_avg = np.mean(local_grads, axis=0)
    oac_result = sim.oac_aggregate(local_grads)
    mse = np.mean(np.abs(oac_result - true_avg)**2)
    
    db_gain = 20*np.log10(gain_ris/gain_direct)
    results.append(db_gain)
    print(f"Trial {trial+1}: {db_gain:.1f} dB")

# Save CSV
df = pd.DataFrame({'trial': range(1,11), 'ris_gain_db': results})
df.to_csv('results/final_results.csv', index=False)

# Save summary
avg_gain = np.mean(results)
std_gain = np.std(results)
with open('results/paper_results.txt', 'w') as f:
    f.write(f"RIS Gain: {avg_gain:.1f} ± {std_gain:.1f} dB\n")
    f.write("K=10, M=64, N=4\n")

print(f"\n✅ SAVED!")
print(f"Average: {avg_gain:.1f} ± {std_gain:.1f} dB")
print("Files: results/final_results.csv + paper_results.txt")
