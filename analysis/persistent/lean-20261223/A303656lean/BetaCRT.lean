module

public import A303656lean.Persistence
public import A303656lean.InertMod

/-! Prime-power decomposition of the actual two-square solution spaces, including modulus one. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Function Finset Grid Local

abbrev Factors (q : ℕ+) := ↥q.val.primeFactors

abbrev modAt (q : ℕ+) (p : Factors q) := p.val ^ q.val.factorization p.val

instance modAt_ne (q : ℕ+) (p : Factors q) : NeZero (modAt q p) :=
  ⟨(Nat.ordProj_pos _ _).ne'⟩

def part (q : ℕ+) (a : ZMod q.val) (p : Factors q) : ZMod (modAt q p) :=
  red (Nat.ordProj_dvd _ _) a

theorem prod_modAt (q : ℕ+) : ∏ p : Factors q, modAt q p = q.val := by
  rw [← prod_subtype q.val.primeFactors (fun _ => Iff.rfl)
    (fun j => j ^ q.val.factorization j)]
  exact (Nat.prod_primeFactors_pow_factorization q.property.ne').symm

theorem part_inj (q : ℕ+) : Injective (part q) := by
  intro a b h
  exact primary_ext q.property.ne' (fun p hp => congrFun h (⟨p,hp⟩ : Factors q))

def splitResidue (q : ℕ+) : ZMod q.val ≃ ∀ p : Factors q, ZMod (modAt q p) :=
  Equiv.ofBijective (part q) ((Fintype.bijective_iff_injective_and_card _).mpr
    ⟨part_inj q,by simp only [Fintype.card_pi,ZMod.card,prod_modAt]⟩)

def splitSolution (q : ℕ+) (a : ZMod q.val) (w : solutions a) (p : Factors q) :
    solutions (part q a p) :=
  ⟨(part q w.val.1 p,part q w.val.2 p),by
    dsimp only [part]
    rw [← red_pow,← red_pow,← map_add,w.property]⟩

theorem splitSolution_bij (q : ℕ+) (a : ZMod q.val) : Bijective (splitSolution q a) := by
  constructor
  · intro u v h
    apply Subtype.ext
    refine Prod.ext (part_inj q ?_) (part_inj q ?_)
    · exact funext fun p => congrArg (fun s => s.val.1) (congrFun h p)
    exact funext fun p => congrArg (fun s => s.val.2) (congrFun h p)
  intro w
  obtain ⟨u,hu⟩ := (splitResidue q).surjective (fun p => (w p).val.1)
  obtain ⟨v,hv⟩ := (splitResidue q).surjective (fun p => (w p).val.2)
  have hx (p : Factors q) : part q u p = (w p).val.1 := congrFun hu p
  have hy (p : Factors q) : part q v p = (w p).val.2 := congrFun hv p
  have he : u^2 + v^2 = a := by
    apply part_inj q
    funext p
    change red (Nat.ordProj_dvd _ _) (u^2 + v^2) = part q a p
    rw [map_add,red_pow,red_pow]
    change (part q u p)^2 + (part q v p)^2 = _
    rw [hx,hy]
    exact (w p).property
  refine ⟨⟨(u,v),he⟩,?_⟩
  funext p
  exact Subtype.ext (Prod.ext (hx p) (hy p))

theorem beta_crt (q : ℕ+) (a : ZMod q.val) :
    beta a = ∏ p ∈ q.val.primeFactors, beta (red (Nat.ordProj_dvd q.val p) a) := by
  have hc := Nat.card_congr (Equiv.ofBijective _ (splitSolution_bij q a))
  rw [Nat.card_pi] at hc
  rw [beta,hc,prod_subtype q.val.primeFactors (fun _ => Iff.rfl)]
  change _ = ∏ p : Factors q, beta (part q a p)
  simp only [beta,prod_div_distrib,Nat.cast_prod]
  rw [← Nat.cast_prod (modAt q),prod_modAt]

end AC.Limit
