import BoundaryKey
import SignedDigitCRT
import Native148417Data
import NativeF34Data

namespace Native148417Boundary

open BoundaryKey SignedDigitCRT JointReceiverCut ReceiverReconstruction
open Native148417Data
open NativeF34Data (A S B g U N F G L0 L1)

set_option maxHeartbeats 15000000
set_option maxRecDepth 16000
set_option exponentiation.threshold 100000

def receiver : Receiver := ⟨A,S,B,g,U⟩
def E : Int := denominator*148417
def Q : Int := N/E
def T (u k : Int) : Int := g*k-13*(F*G)*E*u
def coarse : Nat := 323
def fine : Nat := 5491
def p0 : Int := rootMod coarse
def p1 : Int := rootMod fine
def step : Int := Int.lcm stride p0
def window : List Int := ClippedCRT.clip first step uLo uHi

private theorem addC {m x y z w : Int} (h : Cong m x y) (j : Cong m z w) :
    Cong m (x+z) (y+w) := by
  unfold Cong at *
  rw [Int.add_emod x z m,Int.add_emod y w m,h,j]

private theorem subC {m x y z w : Int} (h : Cong m x y) (j : Cong m z w) :
    Cong m (x-z) (y-w) := by
  unfold Cong at *
  rw [Int.sub_emod x z m,Int.sub_emod y w m,h,j]

private theorem mulC {m x y z w : Int} (h : Cong m x y) (j : Cong m z w) :
    Cong m (x*z) (y*w) := by
  unfold Cong at *
  rw [Int.mul_emod x z m,Int.mul_emod y w m,h,j]

private theorem downC {m n x y : Int} (d : m ∣ n) (h : Cong n x y) : Cong m x y :=
  cong_iff_dvd.mpr (Int.dvd_trans d (cong_iff_dvd.mp h))

/-- Recover the same quotient digit from a literal or modular product equation. -/
theorem same_quotient_digit {m u v k l i n : Int} (h : Cong m u v)
    (hi : Cong m (i*v) 1) (hk : Cong m (u*k) n) (hl : Cong m (v*l) n) :
    Cong m k l := by
  have iu : Cong m (i*u) 1 := (mulC (x := i) rfl h).trans hi
  have h1 : Cong m ((i*u)*k) k := by simpa only [Int.one_mul] using mulC iu (z := k) rfl
  have h2 : Cong m ((i*v)*l) l := by simpa only [Int.one_mul] using mulC hi (z := l) rfl
  have h3 := mulC (x := i) rfl (hk.trans hl.symm)
  rw [← Int.mul_assoc,← Int.mul_assoc] at h3
  exact h1.symm.trans (h3.trans h2)

