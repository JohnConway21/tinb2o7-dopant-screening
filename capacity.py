# Capacity cost of Ta doping (2026-12-05, Claude). Theoretical gravimetric capacity of Ti(1-x)Ta(x)Nb2O7.
# Pristine: 5 Li per f.u. (Ti4+/3+: 1 e, 2 x Nb5+/3+: 4 e) -> 387.7 mAh/g (standard literature value 387.6).
# Doped: each Ta5+ on a Ti4+ site (i) removes one Ti4+/3+ couple and (ii) its donated electron already fills one d state.
#   Ta5+/4+ assumed inactive in the 1-3 V window (Ta is much harder to reduce than Nb) -> 5 - 2x Li; if active: 5 - x.
# Mass: + x (M_Ta - M_Ti). Faraday 26801 mAh/mol.
M = dict(Ti=47.867, Nb=92.906, Ta=180.948, O=15.999); F = 26801.4
def cap(x, ta_active=False):
    m = (1 - x) * M["Ti"] + x * M["Ta"] + 2 * M["Nb"] + 7 * M["O"]
    return (5 - (x if ta_active else 2 * x)) * F / m, m
c0 = cap(0)[0]
print(f"pristine: {c0:.1f} mAh/g")
for x in (0.01, 0.02, 0.05, 0.10):
    c, m = cap(x); ca = cap(x, True)[0]
    print(f"x = {x:.2f}: M = {m:.1f} g/mol, capacity {c:.1f} mAh/g ({100*(c/c0-1):+.1f} %)  [Ta active: {ca:.1f}, {100*(ca/c0-1):+.1f} %]")

# F on O (added 2026-12-06): TiNb2O(7-y)F(y). Each F donates one electron (pre-fills one d state); no Ti couple removed; mass + y (M_F - M_O).
M_F = 18.998
def cap_F(y):
    m = M["Ti"] + 2 * M["Nb"] + (7 - y) * M["O"] + y * M_F
    return (5 - y) * F / m
if __name__ == "__main__":
    print("\nSame number of donor electrons per f.u., Ta on Ti vs F on O:")
    for x in (0.01, 0.02, 0.05, 0.10):
        print(f"  {x:.2f} e/f.u.: Ta {100*(cap(x)[0]/c0-1):+.2f} %   F {100*(cap_F(x)/c0-1):+.2f} %")
