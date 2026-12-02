import AffineCycle

namespace SignedGate

open AffineCycle

/-- The physical progression is origin + stride*t, and the gate is target modulo modulus. -/
structure Gate where
  origin : Int
  stride : Nat
  target : Int
  modulus : Nat

def Gate.g (c : Gate) : Int := c.stride.gcd c.modulus
def Gate.M (c : Gate) : Int := (c.stride / c.stride.gcd c.modulus : Nat)
def Gate.N (c : Gate) : Int := (c.modulus / c.stride.gcd c.modulus : Nat)
def Gate.delta (c : Gate) : Int := c.target-c.origin
def Gate.coord (c : Gate) (t : Int) : Int := c.origin+(c.stride : Int)*t
def Gate.Compatible (c : Gate) : Prop := c.g ∣ c.delta

instance (c : Gate) : Decidable c.Compatible :=
  inferInstanceAs (Decidable (c.g ∣ c.delta))

def Gate.InverseOK (c : Gate) (i : Int) : Prop :=
  c.N = 1 ∨ Congr c.N (c.M*i) 1

instance (c : Gate) (i : Int) : Decidable (c.InverseOK i) :=
  inferInstanceAs (Decidable (c.N = 1 ∨ Congr c.N (c.M*i) 1))

def Gate.residue (c : Gate) (i : Int) : Int := ((c.delta/c.g)*i)%c.N

theorem gcd_factors {c : Gate} (hm : 0 < c.stride) (hn : 0 < c.modulus) :
    0 < c.g ∧ 0 < c.N ∧ c.g*c.M = c.stride ∧ c.g*c.N = c.modulus := by
  have hg := Nat.gcd_pos_of_pos_left c.modulus hm
  have h := Nat.gcd_dvd_right c.stride c.modulus
  have hd := Nat.div_pos (Nat.le_of_dvd hn h) hg
  have em := Nat.mul_div_cancel' (Nat.gcd_dvd_left c.stride c.modulus)
  have en := Nat.mul_div_cancel' h
  exact ⟨by unfold Gate.g; omega,by unfold Gate.N; omega,
    by unfold Gate.g Gate.M; rw [← Int.natCast_mul,em],
    by unfold Gate.g Gate.N; rw [← Int.natCast_mul,en]⟩

theorem reduced_coprime (c : Gate) (hm : 0 < c.stride) :
    (c.stride/c.stride.gcd c.modulus).gcd (c.modulus/c.stride.gcd c.modulus) = 1 :=
  Nat.gcd_div_gcd_div_gcd_of_pos_left hm

/-- Divide by the gcd only on the compatible branch. -/
theorem reduce_gate {c : Gate} (hm : 0 < c.stride) (hn : 0 < c.modulus) (t : Int) :
    Congr c.modulus (c.coord t) c.target ↔ c.Compatible ∧ Congr c.N (c.M*t) (c.delta/c.g) := by
  obtain ⟨hg,_,eM,eN⟩ := gcd_factors hm hn
  have hDiff : c.coord t-c.target = (c.stride : Int)*t-c.delta := by
    unfold Gate.coord Gate.delta
    omega
  simp only [congr_iff_dvd,hDiff]
  have cancel {hd : c.Compatible} :
      (c.modulus : Int) ∣ (c.stride : Int)*t-c.delta ↔ c.N ∣ c.M*t-c.delta/c.g := by
    have hdiv := Int.mul_ediv_cancel_of_dvd hd
    have he : c.g*(c.M*t-c.delta/c.g) = (c.stride : Int)*t-c.delta := by
      rw [Int.mul_sub,← Int.mul_assoc,eM,hdiv]
    rw [← he,← eN,Int.mul_dvd_mul_iff_left (by omega : c.g ≠ 0)]
  constructor
  · intro h
    have hnG : c.g ∣ (c.modulus : Int) := ⟨c.N,eN.symm⟩
    have hmG : c.g ∣ (c.stride : Int)*t := ⟨c.M*t,by rw [← Int.mul_assoc,eM]⟩
    have hD := Int.dvd_sub hmG (Int.dvd_trans hnG h)
    rw [show (c.stride : Int)*t-((c.stride : Int)*t-c.delta) = c.delta by omega] at hD
    exact ⟨hD,(cancel (hd := hD)).mp h⟩
  · rintro ⟨hD,hr⟩
    exact (cancel (hd := hD)).mpr hr

