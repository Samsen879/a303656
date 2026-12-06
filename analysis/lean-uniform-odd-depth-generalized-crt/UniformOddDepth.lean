import OddInertNorm

namespace UniformOddDepth

open InertPrime3557 FreshnessLock3557 OddInertNorm

/-- An exact local residual class with a fixed odd inert-prime depth. -/
structure Lock where
  shift : Int
  prime : Nat
  depth : Nat
  residue : Int
  isPrime : IsPrime prime
  inert : prime%4=3
  odd : depth%2=1
  residue_nonneg : 0≤residue
  residue_below : residue<((prime^(depth+1):Nat):Int)
  exact : Depth (prime:Int) depth residue

def Lock.modulus (w : Lock) : Nat := w.prime^(w.depth+1)

def Lock.Fits (w : Lock) (x : Int) : Prop :=
  (x-w.shift)%(w.modulus:Int)=w.residue

theorem Lock.modulus_pos (w : Lock) : 0<w.modulus :=
  Nat.pow_pos (by have := w.isPrime.1; omega)

theorem Lock.residue_mod (w : Lock) : w.residue%(w.modulus:Int)=w.residue :=
  Int.emod_eq_of_lt w.residue_nonneg w.residue_below

theorem congr_iff_dvd (x y m : Int) : x%m=y%m ↔ m∣x-y :=
  Int.emod_eq_emod_iff_emod_sub_eq_zero.trans
    ⟨Int.dvd_of_emod_eq_zero,Int.emod_eq_zero_of_dvd⟩

/-- Convert the residual condition to a congruence of the original value. -/
theorem Lock.fits_iff_original_congr (w : Lock) (x : Int) :
    w.Fits x ↔ x%(w.modulus:Int)=(w.shift+w.residue)%(w.modulus:Int) := by
  change (x-w.shift)%(w.modulus:Int)=w.residue ↔
    x%(w.modulus:Int)=(w.shift+w.residue)%(w.modulus:Int)
  calc
    _ ↔ (x-w.shift)%(w.modulus:Int)=w.residue%(w.modulus:Int) := by rw [w.residue_mod]
    _ ↔ _ := by
      rw [congr_iff_dvd,congr_iff_dvd,show x-w.shift-w.residue=x-(w.shift+w.residue) by omega]

theorem Lock.depth_of_fits {w : Lock} {x : Int} (h : w.Fits x) :
    Depth (w.prime:Int) w.depth (x-w.shift) := by
  have hmod : (x-w.shift)%(w.modulus:Int)=w.residue%(w.modulus:Int) :=
    h.trans w.residue_mod.symm
  have hm : (x-w.shift)%(w.prime:Int)^(w.depth+1)=w.residue%(w.prime:Int)^(w.depth+1) := by
    simpa only [Lock.modulus,Int.natCast_pow] using hmod
  exact (depth_congr hm).mpr w.exact

/-- Build a canonical residue lock from one signed exact-depth witness. -/
def lockAt (x shift : Int) (p e : Nat) (hp : IsPrime p) (hi : p%4=3)
    (ho : e%2=1) (hd : Depth (p:Int) e (x-shift)) : Lock := by
  let m : Int := ((p^(e+1):Nat):Int)
  have hm : 0<m := by
    have h : 0<p^(e+1) := Nat.pow_pos (by have := hp.1; omega)
    exact Int.ofNat_lt.mpr h
  let r := (x-shift)%m
  have hcong : (x-shift)%(p:Int)^(e+1)=r%(p:Int)^(e+1) := by
    rw [← Int.natCast_pow]
    exact (Int.emod_emod _ _).symm
  exact ⟨shift,p,e,r,hp,hi,ho,Int.emod_nonneg _ (by omega),
    Int.emod_lt_of_pos _ hm,(depth_congr hcong).mp hd⟩

theorem lockAt_fits (x shift : Int) (p e : Nat) (hp : IsPrime p) (hi : p%4=3)
    (ho : e%2=1) (hd : Depth (p:Int) e (x-shift)) :
    (lockAt x shift p e hp hi ho hd).Fits x := rfl

