import OrderBox

namespace Native3660

open OrderBox

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

private def fits (b : Box) (k : Nat) : Bool :=
  b.all fun c => decide (¬ c.forbidden∣k)

private theorem fits_correct (b : Box) (k : Nat) : fits b k=true ↔ Allows b k := by
  simp [fits,Allows,Cap.Allows,List.all_eq_true]

private theorem allows_append (b c : Box) (k : Nat) :
    Allows (b++c) k ↔ Allows b k ∧ Allows c k := by
  unfold Allows
  constructor
  · intro h
    exact ⟨fun d hd => h d (List.mem_append.mpr (Or.inl hd)),
      fun d hd => h d (List.mem_append.mpr (Or.inr hd))⟩
  · rintro ⟨h1,h2⟩ d hd
    exact (List.mem_append.mp hd).elim (h1 d) (h2 d)

private theorem gcd_mul_dvd_iff {k m n a : Nat} (h : Nat.gcd m n=1) :
    Nat.gcd k (m*n)∣a ↔ Nat.gcd k m∣a ∧ Nat.gcd k n∣a := by
  constructor
  · intro hg
    exact ⟨Nat.dvd_trans (Nat.gcd_dvd_gcd_of_dvd_right k (Nat.dvd_mul_right m n)) hg,
      Nat.dvd_trans (Nat.gcd_dvd_gcd_of_dvd_right k (Nat.dvd_mul_left n m)) hg⟩
  · rintro ⟨hm,hn⟩
    have hg : Nat.gcd (Nat.gcd k m) (Nat.gcd k n)=1 := by
      apply Nat.gcd_eq_one_iff.mpr
      intro d hd de
      exact Nat.gcd_eq_one_iff.mp h d (Nat.dvd_trans hd (Nat.gcd_dvd_right _ _))
        (Nat.dvd_trans de (Nat.gcd_dvd_right _ _))
    have hp := Nat.lcm_eq_mul_iff.mpr (Or.inr (Or.inr hg))
    have hl := Nat.lcm_dvd hm hn
    rw [hp] at hl
    exact Nat.dvd_trans (Nat.gcd_mul_right_dvd_mul_gcd k m n) hl

structure Part where
  period : Nat
  caps : Box
  deriving DecidableEq, Repr

def period : List Part → Nat
  | [] => 1
  | p::ps => p.period * period ps

def caps (ps : List Part) : Box := ps.flatMap Part.caps

/-- The finite checker calibrates each cap on one small period factor.
    Divisor checks let the same table apply to arbitrary natural orders. -/
def partCheck (p : Part) (a : Nat) : Bool :=
  decide (0<p.period) &&
    p.caps.all (fun c => decide (c.forbidden∣p.period)) &&
    (List.range p.period).all (fun r => decide
      (decide (Nat.gcd r p.period∣a) = fits p.caps r))