private theorem mul_inverse_iff {q M b i t : Int} (hi : Congr q (M*i) 1) :
    Congr q (M*t) b ↔ Congr q t (b*i) := by
  constructor
  · intro h
    have hM := Congr.mul h (show Congr q i i from rfl)
    rw [show M*t*i=t*(M*i) by ac_rfl] at hM
    have hI := Congr.mul (show Congr q t t from rfl) hi
    rw [Int.mul_one] at hI
    exact hI.symm.trans hM
  · intro h
    have hM := Congr.mul h (show Congr q M M from rfl)
    rw [Int.mul_comm t M,show b*i*M = b*(M*i) by ac_rfl] at hM
    have hI := Congr.mul (show Congr q b b from rfl) hi
    rw [Int.mul_one] at hI
    exact hM.trans hI

/-- The quotient class is canonical. Modulus one needs no inverse. -/
theorem quotient_gate {c : Gate} {i : Int} (hm : 0 < c.stride) (hn : 0 < c.modulus)
    (hInv : c.Compatible → c.InverseOK i) (t : Int) :
    Congr c.modulus (c.coord t) c.target ↔ c.Compatible ∧ Congr c.N t (c.residue i) := by
  rw [reduce_gate hm hn t]
  apply and_congr_right
  intro h
  rcases hInv h with hOne | hUnit
  · simp [Congr,hOne]
  · rw [mul_inverse_iff hUnit]
    unfold Congr Gate.residue
    rw [Int.emod_emod]

theorem no_hit_of_incompatible {c : Gate} (hm : 0 < c.stride) (hn : 0 < c.modulus)
    (h : ¬ c.Compatible) (t : Int) : ¬ Congr c.modulus (c.coord t) c.target :=
  fun ht => h ((reduce_gate hm hn t).mp ht).1

def classCount (period residue L U : Int) : Nat :=
  (upper period residue U-lower period residue L+1).toNat

private theorem lower_le_iff {m r L t : Int} (hm : 0 < m) :
    lower m r L ≤ t ↔ L ≤ r+m*t := by
  have h := Int.le_ediv_iff_mul_le (a := -t) (b := r-L) hm
  rw [Int.neg_mul,Int.mul_comm t m] at h
  unfold lower
  omega

/-- Equivalent floor difference used by signed-window implementations. -/
theorem classCount_floor {m r L U : Int} (hm : 0 < m) :
    classCount m r L U = ((U-r)/m-(L-1-r)/m).toNat := by
  let q := (L-1-r)/m
  have hLo : q*m ≤ L-1-r := (Int.le_ediv_iff_mul_le hm).mp (Int.le_refl q)
  have hHi : L-1-r < (q+1)*m := (Int.ediv_lt_iff_lt_mul hm).mp (by omega)
  have h₁ : lower m r L ≤ q+1 := (lower_le_iff hm).mpr (by
    rw [Int.mul_comm m (q+1)]
    omega)
  have h₂ : ¬ lower m r L ≤ q := by
    intro hh
    have h := (lower_le_iff hm).mp hh
    rw [Int.mul_comm m q] at h
    omega
  have he : lower m r L = q+1 := by omega
  unfold classCount upper
  rw [he]
  unfold q
  congr 1
  omega

/-- Only hits are represented in this specification list. The counter is just arithmetic. -/
def classHits (period residue L U : Int) : List Int :=
  (List.range (classCount period residue L U)).map
    (fun (j : Nat) => residue+period*(lower period residue L+(j : Int)))

theorem classHits_mem {m r L U x : Int} (hm : 0 < m) :
    x ∈ classHits m r L U ↔ L ≤ x ∧ x ≤ U ∧ Congr m x r := by
  simp only [classHits,List.mem_map,List.mem_range]
  constructor
  · rintro ⟨j,hj,rfl⟩
    unfold classCount at hj
    have hCut := (interval_coordinates (r := r) (L := L) (U := U) (k := lower m r L+(j : Int)) hm).mpr
      ⟨by omega,by omega⟩
    exact ⟨hCut.1,hCut.2,congr_iff_dvd.mpr ⟨lower m r L+j,by omega⟩⟩
  · rintro ⟨hL,hU,hR⟩
    obtain ⟨t,ht⟩ := congr_iff_dvd.mp hR
    have he : x = r+m*t := by omega
    rw [he] at hL hU
    have hCut := (interval_coordinates hm).mp ⟨hL,hU⟩
    obtain ⟨j,hj⟩ := Int.exists_add_of_le hCut.1
    have hU' := hCut.2
    rw [hj] at hU'
    exact ⟨j,by unfold classCount; omega,by rw [← hj,← he]⟩

