# Does Ta remove the electronic bottleneck for Li uptake? (2026-12-05, Claude). Order-of-magnitude argument.
# Li insertion into a particle needs Li+ and e- to move together (ambipolar): sigma_amb = sigma_e*sigma_i/(sigma_e+sigma_i), D_chem ~ sigma_amb.
# sigma_i = c q D / (kT/q) (Nernst-Einstein). D_Li (room T, GITT) 1e-13 - 1e-11 cm2/s (TNO/C composites, single crystals; refs in RESULTS).
# c: 0.1-0.5 Li per f.u. early in lithiation (7.32e21 f.u./cm3). sigma_e: pristine 1e-9; Ta 1 % air-made 6e-4 (median), worst 6e-6 S/cm.
# Caveat: GITT D already contains some electronic limitation; lithiation itself self-dopes TNO (Griffith 2019), so this applies to the
# insulating start of lithiation / end of delithiation, which is exactly where fast charging stalls.
import itertools
kT = 0.025693; q = 1.602e-19
for D, cfu in itertools.product((1e-13, 1e-12, 1e-11), (0.1, 0.5)):
    si = cfu * 7.32e21 * q * D / kT
    amb = lambda se: se * si / (se + si)
    print(f"D {D:.0e} cm2/s, c {cfu} Li/f.u.: sigma_i {si:.1e} | ambipolar pristine {amb(1e-9):.1e}, Ta worst {amb(6e-6):.1e}, Ta median {amb(6e-4):.1e}"
          f"  -> speed-up x{amb(6e-6)/amb(1e-9):.0f} (worst) to x{amb(6e-4)/amb(1e-9):.0f}")
