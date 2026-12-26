module

public import A303656lean.Panel
public import A303656lean.Slice
public import A303656lean.Lemma32
public import Mathlib.Algebra.GCDMonoid.Finset

/-! The finite D-CRIT criterion on the actual lcm torus. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

abbrev Panel := Finset IP
abbrev Targets := ∀ p : IP, ZMod p.val

def extendTarget (V : Panel) (z : ∀ p : IP, p ∈ V → ZMod p.val) : Targets :=
  fun p => if h : p ∈ V then z p h else 0

theorem extendTarget_apply {V : Panel} (z : ∀ p : IP, p ∈ V → ZMod p.val)
    {p : IP} (hp : p ∈ V) : extendTarget V z p = z p hp := dite_eq_left hp

def ambient (V : Panel) : Grid :=
  ⟨V.lcm IP.h, V.lcm IP.g,
    Nat.pos_of_ne_zero (lcm_ne_zero_iff.mpr fun p _ => p.h_pos.ne'),
    Nat.pos_of_ne_zero (lcm_ne_zero_iff.mpr fun p _ => p.g_pos.ne')⟩

theorem fits_ambient {V : Panel} {p : IP} (hp : p ∈ V) :
    p.grid.Fits (ambient V) := ⟨dvd_lcm hp, dvd_lcm hp⟩

theorem ambient_minimal {V : Panel} {M : Grid} :
    (ambient V).Fits M ↔ ∀ p ∈ V, p.grid.Fits M := by
  exact ⟨fun h _ hp => (fits_ambient hp).trans h,
    fun h => ⟨lcm_dvd fun p hp => (h p hp).1, lcm_dvd fun p hp => (h p hp).2⟩⟩

theorem ambient_mono {V U : Panel} (hv : V ⊆ U) : (ambient V).Fits (ambient U) :=
  ambient_minimal.mpr fun _ hp => fits_ambient (hv hp)

def Avoids (c : Parity) (V : Panel) (z : Targets) : Prop :=
  ∃ x : (ambient V).Torus, ∀ p (hp : p ∈ V), ¬p.fibre c (z p) ((fits_ambient hp).proj x)

/-- Statement (N) from the dossier, universally quantified over parity and targets. -/
def NoCover : Prop := ∀ c V z, Avoids c V z

theorem proj_value {p : IP} {M : Grid} (h : p.grid.Fits M)
    (c : Parity) (z : ZMod p.val) (x : M.Torus) :
    p.fibre c z (h.proj x) ↔ value p.val c x.1.val x.2.val = z := by
  have he : h.proj x = ((x.1.val : ZMod p.grid.h), (x.2.val : ZMod p.grid.g)) :=
    Prod.ext (red_val h.1 x.1) (red_val h.2 x.2)
  rw [he, p.fibre_nat]

theorem avoids_iff (c : Parity) (V : Panel) (z : Targets) :
    Avoids c V z ↔ ∃ a b : ℕ, ∀ p ∈ V, value p.val c a b ≠ z p := by
  constructor
  · rintro ⟨x,hx⟩
    exact ⟨x.1.val,x.2.val,fun p hp =>
      mt (proj_value (fits_ambient hp) c (z p) x).mpr (hx p hp)⟩
  · rintro ⟨a,b,h⟩
    refine ⟨(a,b),fun p hp => ?_⟩
    rw [proj_nat, p.fibre_nat]
    exact h p hp

theorem Avoids.restrict {c : Parity} {V U : Panel} {z : Targets}
    (h : Avoids c U z) (hv : V ⊆ U) : Avoids c V z := by
  obtain ⟨a,b,hab⟩ := (avoids_iff ..).mp h
  exact (avoids_iff ..).mpr ⟨a,b,fun p hp => hab p (hv hp)⟩

def fibres (c : Parity) (z : Targets) (p : IP) : p.grid.Torus → Prop := p.fibre c (z p)

def rounds (M : Grid) (c : Parity) (V : Panel) (z : Targets) :=
  badSets M IP.grid V (fibres c z)

theorem rounds_adapted {M : Grid} {V : Panel} (h : (ambient V).Fits M)
    (c : Parity) (z : Targets) : Adapted (rounds M c V z) :=
  bad_adapted (ambient_minimal.mp h) _

theorem uncovered_iff {M : Grid} {V : Panel} (h : (ambient V).Fits M)
    (c : Parity) (z : Targets) (x : M.States) :
    uncovered (rounds M c V z) x ↔
      ∀ p (hp : p ∈ V), ¬ p.fibre c (z p) ((ambient_minimal.mp h p hp).read x) := by
  constructor
  · intro hx p hp he
    let f := ambient_minimal.mp h p hp
    exact hx ⟨p.grid.top,f.primes_subset p.top_mem⟩
      ⟨p,mem_round.mpr ⟨hp,rfl⟩,f,he⟩
  · rintro hx k ⟨p,hp,_,he⟩
    exact hx p (mem_round.mp hp).1 he

theorem avoids_of_state {M : Grid} {V : Panel} (h : (ambient V).Fits M)
    {c : Parity} {z : Targets} {x : M.States} (hx : uncovered (rounds M c V z) x) :
    Avoids c V z := by
  refine ⟨h.proj (M.crt.symm x),fun p hp => ?_⟩
  rw [Fits.proj_comp]
  exact (uncovered_iff h c z x).mp hx p hp

def tops (V : Panel) := V.image fun p => p.grid.top

/-- The finite price, with all zero rounds suppressed. -/
def bill (V : Panel) (δ : ℕ → ℝ) (W : IP → ℝ) : ℝ :=
  ∑ k ∈ tops V, κ (δ k) * Psi IP.grid V δ W k

def periodWeight (p : IP) : ℝ := 1 / (p.grid.H : ℝ)

theorem psi_unused {V : Panel} {k : ℕ} (hk : k ∉ tops V) (δ : ℕ → ℝ) (W : IP → ℝ) :
    Psi IP.grid V δ W k = 0 := by
  have he : roundAt IP.grid V k = ∅ := by
    refine eq_empty_iff_forall_notMem.mpr ?_
    intro p hp
    exact hk (mem_image.mpr ⟨p,mem_round.mp hp⟩)
  simp [Psi,psi,he]

theorem bill_eq {M : Grid} {V : Panel} (h : (ambient V).Fits M) (δ : ℕ → ℝ) (W : IP → ℝ) :
    bill V δ W = ∑ k : M.Ix, κ (δ k.val) * Psi IP.grid V δ W k.val := by
  have ht : tops V ⊆ M.primes := by
    intro j hj
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hj
    exact (ambient_minimal.mp h p hp).primes_subset p.top_mem
  rw [bill, sum_subset ht (fun j _ hj => by rw [psi_unused hj, mul_zero])]
  exact sum_subtype M.primes (fun _ => Iff.rfl) (fun j => κ (δ j) * Psi IP.grid V δ W j)

theorem subpanel_bound {M : Grid} {V : Panel} (h : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {W : IP → ℝ} (hw : ∀ p ∈ V, p.weight c ≤ W p)
    {B : M.Ix → M.States → Prop} (hb : Adapted B) :
    (∑ k, E B (onGrid M δ) (past k) (fun x => alpha (rounds M c V z) k x ^ 2) /
      (4 * δ k.val * (1 - δ k.val))) ≤ bill V δ W := by
  rw [bill_eq h]
  apply sum_le_sum
  intro k _
  rw [κ,one_div_mul_eq_div]
  exact div_le_div_of_nonneg_right
    (subfamily_second (F := fibres c z) hb hd (ambient_minimal.mp h)
      (fun p _ => p.fibre_matching c _) (fun p hp => (p.omega_le c _).trans (hw p hp)) k)
    (cost_pos (hd k).1 (hd k).2).le

/-- The criterion with any certified upper bounds for the maximal weights. -/
theorem dcrit_bill (c : Parity) (V : Panel) (z : Targets) {δ : ℕ → ℝ}
    (hd : Schedule (onGrid (ambient V) δ)) {W : IP → ℝ}
    (hw : ∀ p ∈ V, p.weight c ≤ W p) (h : bill V δ W < 1) :
    Avoids c V z := by
  have hf := fits_self (ambient V)
  have hb := rounds_adapted hf c z
  obtain ⟨x,hx⟩ := exists_uncovered hb hd
    (lt_of_le_of_lt (subpanel_bound hf c z hd hw hb) h)
  exact avoids_of_state hf (x := x) (c := c) (z := z) hx

/-- Finite D-CRIT with the product of the two actual lcms as the indexing modulus. -/
theorem dcrit (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ)) (W : IP → ℝ)
    (hw : ∀ p ∈ V, p.weight c ≤ W p)
    (h : (∑ k : (ambient V).Ix, κ (δ k.val) * Psi IP.grid V δ W k.val) < 1) :
    ∃ x : (ambient V).Torus, ∀ p (hp : p ∈ V), ¬p.fibre c (z p) ((fits_ambient hp).proj x) := by
  exact dcrit_bill c V z hd hw ((bill_eq (fits_self _) δ W).trans_lt h)

theorem dcrit_period (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ))
    (h : (∑ k : (ambient V).Ix, κ (δ k.val) * Psi IP.grid V δ periodWeight k.val) < 1) :
    Avoids c V z := by
  exact dcrit c V z δ hd periodWeight (fun p _ => p.weight_bound c) h

end AC
