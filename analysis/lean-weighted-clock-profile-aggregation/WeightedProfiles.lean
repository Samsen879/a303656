import OrdinaryRowBridge

open MovingOffset.FiniteClocks

namespace MovingOffset.WeightedClocks

/-- Sum an executable table over the canonical residues 0 through n - 1. -/
def sumRange (n : Nat) (f : Nat → Nat) : Nat :=
  ((List.range n).map f).sum

theorem sumRange_congr {n : Nat} {f g : Nat → Nat}
    (h : ∀ i < n, f i = g i) : sumRange n f = sumRange n g := by
  unfold sumRange
  rw [List.map_inj_left.mpr (fun i hi => h i (List.mem_range.mp hi))]

@[simp] theorem sumRange_zero (f : Nat → Nat) : sumRange 0 f = 0 := rfl

theorem sumRange_succ (n : Nat) (f : Nat → Nat) :
    sumRange (n + 1) f = sumRange n f + f n := by
  simp [sumRange, List.range_succ, List.sum_append_nat]

theorem sumRange_add (m n : Nat) (f : Nat → Nat) :
    sumRange (m + n) f = sumRange m f + sumRange n (fun i => f (m + i)) := by
  simp [sumRange, List.range_add, List.sum_append_nat, Function.comp_def]

theorem sumRange_add_fun (n : Nat) (f g : Nat → Nat) :
    sumRange n (fun i => f i + g i) = sumRange n f + sumRange n g := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [sumRange_succ, ih]
    omega

theorem sumRange_mul_left (n c : Nat) (f : Nat → Nat) :
    sumRange n (fun i => c * f i) = c * sumRange n f := by
  induction n with
  | zero => simp
  | succ n ih => rw [sumRange_succ, ih, sumRange_succ, Nat.mul_add]

theorem sumRange_mul_right (n c : Nat) (f : Nat → Nat) :
    sumRange n (fun i => f i * c) = sumRange n f * c := by
  simpa only [Nat.mul_comm] using sumRange_mul_left n c f

private theorem sumRange_const_zero (n : Nat) : sumRange n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [sumRange_succ, ih, Nat.add_zero]

/-- A complete block breaks into exact rows a + m*k with each a < m. -/
theorem sumRange_grid (m n : Nat) (f : Nat → Nat) :
    sumRange (m * n) f = sumRange m (fun a => sumRange n (fun k => f (a + m * k))) := by
  induction n with
  | zero => simp only [Nat.mul_zero, sumRange_zero, sumRange_const_zero]
  | succ n ih =>
    rw [Nat.mul_succ, sumRange_add, ih]
    simp only [sumRange_succ, sumRange_add_fun, Nat.add_comm (m * n)]

private theorem affinePermutation (a m n : Nat) (hn : 0 < n) (hcop : Nat.Coprime m n) :
    List.Perm ((List.range n).map (fun k => (a + m*k) % n)) (List.range n) := by
  have hmem (b : Nat) :
      b ∈ (List.range n).map (fun k => (a + m*k) % n) ↔ b ∈ List.range n := by
    simp only [List.mem_map, List.mem_range]
    constructor
    · rintro ⟨k, _, rfl⟩
      exact Nat.mod_lt _ hn
    · intro hb
      obtain ⟨k, hk, he⟩ := crtAlong a m b n hn hcop
      exact ⟨k, hk, he.trans (Nat.mod_eq_of_lt hb)⟩
  have hnodup : ((List.range n).map (fun k => (a + m*k) % n)).Nodup := by
    rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
    apply List.nodup_range.imp_of_mem
    intro k j hk hj hne he
    have hr := addMulResidueCancel hcop he
    rw [Nat.mod_eq_of_lt (List.mem_range.mp hk), Nat.mod_eq_of_lt (List.mem_range.mp hj)] at hr
    exact hne hr
  apply List.perm_iff_count.mpr
  intro b
  simp only [hnodup.count, List.nodup_range.count, hmem]

/-- Every quotient digit occurs once through an affine coprime clock. -/
theorem sumRange_affine (a m n : Nat) (hn : 0 < n) (hcop : Nat.Coprime m n)
    (f : Nat → Nat) :
    sumRange n (fun k => f ((a + m*k) % n)) = sumRange n f := by
  simpa [sumRange, Function.comp_def] using ((affinePermutation a m n hn hcop).map f).sum_nat

