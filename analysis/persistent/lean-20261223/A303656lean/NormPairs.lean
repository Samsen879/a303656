module

public import A303656lean.ProductPairs

/-! The map (x,y,x',y') ↦ (x−x',y−y',x+x',y+y') is injective.
Equal norms imply the product constraint after taking absolute values. -/

@[expose] public noncomputable section

namespace AC.EqualNorm

open Finset Real Limit

def signs (n : ℕ) : Finset ℤ := {(n:ℤ),-(n:ℤ)}

def signed (u : Four ℕ) :=
  (signs u.1.1 ×ˢ signs u.1.2) ×ˢ (signs u.2.1 ×ˢ signs u.2.2)

def forget (v : Four ℤ) : Four ℕ :=
  ((v.1.1.natAbs,v.1.2.natAbs),(v.2.1.natAbs,v.2.2.natAbs))

def mat (z : Four ℤ) : Four ℤ :=
  ((z.1.1-z.2.1,z.1.2-z.2.2),(z.1.1+z.2.1,z.1.2+z.2.2))

def twins (Y : ℕ) := (range (Y+1)).biUnion (fun m => pairs m ×ˢ pairs m)

theorem signed_card (v : Four ℕ) : (signed v).card ≤ 16 := by
  have h (a : ℕ) : (signs a).card ≤ 2 :=
    (card_insert_le ..).trans (by simp)
  simp only [signed,card_product]
  exact Nat.mul_le_mul (Nat.mul_le_mul (h _) (h _)) (Nat.mul_le_mul (h _) (h _))

theorem mem_signed (v : Four ℤ) : v ∈ signed (forget v) := by
  have h (i : ℤ) : i ∈ signs i.natAbs := by
    rw [signs,mem_insert,mem_singleton]
    exact Int.natAbs_eq i
  exact mem_product.mpr ⟨mem_product.mpr ⟨h _,h _⟩,mem_product.mpr ⟨h _,h _⟩⟩

theorem mat_inj : Function.Injective mat := by
  rintro ⟨⟨x,y⟩,x',y'⟩ ⟨⟨a,b⟩,a',b'⟩ he
  simp only [mat,Prod.mk.injEq] at he ⊢
  omega

theorem coord_le {x y : ℤ} {m Y : ℕ} (h : x^2+y^2 = (m:ℤ)) (hm : m ≤ Y) :
    x.natAbs ≤ Y.sqrt ∧ y.natAbs ≤ Y.sqrt := by
  have hu : (x.natAbs:ℤ)^2 + (y.natAbs:ℤ)^2 ≤ Y := by
    rw [Int.natAbs_sq,Int.natAbs_sq,h]
    exact_mod_cast hm
  have hv : x.natAbs^2 + y.natAbs^2 ≤ Y := by exact_mod_cast hu
  rw [Nat.le_sqrt,Nat.le_sqrt,← sq,← sq]
  omega

theorem twins_cover {z : Four ℤ} {Y : ℕ} (hz : z ∈ twins Y) :
    forget (mat z) ∈ cover (2*Y.sqrt) := by
  obtain ⟨m,hm,h⟩ := mem_biUnion.mp hz
  obtain ⟨hp,hq⟩ := mem_product.mp h
  have ha := mem_pairs.mp hp
  have hb := mem_pairs.mp hq
  have hm' := Nat.le_of_lt_succ (mem_range.mp hm)
  obtain ⟨ha₁,ha₂⟩ := coord_le ha hm'
  obtain ⟨hb₁,hb₂⟩ := coord_le hb hm'
  have he : (z.1.1-z.2.1)*(z.1.1+z.2.1) = -((z.1.2-z.2.2)*(z.1.2+z.2.2)) := by
    linarith
  apply in_cover
  · have hv := congrArg Int.natAbs he
    rw [Int.natAbs_neg,Int.natAbs_mul,Int.natAbs_mul] at hv
    exact hv
  · exact (Int.natAbs_sub_le ..).trans (by omega)
  · exact (Int.natAbs_sub_le ..).trans (by omega)
  · exact (Int.natAbs_add_le ..).trans (by omega)
  exact (Int.natAbs_add_le ..).trans (by omega)

theorem twins_card (Y : ℕ) : (twins Y).card = ∑ m ∈ range (Y+1), (r2 m)^2 := by
  unfold twins
  rw [card_biUnion]
  · simp only [card_product,r2,sq]
  intro i hi j hj hne
  apply disjoint_left.mpr
  intro z ha hb
  exact hne (Int.ofNat_injective ((mem_pairs.mp (mem_product.mp ha).1).symm.trans
    (mem_pairs.mp (mem_product.mp hb).1)))

theorem twins_le (Y : ℕ) : (twins Y).card ≤ 16 * (cover (2*Y.sqrt)).card := by
  have hi : Set.MapsTo mat ↑(twins Y) ↑((cover (2*Y.sqrt)).biUnion signed) := by
    intro z hz
    exact mem_biUnion.mpr ⟨_,twins_cover hz,mem_signed _⟩
  refine (card_le_card_of_injOn mat hi mat_inj.injOn).trans (card_biUnion_le.trans ?_)
  exact (sum_le_sum (s := cover (2*Y.sqrt)) (fun a _ => signed_card a)).trans_eq
    (by simp [mul_comm])

theorem diagonal {Y : ℕ} (hy : 0 < Y) :
    ∑ m ∈ range (Y+1), (r2 m:ℝ)^2 ≤ 1280*(Y:ℝ) * (1+log (2*(Y:ℝ))) := by
  let H := 2*Y.sqrt
  have hp : 0 < H := Nat.mul_pos (by decide) (Nat.sqrt_pos.mpr hy)
  have hsq : (H:ℝ)^2 ≤ 4*(Y:ℝ) := by
    exact_mod_cast (show H^2 ≤ 4*Y by
      unfold H
      rw [mul_pow,sq (Y.sqrt)]
      exact Nat.mul_le_mul_left 4 (Nat.sqrt_le _))
  have hl : log H ≤ log (2*(Y:ℝ)) := log_le_log (Nat.cast_pos.mpr hp)
    (by exact_mod_cast Nat.mul_le_mul_left 2 (Nat.sqrt_le_self Y))
  have hn : 0 ≤ 1+log H := by linarith [log_natCast_nonneg H]
  have ht : ((twins Y).card:ℝ) ≤ 16*((cover H).card:ℝ) := by exact_mod_cast twins_le Y
  rw [twins_card,Nat.cast_sum] at ht
  simp only [Nat.cast_pow] at ht
  refine ht.trans ?_
  calc
    _ ≤ 16*(20*(H:ℝ)^2*(1+log H)) := by gcongr; exact cover_bound hp
    _ = 320*(H:ℝ)^2*(1+log H) := by ring
    _ ≤ 320*(4*(Y:ℝ))*(1+log (2*(Y:ℝ))) :=
      mul_le_mul (mul_le_mul_of_nonneg_left hsq (by norm_num)) (by linarith) hn (by positivity)
    _ = _ := by ring

end AC.EqualNorm
