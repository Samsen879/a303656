module

public import A303656lean.WindowFirst

/-! Elementary diagonal bound for Lane V §2.3, part 1. Count solutions
to UA=VB in a box. We only need an upper bound of order H² log H. -/

@[expose] public noncomputable section

namespace AC.EqualNorm

open Finset Real

abbrev Four (α : Type) := (α × α) × (α × α)

/-- For U ≥ V, U>0, write U=du, V=dv, (u,v)=1. Then B=eu and
A=ev, with d and e bounded by H/u. The counting set can drop coprimality. -/
def chart (H u : ℕ) : Finset (Four ℕ) :=
  ((range (u+1)) ×ˢ (range (H/u+1) ×ˢ range (H/u+1))).image
    (fun z => ((z.2.1*u,z.2.1*z.1),(z.2.2*z.1,z.2.2*u)))

def half (H : ℕ) := (Icc 1 H).biUnion (chart H)

def swap (z : Four ℕ) : Four ℕ := ((z.1.2,z.1.1),(z.2.2,z.2.1))

def trivialPairs (H : ℕ) : Finset (Four ℕ) :=
  (range (H+1) ×ˢ range (H+1)).image fun a => ((0,0),a)

def cover (H : ℕ) := (half H ∪ (half H).image swap) ∪ trivialPairs H

theorem in_half {H U V A B : ℕ} (he : U*A = V*B)
    (hu : 0 < U) (hle : V ≤ U) (hU : U ≤ H) (hB : B ≤ H) :
    ((U,V),(A,B)) ∈ half H := by
  let d := Nat.gcd U V
  let u := U/d
  let v := V/d
  have hd : 0 < d := Nat.gcd_pos_of_pos_left _ hu
  have huv : u.Coprime v := Nat.coprime_div_gcd_div_gcd hd
  have hup : 0 < u := Nat.div_pos (Nat.gcd_le_left V hu) hd
  have h₁ : d*u = U := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have h₂ : d*v = V := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hv : v ≤ u := Nat.div_le_div_right hle
  have h₃ : u*A = v*B := by
    apply Nat.eq_of_mul_eq_mul_left hd
    rw [← mul_assoc,← mul_assoc,h₁,h₂,he]
  have h₄ : u ∣ B := huv.dvd_of_dvd_mul_left (h₃ ▸ dvd_mul_right u A)
  let e := B/u
  have h₅ : e*u = B := Nat.div_mul_cancel h₄
  have h₆ : e*v = A := by
    apply Nat.eq_of_mul_eq_mul_left hup
    rw [h₃,← h₅]
    ring
  have hau : u ≤ H := (Nat.div_le_self U d).trans hU
  have hd' : d ≤ H/u := (Nat.le_div_iff_mul_le hup).mpr (h₁.trans_le hU)
  have he' : e ≤ H/u := Nat.div_le_div_right hB
  apply mem_biUnion.mpr
  refine ⟨u,mem_Icc.mpr ⟨hup,hau⟩,mem_image.mpr ⟨(v,d,e),?_,?_⟩⟩
  · simp only [mem_product,mem_range]
    omega
  simp only [h₁,h₂,h₅,h₆]

theorem in_cover {H U V A B : ℕ} (he : U*A = V*B)
    (hu : U ≤ H) (hv : V ≤ H) (ha : A ≤ H) (hb : B ≤ H) :
    ((U,V),(A,B)) ∈ cover H := by
  by_cases hz : U=0 ∧ V=0
  · obtain ⟨rfl,rfl⟩ := hz
    exact mem_union_right _ (mem_image.mpr ⟨(A,B),by simp only [mem_product,mem_range]; omega,rfl⟩)
  apply mem_union_left
  rcases le_total V U with h|h
  · exact mem_union_left _ (in_half he (by omega) h hu hb)
  exact mem_union_right _ (mem_image.mpr ⟨((V,U),(B,A)),in_half he.symm (by omega) h hv ha,rfl⟩)

theorem chart_bound {u H : ℕ} (hp : 0 < u) (h : u ≤ H) :
    ((chart H u).card:ℝ) ≤ 8*(H:ℝ)^2 * (1/(u:ℝ)) := by
  have hc : (chart H u).card ≤ (u+1)*((H/u+1)*(H/u+1)) := by
    unfold chart
    exact card_image_le.trans (by simp)
  have h₁ : u*(H/u+1) ≤ 2*H := by rw [mul_add,mul_one]; have := Nat.mul_div_le H u; omega
  have h₂ : ((chart H u).card * u) ≤ 8*H^2 := by
    calc
      _ ≤ (2*u)*((H/u+1)*(H/u+1))*u :=
        Nat.mul_le_mul_right _ (hc.trans (Nat.mul_le_mul_right _ (by omega)))
      _ = 2*(u*(H/u+1))^2 := by ring
      _ ≤ 2*(2*H)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h₁ 2)
      _ = _ := by ring
  rw [mul_one_div,le_div_iff₀ (Nat.cast_pos.mpr hp)]
  exact_mod_cast h₂

theorem half_bound {H : ℕ} (h : 0 < H) :
    ((half H).card:ℝ) ≤ 8*(H:ℝ)^2 * (1+log H) := by
  have hh := Romanoff.harmonic_upper (s := Icc 1 H) (y := H)
    (by exact_mod_cast h) (fun d hd =>
      ⟨(mem_Icc.mp hd).1,Nat.cast_le.mpr (mem_Icc.mp hd).2⟩)
  have hu : (half H).card ≤ ∑ u ∈ Icc 1 H, (chart H u).card := card_biUnion_le
  refine (Nat.cast_le.mpr hu).trans ?_
  rw [Nat.cast_sum]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hh (by positivity))
  rw [mul_sum]
  exact sum_le_sum fun _ hu => chart_bound (mem_Icc.mp hu).1 (mem_Icc.mp hu).2

theorem cover_bound {H : ℕ} (h : 0 < H) :
    ((cover H).card:ℝ) ≤ 20*(H:ℝ)^2 * (1+log H) := by
  have hc : (trivialPairs H).card ≤ (2*H)^2 := by
    unfold trivialPairs
    refine card_image_le.trans ?_
    rw [card_product,card_range,← sq]
    exact Nat.pow_le_pow_left (by omega) _
  have hu : (cover H).card ≤ (half H).card + (half H).card + (2*H)^2 :=
    (card_union_le ..).trans
      (Nat.add_le_add ((card_union_le ..).trans (Nat.add_le_add_left card_image_le _)) hc)
  have hr : ((cover H).card:ℝ) ≤ (half H).card + ((half H).card:ℝ) + (2*(H:ℝ))^2 := by
    exact_mod_cast hu
  linarith [half_bound h,mul_nonneg (sq_nonneg (H:ℝ)) (log_natCast_nonneg H)]

end AC.EqualNorm