/-- A quotient clock has a nonzero modulus and an exact weight for each
shared residue and quotient residue. Boolean survival uses weights 0 and 1. -/
structure ClockProfile where
  modulus : Nat
  positive : 0 < modulus
  weight : Nat → Nat → Nat

def quotientPeriod (clocks : List ClockProfile) : Nat :=
  (clocks.map ClockProfile.modulus).foldr (· * ·) 1

def jointWeight (clocks : List ClockProfile) (a k : Nat) : Nat :=
  (clocks.map (fun c => c.weight a (k % c.modulus))).foldr (· * ·) 1

def profileMass (clocks : List ClockProfile) (a : Nat) : Nat :=
  clocks.foldr (fun c r => sumRange c.modulus (c.weight a) * r) 1

theorem quotientPeriod_pos (clocks : List ClockProfile) : 0 < quotientPeriod clocks := by
  induction clocks with
  | nil => decide
  | cons c cs ih => exact Nat.mul_pos c.positive ih

private theorem modulus_dvd_period {c : ClockProfile} {clocks : List ClockProfile}
    (hc : c ∈ clocks) : c.modulus ∣ quotientPeriod clocks := by
  induction clocks with
  | nil => simp at hc
  | cons d ds ih =>
    change c.modulus ∣ d.modulus * quotientPeriod ds
    rcases List.mem_cons.mp hc with rfl | hc
    · exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_trans (ih hc) (Nat.dvd_mul_left _ _)

private theorem jointWeight_mod (clocks : List ClockProfile) (a k : Nat) :
    jointWeight clocks a (k % quotientPeriod clocks) = jointWeight clocks a k := by
  unfold jointWeight
  have same : clocks.map (fun c => c.weight a ((k % quotientPeriod clocks) % c.modulus)) =
      clocks.map (fun c => c.weight a (k % c.modulus)) := by
    apply List.map_inj_left.mpr
    intro c hc
    rw [Nat.mod_mod_of_dvd k (modulus_dvd_period hc)]
  rw [same]

private theorem coprime_period (q : Nat) (clocks : List ClockProfile)
    (hc : ∀ c ∈ clocks, Nat.Coprime q c.modulus) :
    Nat.Coprime q (quotientPeriod clocks) := by
  induction clocks with
  | nil => simp [quotientPeriod, Nat.Coprime]
  | cons c cs ih =>
    exact (hc c (by simp)).mul_right (ih (fun d hd => hc d (List.mem_cons_of_mem _ hd)))

/-- After fixing the exact shared residue, the quotient-clock masses
multiply over one complete quotient block. -/
theorem rowMass (clocks : List ClockProfile)
    (hcop : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus)) (a : Nat) :
    sumRange (quotientPeriod clocks) (jointWeight clocks a) = profileMass clocks a := by
  induction clocks with
  | nil => rfl
  | cons c cs ih =>
    obtain ⟨hhead, htail⟩ := List.pairwise_cons.mp hcop
    let M := quotientPeriod cs
    have hc : Nat.Coprime M c.modulus := (coprime_period c.modulus cs hhead).symm
    change sumRange (c.modulus * M) (fun k => c.weight a (k % c.modulus) * jointWeight cs a k) =
      sumRange c.modulus (c.weight a) * profileMass cs a
    rw [Nat.mul_comm c.modulus M, sumRange_grid]
    have row (b : Nat) (hb : b < M) :
        sumRange c.modulus (fun k => c.weight a ((b + M*k) % c.modulus) *
            jointWeight cs a (b + M*k)) =
          sumRange c.modulus (c.weight a) * jointWeight cs a b := by
      have periodic (k : Nat) : jointWeight cs a (b + M*k) = jointWeight cs a b := by
        calc
          jointWeight cs a (b + M*k) = jointWeight cs a ((b + M*k) % M) :=
            (jointWeight_mod cs a _).symm
          _ = jointWeight cs a b := by rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hb]
      simp only [periodic, sumRange_mul_right, sumRange_affine b M c.modulus c.positive hc]
    rw [sumRange_congr row, sumRange_mul_left, ih htail]

/-- Address k determines the exact shared row k % shared and its quotient k / shared. -/
def addressWeight (shared : Nat) (classWeight : Nat → Nat) (clocks : List ClockProfile) (k : Nat) : Nat :=
  classWeight (k % shared) * jointWeight clocks (k % shared) (k / shared)

def aggregateMass (shared : Nat) (classWeight : Nat → Nat) (clocks : List ClockProfile) : Nat :=
  sumRange shared (fun a => classWeight a * profileMass clocks a)

