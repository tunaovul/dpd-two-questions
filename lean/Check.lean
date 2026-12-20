import DPDSets.Main

/-! Run `lake env lean Check.lean`. The statements are written out in full, and the axioms of the
proofs are printed. -/

open SimpleGraph

/-- For every `k ≥ 3` there is a connected `k`-regular graph with a DPD-set. -/
theorem check_regular : ∀ k : ℕ, 3 ≤ k → ∃ (V : Type) (_ : Finite V) (G : SimpleGraph V),
    G.Connected ∧ (∀ v, (G.neighborSet v).ncard = k) ∧
      ∃ M : Finset V, M.Nonempty ∧ Function.Injective fun u : V ↦ M.image (G.dist u) :=
  DPDQuestions.proof.1

/-- The smallest DPD-set can exceed the diameter by any amount. -/
theorem check_excess : ∀ c : ℕ, ∃ (V : Type) (_ : Finite V) (G : SimpleGraph V),
    G.Connected ∧
      (∃ M : Finset V, M.Nonempty ∧ Function.Injective fun u : V ↦ M.image (G.dist u)) ∧
      ∀ M : Finset V, (M.Nonempty ∧ Function.Injective fun u : V ↦ M.image (G.dist u)) →
        G.diam + c < M.card :=
  DPDQuestions.proof.2

#print axioms check_regular
#print axioms check_excess
#print axioms DPD.Seven.result
