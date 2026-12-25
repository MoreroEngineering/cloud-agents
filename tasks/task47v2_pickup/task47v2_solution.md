# Golden solution

Step 1: The picture gives the observed rate $m = 5000\ \text{s}^{-1}$ and the dead time $\tau = 40.0\ \mu\text{s} = 4.00000 \times 10^{-5}\ \text{s}$.

Step 2: The product is $m\tau = 5000 \times 4.00000 \times 10^{-5} = 0.200000$.

Step 3: The lower bracket of length $\tau$ starts at the first pulse and ends after the second pulse. The second pulse therefore falls inside that dead interval. The upper bracket of length $\tau$ starts at that second pulse. A pulse inside the dead interval starts the dead time again, so the detector is paralysable and $m = n e^{-n\tau}$.

Step 4: With $x = n\tau$, the equation is $x e^{-x} = 0.200000$. The root below $x = 1$ is $x = 0.259171$.

Step 5: The true rate is $n = x/\tau = 0.259171 / 4.00000 \times 10^{-5} = 6479.28\ \text{s}^{-1}$.

Step 6: To 3 significant figures, the true count rate is $6480$.

Final Answer: $6480$
