# 90-atom Ta on Ti atom 1 (plan in RESULTS.md, 2026-11-30). Steps A and B; C is added once B is checked. One pw.x at a time.
import os, re, subprocess, sys, time, datetime
import pipeline_relaxed_ref as P
import numpy as np
B = "/Users/devb/miniforge3/envs/isef_arm/bin"; LOG = "ta_ti.log"
def log(m): open(LOG, "a").write(f"{datetime.datetime.now():%a %b %d %H:%M:%S} {m}\n")
TA = "  Ta  180.9479 Ta.pbe-spn-kjpaw_psl.1.0.0.UPF\n"
def swap_ta(s):
    h, at, t = P.split_pos(s); lab = [a[0] for a in at]; assert lab[0] == "Ti"; lab[0] = "Ta"
    tit = "  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n"; assert tit in h
    h = h.replace("ntyp = 3,", "ntyp = 4,").replace(tit, tit + TA).replace("U Nb-4d 5.2\n", "U Nb-4d 5.2\nU Ta-5d 3.1\n")
    assert "ntyp = 4" in h and "U Ta-5d 3.1" in h
    f = np.array([[float(x) for x in a[1:4]] for a in at]); return P.join_pos(h, lab, f, t)
def in_A():
    f = P.final_positions("relax_pristine_neutral_sc")[1]
    s = P.neutral_relax_input(f, "TaTi_ion_sc"); s = swap_ta(s)
    s = s.replace("ntyp = 4,", "ntyp = 4,\n  tot_charge = 1,"); assert "tot_charge = 1," in s and "prefix = 'TaTi_ion_sc'" in s; return s
def in_B():
    f = P.final_positions("relax_TaTi_ion_sc")[1]
    s = open("scf_pristine_e_sc_spin_rlx.in").read().replace("prefix = 'pristine_e_sc_spin_rlx'", "prefix = 'TaTi_e_sc'")
    s = swap_ta(s); h, at, t = P.split_pos(s); s = P.join_pos(h, [a[0] for a in at], f, t)
    s = s.replace("  tot_charge = -1,\n", "").replace("  starting_magnetization(3) = 0.1,\n", "  starting_magnetization(3) = 0.1,\n  starting_magnetization(4) = 0.1,\n")
    assert "tot_charge" not in s and "starting_magnetization(4)" in s and "TaTi_e_sc" in s; return s
def ac_ok():
    b = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout
    return "Battery Power" not in b and int(re.search(r"(\d+)%", b).group(1)) >= 12
def run(name, build):
    if not os.path.exists(name + ".in"): open(name + ".in", "w").write(build()); log(f"built {name}.in")
    while True:
        n = P.cur(name); st = P.ok(n)
        if st: log(f"skip {n} (done)"); return
        if st is False:
            t = open(n + ".out", errors="ignore").read()
            if "Program stopped by user request" not in t: log(f"STOP: {n} unfinished or failed, needs a look"); sys.exit(1)
            if not ac_ok(): time.sleep(60); continue
            k = 2
            while os.path.exists(f"{name}_r{k}.in"): k += 1
            s = open(n + ".in").read()
            if "restart_mode" not in s: s = re.sub(r"(calculation = '[a-z]+',)", r"\1\n  restart_mode = 'restart',", s)
            open(f"{name}_r{k}.in", "w").write(s); n = f"{name}_r{k}"
            pre = re.search(r"prefix = '([^']*)'", s).group(1)
            for p in (pre + ".EXIT", "tmp/" + pre + ".EXIT", "tmp_screen/" + pre + ".EXIT"):
                if os.path.exists(p): os.remove(p)
        if subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0: log("pw.x already running; not starting"); sys.exit(1)
        log(f"start {n}")
        with open(n + ".in") as i, open(n + ".out", "w") as o: subprocess.run([B + "/mpirun", "-np", "3", B + "/pw.x"], stdin=i, stdout=o, stderr=subprocess.STDOUT)
        if P.ok(n):
            ex = [l for l in open(n + ".out", errors="ignore") if l.startswith("!")]
            log(f"done {n}: " + (ex[-1].strip() if ex else "accepted (stalled-but-settled, see .accepted)"))   # 2026-12-06: no crash on accepted runs
if __name__ == "__main__":
    run("relax_TaTi_ion_sc", in_A); run("scf_TaTi_e_sc", in_B); log("TATI A+B COMPLETE")
