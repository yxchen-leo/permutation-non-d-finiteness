module

public import PermutationAvoidance.Obstruction

-- Reorganized for Lean 4.35.0. See NOTICE for sources and credits.

@[expose] public section

/-!
# The ordinary generating function of OEIS A053617 is not D-finite

This companion derives the power series assertion from the recurrence obstruction
in the preceding modules. It also rules out recurrences with finitely many exceptional
indices and polynomial right sides of differential equations. The coefficients
of the differential equation may belong to any field of characteristic zero.

The proof only uses the coefficient formula for iterated formal derivatives.
A rational linear functional detects one nonzero scalar. At the least derivative
order with a nonzero projected coefficient, evaluation at a nonpositive integer
isolates one summand of a recurrence coefficient.
-/

noncomputable section
open Finset Polynomial
open OMA.S_oeis_a053617 (a IsPRecursive)
namespace A053617

/-- Removing finitely many initial equations does not help. -/
theorem no_eventual_recurrence (N r : ℕ) (p : ℕ → Polynomial ℚ) (hp : p r ≠ 0) :
    ¬ ∀ n : ℕ, N ≤ n →
       ∑ i ∈ range (r+1), (p i).eval (n : ℚ) * (a (n+i) : ℚ) = 0 := by
  intro h
  let b : Polynomial ℚ := ∏ j ∈ range N, (X - C (j : ℚ))
  have hb : b ≠ 0 := prod_ne_zero_iff.mpr fun _ _ => X_sub_C_ne_zero _
  apply OMA.S_oeis_a053617.main
  refine ⟨r,fun i => b*p i, mul_ne_zero hb hp,?_⟩
  intro n
  simp only [eval_mul,mul_assoc,← Finset.mul_sum]
  by_cases hn : N ≤ n
  · rw [h n hn,mul_zero]
  have he : b.eval (n : ℚ) = 0 := by
    unfold b
    rw [eval_prod]
    exact prod_eq_zero (mem_range.mpr (lt_of_not_ge hn)) (by simp)
  rw [he,zero_mul]

