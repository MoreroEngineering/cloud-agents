# Task 47 slot (v2 pickup), picture task: cycles on a pipeline with one forwarding path

Picture: `task47v2_diagram.png` (made by `make_diagram.py`). Check script: `verify_task47v2.py`.

## Subdomain

Computer Engineering. The answer is the cycle count of a short pipeline sequence.

## Prompt

The picture shows a five-stage pipeline. The only forwarding path is the one drawn. The register file writes in the first half of $\text{WB}$ and reads in the second half of $\text{ID}$. The sequence is

$\text{lw } \$t1, 0(\$t2)$
$\text{add } \$t3, \$t1, \$t4$
$\text{sub } \$t5, \$t3, \$t6$
$\text{lw } \$t7, 4(\$t2)$
$\text{and } \$t8, \$t7, \$t5$
$\text{or } \$t9, \$t8, \$t3$

The first instruction enters $\text{IF}$ in cycle $1$. How many cycles pass until the last instruction finishes $\text{WB}$? Answer with the exact integer.

## Answer type

Integer.

## Final Answer field

```
$19$
```

## Image description

The picture is a five-stage pipeline datapath. The stage names above the datapath are $\text{IF}$, $\text{ID}$, $\text{EX}$, $\text{MEM}$, and $\text{WB}$.

In $\text{IF}$ the block is labelled Instr. memory. Its output goes to the pipeline register labelled $\text{IF/ID}$.

In $\text{ID}$ the block is labelled Register file. Its output goes to the pipeline register labelled $\text{ID/EX}$.

In $\text{EX}$ the block is labelled $\text{ALU}$. Its output goes to the pipeline register labelled $\text{EX/MEM}$.

In $\text{MEM}$ the block is labelled Data memory. Its output goes to the pipeline register labelled $\text{MEM/WB}$.

In $\text{WB}$ the block is labelled Register write.

A path leaves the bottom of the $\text{EX/MEM}$ register, runs down and left, and enters the bottom of the $\text{ALU}$. The label under that path reads $\text{EX/MEM}$ to $\text{EX}$.

A path leaves the bottom of the Register write block, runs down and left, and enters the bottom of the Register file. The label under that path reads $\text{WB}$ to register file.

The $\text{IF/ID}$ register feeds the Register file. The $\text{ID/EX}$ register feeds the $\text{ALU}$. The $\text{EX/MEM}$ register feeds the Data memory. The $\text{MEM/WB}$ register feeds Register write. The only path from a later pipeline register back to the $\text{ALU}$ is the path from $\text{EX/MEM}$. The write-back path returns to the Register file.

The instruction memory sits in $\text{IF}$. The register file sits in $\text{ID}$. The $\text{ALU}$ sits in $\text{EX}$. The data memory sits in $\text{MEM}$. Register write sits in $\text{WB}$. The $\text{EX/MEM}$ to $\text{EX}$ path joins the $\text{ALU}$ from below. The write-back path joins the register file from below. The two return paths run at different heights, and the write-back path is the lower one.

## Golden solution

Step 1: $\text{lw } \$t1$ is in $\text{WB}$ in cycle $6$.

Step 2: The picture has no path from $\text{MEM/WB}$ to $\text{EX}$, so $\text{add}$ cannot take $\$t1$ until the register write. $\text{add}$ enters $\text{EX}$ in cycle $8$.

Step 3: The drawn path forwards $\$t3$ from $\text{EX/MEM}$ to $\text{EX}$, so $\text{sub}$ enters $\text{EX}$ in cycle $10$.

Step 4: $\text{lw } \$t7$ is in $\text{WB}$ in cycle $13$.

Step 5: $\text{and}$ cannot take $\$t7$ from $\text{MEM/WB}$, so $\text{and}$ enters $\text{EX}$ in cycle $15$.

Step 6: The drawn path forwards $\$t8$ to $\text{or}$, so $\text{or}$ enters $\text{EX}$ in cycle $17$.

Step 7: $\text{or}$ is in $\text{WB}$ in cycle $19$. The sequence takes $19$ cycles.

Final Answer: $19$

## Distractors

```
$15$
$16$
$17$
$18$
$21$
```

- $15$: counts the six instructions and the five stages, and ignores every stall.
- $16$: adds one stall for the first load and ignores the second load.
- $17$: assumes a path from $\text{MEM/WB}$ to $\text{EX}$ and uses one stall after each load.
- $18$: uses the drawn path, but stalls only one cycle after each load.
- $21$: stalls two cycles after each load and also stalls the two ALU dependencies.

## Trap answer

$17$

## Error type

Reasoning error (image read correctly).

## Failure justification (draft until a platform block is picked)

The mistake is in the stall count after each load. The response traces the sequence with a path from $\text{MEM/WB}$ to $\text{EX}$ and reports $17$.

The picture draws only the path from $\text{EX/MEM}$ to $\text{EX}$. A load value is not on that path. The next instruction has to wait until the load writes the register file.

The drawn datapath needs $19$ cycles. The full-forwarding count is $17$.

## Fairness check

The prompt gives the sequence, the register-file timing, and says the only forwarding path is the one drawn. The picture shows that path from $\text{EX/MEM}$ to the $\text{ALU}$. A reader who adds the usual load forwarding gets $17$. A reader who traces the drawn path gets $19$.

The figure is a plain datapath. Each stage, register, and drawn path is labelled.

## Why this does not repeat the registry

The Evans polarization prompt was solved from the printed Tafel numbers. That package is withdrawn.

This item is a pipeline datapath. The miss is assuming a forwarding path that the picture does not draw. It is not a corrosion plot, not a phase diagram, and not a stability check.

## Notes (not for the form)

- The Evans candidate was withdrawn after the blind solver answered $46.4$.
- `verify_task47v2.py` checks the drawn-datapath count $19$ and the full-forwarding count $17$.
- This prompt still needs the external blind check.
- The prompt asks for an exact integer, so the answer type is Integer and the closing 3-significant-figure block is not used.
