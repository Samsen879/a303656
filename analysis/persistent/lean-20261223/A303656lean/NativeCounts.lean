module

public import A303656lean.DivisorInverse

/-! ENERGY (E1), with an arbitrary lower cutoff. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

def Wcount (L a b : ℕ) : ℝ := (dividing L a b).card

def exactOrders (L h g : ℕ) :=
  (dividing L h g).filter (fun p => p.h = h ∧ p.g = g)

def countOrders (L h g : ℕ) : ℝ := (exactOrders L h g).card

theorem mem_exactOrders {L h g : ℕ} (hh : 0 < h) {p : IP} :
    p ∈ exactOrders L h g ↔ L < p.val ∧ p.h = h ∧ p.g = g := by
  rw [exactOrders,mem_filter,mem_dividing hh]
  exact ⟨fun x => ⟨x.1.1,x.2⟩,
    fun ⟨hl,ha,hb⟩ => ⟨⟨hl,dvd_of_eq ha,dvd_of_eq hb⟩,ha,hb⟩⟩

theorem native_eq_orders (L : ℕ) (A : Grid) :
    nativeCount L A = countOrders L A.h A.g := by
  have he : nativeCell L A = exactOrders L A.h A.g := by
    ext p
    rw [mem_nativeCell,mem_exactOrders A.hpos]
    exact and_congr_right fun _ => ⟨fun h => ⟨congrArg Grid.h h,congrArg Grid.g h⟩,
      fun e => Grid.ext e.1 e.2⟩
  rw [nativeCount,countOrders,he]

theorem sum_orders (L : ℕ) (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    ∑ a ∈ m.divisors, ∑ b ∈ n.divisors, countOrders L a b = Wcount L m n := by
  let s := dividing L m n
  let f : IP → ℕ × ℕ := fun p => (p.h,p.g)
  have hmem : ∀ p ∈ s, f p ∈ m.divisors ×ˢ n.divisors := by
    intro p hp
    obtain ⟨_,ha,hb⟩ := (mem_dividing hm).mp hp
    exact mem_product.mpr ⟨Nat.mem_divisors.mpr ⟨ha,hm.ne'⟩,Nat.mem_divisors.mpr ⟨hb,hn.ne'⟩⟩
  have hsum := sum_fiberwise_of_maps_to hmem (fun _ => (1:ℝ))
  rw [sum_product,sum_const,nsmul_eq_mul,mul_one] at hsum
  refine Eq.trans ?_ hsum
  apply sum_congr rfl
  intro a ha
  apply sum_congr rfl
  intro b hb
  have he : s.filter (fun p => f p = (a,b)) = exactOrders L a b := by
    ext p
    rw [mem_filter,mem_exactOrders (Nat.pos_of_mem_divisors ha)]
    simp only [s,f,mem_dividing hm,Prod.mk.injEq]
    exact ⟨fun h => ⟨h.1.1,h.2⟩,fun ⟨hl,h₁,h₂⟩ =>
      ⟨⟨hl,h₁.symm ▸ Nat.dvd_of_mem_divisors ha,h₂.symm ▸ Nat.dvd_of_mem_divisors hb⟩,h₁,h₂⟩⟩
  rw [sum_const,nsmul_eq_mul,mul_one,he,countOrders]

def E1 (L : ℕ) (A : Grid) := invPair (Wcount L) A.h A.g

theorem E1_exact (L : ℕ) (A : Grid) :
    (∑ a ∈ A.h.divisors, ∑ b ∈ A.g.divisors,
      mu (A.h/a) * mu (A.g/b) * Wcount L a b) = nativeCount L A := by
  rw [native_eq_orders]
  exact invPair_of_sum (sum_orders L) A.hpos A.gpos

theorem E1_eq (L : ℕ) : E1 L = nativeCount L := funext (E1_exact L)

theorem E1_trivial (L : ℕ) : E1 L ⟨1,1,by decide,by decide⟩ = 0 := by
  rw [E1_eq,native_eq_orders,countOrders]
  have he : exactOrders L 1 1 = ∅ := by
    refine eq_empty_iff_forall_notMem.mpr ?_
    intro p hp
    exact p.h_ne_one ((mem_exactOrders (by decide : 0 < 1)).mp hp).2.1
  simp [he]

end AC
