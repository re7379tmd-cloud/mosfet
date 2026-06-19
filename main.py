import numpy as np
import matplotlib.pyplot as plt

vgs = np.linspace(0, 5, 100)  # Gate-source voltage range
vth = 1.0  # Threshold voltage

id_current = np.where(vgs > vth, (vgs - vth) ** 2, 0)  # Drain current using the quadratic model

plt.plot(vgs, id_current)
plt.xlabel('Gate-Source Voltage (V)')
plt.ylabel('Drain Current (A)')
plt.title('MOSFET Id-Vgs Characteristics')
plt.grid(True)
plt.show()