/-- Exact weighted aggregation over one complete shared-and-quotient block. -/
theorem weightedProfileAggregation (shared : Nat) (hs : 0 < shared) (classWeight : Nat → Nat)
    (clocks : List ClockProfile)
    (hcop : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus)) :
    sumRange (shared * quotientPeriod clocks) (addressWeight shared classWeight clocks) =
      aggregateMass shared classWeight clocks := by
  rw [sumRange_grid]
  apply sumRange_congr
  intro a ha
  have rem (k : Nat) : (a + shared*k) % shared = a := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha]
  have quo (k : Nat) : (a + shared*k) / shared = k := by
    rw [Nat.add_mul_div_left a k hs, Nat.div_eq_of_lt ha, Nat.zero_add]
  simp only [addressWeight, rem, quo, sumRange_mul_left, rowMass clocks hcop]


/-- The canonical representative modulo shared*q, expressed in its exact shared row. -/
theorem sharedQuotientResidue (n shared q : Nat) (hs : 0 < shared) (hq : 0 < q) :
    n % (shared*q) = n % shared + shared * ((n / shared) % q) := by
  let a := n % shared
  let k := n / shared
  have ha : a < shared := Nat.mod_lt _ hs
  have hk : k % q < q := Nat.mod_lt _ hq
  have hbound : a + shared * (k % q) < shared*q := by
    have hm := Nat.mul_le_mul_left shared (show k % q + 1 ≤ q by omega)
    rw [Nat.mul_succ] at hm
    omega
  calc
    n % (shared*q) = (a + shared*k) % (shared*q) :=
      congrArg (· % (shared*q)) (Nat.mod_add_div n shared).symm
    _ = (a + shared*(k % q)) % (shared*q) := by
      rw [← Nat.mul_mod_mul_left shared, Nat.add_mod_mod]
    _ = a + shared*(k % q) := Nat.mod_eq_of_lt hbound

/-- Read a table indexed by absolute residues modulo shared*q as a quotient clock. -/
def ClockProfile.ofAbsolute (shared q : Nat) (hq : 0 < q) (table : Nat → Nat) : ClockProfile :=
  ⟨q, hq, fun a b => table (a + shared*b)⟩

theorem ClockProfile.ofAbsolute_apply (shared q n : Nat) (hs : 0 < shared)
    (hq : 0 < q) (table : Nat → Nat) :
    (ClockProfile.ofAbsolute shared q hq table).weight (n % shared) ((n / shared) % q) =
      table (n % (shared*q)) := by
  simp only [ClockProfile.ofAbsolute, sharedQuotientResidue n shared q hs hq]

/-- A raw executable weight table can use the aggregation as soon as its
profile has been identified on the exact canonical addresses. -/
theorem weightedProfileAggregationFrom (shared : Nat) (hs : 0 < shared)
    (classWeight : Nat → Nat) (clocks : List ClockProfile)
    (hcop : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus)) (raw : Nat → Nat)
    (cert : ∀ k < shared * quotientPeriod clocks, raw k = addressWeight shared classWeight clocks k) :
    sumRange (shared * quotientPeriod clocks) raw = aggregateMass shared classWeight clocks :=
  (sumRange_congr cert).trans (weightedProfileAggregation shared hs classWeight clocks hcop)

theorem addressWeight_add_period (shared : Nat) (hs : 0 < shared) (classWeight : Nat → Nat)
    (clocks : List ClockProfile) (k rounds : Nat) :
    addressWeight shared classWeight clocks (k + (shared * quotientPeriod clocks) * rounds) =
      addressWeight shared classWeight clocks k := by
  let period := quotientPeriod clocks
  have hr : (k + (shared * period) * rounds) % shared = k % shared := by
    rw [Nat.mul_assoc, Nat.add_mul_mod_self_left]
  have hq : (k + (shared * period) * rounds) / shared = k / shared + period * rounds := by
    rw [Nat.mul_assoc, Nat.add_mul_div_left _ _ hs]
  unfold addressWeight
  rw [hr, hq]
  congr 1
  calc
    jointWeight clocks (k % shared) (k / shared + period * rounds) =
        jointWeight clocks (k % shared) ((k / shared + period * rounds) % period) :=
      (jointWeight_mod clocks (k % shared) _).symm
    _ = jointWeight clocks (k % shared) (k / shared % period) := by rw [Nat.add_mul_mod_self_left]
    _ = jointWeight clocks (k % shared) (k / shared) := jointWeight_mod clocks (k % shared) _

