import numpy as np
from channels import RIS_Channels

sim = RIS_Channels()
sim.generate_channels()
sim.optimize_ris()
gain_opt, gain_direct = sim.evaluate_gains()
print(f"RIS Gain: {20*np.log10(gain_opt/gain_direct):.1f} dB")

# Test OAC
sim.test_oac()
