# Donor screen (2026-11-29). Native arm64 QE 7.6, 30-atom cell, one pw.x at a time. Neutral, unrelaxed, spin-polarized.
# Question: if a higher-valent dopant replaces Ti (atom 1), do its extra electrons sit on the dopant (deep) or on host Nb/Ti (shallow)?
# RULE (fixed before any result): dopant share = |m_d(dopant)| / sum|m_d| over all metals (m_d = Tr[ns] up-down).
#   share < 0.25 -> shallow (pass); 0.25-0.5 unclear; > 0.5 deep (fail). Report all. Rank by share.
# LIMITS: 1 in 3 Ti replaced, fixed atoms, 30-atom cell (too small for polarons), ecutrho 240 (W pseudo suggests 475).
# CHANGE 2026-11-30: screen_W_Ti at ecutrho 240 diverged (accuracy ~1e3 Ry, |m| up to 400; kept as *.diverged). W pseudo suggests 475.
#   Both W runs now use ecutrho 480 (names *_rho480); nothing else changed. Rule unchanged.
# Passing is necessary, not sufficient; it is not a conductivity or trapping-energy result.
import os, re, subprocess, sys, time, datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = "/Users/devb/miniforge3/envs/isef_arm/bin"
def log(m): open("screen.log", "a").write(f"{datetime.datetime.now():%a %b %d %H:%M:%S} {m}\n")
BASE = open("scf_pristine_neutral_k3.in").read()
REF = -3431.47210776   # pristine k3, QE 7.5 (osx-64)
def base(prefix): return BASE.replace("prefix = 'pristine_neutral_k3'", f"prefix = '{prefix}'").replace("outdir = './tmp'", "outdir = './tmp_screen'")
# name: element label, mass, pseudo, Hubbard manifold, U (Mo 4.38 as in project; W 6.2 = Materials Project value; 3.1 = sensitivity)
D = {"Nb_Ti":     ("NbD", "92.9064", "Nb.pbe-spn-kjpaw_psl.1.0.0.UPF", "4d", 5.2),
     "Ta_Ti":     ("Ta", "180.9479", "Ta.pbe-spn-kjpaw_psl.1.0.0.UPF", "5d", 3.1),
     "Mo_Ti":     ("Mo", "95.95",    "Mo.pbe-spn-kjpaw_psl.1.0.0.UPF", "4d", 4.38),
     "W_Ti_rho480":     ("W",  "183.84",   "W.pbe-spn-kjpaw_psl.1.0.0.UPF",  "5d", 6.2),
     "W_Ti_U31_rho480": ("W",  "183.84",   "W.pbe-spn-kjpaw_psl.1.0.0.UPF",  "5d", 3.1),
     "Ta_Ti_U52":    ("Ta", "180.9479", "Ta.pbe-spn-kjpaw_psl.1.0.0.UPF", "5d", 5.2),   # robustness checks, plan in RESULTS.md
     "Ta_Ti_rho480": ("Ta", "180.9479", "Ta.pbe-spn-kjpaw_psl.1.0.0.UPF", "5d", 3.1),
     "Ta_Ti_seedTa": ("Ta", "180.9479", "Ta.pbe-spn-kjpaw_psl.1.0.0.UPF", "5d", 3.1)}
def build(n):
    el, mass, pp, man, U = D[n]; s = base("screen_" + n)
    s = s.replace("ntyp = 3,", "ntyp = 4,\n  nspin = 2,\n  starting_magnetization(1) = 0.1,\n  starting_magnetization(3) = 0.1,\n  starting_magnetization(4) = 0.1,")
    s = s.replace("conv_thr = 1.0d-8", "conv_thr = 1.0d-6")
    s = s.replace("  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n", f"  Ti  47.8670 Ti.pbe-spn-kjpaw_psl.1.0.0.UPF\n  {el} {mass} {pp}\n")
    s = s.replace("U Nb-4d 5.2\n", f"U Nb-4d 5.2\nU {el}-{man} {U}\n")
    if "seedTa" in n: s = s.replace("starting_magnetization(4) = 0.1", "starting_magnetization(4) = 1.0"); assert "(4) = 1.0" in s
    if "rho480" in n:
        assert "ecutrho = 240" in s; s = s.replace("ecutrho = 240", "ecutrho = 480")
    h, t = s.split("ATOMIC_POSITIONS crystal\n"); assert t.startswith("  Ti "); t = "  " + el + t[len("  Ti"):]
    assert "ntyp = 4" in h and f"U {el}-" in h and "nspin = 2" in h; return h + "ATOMIC_POSITIONS crystal\n" + t
def run(name, text):
    if not os.path.exists(name + ".in"): open(name + ".in", "w").write(text)
    while True:
        o = name + ".out"
        if os.path.exists(o):
            t = open(o, errors="ignore").read()
            if "JOB DONE" in t and "convergence has been achieved" in t: log(f"done {name}"); return t
            if "Program stopped by user request" not in t: log(f"STOP {name}: unfinished or failed, needs a look"); sys.exit(1)
            b = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout   # battery pause
            pc = int(re.search(r"(\d+)%", b).group(1))
            if "Battery Power" in b or pc < 20: time.sleep(60); continue
            k = 1
            while os.path.exists(f"{o}.paused{k}"): k += 1
            os.rename(o, f"{o}.paused{k}")
            pre = re.search(r"prefix = '([^']*)'", open(name + ".in").read()).group(1)
            for p in (pre + ".EXIT", "tmp/" + pre + ".EXIT", "tmp_screen/" + pre + ".EXIT"):
                if os.path.exists(p): os.remove(p)
        log(f"start {name}")
        with open(name + ".in") as i, open(o, "w") as f: subprocess.run([B + "/mpirun", "-np", "4", B + "/pw.x"], stdin=i, stdout=f, stderr=subprocess.STDOUT)
def energy(t): return float(re.findall(r"^!\s+total energy\s+=\s+(-[\d.]+)", t, re.M)[-1])
if __name__ == "__main__":
    if subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0: log("pw.x already running; not starting"); sys.exit(1)
    t = run("bench_native_pristine_k3", base("bench_native_pristine_k3")); d = energy(t) - REF
    w = re.findall(r"PWSCF\s+:.*?([\dhms. ]+)\s+WALL", t); log(f"native check: dE = {d:+.2e} Ry vs QE 7.5; wall {w[-1].strip() if w else '?'} (emulated: 28m43s)")
    if abs(d) > 1e-5: log("STOP native energy differs by more than 1e-5 Ry"); sys.exit(1)
    for n in D: t = run("screen_" + n, build(n)); log(f"screen_{n} E = {energy(t)}")
    log("SCREEN COMPLETE")
