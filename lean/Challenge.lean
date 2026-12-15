module

public import Mathlib

/-!
# Challenge for the paper

Independent statements for comparison. The placeholders specify proof obligations.
See NOTICE for the external statements and contributions.
-/

@[expose] public section
noncomputable section
namespace PermutationAvoidanceClaim

open Finset

def occurrences {n : ℕ} (σ : Equiv.Perm (Fin n)) (q : Fin 4 → ℕ) : ℕ :=
  (univ.filter (fun idx : Fin 4 → Fin n =>
    (∀ i j : Fin 4, i < j → idx i < idx j) ∧
    ∀ i j : Fin 4, (σ (idx i) < σ (idx j) ↔ q i < q j))).card

def count (n : ℕ) : ℕ :=
  (univ.filter (fun σ : Equiv.Perm (Fin n) =>
    occurrences σ ![1, 2, 3, 4] = 0 ∧ occurrences σ ![1, 3, 2, 4] = 0)).card

variable (K : Type*) [Field K]

def series : PowerSeries K := PowerSeries.mk fun n => (count n : K)

variable [CharZero K]

theorem no_recurrence (N r : ℕ) (p : ℕ → Polynomial ℚ) (hp : p r ≠ 0) :
    ¬ ∀ n : ℕ, N ≤ n →
      ∑ i ∈ range (r+1), (p i).eval (n : ℚ) * (count (n+i) : ℚ) = 0 := by
  sorry

theorem no_polynomial_rhs (r : ℕ) (p : ℕ → Polynomial K) (q : Polynomial K) (hp : p r ≠ 0) :
    (∑ i ∈ range (r+1), (p i : PowerSeries K) *
      (PowerSeries.derivative (R := K))^[i] (series K)) ≠ (q : PowerSeries K) := by
  sorry

theorem not_d_finite :
    ¬ ∃ (r : ℕ) (p : ℕ → Polynomial K), p r ≠ 0 ∧
      (∑ i ∈ range (r+1), (p i : PowerSeries K) *
        (PowerSeries.derivative (R := K))^[i] (series K)) = 0 := by
  sorry

end PermutationAvoidanceClaim
end
