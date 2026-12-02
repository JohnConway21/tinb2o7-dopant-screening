# Step C runner (90-atom Ta on Ti): seeded polaron relax on Nb9 (same copy as Ta). seed39 is run only after seed9 is checked.
# Same battery/restart handling as ta_ti_sc.py (reuses its run()). One pw.x at a time.
import sys, ta_ti_sc as T
site = sys.argv[1] if len(sys.argv) > 1 else "9"
name = f"relax_TaTi_e_sc_seed{site}"
def build(): raise SystemExit(f"{name}.in missing: build it with ta_ti_c.py first")
T.run(name, build); T.log(f"TATI C seed{site} COMPLETE")
