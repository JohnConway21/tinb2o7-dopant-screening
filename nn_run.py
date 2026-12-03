# Nearest-neighbour binding screen: SCF with identical 0.10 A O push on Nb5 (3.3 A from Ta) then Nb35 (6.3 A). Log: ta_ti.log
import ta_ti_sc as T
def nob(): raise SystemExit("input missing")
for k in (5, 35): T.run(f"scf_TaTi_e_sc_nn{k}", nob); T.log(f"NN scf {k} COMPLETE")