/-- The common step uses the lcm, so repeated or nested moduli do not enlarge it. -/
def stride : List Lock → Nat
  | [] => 1
  | w::ws => Nat.lcm w.modulus (stride ws)

theorem stride_pos (ws : List Lock) : 0<stride ws := by
  induction ws with
  | nil => decide
  | cons w ws ih =>
    exact Nat.lcm_pos w.modulus_pos ih

private theorem stride_dvd_nat (ws : List Lock) (n : Nat) :
    stride ws∣n ↔ ∀ w∈ws, w.modulus∣n := by
  induction ws with
  | nil => simp [stride]
  | cons w ws ih => simp [stride,Nat.lcm_dvd_iff,ih]

theorem stride_dvd (ws : List Lock) (z : Int) :
    (stride ws:Int)∣z ↔ ∀ w∈ws, (w.modulus:Int)∣z := by
  simp only [Int.ofNat_dvd_left,stride_dvd_nat]

/-- Any common seed calibrates the entire signed intersection of the locks.
    This equivalence is exact, including whenever some moduli share factors. -/
theorem all_fits_iff (ws : List Lock) {seed : Int}
    (hs : ∀ w∈ws, w.Fits seed) (x : Int) :
    (∀ w∈ws, w.Fits x) ↔ x%(stride ws:Int)=seed%(stride ws:Int) := by
  rw [congr_iff_dvd,stride_dvd]
  constructor
  · intro hx w hw
    apply (congr_iff_dvd _ _ _).mp
    exact ((w.fits_iff_original_congr x).mp (hx w hw)).trans
      ((w.fits_iff_original_congr seed).mp (hs w hw)).symm
  · intro hx w hw
    apply (w.fits_iff_original_congr x).mpr
    exact ((congr_iff_dvd _ _ _).mpr (hx w hw)).trans
      ((w.fits_iff_original_congr seed).mp (hs w hw))

/-- The threshold forces both a positive value and strictly positive residuals. -/
def lowerBound (lower : Int) : List Lock → Int
  | [] => max 1 lower
  | w::ws => max (w.shift+1) (lowerBound lower ws)

theorem lowerBound_spec (lower : Int) (ws : List Lock) :
    0<lowerBound lower ws ∧ lower≤lowerBound lower ws ∧
      ∀ w∈ws, w.shift<lowerBound lower ws := by
  induction ws with
  | nil =>
    exact ⟨Int.lt_of_lt_of_le (by decide) (Int.le_max_left 1 lower),
      Int.le_max_right 1 lower,by simp⟩
  | cons w ws ih =>
    have htail : lowerBound lower ws≤lowerBound lower (w::ws) := Int.le_max_right _ _
    have hhead : w.shift+1≤lowerBound lower (w::ws) := Int.le_max_left _ _
    refine ⟨Int.lt_of_lt_of_le ih.1 htail,Int.le_trans ih.2.1 htail,?_⟩
    intro a ha
    rcases List.mem_cons.mp ha with rfl | ha
    · omega
    · exact Int.lt_of_lt_of_le (ih.2.2 a ha) htail

/-- The unique representative in the first stride-length block above cutoff. -/
def first (lower seed : Int) (ws : List Lock) : Int :=
  lowerBound lower ws+(seed-lowerBound lower ws)%(stride ws:Int)

theorem first_spec (lower seed : Int) (ws : List Lock) :
    lowerBound lower ws≤first lower seed ws ∧
      first lower seed ws<lowerBound lower ws+(stride ws:Int) ∧
      first lower seed ws%(stride ws:Int)=seed%(stride ws:Int) := by
  have hd : 0<(stride ws:Int) := by exact_mod_cast stride_pos ws
  have hl := Int.emod_nonneg (seed-lowerBound lower ws) (by omega : (stride ws:Int)≠0)
  have hh := Int.emod_lt_of_pos (seed-lowerBound lower ws) hd
  refine ⟨by unfold first; omega,by unfold first; omega,?_⟩
  unfold first
  rw [Int.add_emod_emod,show lowerBound lower ws+(seed-lowerBound lower ws)=seed by omega]