private lemma shorten {u : ℕ → ℚ} (k : ℕ) (p : ℕ → Polynomial ℚ)
    (hp : ∃ i ≤ k, p i ≠ 0)
    (h : ∀ n : ℕ, ∑ i ∈ range (k+1), (p i).eval (n : ℚ) * u (n+i) = 0) :
    IsPRecursive u := by
  induction k with
  | zero =>
    obtain ⟨i,hi,hp⟩ := hp
    exact ⟨0,p,by simpa [Nat.eq_zero_of_le_zero hi] using hp,h⟩
  | succ k ih =>
    by_cases hx : p (k+1) = 0
    · obtain ⟨i,hi,hi'⟩ := hp
      refine ih ⟨i,?_,hi'⟩ (fun n => ?_)
      · exact Nat.le_of_lt_succ (lt_of_le_of_ne hi (by
        intro h0
        exact hi' (by rw [h0,hx])))
      · simpa only [sum_range_succ _ (k+1),hx,eval_zero,zero_mul,add_zero] using h n
    exact ⟨k+1,p,hx,h⟩

/-- A derivative of order i, multiplied by X^j, contributes this factor
to the coefficient at position n+d. -/
private def rise (d i j : ℕ) : Polynomial ℚ :=
  ∏ v ∈ range i, (X + C ((d-j+1+v : ℕ) : ℚ))

private lemma rise_eval (n d i j : ℕ) :
    (rise d i j).eval (n : ℚ) = ((n+(d-j)+1).ascFactorial i : ℚ) := by
  rw [rise, eval_prod,Nat.ascFactorial_eq_prod_range,Nat.cast_prod]
  apply prod_congr rfl
  intro v _
  simp only [eval_add,eval_X,eval_C]
  push_cast
  ring

private def collected (r d : ℕ) (b : ℕ → ℕ → ℚ) (k : ℕ) : Polynomial ℚ :=
  ∑ i ∈ range (r+1), ∑ j ∈ range (d+1),
    if d-j+i = k then C (b i j) * rise d i j else 0

private lemma surviving_term (r d : ℕ) (b : ℕ → ℕ → ℚ)
    (hb : ∃ i ≤ r, ∃ j ≤ d, b i j ≠ 0) :
    ∃ k ≤ d+r, collected r d b k ≠ 0 := by
  classical
  let m := Nat.find hb
  obtain ⟨hm,q,hq,hbq⟩ := (show m ≤ r ∧ ∃ q ≤ d, b m q ≠ 0 from Nat.find_spec hb)
  let x : ℚ := -((d-q : ℕ) : ℚ)
  have top : (rise d m q).eval x ≠ 0 := by
    rw [rise,eval_prod]
    apply prod_ne_zero_iff.mpr
    intro v _
    simp only [eval_add,eval_X,eval_C,x]
    push_cast
    have hv : (0:ℚ) ≤ v := by positivity
    linarith
  have drop (i j : ℕ) (hij : d-j+i = d-q+m) (hmi : m < i) :
      (rise d i j).eval x = 0 := by
    rw [rise,eval_prod]
    have he : d-j+1+(i-m-1) = d-q := by omega
    apply prod_eq_zero (mem_range.mpr (show i-m-1 < i by omega))
    rw [eval_add,eval_X,eval_C,he]
    exact neg_add_cancel _
  refine ⟨d-q+m,by omega,?_⟩
  suffices (collected r d b (d-q+m)).eval x ≠ 0 by
    intro he
    exact this (by rw [he,eval_zero])
  rw [collected,eval_finsetSum,sum_eq_single_of_mem m (mem_range.mpr (by omega))]
  · rw [eval_finsetSum,sum_eq_single_of_mem q (mem_range.mpr (by omega))]
    · rw [ite_eq_left rfl,eval_mul,eval_C]
      exact mul_ne_zero hbq top
    intro j hj hjq
    simp only [mem_range] at hj
    rw [ite_eq_right (by omega), eval_zero]
  intro i hi him
  rw [mem_range] at hi
  rw [eval_finsetSum]
  apply sum_eq_zero
  intro j hj
  rw [mem_range] at hj
  split_ifs with hij
  · rw [eval_mul,eval_C]
    rcases lt_or_gt_of_ne him with hl|hl
    · have hz : b i j = 0 := by
        by_contra he
        exact Nat.find_min hb hl ⟨by omega,j,by omega,he⟩
      rw [hz,zero_mul]
    · rw [drop i j hij hl,mul_zero]
  exact eval_zero

private lemma collect_eq (r d : ℕ) (b : ℕ → ℕ → ℚ) (n : ℕ) :
    (∑ k ∈ range (d+r+1), (collected r d b k).eval (n:ℚ) * (a (n+k) : ℚ)) =
      ∑ i ∈ range (r+1), ∑ j ∈ range (d+1),
        b i j * ((n+(d-j)+1).ascFactorial i : ℚ) * (a (n+(d-j)+i) : ℚ) := by
  simp only [collected,eval_finsetSum,Finset.sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [sum_comm]
  apply sum_congr rfl
  intro j hj
  simp only [mem_range] at hi hj
  rw [sum_eq_single_of_mem (d-j+i) (mem_range.mpr (by omega))]
  · rw [ite_eq_left rfl,eval_mul,eval_C,rise_eval,← add_assoc n]
  intro k _ h
  rw [ite_eq_right (Ne.symm h),eval_zero,zero_mul]

variable (K : Type*) [Field K]

/-- Ordinary generating function of the permutation counts, starting at n = 0. -/
def series : PowerSeries K := PowerSeries.mk fun n => (a n : K)

@[simp] lemma coeff_series (n : ℕ) :
    PowerSeries.coeff n (series K) = (a n : K) :=
  PowerSeries.coeff_mk _ _

private lemma coefficient (n d i : ℕ) (p : Polynomial K) (hd : p.natDegree ≤ d) :
    PowerSeries.coeff (n+d)
      ((p : PowerSeries K) * (PowerSeries.derivative (R := K))^[i] (series K)) =
      ∑ j ∈ range (d+1), p.coeff j * ((n+(d-j)+1).ascFactorial i : K) *
        (a (n+(d-j)+i) : K) := by
  have hh : (p : PowerSeries K) =
      ∑ j ∈ range (d+1), PowerSeries.C (p.coeff j) * PowerSeries.X ^ j := by
    have he := congrArg (Polynomial.coeToPowerSeries.ringHom (R:=K))
      (p.as_sum_range_C_mul_X_pow' (Nat.lt_succ_of_le hd))
    simpa only [map_sum,map_mul,map_pow,Polynomial.coeToPowerSeries.ringHom_apply,
      Polynomial.coe_C,Polynomial.coe_X] using he
  rw [hh,Finset.sum_mul,map_sum]
  apply sum_congr rfl
  intro j hj
  rw [mem_range] at hj
  rw [mul_assoc,PowerSeries.coeff_C_mul,PowerSeries.coeff_X_pow_mul',ite_eq_left (by omega),
    PowerSeries.coeff_iterate_derivative,coeff_series,show n+d-j = n+(d-j) by omega,
    mul_assoc]

variable [CharZero K]

private lemma project (φ : K →ₗ[ℚ] ℚ) (x : K) (u v : ℕ) :
    φ (x * (u:K) * (v:K)) = φ x * (u:ℚ) * (v:ℚ) := by
  have h (z : K) (m : ℕ) : φ (z * (m:K)) = φ z * (m:ℚ) := by
    rw [mul_comm z,← nsmul_eq_mul,map_nsmul,nsmul_eq_mul,mul_comm]
  rw [h,h]

/-- Even allowing a polynomial right side, no nonzero linear differential
operator with polynomial coefficients annihilates the tail of this series. -/
theorem no_polynomial_rhs (r : ℕ) (p : ℕ → Polynomial K) (q : Polynomial K)
    (hp : p r ≠ 0) :
    (∑ i ∈ range (r+1),
      (p i : PowerSeries K) * (PowerSeries.derivative (R := K))^[i] (series K)) ≠
      (q : PowerSeries K) := by
  intro heq
  classical
  let d := max (q.natDegree + 1) ((range (r+1)).sup fun i => (p i).natDegree)
  have hd (i : ℕ) (hi : i ∈ range (r+1)) : (p i).natDegree ≤ d :=
    le_trans (le_sup (f:=fun j => (p j).natDegree) hi) (le_max_right _ _)
  have hq : q.natDegree < d :=
    lt_of_lt_of_le (Nat.lt_succ_self _) (le_max_left _ _)
  have hn : (p r).coeff (p r).natDegree ≠ 0 := by
    rw [coeff_natDegree]
    exact leadingCoeff_ne_zero.mpr hp
  obtain ⟨φ,hφ⟩ := Module.Projective.exists_dual_ne_zero ℚ hn
  let b (i j : ℕ) : ℚ := φ ((p i).coeff j)
  have hb : ∃ i ≤ r, ∃ j ≤ d, b i j ≠ 0 :=
    ⟨r,le_rfl,(p r).natDegree,hd r (mem_range.mpr (by omega)),hφ⟩
  apply OMA.S_oeis_a053617.main
  apply shorten (d+r) (collected r d b) (surviving_term r d b hb)
  intro n
  rw [collect_eq]
  have h := congrArg (PowerSeries.coeff (n+d)) heq
  rw [map_sum,Polynomial.coeff_coe,coeff_eq_zero_of_natDegree_lt (by omega)] at h
  have h' := congrArg φ h
  rw [map_sum,map_zero] at h'
  refine Eq.trans ?_ h'
  apply sum_congr rfl
  intro i hi
  rw [coefficient K n d i (p i) (hd i hi),map_sum]
  apply sum_congr rfl
  intro j _
  exact (project K φ ((p i).coeff j) _ _).symm

/-- D-finiteness in the usual formal differential-equation convention. -/
def IsDFinite (f : PowerSeries K) : Prop :=
  ∃ (r : ℕ) (p : ℕ → Polynomial K), p r ≠ 0 ∧
    (∑ i ∈ range (r+1), (p i : PowerSeries K) * (PowerSeries.derivative (R := K))^[i] f) = 0

/-- This applies in particular to K = ℚ and K = ℂ. -/
theorem not_d_finite : ¬ IsDFinite K (series K) := by
  rintro ⟨r,p,hp,h⟩
  exact no_polynomial_rhs K r p 0 hp (by simpa only [Polynomial.coe_zero] using h)

end A053617
end
