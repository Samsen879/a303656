import ReceiverReconstruction

namespace JointReceiverCut

open ReceiverReconstruction

/-- The padding preserves all literal divisions when the quotient
precision is q. Receiver norms are doubled, so their precision is 2q. -/
def rootMod (q : Nat) : Nat := 26*q

structure Input where
  trace : Int
  radL : Int
  radM : Int
  baseTarget : Int
  edgeTarget : Int
  deriving DecidableEq

def project (q : Nat) (r : Receiver) (T : Int) : Input :=
  let rr := TwoRadicand.reducedResidues (rootMod q) r.A r.sigma T
  ⟨T%(rootMod q:Int),rr.1,rr.2,(r.U-r.B)%(2*(q:Int)),(r.U-r.gap)%(2*(q:Int))⟩

def aAt (l m : Int) : Int := (m-l)/26
def bAt (l m : Int) : Int := (m+l)/2
def xAt (l t : Int) : Int := (3*l+2*t)/26
def yAt (l t : Int) : Int := (3*t-2*l)/26

def divisions (c : Input) (l m : Int) : Prop :=
  (26:Int) ∣ m-l ∧ (2:Int) ∣ m+l ∧
    (26:Int) ∣ 3*l+2*c.trace ∧ (26:Int) ∣ 3*c.trace-2*l

def norms (modulus : Int) (c : Input) (l m : Int) : Prop :=
  let x := xAt l c.trace
  let y := yAt l c.trace
  let a := aAt l m
  (2*norm x y)%modulus = c.baseTarget%modulus ∧
    (2*norm (x+3*a) (y-2*a))%modulus = c.edgeTarget%modulus

instance (c : Input) (l m : Int) : Decidable (divisions c l m) := by
  unfold divisions
  infer_instance

instance (n : Int) (c : Input) (l m : Int) : Decidable (norms n c l m) := by
  unfold norms
  infer_instance

def pass (q : Nat) (c : Input) (l m : Int) : Bool :=
  decide (divisions c l m ∧ norms (2*(q:Int)) c l m)

theorem pass_iff (q : Nat) (c : Input) (l m : Int) :
    pass q c l m = true ↔ divisions c l m ∧ norms (2*(q:Int)) c l m := by
  simp only [pass,decide_eq_true_eq]

def squareLabels (n : Nat) (target : Int) : List Int :=
  ((List.range n).map Int.ofNat).filter (fun x => decide ((x*x)%(n:Int) = target%(n:Int)))

theorem mem_squareLabels {n : Nat} {target x : Int} :
    x ∈ squareLabels n target ↔
      0 ≤ x ∧ x < (n:Int) ∧ (x*x)%(n:Int) = target%(n:Int) := by
  rw [squareLabels,List.mem_filter,List.mem_map,decide_eq_true_eq]
  constructor
  · rintro ⟨⟨k,hk,rfl⟩,hr⟩
    exact ⟨Int.natCast_nonneg _,Int.ofNat_lt.mpr (List.mem_range.mp hk),hr⟩
  · rintro ⟨hl,hu,hr⟩
    exact ⟨⟨x.toNat,List.mem_range.mpr (by omega),Int.toNat_of_nonneg hl⟩,hr⟩

def shortlist (q : Nat) (c : Input) : List (Int × Int) :=
  (squareLabels (rootMod q) c.radL).flatMap (fun l =>
    ((squareLabels (rootMod q) c.radM).filter (pass q c l)).map (Prod.mk l))

theorem mem_shortlist {q : Nat} {c : Input} {l m : Int} :
    (l,m) ∈ shortlist q c ↔
      l ∈ squareLabels (rootMod q) c.radL ∧ m ∈ squareLabels (rootMod q) c.radM ∧
        divisions c l m ∧ norms (2*(q:Int)) c l m := by
  rw [shortlist,List.mem_flatMap]
  constructor
  · rintro ⟨j,hj,hh⟩
    obtain ⟨k,hk,he⟩ := List.mem_map.mp hh
    injection he with hl hm
    subst j
    subst k
    obtain ⟨hmCheck,hBool⟩ := List.mem_filter.mp hk
    exact ⟨hj,hmCheck,(pass_iff q c l m).mp hBool⟩
  · rintro ⟨hl,hm,hd,hNorm⟩
    exact ⟨l,hl,List.mem_map.mpr ⟨m,List.mem_filter.mpr ⟨hm,
      (pass_iff q c l m).mpr ⟨hd,hNorm⟩⟩,rfl⟩⟩

