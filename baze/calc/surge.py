# Netopýr, the 3.3 V branch's surges: is one C_P (47 uF Al polymer, 55 mohm, + 1 uF) before the
# eight petals' LDOs enough when the Báze's other loads share U23's 3.3 V? The largest of them step by
# 0.30 A (the camera) and 0.375 A (the communication module sending; power.py), so 0.1-0.5 A is
# swept. U23's own answer read from TPS63020 SLVS916I fig. 21 (a 1 A step, 0.5 -> 1.5 A,
# VIN 2.4 V): the output moves ~50-60 mV (50 mV/div), settled within the 2 ms/div trace's resolution.
import math
C_U23 = 2*22e-6*0.6          # U23's 2 x 22 uF ceramics, ~60 % left at 3.3 V (DC bias, guessed)
C_P   = 47e-6 + 1e-6         # one C_P
ESR   = 0.055
FIG21 = 0.060                # V per A, from the figure
T_LOOP = 20e-6               # time until U23's loop answers (a 2.4 MHz converter, assumed)
PSRR_LDO = 10**(-75/20)      # TPS7A20 at 20 mA, 10-100 kHz (SBVS338H)
def lc(f, L=33e-6, R=0.82, C=48e-6, esr=ESR):
    w = 2*math.pi*f; zc = complex(esr, -1/(w*C)); return abs(zc/(zc + complex(R, w*L)))
print("a load's step | U23 (fig. 21) | caps alone for 20 us: one C_P at the branch / two | at a petal's 1.8 V (LDO + LC at 10 kHz)")
for dI in (0.1, 0.2, 0.3, 0.5):
    v_fig = dI*FIG21
    v1 = dI*ESR/2 + dI*T_LOOP/(C_U23 + 2*C_P)      # U23's C_P and the branch's C_P in parallel
    v2 = dI*ESR/3 + dI*T_LOOP/(C_U23 + 3*C_P)
    print(f"{dI*1e3:4.0f} mA | {v_fig*1e3:5.1f} mV | {v1*1e3:5.1f} / {v2*1e3:5.1f} mV | "
          f"{max(v_fig,v1)*PSRR_LDO*lc(10e3)*1e6:.2f} uV")
# a ripple in the band: the camera's line rate, VGA at ~90 frames a second (../HARDWARE.md, *The
# camera*): 480 lines x 90 = 43 kHz, ~45 kHz with the blanking (estimated)
f = 45e3; w = 2*math.pi*f
z = abs(1/(1/complex(ESR, -1/(w*47e-6)) + 1/complex(0.002, -1/(w*(C_U23 + 1e-6)))))
for dI in (0.01, 0.05):
    v = dI*z
    print(f"line-rate ripple {dI*1e3:.0f} mA at {f/1e3:.0f} kHz: {v*1e3:.2f} mV on 3.3 V -> "
          f"{v*PSRR_LDO*lc(f)*1e9:.2f} nV at the petal")
