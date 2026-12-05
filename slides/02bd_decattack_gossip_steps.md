---
kind: build
steps: s02bd_1_init, s02bd_2_iter1, s02bd_3_iter2, s02bd_4_iter3, s02bd_5_rref, s02bd_6_final
caption: Step-by-step reconstruction (Init, Iter 1..3, RREF, Final graph): 4 nodes leak, 2 stay saved.
---

# Step-by-Step Gossip Attack & RREF Solving

## Notes

Click 0 (Init): Attackers {0,1} know only their own inputs (0 leaked). Click 1 (Iter 1): Neighbors {2,3} send theta^(0); nodes 2 and 3 turn green. Click 2 (Iter 2): Observing theta^(1) leaks 2-hop node 4. Click 3 (Iter 3): Observing theta^(2) leaks 3-hop node 5. Click 4: Apply RREF to reduce K_3 X = Y_3 to U X = L Y_3. Click 5: Final graph showing attackers (red), leaked nodes (green: 2,3,4,5), and saved twins (blue: 6,7).
