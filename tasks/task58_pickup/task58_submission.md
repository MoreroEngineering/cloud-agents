# Task 58 submission

## Subdomain

Fluid mechanics. Siphon flow with a cavitation limit at the crest.

## Prompt

A siphon is already running and emptying an open upper tank into an open lower tank. Both tanks are open to the air. The pipe is 50.0 mm in diameter, stays full of water, and has no friction loss and no minor losses.

Use one elevation datum for every height below.

- Upper tank free surface: 3.20 m
- Highest point of the pipe (the crest): 12.60 m
- Lower tank free surface: 1.70 m
- Pipe exit, which sits under the lower tank free surface: 0.850 m

Water density is 998 kg/m^3. Air pressure is 101.3 kPa. Water vapor pressure is 2.34 kPa. Take g = 9.81 m/s^2.

Find the volume flow rate through the siphon in litres per second.

Give the answer as a number with three significant figures. Do not include units.

## Answer

7.32

## Trap answer

10.7

That is the flow from the free-surface head alone, H = 3.20 - 1.70 = 1.50 m, with no crest check.

A second clean miss is 13.3, from using the submerged exit at 0.850 m as the downstream head.

## New error type

Crest cap ignored after a free-surface siphon head.

The two stated details interact. The lower tank free surface sets a candidate speed of 5.42494 m/s. The crest height sets a vapor-pressure cap of 3.72675 m/s. A single-step reading uses the free-surface drop, gets 10.7 L/s, and never asks whether that speed would drive the crest pressure below vapor pressure. At that candidate speed the crest pressure would be -5415 Pa absolute, which is below 2340 Pa, so the candidate is impossible. The crest cap binds, and the true rate is 7.32 L/s.

The lower tank level still matters. It is what makes the free-surface candidate faster than the crest cap. If that level were high enough, the free-surface speed would be the one that runs. The exit being submerged is a separate stated fact, so a solver also has to keep the lower free surface, not the pipe exit, as the downstream head.

## Fairness check

Every height, the diameter, density, air pressure, vapor pressure, and g are given. The pipe is stated to be full, frictionless, and already running. Both tanks are stated to be open. The exit is stated to lie under the lower free surface. No figure is needed. The arithmetic is a pair of Bernoulli evaluations, a comparison, and Q = V A. A person can do it by hand. The crest pressure at the free-surface speed is negative absolute, so the cap is not a close call. Rounding to three significant figures is stable with the stated g = 9.81 m/s^2.

## Why this does not repeat the registry

The checkout for this pickup had no Hurricane error-type registry, no diversity file, and no earlier Task 58 notes. Those files were searched for in the repo and were not present.

This item does not reuse the failed Task 58 cage package. It does not reuse the lathe-disc tailstock drill. It is not a one-clue layout trap. It is not core saturation timing. It is not in the stability family. The miss is a two-detail fluids interaction: free-surface siphon head against a crest vapor-pressure cap, with a submerged discharge that must not be swapped in for the lower free surface.
