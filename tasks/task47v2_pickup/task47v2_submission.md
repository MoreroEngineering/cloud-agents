# Task 47 slot (v2 pickup), picture task: temperature rise in a heated tube with a bypass

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Nuclear Engineering. The picture is a heated coolant tube with a bypass, and the answer is a coolant temperature rise.

## Prompt

The picture shows a heated tube and a bypass tube between the same two headers. The inlet volume flow is $1.70 \times 10^{-4}\ \text{m}^{3}\,\text{s}^{-1}$. The fluid density is $998\ \text{kg}\,\text{m}^{-3}$ and the specific heat is $4180\ \text{J}\,\text{kg}^{-1}\,\text{K}^{-1}$. The heater adds $800\ \text{W}$ to the fluid in the heated tube. The bypass tube has no heater. Both tubes have the same length, the same pressure drop, and the same fluid. The flow in both tubes is laminar. What is the temperature rise of the fluid that leaves the heated tube?

The answer should be expressed in $\text{K}$. Report your final answer as a 3 significant figure number without units. Any intermediate calculations should be carried out to 6 significant figures. All unstated fundamental physical constants should be used to 4 significant figures.

## Answer type

Decimal.

## Final Answer field

```
$1.20$
```

## Image description

The picture shows two tubes between two headers. A note says that the dimensions are in $\text{mm}$.

The lower rectangle is labelled $\text{Inlet header}$. An arrow inside that header points to the right. The label under the left end of the header reads $\text{Inlet}$.

The upper rectangle is labelled $\text{Outlet header}$. An arrow inside that header points to the right. The label above the right end of the header reads $\text{Outlet}$.

The left tube runs from the inlet header up to the outlet header. The label to the left of that tube reads $\text{Heated tube}$. A sleeve sits on the middle of that tube. The label inside the sleeve reads $\text{Heater}$. A horizontal dimension under the heated tube gives its inside diameter as $12.0$. The extension lines of that dimension drop from the two sides of the heated tube.

The right tube runs from the inlet header up to the outlet header. The label to the right of that tube reads $\text{Bypass tube}$. A horizontal dimension under the bypass tube gives its inside diameter as $6.00$. The extension lines of that dimension drop from the two sides of the bypass tube.

Both tubes open into the inlet header and into the outlet header. The heated tube is the wider tube. The bypass tube is the narrower tube. The heater sleeve is on the heated tube only. The inlet flow enters the inlet header, splits into the two tubes, and leaves through the outlet header.

## Golden solution

Step 1: The picture gives the heated-tube diameter as $d_A = 12.0\ \text{mm} = 0.0120000\ \text{m}$.

Step 2: The bypass diameter is $d_B = 6.00\ \text{mm} = 0.00600000\ \text{m}$.

Step 3: For laminar flow in tubes with the same length and pressure drop, the volume flows follow $\frac{Q_A}{Q_B} = \left(\frac{d_A}{d_B}\right)^{4} = \left(\frac{0.0120000}{0.00600000}\right)^{4} = 16.0000$.

Step 4: The heated tube takes the fraction $\frac{16.0000}{17.0000} = 0.941176$ of the inlet flow.

Step 5: The inlet volume flow is $1.70000 \times 10^{-4}\ \text{m}^{3}\,\text{s}^{-1}$, so $Q_A = 1.70000 \times 10^{-4} \times 0.941176 = 1.60000 \times 10^{-4}\ \text{m}^{3}\,\text{s}^{-1}$.

Step 6: The mass flow in the heated tube is $998.000 \times 1.60000 \times 10^{-4} = 0.159680\ \text{kg}\,\text{s}^{-1}$.

Step 7: Then $\dot{m} c_p = 0.159680 \times 4180.00 = 667.462\ \text{W}\,\text{K}^{-1}$.

Step 8: The temperature rise is $\frac{800.000}{667.462} = 1.19857\ \text{K}$.

Step 9: To 3 significant figures the answer is $1.20$.

Final Answer: $1.20$

## Distractors

```
$1.13$
$1.27$
$1.41$
$1.69$
$2.26$
```

- $1.13$: puts the whole inlet flow through the heated tube.
- $1.27$: splits the flow by the cube of the diameter ratio.
- $1.41$: splits the flow by the tube areas.
- $1.69$: splits the flow by the diameters.
- $2.26$: splits the inlet flow equally between the two tubes.

## Trap answer

$1.41$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the step that splits the flow. The response reads the $12.0\ \text{mm}$ and $6.00\ \text{mm}$ diameters, splits the flow by area, and reports $1.41$.

The prompt says the flow is laminar and the two tubes have the same pressure drop. In that case the wider tube takes a larger share than its area alone would give. The area split leaves too little flow in the heated tube.

The temperature rise with the laminar split is $1.20\ \text{K}$. The area split makes the rise about $18\%$ high.

## Fairness check

The prompt states the inlet flow, the density, the specific heat, the heater power, laminar flow, and the same length and pressure drop. The picture shows which tube is heated and gives both diameters. A reader who splits the flow by area gets $1.41$. A reader who uses the laminar tube law reaches $1.20$ by hand. The two values differ by more than $2\%$.

The figure is a plain header-and-tube drawing. Both diameters are written as numbers, and the heater is marked on one tube only.

## Why this does not repeat the registry

The slanted-bore prompt was solved by a blind hand solver. That package is withdrawn, and so are the stepped-hole and tilted-detector prompts. Those three were point-source solid-angle problems.

This item asks for a temperature rise after a laminar flow split. The miss is splitting the flow by area, not a solid angle, not a stability check, and not a saturation timing.

## Notes (not for the form)

- The blind solver answered the slanted-bore prompt with $3.95$. That prompt is dead.
- `verify_task47v2.py` checks the laminar split and the 3 significant figure values.
- No clean solver CLI is installed on this VM, so this prompt still needs the external blind check.
