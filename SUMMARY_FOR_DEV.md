> **AI-written (Claude). Not for ISEF submission: Dev writes all submitted text.**

# The project in plain words (updated 2026-12-05)

## The problem
TiNb₂O₇ is a promising battery anode: it charges fast and safely. But it barely conducts electricity: it is an electrical insulator.
Electrons have to get in and out for the battery to work, so this slows it down.

## The idea
Swap a few titanium atoms for tantalum. Tantalum carries one more electron than titanium, so each swap adds one spare electron that can carry current.

## What we found (by simulating the atoms on this computer)
1. **Tantalum is the only one of four candidates that works.** With tungsten, molybdenum or extra niobium, the spare electron stays stuck on the dopant atom.
   With tantalum it moves into the crystal and is free to carry current.
2. **The freed electron moves just as easily as in plain TiNb₂O₇.** Tantalum does not slow it down or hold onto it.
3. **The catch:** when the material is made by heating in air, some titanium atoms go missing, and each gap eats four of the spare electrons.
   We calculated how many survive. In air, a few percent survive. In argon gas, many more. In hydrogen, all of them.
4. **Even so, tantalum wins by a huge margin.** Made the same way, tantalum-doped TiNb₂O₇ conducts roughly a thousand to a million times better than plain.
   This holds even when every uncertain assumption is pushed to its worst case.
5. **A little is enough.** Because the gaps eat electrons, adding more tantalum helps less and less, while each extra bit costs a little battery capacity.
   The sweet spot is about 1–2 % of the titanium replaced. That costs less than 2 % of capacity.
6. **It helps charging speed, within limits.** With tantalum, electrons are no longer the slow part. Lithium ions become the limit,
   so charging gets faster at the start (somewhere between 1.5× and a few hundred times, depending on lab data), not a million times faster.

## Why the furnace matters (the short version)
"Does Ta work better?" has two parts:
1. **Does Ta give the material free electrons?** Yes. That was the first set of simulations.
2. **Do those electrons survive when someone actually makes the material?** TiNb₂O₇ is always made by heating powders in a furnace. During that heating,
   titanium atoms can go missing, and each gap eats four of Ta's electrons. If they ate all of them, Ta would do nothing in real life.
   So we had to simulate that too. Answer: some get eaten, but plenty survive, and Ta still wins by a thousand to a million times.

The simulation running now is about **plain** TiNb₂O₇ in the furnace (how easily it loses oxygen), so the "Ta vs plain" comparison is fair on both sides.
It only matters for one special case (heating in hydrogen gas). The main answer, that Ta works much better, is already settled.

## Does real-world data agree?
Yes, in three independent ways:
- Plain TiNb₂O₇ given extra electrons in other ways conducts at about the level we predict (Griffith 2019).
- Plain TiNb₂O₇ treated with hydrogen conducts at a level that fits our electron-mobility estimate, which, if anything, is too cautious (Voskanyan 2022).
- A 2025 lab study measured that tantalum doping improves the conductivity of TiNb₂O₇ (Dong 2025).

## The recipe we predict works best
Replace titanium (not niobium) with tantalum, at about 1–2 %. Heat it hot (the usual 1200–1350 °C) and let it cool in argon, or cool it quickly.
The missing-titanium gaps that eat electrons mostly form while the material is hot and cooling slowly in air, so this keeps most of tantalum's electrons.
The exact powder amounts and steps are in SYNTHESIS_RECIPE.md.

## What's still running
One last simulation: the fine-tuned version of how easily plain TiNb₂O₇ loses oxygen (the rough version is done and already fits real data). That settles how plain TiNb₂O₇ behaves in hydrogen, where it starts to conduct on its own.
The air and argon conclusions above no longer depend on it.

## Honest limits
These are computer predictions, not lab measurements. The model simplifies some things (one crystal arrangement, a medium-size simulation box).
WEAK_POINTS.md lists every objection we could think of, with our answer to each.