theorem project_trace_eq {r : Receiver} {q : Nat} {t t' : Int}
    (h : Cong (rootMod q:Int) t t') : project q r t = project q r t' := by
  have hL : Cong (rootMod q:Int) (TwoRadicand.lower r.sigma t)
      (TwoRadicand.lower r.sigma t') := subC rfl (mulC h h)
  have hM : Cong (rootMod q:Int) (TwoRadicand.upper r.A r.sigma t)
      (TwoRadicand.upper r.A r.sigma t') := addC hL rfl
  unfold project
  rw [TwoRadicand.reducedResidues_exact,TwoRadicand.reducedResidues_exact]
  unfold Cong at h hL hM
  rw [h,hL,hM]

private theorem traceCong {m u v k l : Int} (hu : Cong m u v) (hk : Cong m k l) :
    Cong m (T u k) (T v l) := subC (mulC rfl hk) (mulC rfl hu)

theorem smaller_projected_reads {r : Receiver} {q : Nat} {m t t' : Int}
    (d : (rootMod q:Int) ∣ m) (h : Cong m t t') :
    project q r t = project q r t' :=
  project_trace_eq (downC d h)

theorem original_identity :
    E = 6561108254852050017432482925908929 ∧ N = E*Q ∧
    S = g*(F*G)*N ∧ receiver.balanced ∧ U%4294967296 = 1694572635 ∧
    0 < E ∧ eLo ≤ E*uLo ∧ E*uHi ≤ eHi ∧ E*uLo%32 = 17 := by
  unfold E receiver Receiver.balanced Q
  decide

theorem exact_window (u : Int) :
    u ∈ window ↔ (uLo ≤ u ∧ u ≤ uHi ∧ stride ∣ u-uLo) ∧ Cong p0 u bad := by
  unfold window
  have hd : 0 < step := by decide
  have hj := ClippedCRT.congruences_iff (x := u)
    (by decide : stride ∣ first-uLo) (by decide : p0 ∣ first-bad)
  rw [ClippedCRT.mem_clip_iff hd,cong_iff_dvd]
  change (_ ∧ _ ∧ (Int.lcm stride p0:Int) ∣ _) ↔ _
  rw [← hj]
  exact ⟨fun h => ⟨⟨h.1,h.2.1,h.2.2.1⟩,h.2.2.2⟩,fun h => ⟨h.1.1,h.1.2.1,h.1.2.2,h.2⟩⟩

theorem signed_window {u : Int} (hu : u ∈ window) :
    eLo ≤ E*u ∧ E*u ≤ eHi ∧ E*u%32 = 17 := by
  obtain ⟨⟨hl,hh,hd⟩,_⟩ := (exact_window u).mp hu
  obtain ⟨_,_,_,_,_,hp,hlo,hhi,hphase⟩ := original_identity
  have hb : Cong 32 u uLo := cong_iff_dvd.mpr (Int.dvd_trans (by decide : (32:Int) ∣ stride) hd)
  exact ⟨Int.le_trans hlo (Int.mul_le_mul_of_nonneg_left hl (Int.le_of_lt hp)),
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hh (Int.le_of_lt hp)) hhi,
    (mulC (m := 32) (x := E) rfl hb).trans hphase⟩

theorem window_endpoints :
    ClippedCRT.lowIndex first step uLo = 0 ∧
    first+step*ClippedCRT.highIndex first step uHi = last ∧
    (window.length : Int) = count ∧ step = 3627936 ∧ count = 5468313736725770 := by
  unfold window
  rw [ClippedCRT.clip_length]
  decide

theorem controls_in_window :
    bad ∈ window ∧ good ∈ window ∧ shifted ∈ window := by
  unfold window
  rw [ClippedCRT.mem_clip_iff (by decide : 0 < step),ClippedCRT.mem_clip_iff (by decide : 0 < step),
      ClippedCRT.mem_clip_iff (by decide : 0 < step)]
  decide

theorem read_modular_controls :
    Cong p1 (bad*digit) Q ∧ Cong p1 (good*digit) Q ∧ Cong p1 (shifted*digit) Q ∧
    T bad digit%p1 = 112520 ∧ T good digit%p1 = 129316 ∧ T shifted digit%p1 = 129316 ∧
    N%(E*bad) ≠ 0 ∧ N%(E*good) ≠ 0 ∧ N%(E*shifted) ≠ 0 := by
  unfold Cong
  decide

theorem common_coarse_exact {u k : Int} (hu : u ∈ window) (hQ : (E*u)*k = N) :
    project coarse receiver (T u k) = project coarse receiver (T bad digit) := by
  have hv := ((exact_window u).mp hu).2
  have hprod : u*k = Q := by
    have hE : 0 < E := original_identity.2.2.2.2.2.1
    rw [original_identity.2.1,Int.mul_assoc] at hQ
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hQ
  have hk : Cong p0 k digit := same_quotient_digit hv
    (by decide : Cong p0 (coarseInv*bad) 1) (by rw [hprod]; rfl)
    (downC (by decide : p0 ∣ p1) read_modular_controls.1)
  exact project_trace_eq (traceCong hv hk)

def w0 : Label := ⟨5474,7944,95,1218,5088,3518⟩
def w1 : Label := ⟨5474,19800,551,1655,5088,3518⟩

private instance (q : Nat) (c : Input) (w : Label) : Decidable (At q c w) := by
  unfold At
  infer_instance

theorem identical_coarse :
    project coarse receiver (T bad digit) = project coarse receiver (T good digit) ∧
      At coarse (project coarse receiver (T bad digit)) (reduceLabel coarse w0) := by
  exact ⟨project_trace_eq (by decide : Cong p0 (T bad digit) (T good digit)),by decide⟩

theorem real_fine_labels :
    At fine (project fine receiver (T good digit)) w0 ∧
    At fine (project fine receiver (T good digit)) w1 := by decide

private theorem no_square85 (z : Int) : ¬ Cong 289 (z*z) 85 := by
  intro hz
  have h : (z*z)%17 = 0 := downC (by decide : (17:Int) ∣ 289) hz
  have test : ∀ r : Fin 17, (r.val*r.val)%17=0 → r.val=0 := by decide +kernel
  let r := z%17
  have lo : 0 ≤ r := Int.emod_nonneg _ (by decide)
  have hi : r < 17 := Int.emod_lt_of_pos _ (by decide)
  have hS : (r*r)%17 = 0 := (Int.mul_emod z z 17).symm.trans h
  have hN : (r.toNat*r.toNat)%17 = 0 := by
    have eq : (↑((r.toNat*r.toNat)%17):Int) = (r*r)%17 := by
      rw [← Int.ofNat_mod_ofNat,Int.natCast_mul,Int.toNat_of_nonneg lo]
      rfl
    omega
  have hr := test ⟨r.toNat,by omega⟩ hN
  change r.toNat = 0 at hr
  have h0 : z%17 = 0 := by change r = 0; omega
  obtain ⟨d,hd⟩ := Int.dvd_iff_emod_eq_zero.mpr h0
  have h2 : (289:Int) ∣ z*z := ⟨d*d,by rw [hd]; grind⟩
  exact (by decide : (85:Int)%289 ≠ 0)
    (hz.symm.trans (Int.dvd_iff_emod_eq_zero.mp h2))

theorem bad_has_no_fine_label (w : Label) :
    ¬ At fine (project fine receiver (T bad digit)) w := by
  intro h
  have hb : Cong 289 ((project fine receiver (T bad digit)).radL) 85 := by decide
  exact no_square85 w.L ((downC (by decide : (289:Int) ∣ (rootMod fine:Int)) h.1).trans hb)

theorem bad_exact_fiber_has_no_roots {u k L M : Int} (hu : Cong p1 u bad)
    (hk : (E*u)*k = N) :
    ¬ ReceiverRoots receiver ⟨L0,L1⟩ (T u k) L M := by
  intro h
  have hP : u*k = Q := by
    have hE : 0 < E := original_identity.2.2.2.2.2.1
    rw [original_identity.2.1,Int.mul_assoc] at hk
    exact Int.eq_of_mul_eq_mul_left (by omega : E ≠ 0) hk
  have hK : Cong p1 k digit := same_quotient_digit hu
    (by decide : Cong p1 (badInv*bad) 1) (by rw [hP]; rfl) read_modular_controls.1
  have ht := downC (by decide : (289:Int) ∣ p1) (traceCong hu hK)
  have hL : Cong 289 (L*L) (TwoRadicand.lower receiver.sigma (T bad digit)) := by
    rw [h.lowerSquare]
    exact subC rfl (mulC ht ht)
  exact no_square85 L (hL.trans (by decide))

theorem good_has_canonical_root_pair :
    (w0.L,w0.M) ∈ shortlist fine (project fine receiver (T good digit)) := by
  rw [project_eq]
  have h : At fine (rawInput receiver (T good digit)) w0 := by decide
  simpa only [show w0.L%p1 = w0.L by decide,show w0.M%p1 = w0.M by decide] using
    project_member (by decide : 0 < fine) h

inductive Node where
  | physical (u k : Int)
  | root (w : Label)

def boundary (m : Int) : Node → Int × Int
  | .physical u k => (0,T u k%m)
  | .root _ => (1,0)

def observation : Node → Int × Int
  | .root w => (w.L,w.M)
  | .physical _ _ => (-1,0)

def edge : Node → Node → Bool
  | .physical u k, .root w => decide (At fine (project fine receiver (T u k)) w)
  | _, _ => false

def gate : Layer Node (Int × Int) := ⟨[.root w0,.root w1],observation,edge⟩
def badNode : Node := .physical bad digit
def goodNode : Node := .physical good digit
def shiftedNode : Node := .physical shifted digit

theorem fine_is_stable : Stable (boundary p1) gate := by
  apply stable_of_read
  intro a b h dst _
  cases dst with
  | physical v l => cases a <;> cases b <;> rfl
  | root w =>
    cases a with
    | root x =>
      cases b with
      | root y => rfl
      | physical v l =>
        exact ((by decide : (1:Int) ≠ 0) (congrArg Prod.fst h)).elim
    | physical u k =>
      cases b with
      | root x =>
        exact ((by decide : (0:Int) ≠ 1) (congrArg Prod.fst h)).elim
      | physical v l =>
        have hp := project_trace_eq (r := receiver) (q := fine)
          (show Cong p1 (T u k) (T v l) from congrArg Prod.snd h)
        change decide (At fine (project fine receiver (T u k)) w) =
          decide (At fine (project fine receiver (T v l)) w)
        rw [hp]

theorem genuinely_dropped_coordinates :
    bad ≠ good ∧ good ≠ shifted ∧ boundary p1 goodNode = boundary p1 shiftedNode ∧
      signature gate goodNode = signature gate shiftedNode := by
  have hk : boundary p1 goodNode = boundary p1 shiftedNode := by decide
  exact ⟨by decide,by decide,hk,(factors_through_key.mp fine_is_stable) _ _ hk⟩

theorem coarser_key_fails :
    boundary p0 badNode = boundary p0 goodNode ∧
      signature gate badNode = [false,false] ∧ signature gate goodNode = [true,true] ∧
      ¬ Stable (boundary p0) gate := by
  have hk : boundary p0 badNode = boundary p0 goodNode := by decide
  have hb : signature gate badNode = [false,false] := by decide
  have hg : signature gate goodNode = [true,true] := by decide
  refine ⟨hk,hb,hg,?_⟩
  intro hs
  have he := (factors_through_key.mp hs) _ _ hk
  rw [hb,hg] at he
  contradiction

/-- Keeping the first (bad) representative of the coarse key loses a
real local continuation. At the certified fine key both paths agree. -/
theorem false_prune_control :
    (∃ x ∈ [badNode,goodNode], Trace x [gate] [observation (.root w0)]) ∧
    (¬ ∃ x ∈ [badNode], Trace x [gate] [observation (.root w0)]) := by
  refine ⟨⟨goodNode,by simp,.root w0,by simp [gate],by decide,rfl,trivial⟩,?_⟩
  rintro ⟨x,hx,b,hb,he,_,_⟩
  have hxb : x = badNode := by simpa using hx
  subst x
  have hh : b = Node.root w0 ∨ b = Node.root w1 := by simpa [gate] using hb
  rcases hh with rfl | rfl <;> cases he

theorem compressed_native_prefix (n : Nat) :
    (∃ a ∈ [badNode,goodNode,shiftedNode], ∃ ks, Trace a ([gate].take n) ks) ↔
    (∃ k ∈ [badNode,goodNode,shiftedNode].map (boundary p1),
      ∃ ks, KeyTrace (boundary p1) k ([gate].take n) ks) :=
  prefix_iff (gs := [gate]) (show Valid (boundary p1) [gate] from ⟨fine_is_stable,trivial⟩) _ n

end Native148417Boundary

#print axioms Native148417Boundary.same_quotient_digit
#print axioms Native148417Boundary.project_trace_eq
#print axioms Native148417Boundary.original_identity
#print axioms Native148417Boundary.exact_window
#print axioms Native148417Boundary.signed_window
#print axioms Native148417Boundary.window_endpoints
#print axioms Native148417Boundary.controls_in_window
#print axioms Native148417Boundary.read_modular_controls
#print axioms Native148417Boundary.common_coarse_exact
#print axioms Native148417Boundary.identical_coarse
#print axioms Native148417Boundary.real_fine_labels
#print axioms Native148417Boundary.bad_has_no_fine_label
#print axioms Native148417Boundary.fine_is_stable
#print axioms Native148417Boundary.genuinely_dropped_coordinates
#print axioms Native148417Boundary.coarser_key_fails
#print axioms Native148417Boundary.false_prune_control
#print axioms Native148417Boundary.compressed_native_prefix
#print axioms Native148417Boundary.smaller_projected_reads
#print axioms Native148417Boundary.bad_exact_fiber_has_no_roots
#print axioms Native148417Boundary.good_has_canonical_root_pair
