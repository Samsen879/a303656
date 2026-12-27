module

public import A303656lean.DivisorInverse

/-! Exact integration of finite, right-closed step functions as in ENERGY.
The width charged to z is z minus the preceding distinct breakpoint, or zero
as the left endpoint of the first interval. -/

@[expose] public noncomputable section

namespace AC

open Finset
open scoped Classical

def lastBreak (S : Finset ℝ) := (insert 0 S).sup' (insert_nonempty ..) id
def width (S : Finset ℝ) (z : ℝ) := z - lastBreak (S.filter (· < z))
def stepIntegral (S : Finset ℝ) (f : ℝ → ℝ) := ∑ z ∈ S, width S z * f z

theorem lastBreak_eq {S : Finset ℝ} {x : ℝ} (hx : x ∈ S) (hp : 0 ≤ x)
    (hm : ∀ t ∈ S, t ≤ x) : lastBreak S = x := by
  refine le_antisymm (sup'_le _ _ ?_) (le_sup' id (mem_insert_of_mem hx))
  intro y hy
  rcases mem_insert.mp hy with he|he
  · exact he ▸ hp
  · exact hm y he

theorem total_width (S : Finset ℝ) (hp : ∀ z ∈ S, 0 ≤ z) :
    ∑ z ∈ S, width S z = lastBreak S := by
  induction S using Finset.induction_on_max with
  | empty => simp [lastBreak]
  | insert x s hlt ih =>
    have hn : x ∉ s := fun h => lt_irrefl _ (hlt x h)
    have hx := mem_insert_self x s
    have hm : lastBreak (insert x s) = x := by
      apply lastBreak_eq hx (hp x hx)
      intro t ht
      rcases mem_insert.mp ht with rfl|h
      · exact le_rfl
      · exact (hlt t h).le
    have hs : (insert x s).filter (· < x) = s := by
      rw [filter_insert, ite_eq_right (lt_irrefl x), filter_true_of_mem hlt]
    have he (t) (ht : t ∈ s) : width (insert x s) t = width s t := by
      rw [width, filter_insert, ite_eq_right (not_lt_of_ge (hlt t ht).le)]
      rfl
    rw [hm,sum_insert hn,sum_congr rfl he,ih (fun z hz => hp z (mem_insert_of_mem hz)),
      width,hs,sub_add_cancel]

theorem prefix_width {S : Finset ℝ} (hp : ∀ z ∈ S, 0 ≤ z) {x : ℝ} (hx : x ∈ S) :
    ∑ z ∈ S, width S z * bit (z ≤ x) = x := by
  let T := S.filter (· ≤ x)
  have hh : ∑ z ∈ S, width S z * bit (z ≤ x) = ∑ z ∈ T, width T z := by
    calc
      _ = ∑ z ∈ T, width S z := by
        rw [show T = S.filter (· ≤ x) from rfl,sum_filter]
        simp [bit]
      _ = _ := by
        apply sum_congr rfl
        intro z hz
        have he : T.filter (· < z) = S.filter (· < z) := by
          rw [show T = S.filter (· ≤ x) from rfl,filter_filter]
          exact filter_congr fun y _ => and_iff_right_of_imp fun hy =>
            hy.le.trans (mem_filter.mp hz).2
        rw [width,width,he]
  rw [hh,total_width T (fun t ht => hp t (mem_filter.mp ht).1)]
  exact lastBreak_eq (mem_filter.mpr ⟨hx,le_rfl⟩) (hp x hx) (fun _ h => (mem_filter.mp h).2)

theorem bit_and (a b : Prop) : bit (a ∧ b) = bit a * bit b := by
  by_cases ha : a <;> by_cases hb : b <;> simp [bit,ha,hb]

theorem stair_square {ι : Type*} (S : Finset ι) (a w : ι → ℝ)
    (ha : ∀ i ∈ S, 0 ≤ a i) :
    stepIntegral (S.image a) (fun z => (∑ i ∈ S, w i * bit (z ≤ a i))^2) =
      ∑ i ∈ S, ∑ j ∈ S, w i * w j * min (a i) (a j) := by
  let T := S.image a
  have ht : ∀ z ∈ T, 0 ≤ z := by
    intro z hz
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hz
    exact ha i hi
  unfold stepIntegral
  simp only [sq, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [sum_comm]
  apply sum_congr rfl
  intro j hj
  have hm : min (a i) (a j) ∈ T := by
    rcases le_total (a i) (a j) with h|h
    · rw [min_eq_left h]; exact mem_image_of_mem _ hi
    · rw [min_eq_right h]; exact mem_image_of_mem _ hj
  conv_rhs => rw [← prefix_width ht hm, mul_sum]
  apply sum_congr rfl
  intro z _
  rw [le_min_iff,bit_and]
  ring

end AC
