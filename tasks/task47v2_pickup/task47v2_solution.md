# Golden solution

Step 1: $\text{lw } \$t1$ is in $\text{WB}$ in cycle $6$.

Step 2: The picture has no path from $\text{MEM/WB}$ to $\text{EX}$, so $\text{add}$ cannot take $\$t1$ until the register write. $\text{add}$ enters $\text{EX}$ in cycle $8$.

Step 3: The drawn path forwards $\$t3$ from $\text{EX/MEM}$ to $\text{EX}$, so $\text{sub}$ enters $\text{EX}$ in cycle $10$.

Step 4: $\text{lw } \$t7$ is in $\text{WB}$ in cycle $13$.

Step 5: $\text{and}$ cannot take $\$t7$ from $\text{MEM/WB}$, so $\text{and}$ enters $\text{EX}$ in cycle $15$.

Step 6: The drawn path forwards $\$t8$ to $\text{or}$, so $\text{or}$ enters $\text{EX}$ in cycle $17$.

Step 7: $\text{or}$ is in $\text{WB}$ in cycle $19$. The sequence takes $19$ cycles.

Final Answer: $19$
