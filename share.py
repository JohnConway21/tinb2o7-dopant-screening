# Dopant share for the donor screen (added 2026-12-06, Claude). Rule fixed in screen_donors.py header:
# share = |m_d(dopant)| / sum |m_d| over all metals, m_d = Tr[ns] up - down from the LAST Hubbard occupation block. < 0.25 pass, > 0.5 fail.
import re, sys
def share(out, inp):
    t = open(out, errors="ignore").read().split("=================== HUBBARD OCCUPATIONS ===================")[-1]
    m = {int(a): float(u) - float(d) for a, u, d in re.findall(r"Tr\[ns\(\s*(\d+)\)\] \(up, down, total\) =\s+([\d.]+)\s+([\d.]+)", t)}
    s = open(inp).read().split("\n"); a0 = s.index("ATOMIC_POSITIONS crystal")
    lab = [l.split()[0] for l in s[a0 + 1:a0 + 1 + max(m)]]
    dop = [i for i in m if lab[i - 1] not in ("Ti", "Nb")]
    tot = sum(abs(v) for v in m.values())
    return {lab[i-1] + str(i): round(m[i], 3) for i in m}, sum(abs(m[i]) for i in dop) / tot
if __name__ == "__main__":
    for n in sys.argv[1:]:
        mom, sh = share(n + ".out", n + ".in"); top = sorted(mom.items(), key=lambda kv: -abs(kv[1]))[:5]
        print(f"{n}: dopant share {sh:.3f}  top moments {top}")
