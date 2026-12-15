module
public import DedekindZetaSolution
@[expose] public section

-- This independent wrapper spells out the exact semantic target.
theorem atlas_zero_free_replay (K : Type) [Field K] [NumberField K] :
    ∃ f : ℂ → ℂ,
      DifferentiableOn ℂ f ({1}ᶜ : Set ℂ) ∧
      (∀ s : ℂ, (1 : ℝ) < s.re → f s = NumberField.dedekindZeta K s) ∧
      (∀ s : ℂ, (31 : ℝ) / 32 < s.re → s ≠ 1 → f s ≠ 0) :=
  DedekindZetaZeroFree.main K

#print axioms atlas_zero_free_replay
#print axioms DedekindZetaZeroFree.main
#print axioms DedekindZetaZeroFree.heckeCorollary
#print DedekindZetaZeroFree.main
#print NumberField.dedekindZeta
#print LSeries
#print LSeries.term
#check atlas_zero_free_replay ℚ
