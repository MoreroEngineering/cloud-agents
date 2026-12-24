# Task 56 submission, text only, tilted search coil beside a long wire

Lane: 34539 Text, Task 56.
Answer type: Decimal.
Subdomain: Electrical Engineering, Electromagnetics.
Second choice: Electrical Engineering, Electronics and Circuit Design.
Final answer field: `$146$`
Error type of the failing response: Conceptual or reasoning error.

## Prompt

A long straight wire carries $100\ \text{A}$. A flat rectangular search coil of $100$ turns sits beside it. The coil is $50.0\ \text{mm}$ long in the direction of the wire and $64.0\ \text{mm}$ wide. The side nearest the wire is held parallel to the wire, $16.0\ \text{mm}$ from the wire axis. The coil is then swung $80.0^\circ$ about that near side, so the far side leaves the plane that contains the wire and the near side. The wire is long enough that end effects can be left out. What is the flux linkage of the coil?

The answer should be expressed in $\mu\text{Wb}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Final answer

$146$

## Trap answer

$161$

The flat search-coil formula puts the far side at $16.0 + 64.0 = 80.0\ \text{mm}$ from the wire and uses

$$
\lambda = N\frac{\mu_0 I L}{2\pi}\ln\frac{a+b}{a}
$$

That gives $160.944\ \mu\text{Wb}$, which is $161$ to 3 significant figures.

## New error type

The coil width is used as a radial span after the coil has been swung out of the plane of the wire.

The textbook picture is a flat coil whose near and far sides both lie in the plane that holds the wire. In that picture the far side really is $a+b$ from the wire, and the log formula is right. Here the near side stays put and the coil is swung $80.0^\circ$ about that side. The far side moves on a circle of radius $64.0\ \text{mm}$ about the near side, so its distance from the wire falls to $68.6\ \text{mm}$. The flux still follows the same log, but the far distance in the log is that swung distance, not the flat width.

This is a spatial reading of the setup. The numbers that invite the flat formula are all present. The swing is stated in the same plain way as the other sizes. Nothing in the wording says to keep the flat formula.

## Distractors

$161$
Flat width taken as the radial span. This is the trap answer.

$153$
Centre field times area. $B_n$ at the middle of the tilted coil, times the coil area and the turn count, gives $152.682\ \mu\text{Wb}$.

$137$
Law of cosines with the swing angle used as the interior angle, so the far side is put at $63.2\ \text{mm}$.

$72.8$
The right linkage with half the turns, as if only one side of the coil counted.

$400$
Near-side field times the coil area, with the field taken as uniform.

## Failure justification

The response uses the flat search-coil result. It takes the far side to be $80.0\ \text{mm}$ from the wire, computes $\ln(80.0/16.0)$, and reports $161\ \mu\text{Wb}$. The current, the length, the turn count and the log form can all be right. The wrong piece is the far-side distance.

The coil is swung $80.0^\circ$ about the near side, so the far side is $68.6122\ \text{mm}$ from the wire axis, not $80.0\ \text{mm}$. With that distance the linkage is $145.588\ \mu\text{Wb}$, which is $146$ to 3 significant figures. A surface integral of the wire field over the tilted rectangle gives the same value. The miss is the 3D placement of the far side, not a slip in the arithmetic.

## Fairness check

Every size needed for the swung distance is in the prompt: the near-side gap, the coil width, and the swing about the near side. The wire is stated to be long, so the field is the usual field of a straight wire. End effects are set aside in the prompt.

The question asks for flux linkage, not for a named formula. A solver who draws the triangle gets $\rho$ from the law of cosines and then uses the same log that the flat case uses. No table and no hidden part are needed. The only unstated constant is $\mu_0$.

The flat answer $161$ and the key $146$ differ by about $10$ percent, so 3 significant figures separate them cleanly. The other distractors are distinct as well. Using $\mu_0 = 1.257 \times 10^{-6}\ \text{H/m}$ gives $145.630\ \mu\text{Wb}$, which is still $146$. The same 4 significant figure constant leaves the five distractors on the same 3 significant figure values.

The prompt does not say "radial", "do not use the flat formula", or "law of cosines". Those sentences would hand over the method. The geometry is enough on its own.

## Why this does not repeat the registry

The local Hurricane registry file was not in the cloud checkout. The used and banned types were taken from the Task 56 notes, the Task 51 keep-off list, the picture claims log, and the Task 46 to Task 58 notes on OneDrive.

This item does not use core saturation timing or the stability family. It does not use current sharing, summed step responses, a missed field effect, added mass, ion migration, cycle pairing, a start value held through a stroke, a lumped surge model, mirror walls, shell edge bending, or the washer-cage lever arm.

The cage trap was also spatial, but the miss there was a welded joint rolling a ring. Here the joint is not the issue. The miss is taking a swung coil width as if it were still a radial span in the plane of the wire. The device, the field, and the wrong distance are new.

## Golden solution

See `task56_solution.md`. The check script is `verify_task56.py`.

## Notes, not for the form

The previous Task 56 text packages, body diode, lap joint and rectenna, were solved on the platform. The last local note was to leave one-line specialist traps and use a spatial setup. This package follows that note.

The registry memory file named in the 22 Dec dispatcher prompt was not synced into this environment. If a later registry line already claims "swung width taken as a radial span", this type has to be renamed or dropped before the form is filed.
