import numpy as np
import matplotlib.pyplot as plt
from channels import RIS_Channels

print("🔬 RIS-OAC-FL Simulation Results")
print("="*50)

results = []
for trial in range(10):  # 10 Monte-Carlo runs
    sim = RIS_Channels()
    sim.generate_channels()
    sim.optimize_ris()
    gain_ris, gain_direct = sim.evaluate_gains()
    sim.test_oac()
    
    db_gain = 20*np.log10(gain_ris/gain_direct)
    results.append(db_gain)
    print(f"Trial {trial+1}: {db_gain:.1f} dB")

print(f"\n📈 Average RIS Gain: {np.mean(results):.1f} ± {np.std(results):.1f} dB")
print("✅ PROJECT COMPLETE - Ready for 6G paper submission!")
