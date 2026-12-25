The picture shows a five-stage pipeline. The only forwarding path is the one drawn. The register file writes in the first half of $\text{WB}$ and reads in the second half of $\text{ID}$. The sequence is

$\text{lw } \$t1, 0(\$t2)$
$\text{add } \$t3, \$t1, \$t4$
$\text{sub } \$t5, \$t3, \$t6$
$\text{lw } \$t7, 4(\$t2)$
$\text{and } \$t8, \$t7, \$t5$
$\text{or } \$t9, \$t8, \$t3$

The first instruction enters $\text{IF}$ in cycle $1$. How many cycles pass until the last instruction finishes $\text{WB}$? Answer with the exact integer.