/-- An arbitrary finite number of complete blocks has the corresponding exact total weight. -/
theorem weightedCompleteBlocks (shared : Nat) (hs : 0 < shared) (classWeight : Nat → Nat)
    (clocks : List ClockProfile)
    (hcop : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus)) (rounds : Nat) :
    sumRange ((shared * quotientPeriod clocks) * rounds) (addressWeight shared classWeight clocks) =
      rounds * aggregateMass shared classWeight clocks := by
  induction rounds with
  | zero => simp
  | succ rounds ih =>
    let period := shared * quotientPeriod clocks
    rw [Nat.mul_succ, sumRange_add, ih]
    have shifted :
        sumRange period (fun k => addressWeight shared classWeight clocks (period * rounds + k)) =
          sumRange period (addressWeight shared classWeight clocks) := by
      apply sumRange_congr
      intro k _
      rw [Nat.add_comm (period * rounds)]
      exact addressWeight_add_period shared hs classWeight clocks k rounds
    rw [shifted, weightedProfileAggregation shared hs classWeight clocks hcop, Nat.succ_mul]


private theorem sumRange_swap (m n : Nat) (f : Nat → Nat → Nat) :
    sumRange m (fun a => sumRange n (f a)) =
      sumRange n (fun b => sumRange m (fun a => f a b)) := by
  induction m with
  | zero => simp only [sumRange_zero, sumRange_const_zero]
  | succ m ih =>
    simp only [sumRange_succ, sumRange_add_fun, ih]

private theorem sumRange_pick (n a : Nat) (f : Nat → Nat) :
    sumRange n (fun i => if i = a then f i else 0) = if a < n then f a else 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sumRange_succ, ih]
    by_cases h : n = a
    · subst a
      simp
    · have hlt : a < n + 1 ↔ a < n := by omega
      simp [h, hlt]

/-- Total weight of the exact shared residues that carry one profile label. -/
def profileMultiplicity (shared : Nat) (classWeight label : Nat → Nat) (p : Nat) : Nat :=
  sumRange shared (fun a => if label a = p then classWeight a else 0)

/-- Regroup a finite shared residue sum using certified profile labels and masses. -/
theorem aggregateGrouped (shared labels : Nat) (classWeight label profile : Nat → Nat)
    (hlabel : ∀ a < shared, label a < labels) :
    sumRange shared (fun a => classWeight a * profile (label a)) =
      sumRange labels (fun p => profileMultiplicity shared classWeight label p * profile p) := by
  let contribution := fun a p => (if label a = p then classWeight a else 0) * profile p
  calc
    _ = sumRange shared (fun a => sumRange labels (contribution a)) := by
      apply sumRange_congr
      intro a ha
      symm
      have eq : sumRange labels (contribution a) =
          sumRange labels (fun p => if p = label a then classWeight a * profile p else 0) := by
        apply sumRange_congr
        intro p _
        by_cases hp : p = label a
        · subst p
          simp [contribution]
        · simp [contribution, hp, Ne.symm hp]
      rw [eq, sumRange_pick, if_pos (hlabel a ha)]
    _ = sumRange labels (fun p => sumRange shared (fun a => contribution a p)) :=
      sumRange_swap shared labels contribution
    _ = _ := by
      apply sumRange_congr
      intro p _
      exact sumRange_mul_right shared (profile p) (fun a => if label a = p then classWeight a else 0)

/-- Shared residues may be compressed by profile label once their exact
local product masses and label bounds have been certified. -/
theorem weightedProfileAggregationGrouped (shared : Nat) (hs : 0 < shared)
    (classWeight : Nat → Nat) (clocks : List ClockProfile)
    (hcop : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus))
    (labels : Nat) (label profile : Nat → Nat) (hlabel : ∀ a < shared, label a < labels)
    (hprofile : ∀ a < shared, profileMass clocks a = profile (label a)) :
    sumRange (shared * quotientPeriod clocks) (addressWeight shared classWeight clocks) =
      sumRange labels (fun p => profileMultiplicity shared classWeight label p * profile p) := by
  calc
    _ = aggregateMass shared classWeight clocks := weightedProfileAggregation shared hs classWeight clocks hcop
    _ = sumRange shared (fun a => classWeight a * profile (label a)) :=
      sumRange_congr (fun a ha => congrArg (classWeight a * ·) (hprofile a ha))
    _ = _ := aggregateGrouped shared labels classWeight label profile hlabel

end MovingOffset.WeightedClocks
