module

public import A303656lean.Grid

/-! Prime-primary coordinates, with exponent-zero factors of cardinality one.
The moduli of an ambient grid are arbitrary common multiples. -/

@[expose] public noncomputable section

namespace AC.Grid

open Finset Function
open scoped Classical

abbrev Ix (M : Grid) := ↥M.primes
/-- Use the same decidable equality as the abstract linearly ordered product.
This also fixes the Fintype instance for functions on the index type. -/
@[reducible] scoped instance (priority := high) indexDec (M : Grid) : DecidableEq M.Ix :=
  LinearOrder.toDecidableEq

abbrev block (M : Grid) (j : M.Ix) := (M.primary j.val).Torus
abbrev States (M : Grid) := Point M.block

theorem index_prime {M : Grid} (j : M.Ix) : j.val.Prime := (mem_primes.mp j.property).1

def splitMap (M : Grid) : M.Torus →+ M.States where
  toFun x j := (M.primary_fits j.val).proj x
  map_zero' := funext fun _ => map_zero _
  map_add' x y := funext fun j => map_add (M.primary_fits j.val).proj x y

theorem axis_prod {M : Grid} {n : ℕ} (hn : n ≠ 0) (hs : n.primeFactors ⊆ M.primes) :
    ∏ j : M.Ix, ordProj[j.val] n = n := by
  rw [← prod_subtype M.primes (fun _ => Iff.rfl) (fun j => ordProj[j] n)]
  refine (prod_subset hs ?_).symm.trans (Nat.prod_primeFactors_pow_factorization hn).symm
  intro j hj h
  have hd : ¬j ∣ n := fun he => h (Nat.mem_primeFactors.mpr ⟨(mem_primes.mp hj).1, he, hn⟩)
  rw [Nat.factorization_eq_zero_of_not_dvd hd, pow_zero]

theorem card_states (M : Grid) : Fintype.card M.States = M.size := by
  have hs : M.h.primeFactors ⊆ M.primes := by rw [M.primes_eq]; exact subset_union_left
  have ht : M.g.primeFactors ⊆ M.primes := by rw [M.primes_eq]; exact subset_union_right
  rw [Fintype.card_pi]
  calc
    _ = ∏ i : M.Ix, (M.primary i.val).size :=
      prod_congr rfl fun i _ => (M.primary i.val).card_torus
    _ = _ := by
      change (∏ i : M.Ix, ordProj[i.val] M.h * ordProj[i.val] M.g) = M.h * M.g
      rw [prod_mul_distrib, axis_prod M.hpos.ne' hs, axis_prod M.gpos.ne' ht]

theorem crt_axis (M : Grid) (n : ℕ) (a : M.Ix → ℕ) :
    ∃ s : ℕ, ∀ j : M.Ix, s ≡ a j [MOD ordProj[j.val] n] := by
  let t (j : M.Ix) := ordProj[j.val] n
  have hp : (↑(univ : Finset M.Ix) : Set M.Ix).Pairwise (fun i j => (t i).Coprime (t j)) := by
    intro i _ j _ hn
    exact ((Nat.coprime_primes (index_prime i) (index_prime j)).mpr
      (fun he => hn (Subtype.ext he))).pow _ _
  obtain ⟨s, hs⟩ := Nat.chineseRemainderOfFinset a t univ
    (fun j _ => (Nat.ordProj_pos n j.val).ne') hp
  exact ⟨s, fun j => hs j (mem_univ _)⟩

theorem split_surj (M : Grid) : Surjective M.splitMap := by
  intro x
  obtain ⟨a, ha⟩ := crt_axis M M.h (fun j => (x j).1.val)
  obtain ⟨b, hb⟩ := crt_axis M M.g (fun j => (x j).2.val)
  refine ⟨(a,b), ?_⟩
  funext j
  change (M.primary_fits j.val).proj (a,b) = x j
  rw [proj_nat]
  apply Prod.ext
  · exact ((ZMod.natCast_eq_natCast_iff ..).mpr (ha j)).trans (ZMod.natCast_zmod_val _)
  · exact ((ZMod.natCast_eq_natCast_iff ..).mpr (hb j)).trans (ZMod.natCast_zmod_val _)

theorem split_bij (M : Grid) : Bijective M.splitMap :=
  (Fintype.bijective_iff_surjective_and_card _).mpr
    ⟨M.split_surj, M.card_torus.trans M.card_states.symm⟩

/-- The literal product decomposition of D-CRIT §2. -/
def crt (M : Grid) : M.Torus ≃+ M.States := AddEquiv.ofBijective M.splitMap M.split_bij

variable {A B M : Grid}

def Fits.read (h : A.Fits M) : M.States →+ A.Torus := h.proj.comp M.crt.symm.toAddMonoidHom

theorem Fits.read_surj (h : A.Fits M) : Surjective h.read :=
  h.proj_surj.comp M.crt.symm.surjective

theorem Fits.read_crt (h : A.Fits M) (z : M.Torus) : h.read (M.crt z) = h.proj z := by
  change h.proj (M.crt.symm (M.crt z)) = _
  rw [AddEquiv.symm_apply_apply]

theorem Fits.proj_read (h : A.Fits B) (h' : B.Fits M) (x : M.States) :
    h.proj (h'.read x) = (h.trans h').read x :=
  h.proj_comp h' _

theorem Fits.read_primary (h : A.Fits M) (j : M.Ix) (x : M.States) :
    (A.primary_fits j.val).proj (h.read x) = (h.primary_fit j.val).proj (x j) := by
  obtain ⟨z, rfl⟩ := M.crt.surjective x
  rw [h.read_crt]
  change _ = (h.primary_fit j.val).proj ((M.primary_fits j.val).proj z)
  rw [Fits.proj_comp, Fits.proj_comp]

theorem Fits.read_agree (h : A.Fits M) {x y : M.States}
    (he : ∀ j : M.Ix, j.val ∈ A.primes → x j = y j) :
    h.read x = h.read y := by
  apply A.split_bij.1
  funext j
  let i : M.Ix := ⟨j.val, h.primes_subset j.property⟩
  change (A.primary_fits i.val).proj (h.read x) = (A.primary_fits i.val).proj (h.read y)
  rw [h.read_primary, h.read_primary, he i j.property]

theorem Fits.low_agree (h : A.Fits M) {k : M.Ix} {x y : M.States} (he : AgreeOff k x y) :
    (A.low_fits k.val).proj (h.read x) = (A.low_fits k.val).proj (h.read y) := by
  rw [Fits.proj_read, Fits.proj_read]
  apply Fits.read_agree
  intro j hj
  exact he j (fun eq => A.low_not_mem (index_prime k) (eq ▸ hj))

theorem Fits.replace (h : A.Fits M) {k : M.Ix} (x y : M.States)
    (he : (A.low_fits k.val).proj (h.read x) = (A.low_fits k.val).proj (h.read y)) :
    h.read (update x k (y k)) = h.read y := by
  apply eq_of_parts (index_prime k)
  · rw [h.read_primary, h.read_primary, update_self]
  · have ha := agree_update (G := M.block) k x (y k)
    have hlow := h.low_agree (k := k) (x := x) (y := update x k (y k)) ha
    exact hlow.symm.trans he

end AC.Grid