theorem classHits_nodup {m r L U : Int} (hm : 0 < m) : (classHits m r L U).Nodup := by
  unfold classHits
  apply List.pairwise_map.mpr
  apply List.nodup_range.imp
  intro i j hne he
  have hArg := Int.eq_of_mul_eq_mul_left (by omega : m ≠ 0)
    (show m*(lower m r L+(i : Int)) = m*(lower m r L+(j : Int)) by omega)
  exact hne (by omega)

theorem classHits_length (m r L U : Int) : (classHits m r L U).length = classCount m r L U := by
  simp only [classHits,List.length_map,List.length_range]

def Gate.first (c : Gate) (L : Int) : Int := lower c.stride c.origin L
def Gate.last (c : Gate) (U : Int) : Int := upper c.stride c.origin U

def Gate.hits (c : Gate) (i L U : Int) : List Int :=
  if c.Compatible then
    (classHits c.N (c.residue i) (c.first L) (c.last U)).map c.coord
  else []

def Gate.count (c : Gate) (i L U : Int) : Nat :=
  if c.Compatible then classCount c.N (c.residue i) (c.first L) (c.last U) else 0

def Gate.accepts (c : Gate) (L U x : Int) : Prop :=
  L ≤ x ∧ x ≤ U ∧ Congr c.stride x c.origin ∧ Congr c.modulus x c.target