private theorem first_progression_congr (lower seed : Int) (ws : List Lock) (t : Int) :
    (first lower seed ws+(stride ws:Int)*t)%(stride ws:Int)=seed%(stride ws:Int) := by
  rw [Int.add_mul_emod_self_left,(first_spec lower seed ws).2.2]

/-- The exact congruences hold at every signed index. Positivity is
    supplied separately on the nonnegative tail. -/
theorem signed_progression_fits (ws : List Lock) (lower seed : Int)
    (hs : ∀ w∈ws, w.Fits seed) (t : Int) :
    ∀ w∈ws, w.Fits (first lower seed ws+(stride ws:Int)*t) :=
  (all_fits_iff ws hs _).mpr (first_progression_congr lower seed ws t)

/-- Above the threshold, the intersection is exactly one half-infinite
    progression. The step is the lcm and the first value is canonical. -/
theorem tail_iff_progression (ws : List Lock) (lower seed : Int)
    (hs : ∀ w∈ws, w.Fits seed) (x : Int) :
    (lowerBound lower ws≤x ∧ ∀ w∈ws, w.Fits x) ↔
      ∃ t : Int, 0≤t ∧ x=first lower seed ws+(stride ws:Int)*t := by
  have hf := first_spec lower seed ws
  have hpos : 0<(stride ws:Int) := by exact_mod_cast stride_pos ws
  constructor
  · rintro ⟨hl,hx⟩
    have hm := ((all_fits_iff ws hs x).mp hx).trans hf.2.2.symm
    obtain ⟨t,ht⟩ := (congr_iff_dvd _ _ _).mp hm
    refine ⟨t,?_,by omega⟩
    by_cases ht' : 0≤t
    · exact ht'
    · have hmul := Int.mul_le_mul_of_nonneg_left (show t≤ -1 by omega) (Int.le_of_lt hpos)
      omega
  · rintro ⟨t,ht,rfl⟩
    exact ⟨by have := Int.mul_nonneg (Int.le_of_lt hpos) ht; omega,
      signed_progression_fits ws lower seed hs t⟩

/-- Uniform arithmetic exclusion on a common progression built explicitly
    from the local residue locks and one compatible seed. -/
theorem uniform_exclusion (ws : List Lock) (lower seed : Int)
    (hs : ∀ w∈ws, w.Fits seed) :
    0<stride ws ∧ 0<first lower seed ws ∧ lower≤first lower seed ws ∧
      ∀ t : Int, 0≤t → ∀ w∈ws,
        let x := first lower seed ws+(stride ws:Int)*t
        0<x-w.shift ∧ w.Fits x ∧ Depth (w.prime:Int) w.depth (x-w.shift) ∧
           ¬ TwoSquares (x-w.shift) := by
  have hb := lowerBound_spec lower ws
  have hf := (first_spec lower seed ws).1
  refine ⟨stride_pos ws,Int.lt_of_lt_of_le hb.1 hf,Int.le_trans hb.2.1 hf,?_⟩
  intro t ht w hw
  let x := first lower seed ws+(stride ws:Int)*t
  have hx := (tail_iff_progression ws lower seed hs x).mpr ⟨t,ht,rfl⟩
  have hp : 0<x-w.shift := by have := hb.2.2 w hw; have := hx.1; omega
  have hr := hx.2 w hw
  have hd := w.depth_of_fits hr
  exact ⟨hp,hr,hd,odd_integer_depth (Int.le_of_lt hp) w.isPrime w.inert w.odd hd⟩

end UniformOddDepth

#print axioms UniformOddDepth.Lock.depth_of_fits
#print axioms UniformOddDepth.lockAt_fits
#print axioms UniformOddDepth.stride_dvd
#print axioms UniformOddDepth.all_fits_iff
#print axioms UniformOddDepth.first_spec
#print axioms UniformOddDepth.signed_progression_fits
#print axioms UniformOddDepth.tail_iff_progression
#print axioms UniformOddDepth.uniform_exclusion
