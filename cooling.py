# Cooling model (2026-12-05, Claude): at what temperature do Ti vacancies freeze during furnace cooling, and how many Ta electrons remain?
# Cation diffusion proxy: Nb in rutile, D = 4.7e-7 m2/s exp(-244 kJ/mol/RT) (Sheppard 2007). Linear cooling at rate r from T0.
# Freezing temperature T_f: remaining diffusion length below T, sqrt(integral_T^0 D dt), equals the particle radius R. Below T_f nothing changes.
# Vacancies equilibrate down to T_f; the kept fraction is evaluated at T_f in the cooling gas (dilute model, both corrections bracketed).
import numpy as np, comp_analysis as C
def D(T): return 4.7e-7 * np.exp(-244e3 / (8.314 * T)) * 1e4      # cm2/s
def T_freeze(R_um, rate_K_min, T0=1623):
    Ts = np.arange(T0, 600, -1.0); dt = 60.0 / rate_K_min           # s per K
    tail = np.cumsum((D(Ts) * dt)[::-1])[::-1]                      # integral from T down to 600 K
    L = np.sqrt(tail) * 1e4                                         # um
    i = np.argmax(L < R_um); return Ts[i]
for R in (0.2, 1.0, 5.0):
    for r in (2, 5, 20):
        Tf = T_freeze(R, r)
        out = []
        for lab, p in (("air", 0.21), ("Ar", 1e-5)):
            m = C.mu(Tf, p); lo = C.surviving(C.dE0 + C.POL - C.O2C - 2*m, x=0.01, T=Tf); hi = C.surviving(C.dE0 + C.POL - 2*m, x=0.01, T=Tf)
            out.append(f"{lab} kept {lo:.0e}-{hi:.0e}")
        print(f"particle radius {R} um, cooling {r} K/min: freeze at {Tf-273:.0f} C | " + " | ".join(out))
