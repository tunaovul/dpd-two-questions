# Lean 4 proofs

[Check.lean](Check.lean) states the two answers in full, in plain Mathlib:

- `check_regular`: for every $`k\ge3`$ there is a connected $`k`$-regular graph with a DPD-set. This answers Question 2 of the problem sheet, which is Problem 4.8.3 of the thesis.
- `check_excess`: for every $`c`$ there is a connected graph that has a DPD-set and in which every DPD-set has more than $`\mathrm{diam}+c`$ elements. This answers Problem 4.8.1.

A DPD-set is a nonempty set $`M`$ of vertices for which the sets $`\lbrace d(u,v) : v\in M\rbrace`$ are different for different vertices $`u`$.

```bash
lake exe cache get
lake build
lake env lean Check.lean
```

The last command prints the axioms, which are `propext`, `Classical.choice` and `Quot.sound`. There is no `sorry` and no `native_decide`.

| File in `DPDSets/` | Content | In the note |
|---|---|---|
| `DPD.lean` | distance patterns, DPD-sets and the DPD-number | Section 1 |
| `Cycle.lean`, `Blocks.lean`, `Profiles.lean`, `TheoremA.lean` | the regular graphs with their order, `theoremA` | Theorem A, Theorem 1 |
| `Packing.lean` | `patterns_bound` and `order_lower_bound` | Theorem A, lower bound on the order |
| `Twins.lean`, `Blowup.lean` | twins and doubled vertices | Lemmas 3 and 4, Corollary 5 |
| `Spine.lean`, `Markers.lean`, `TheoremB.lean` | the family $`G(h,L)`$ for even $`L\ge6`$ and $`h\ge4`$, `family`, `quadratic`, `ratio`, `unbounded` | Theorem 6 and Theorem B |
| `Seven.lean` | the graph on seven vertices with diameter 3 and DPD-number 4 | Proposition 2 |
| `Statement.lean`, `Main.lean` | the two statements and their proofs | |

The proofs were written by GPT-6.3 Astra. The proof files start with `set_option autoImplicit true` because they were first compiled with Lean's default options. The option only lets free variable names bind as implicit arguments.