private def Cong (n a b : Int) : Prop := a%n = b%n

private theorem cong_dvd {n a b : Int} : Cong n a b ↔ n ∣ a-b := by
  unfold Cong
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero,Int.dvd_iff_emod_eq_zero]

private theorem congResidue (n a : Int) : Cong n a (a%n) := by
  unfold Cong
  rw [Int.emod_emod]

private theorem congAdd {n a b c d : Int} (h : Cong n a b) (h' : Cong n c d) :
    Cong n (a+c) (b+d) := by
  unfold Cong at *
  rw [Int.add_emod a c n,Int.add_emod b d n,h,h']

private theorem congMul {n a b c d : Int} (h : Cong n a b) (h' : Cong n c d) :
    Cong n (a*c) (b*d) := by
  unfold Cong at *
  rw [Int.mul_emod a c n,Int.mul_emod b d n,h,h']

private theorem congNorm {n x y u v : Int} (hx : Cong n x u) (hy : Cong n y v) :
    Cong n (norm x y) (norm u v) :=
  congAdd (congMul hx hx) (congMul hy hy)

private theorem doubleCong {n a b : Int} (h : Cong n a b) :
    Cong (2*n) (2*a) (2*b) := by
  apply cong_dvd.mpr
  rw [← Int.mul_sub]
  exact Int.mul_dvd_mul (Int.dvd_refl 2) (cong_dvd.mp h)

private theorem transport_division {q d original residue x : Int} (hd : d ≠ 0)
    (h : original = d*x) (hr : d*q ∣ original-residue) :
    d ∣ residue ∧ Cong q x (residue/d) := by
  obtain ⟨k,hk⟩ := hr
  have he : residue = d*(x-q*k) := by grind
  refine ⟨⟨x-q*k,he⟩,cong_dvd.mpr ?_⟩
  rw [Int.ediv_eq_of_eq_mul_right hd he]
  exact ⟨k,by omega⟩

private theorem aEdge {r : Receiver} {window : Bounds} {T L M a b x y : Int}
    (hr : r.balanced) (h : FrameData r window T L M a b x y) :
    2*norm (x+3*a) (y-2*a) = r.U-r.gap := by
  have hx := h.x_eq
  have hy := h.y_eq
  have hL := h.lower_eq
  have hl : 2*(3*x-2*y) = b-13*a := by omega
  have hp : 2*norm (x+3*a) (y-2*a) = 2*norm x y+2*(a*b) := by
    calc
      2*norm (x+3*a) (y-2*a) = 2*norm x y+2*a*(2*(3*x-2*y))+26*a*a := by
        unfold norm
        grind
      _ = 2*norm x y+2*(a*b) := by rw [hl]; grind
  rw [h.baseNorm,h.product] at hp
  obtain ⟨hB,hG⟩ := hr
  omega

/-- A true original A-side pair survives the joint cut with the same
signed root representatives. Each pushed norm retains its leading 2. -/
theorem exact_roots_mem {q : Nat} {r : Receiver} {window : Bounds} {T L M : Int}
    (hq : 0 < q) (hr : r.balanced) (hw : ReceiverRoots r window T L M) :
    (L%(rootMod q:Int),M%(rootMod q:Int)) ∈ shortlist q (project q r T) := by
  obtain ⟨a,b,x,y,hf⟩ := receiver_roots_iff_frameAt.mp hw
  let n : Int := q
  let u : Int := (rootMod q:Int)
  let l := L%u
  let m := M%u
  let tr := T%u
  have hu : 0 < u := by
    change 0 < (rootMod q:Int)
    exact Int.natCast_pos.mpr (Nat.mul_pos (by decide) hq)
  have huEq : u = 26*n := by simp [u,n,rootMod,Int.natCast_mul]
  have hlCong := congResidue u L
  have hmCong := congResidue u M
  have htCong := congResidue u T
  have hl : 26*n ∣ L-l := huEq ▸ cong_dvd.mp hlCong
  have hm : 26*n ∣ M-m := huEq ▸ cong_dvd.mp hmCong
  have ht : 26*n ∣ T-tr := huEq ▸ cong_dvd.mp htCong
  have haDiff : 26*n ∣ (M-L)-(m-l) := by
    simpa only [show (M-m)-(L-l) = (M-L)-(m-l) by omega] using Int.dvd_sub hm hl
  have hbDiff : 2*n ∣ (M+L)-(m+l) := by
    have hs := Int.dvd_add hm hl
    rw [show (M-m)+(L-l) = (M+L)-(m+l) by omega] at hs
    exact Int.dvd_trans ⟨13,by grind⟩ hs
  have hxDiff : 26*n ∣ (3*L+2*T)-(3*l+2*tr) := by
    have hs := Int.dvd_add (Int.dvd_mul_of_dvd_right (b := 3) hl)
      (Int.dvd_mul_of_dvd_right (b := 2) ht)
    simpa only [show 3*(L-l)+2*(T-tr) = (3*L+2*T)-(3*l+2*tr) by omega] using hs
  have hyDiff : 26*n ∣ (3*T-2*L)-(3*tr-2*l) := by
    have hs := Int.dvd_sub (Int.dvd_mul_of_dvd_right (b := 3) ht)
      (Int.dvd_mul_of_dvd_right (b := 2) hl)
    simpa only [show 3*(T-tr)-2*(L-l) = (3*T-2*L)-(3*tr-2*l) by omega] using hs
  have hLf := hf.lower_eq
  have hMf := hf.upper_eq
  obtain ⟨ha,haCong⟩ := transport_division (by decide : (26:Int) ≠ 0)
    (by omega : M-L=26*a) haDiff
  obtain ⟨hb,_⟩ := transport_division (by decide : (2:Int) ≠ 0)
    (by omega : M+L=2*b) hbDiff
  obtain ⟨hx,hxCong⟩ := transport_division (by decide : (26:Int) ≠ 0) hf.x_eq.symm hxDiff
  obtain ⟨hy,hyCong⟩ := transport_division (by decide : (26:Int) ≠ 0) hf.y_eq.symm hyDiff
  have hBase := doubleCong (congNorm hxCong hyCong)
  have hyEdge : Cong n (y-2*a) ((3*tr-2*l)/26-2*((m-l)/26)) := by
    have hOp := congAdd hyCong (congMul (show Cong n (-2) (-2) from rfl) haCong)
    rw [@Int.sub_eq_add_neg y (2*a),
      @Int.sub_eq_add_neg ((3*tr-2*l)/26) (2*((m-l)/26))]
    simpa only [Int.neg_mul] using hOp
  have hEdge := doubleCong (congNorm
    (congAdd hxCong (congMul (show Cong n 3 3 from rfl) haCong)) hyEdge)
  rw [hf.baseNorm] at hBase
  rw [aEdge hr hf] at hEdge
  have hLower := congMul hlCong hlCong
  have hUpper := congMul hmCong hmCong
  rw [hw.lowerSquare] at hLower
  rw [hw.upperSquare] at hUpper
  unfold Cong at hLower hUpper hBase hEdge
  apply mem_shortlist.mpr
  refine ⟨mem_squareLabels.mpr ⟨Int.emod_nonneg _ (Int.ne_of_gt hu),
      Int.emod_lt_of_pos _ hu,?_⟩, mem_squareLabels.mpr ⟨Int.emod_nonneg _ (Int.ne_of_gt hu),
      Int.emod_lt_of_pos _ hu,?_⟩,⟨ha,hb,hx,hy⟩,?_⟩
  · simpa only [project,TwoRadicand.reducedResidues_exact,Int.emod_emod] using hLower.symm
  · simpa only [project,TwoRadicand.reducedResidues_exact,Int.emod_emod] using hUpper.symm
  · exact ⟨by simpa only [norms,project,xAt,yAt,Int.emod_emod] using hBase.symm,
      by simpa only [norms,project,xAt,yAt,aAt,Int.emod_emod] using hEdge.symm⟩

theorem empty_shortlist_rejects {q : Nat} {r : Receiver} {window : Bounds} {T : Int}
    (hq : 0 < q) (hr : r.balanced) (he : shortlist q (project q r T) = []) :
    ¬ ∃ L M : Int, FrameAt r window T L M := by
  rintro ⟨L,M,h⟩
  have hmem := exact_roots_mem hq hr (receiver_roots_iff_frameAt.mpr h)
  rw [he] at hmem
  exact List.not_mem_nil hmem

end JointReceiverCut

#print axioms JointReceiverCut.pass_iff
#print axioms JointReceiverCut.mem_squareLabels
#print axioms JointReceiverCut.mem_shortlist
#print axioms JointReceiverCut.exact_roots_mem
#print axioms JointReceiverCut.empty_shortlist_rejects