private theorem quotient_hits_mem {c : Gate} {i L U t : Int}
    (hm : 0 < c.stride) (hn : 0 < c.modulus) (hc : c.Compatible) (hi : c.InverseOK i) :
    t ∈ classHits c.N (c.residue i) (c.first L) (c.last U) ↔
      (L ≤ c.coord t ∧ c.coord t ≤ U) ∧ Congr c.modulus (c.coord t) c.target := by
  have hn' := (gcd_factors hm hn).2.1
  rw [classHits_mem hn',quotient_gate hm hn (fun _ => hi)]
  change (lower c.stride c.origin L ≤ t ∧ t ≤ upper c.stride c.origin U ∧
    Congr c.N t (c.residue i)) ↔
      (L ≤ c.coord t ∧ c.coord t ≤ U) ∧ c.Compatible ∧ Congr c.N t (c.residue i)
  rw [← and_assoc,← interval_coordinates (by omega : 0 < (c.stride : Int))]
  simp only [hc,true_and,Gate.coord]

theorem hits_mem {c : Gate} {i L U x : Int} (hm : 0 < c.stride) (hn : 0 < c.modulus)
    (hi : c.Compatible → c.InverseOK i) :
    x ∈ c.hits i L U ↔ c.accepts L U x := by
  have coordinates (hx : Congr c.stride x c.origin) : ∃ t : Int, x = c.coord t := by
    obtain ⟨t,h⟩ := congr_iff_dvd.mp hx
    exact ⟨t,by unfold Gate.coord; omega⟩
  by_cases hc : c.Compatible
  · simp only [Gate.hits,if_pos hc,List.mem_map,Gate.accepts]
    constructor
    · rintro ⟨t,ht,rfl⟩
      have h := (quotient_hits_mem hm hn hc (hi hc)).mp ht
      have hParent : Congr c.stride (c.coord t) c.origin := by
        apply congr_iff_dvd.mpr
        refine ⟨t,?_⟩
        unfold Gate.coord
        omega
      exact ⟨h.1.1,h.1.2,hParent,h.2⟩
    · rintro ⟨hl,hu,hParent,hGate⟩
      obtain ⟨t,rfl⟩ := coordinates hParent
      exact ⟨t,(quotient_hits_mem hm hn hc (hi hc)).mpr ⟨⟨hl,hu⟩,hGate⟩,rfl⟩
  · simp only [Gate.hits,if_neg hc,List.not_mem_nil,false_iff,Gate.accepts]
    rintro ⟨_,_,hParent,hGate⟩
    obtain ⟨t,rfl⟩ := coordinates hParent
    exact no_hit_of_incompatible hm hn hc t hGate

/-- The intersection can be reused as one physical progression for a subsequent gate. -/
theorem accepts_one_class {c : Gate} {i L U x : Int}
    (hm : 0 < c.stride) (hn : 0 < c.modulus) (hc : c.Compatible) (hi : c.InverseOK i) :
    c.accepts L U x ↔
      L ≤ x ∧ x ≤ U ∧ Congr ((c.stride : Int)*c.N) x (c.coord (c.residue i)) := by
  constructor
  · rintro ⟨hL,hU,hPar,hGate⟩
    obtain ⟨t,ht⟩ := congr_iff_dvd.mp hPar
    have he : x = c.coord t := by unfold Gate.coord; omega
    rw [he] at hGate
    obtain ⟨k,hk⟩ := congr_iff_dvd.mp ((quotient_gate hm hn (fun _ => hi) t).mp hGate).2
    refine ⟨hL,hU,congr_iff_dvd.mpr ⟨k,?_⟩⟩
    rw [he]
    unfold Gate.coord
    calc
      c.origin+(c.stride : Int)*t-(c.origin+(c.stride : Int)*c.residue i) =
          (c.stride : Int)*(t-c.residue i) := by grind
      _ = (c.stride : Int)*c.N*k := by rw [hk,Int.mul_assoc]
  · rintro ⟨hL,hU,hClass⟩
    obtain ⟨k,hk⟩ := congr_iff_dvd.mp hClass
    let t := c.residue i+c.N*k
    have he : x = c.coord t := by
      unfold Gate.coord t at *
      grind
    refine ⟨hL,hU,congr_iff_dvd.mpr ⟨t,by rw [he]; unfold Gate.coord; omega⟩,?_⟩
    rw [he,quotient_gate hm hn (fun _ => hi)]
    exact ⟨hc,congr_iff_dvd.mpr ⟨k,by unfold t; omega⟩⟩

theorem hits_nodup {c : Gate} {i L U : Int} (hm : 0 < c.stride) (hn : 0 < c.modulus) :
    (c.hits i L U).Nodup := by
  unfold Gate.hits
  split
  · apply List.pairwise_map.mpr
    exact (classHits_nodup (gcd_factors hm hn).2.1).imp (fun hne he => hne
      (Int.eq_of_mul_eq_mul_left (by omega : (c.stride : Int) ≠ 0) (by
        unfold Gate.coord at he
        omega)))
  · exact List.nodup_nil

theorem hits_length (c : Gate) (i L U : Int) : (c.hits i L U).length = c.count i L U := by
  unfold Gate.hits Gate.count
  split <;> simp only [List.length_map,classHits_length,List.length_nil]

/-- Successful arithmetic counts have an exact specification list. An invalid inverse is an error. -/
def checkedCount (c : Gate) (i L U : Int) : Option Nat :=
  if 0 < c.stride ∧ 0 < c.modulus then
    if c.Compatible then
      if c.InverseOK i then some (c.count i L U) else none
    else some 0
  else none

theorem checked_count_sound {c : Gate} {i L U : Int} {n : Nat}
    (h : checkedCount c i L U = some n) :
    (c.hits i L U).Nodup ∧ (c.hits i L U).length = n ∧
      (∀ x, x ∈ c.hits i L U ↔ c.accepts L U x) := by
  by_cases hp : 0 < c.stride ∧ 0 < c.modulus
  · have hInv (hc : c.Compatible) : c.InverseOK i := by
      by_cases hi : c.InverseOK i
      · exact hi
      · simp [checkedCount,hp,hc,hi] at h
    have hCount : c.count i L U = n := by
      by_cases hc : c.Compatible
      · simpa only [checkedCount,if_pos hp,if_pos hc,if_pos (hInv hc),Option.some.injEq] using h
      · simpa only [checkedCount,if_pos hp,if_neg hc,Option.some.injEq,Gate.count] using h
    exact ⟨hits_nodup hp.1 hp.2,(hits_length c i L U).trans hCount,
      fun _ => hits_mem hp.1 hp.2 hInv⟩
  · simp [checkedCount,hp] at h

end SignedGate