private theorem part_exact {p : Part} {a : Nat} (h : partCheck p a=true) (k : Nat) :
    Allows p.caps k ↔ Nat.gcd k p.period∣a := by
  simp only [partCheck,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at h
  obtain ⟨⟨hp,hd⟩,ht⟩ := h
  let r := k%p.period
  have hr : r∈List.range p.period := List.mem_range.mpr (Nat.mod_lt _ hp)
  have htab := ht r hr
  have hmod : Allows p.caps k ↔ Allows p.caps r := by
    simp only [Allows,Cap.Allows]
    exact ⟨fun hk c hc hv => hk c hc ((Nat.dvd_mod_iff (hd c hc)).mp hv),
      fun hk c hc hv => hk c hc ((Nat.dvd_mod_iff (hd c hc)).mpr hv)⟩
  have hg : Nat.gcd k p.period=Nat.gcd r p.period :=
    (Nat.gcd_comm _ _).trans (Nat.gcd_rec _ _)
  rw [hmod,← fits_correct,← htab,hg]
  simp

def check (a : Nat) : List Part → Bool
  | [] => true
  | p::ps => partCheck p a && decide (Nat.gcd p.period (period ps)=1) && check a ps

theorem caps_exact {a : Nat} {ps : List Part} (h : check a ps=true) (k : Nat) :
    Allows (caps ps) k ↔ Nat.gcd k (period ps)∣a := by
  induction ps with
  | nil => simp [period,caps,Allows]
  | cons p ps ih =>
    simp only [check,Bool.and_eq_true,decide_eq_true_eq] at h
    change Allows (p.caps++caps ps) k ↔ Nat.gcd k (p.period*period ps)∣a
    rw [allows_append,part_exact h.1.1,ih h.2,gcd_mul_dvd_iff h.1.2]

structure Clock where
  p : Nat
  phase : Nat
  parts : List Part
  deriving DecidableEq, Repr

def shift2 : List Clock :=
  [⟨211,56,[⟨2,[]⟩,⟨53,[⟨53,0⟩]⟩]⟩,
   ⟨211,49,[⟨2,[⟨2,0⟩]⟩,⟨53,[⟨53,0⟩]⟩]⟩,
   ⟨179,32,[⟨89,[⟨89,0⟩]⟩]⟩,
   ⟨179,56,[⟨89,[⟨89,0⟩]⟩]⟩]

def shift6 : List Clock :=
  [⟨97843,48645,[⟨3,[]⟩,⟨23,[]⟩,⟨709,[⟨709,0⟩]⟩]⟩,
   ⟨97843,275,[⟨3,[⟨3,0⟩]⟩,⟨23,[⟨23,0⟩]⟩,⟨709,[⟨709,0⟩]⟩]⟩]

def shift10 : List Clock :=
  [⟨107,1,[⟨27,[⟨3,0⟩]⟩]⟩,
   ⟨107,25,[⟨27,[⟨3,0⟩]⟩]⟩,
   ⟨1187,21,[⟨27,[⟨3,1⟩]⟩,⟨11,[⟨11,0⟩]⟩]⟩,
   ⟨1187,275,[⟨27,[⟨3,0⟩]⟩,⟨11,[]⟩]⟩,
   ⟨283,42,[⟨3,[]⟩,⟨47,[⟨47,0⟩]⟩]⟩,
   ⟨283,98,[⟨3,[⟨3,0⟩]⟩,⟨47,[⟨47,0⟩]⟩]⟩]

def Clock.h (c : Clock) : Nat := period c.parts

def native_addresses (cs : List Clock) : List (Nat×Nat×Nat) :=
  cs.map fun c => (c.p,c.h,c.phase)

theorem native_address_lock :
    native_addresses shift2 = [(211,106,56),(211,106,49),(179,89,32),(179,89,56)] ∧
    native_addresses shift6 = [(97843,48921,48645),(97843,48921,275)] ∧
    native_addresses shift10 =
      [(107,27,1),(107,27,25),(1187,297,21),(1187,297,275),(283,141,42),(283,141,98)] :=
  ⟨rfl,rfl,rfl⟩

theorem finite_calibration :
    (shift2++shift6++shift10).all (fun c => check c.phase c.parts) = true := by decide

def Clock.compatible (c d : Clock) : Bool :=
  decide (c.phase % Nat.gcd c.h d.h = d.phase % Nat.gcd c.h d.h)

abbrev Route := Clock×Clock×Clock

def allRoutes : List Route :=
  shift2.flatMap fun a => shift6.flatMap fun b => shift10.map fun c => (a,b,c)

def Route.compatible (r : Route) : Bool :=
  r.1.compatible r.2.1 && r.1.compatible r.2.2 && r.2.1.compatible r.2.2

def routes : List Route := allRoutes.filter Route.compatible

def Route.box (r : Route) : Box := caps r.1.parts ++ caps r.2.1.parts ++ caps r.2.2.parts

def boxes : List Box := routes.map Route.box

def divisors : List Nat := [423,709,1551,4717,11891]

theorem route_count : allRoutes.length=48 ∧ routes.length=16 := ⟨rfl,rfl⟩

theorem computed_basis : compile boxes=[4717,709,423,11891,1551] := rfl

def ScalarAllowed (r : Route) (k : Nat) : Prop :=
  Nat.gcd k r.1.h∣r.1.phase ∧ Nat.gcd k r.2.1.h∣r.2.1.phase ∧
    Nat.gcd k r.2.2.h∣r.2.2.phase

/-- The checked scalar predicate uses the pairwise original clock gcd tests
    and all three return-anchor gcd tests. -/
def ScalarAdmitted (k : Nat) : Prop := ∃ r∈routes, ScalarAllowed r k

private theorem route_box_exact {r : Route} (hr : r∈routes) (k : Nat) :
    Allows r.box k ↔ ScalarAllowed r k := by
  obtain ⟨a,b,c⟩ := r
  have h := (List.mem_filter.mp hr).1
  obtain ⟨x,hx,hy⟩ := List.mem_flatMap.mp h
  obtain ⟨y,hy,hz⟩ := List.mem_flatMap.mp hy
  obtain ⟨z,hz,he⟩ := List.mem_map.mp hz
  cases he
  have hc := List.all_eq_true.mp finite_calibration
  have h1 := hc a (List.mem_append.mpr (Or.inl (List.mem_append.mpr (Or.inl hx))))
  have h2 := hc b (List.mem_append.mpr (Or.inl (List.mem_append.mpr (Or.inr hy))))
  have h3 := hc c (List.mem_append.mpr (Or.inr hz))
  simp only [Route.box,ScalarAllowed,Clock.h,allows_append,
    caps_exact h1,caps_exact h2,caps_exact h3,and_assoc]

theorem native_correct (k : Nat) : Hits divisors k ↔ ¬ ScalarAdmitted k := by
  have he : Admitted boxes k ↔ ScalarAdmitted k := by
    constructor
    · rintro ⟨b,hb,ha⟩
      obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hb
      exact ⟨r,hr,(route_box_exact hr k).mp ha⟩
    · rintro ⟨r,hr,hk⟩
      exact ⟨r.box,List.mem_map_of_mem hr,(route_box_exact hr k).mpr hk⟩
  rw [← he,← compile_correct,computed_basis]
  simp [Hits,divisors,or_comm,or_left_comm]

def hitsBool (k : Nat) : Bool := divisors.any fun d => decide (d∣k)

theorem native_control :
    ([282,1034,506].map hitsBool)=[false,false,false] ∧
    ((divisors.map (fun d => 2*d)).map fun k => divisors.filter (fun d => decide (d∣k))) =
      [[423],[709],[1551],[4717],[11891]] := by decide

/-- Dropping the 3² cap from the unreflected 1187 phase admits k=9
    even though its literal scalar gcd is 9 and does not divide 21. -/
theorem lost_depth_control : ¬ (Nat.gcd 9 297∣21) ∧ fits [⟨11,0⟩] 9 = true := by decide

#reduce compile boxes

end Native3660

#print axioms Native3660.caps_exact
#print axioms Native3660.finite_calibration
#print axioms Native3660.computed_basis
#print axioms Native3660.native_correct
#print axioms Native3660.native_control
#print axioms Native3660.lost_depth_control
