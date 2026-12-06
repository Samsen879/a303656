import JointReceiverCut
import ClippedCRT

namespace SignedDigitCRT

open ReceiverReconstruction JointReceiverCut

def Cong (n a b : Int) : Prop := a%n = b%n

instance (n a b : Int) : Decidable (Cong n a b) := by unfold Cong; infer_instance

theorem cong_iff_dvd {n a b : Int} : Cong n a b ↔ n ∣ a-b := by
  unfold Cong
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero,Int.dvd_iff_emod_eq_zero]

private theorem selfC (n a : Int) : Cong n a a := rfl

private theorem residueC (n a : Int) : Cong n a (a%n) := by
  unfold Cong
  rw [Int.emod_emod]

private theorem symmC {n a b : Int} (h : Cong n a b) : Cong n b a := Eq.symm h

private theorem chainC {n a b c : Int} (h : Cong n a b) (g : Cong n b c) : Cong n a c :=
  Eq.trans h g

private theorem addC {n a b c d : Int} (h : Cong n a b) (g : Cong n c d) :
    Cong n (a+c) (b+d) := by
  unfold Cong at *
  rw [Int.add_emod a c n,Int.add_emod b d n,h,g]

private theorem subC {n a b c d : Int} (h : Cong n a b) (g : Cong n c d) :
    Cong n (a-c) (b-d) := by
  unfold Cong at *
  rw [Int.sub_emod a c n,Int.sub_emod b d n,h,g]

private theorem mulC {n a b c d : Int} (h : Cong n a b) (g : Cong n c d) :
    Cong n (a*c) (b*d) := by
  unfold Cong at *
  rw [Int.mul_emod a c n,Int.mul_emod b d n,h,g]

private theorem smulC {n a b : Int} (c : Int) (h : Cong n a b) :
    Cong (c*n) (c*a) (c*b) := by
  apply cong_iff_dvd.mpr
  rw [← Int.mul_sub]
  exact Int.mul_dvd_mul (Int.dvd_refl c) (cong_iff_dvd.mp h)

private theorem smulAt {n a b : Int} (c : Int) (h : Cong n a b) :
    Cong n (c*a) (c*b) := mulC (selfC n c) h

private theorem downC {m n a b : Int} (h : m ∣ n) (g : Cong n a b) : Cong m a b :=
  cong_iff_dvd.mpr (Int.dvd_trans h (cong_iff_dvd.mp g))

private theorem doubledNormC {n x y u v : Int} (h : Cong n x u) (g : Cong n y v) :
    Cong (2*n) (2*norm x y) (2*norm u v) :=
  smulC 2 (addC (mulC h h) (mulC g g))

structure Label where
  L : Int
  M : Int
  a : Int
  b : Int
  x : Int
  y : Int
  deriving DecidableEq

def rawInput (r : Receiver) (T : Int) : Input :=
  ⟨T,TwoRadicand.lower r.sigma T,TwoRadicand.upper r.A r.sigma T,r.U-r.B,r.U-r.gap⟩

def reduceInput (q : Nat) (c : Input) : Input :=
  ⟨c.trace%(rootMod q:Int),c.radL%(rootMod q:Int),c.radM%(rootMod q:Int),
    c.baseTarget%(2*(q:Int)),c.edgeTarget%(2*(q:Int))⟩

theorem project_eq (q : Nat) (r : Receiver) (T : Int) :
    project q r T = reduceInput q (rawInput r T) := by
  unfold project reduceInput rawInput
  rw [TwoRadicand.reducedResidues_exact]

def reduceLabel (q : Nat) (w : Label) : Label :=
  ⟨w.L%(rootMod q:Int),w.M%(rootMod q:Int),w.a%(q:Int),w.b%(q:Int),w.x%(q:Int),w.y%(q:Int)⟩

/-- Signed root labels have precision 26q. Recovered quotient digits
have precision q. In particular the b equation needs precision 2q. -/
def At (q : Nat) (c : Input) (w : Label) : Prop :=
  let p : Int := rootMod q
  let n : Int := q
  Cong p (w.L*w.L) c.radL ∧ Cong p (w.M*w.M) c.radM ∧
  Cong p (w.M-w.L) (26*w.a) ∧ Cong (2*n) (w.M+w.L) (2*w.b) ∧
  Cong p (3*w.L+2*c.trace) (26*w.x) ∧ Cong p (3*c.trace-2*w.L) (26*w.y) ∧
  Cong (2*n) (2*norm w.x w.y) c.baseTarget ∧
  Cong (2*n) (2*norm (w.x+3*w.a) (w.y-2*w.a)) c.edgeTarget

def AgreeAt (q : Nat) (w z : Label) : Prop :=
  Cong (rootMod q:Int) w.L z.L ∧ Cong (rootMod q:Int) w.M z.M ∧
    Cong (q:Int) w.a z.a ∧ Cong (q:Int) w.b z.b ∧ Cong (q:Int) w.x z.x ∧ Cong (q:Int) w.y z.y

private theorem padded (q : Nat) : (rootMod q:Int) = 26*(q:Int) := by
  simp [rootMod,Int.natCast_mul]

private theorem transport {q : Nat} {c c' : Input} {w z : Label}
    (hT : Cong (rootMod q:Int) c.trace c'.trace)
    (hR0 : Cong (rootMod q:Int) c.radL c'.radL) (hR1 : Cong (rootMod q:Int) c.radM c'.radM)
    (hN0 : Cong (2*(q:Int)) c.baseTarget c'.baseTarget) (hN1 : Cong (2*(q:Int)) c.edgeTarget c'.edgeTarget)
    (hl : AgreeAt q w z) (h : At q c w) : At q c' z := by
  obtain ⟨hL,hM,ha,hb,hx,hy⟩ := hl
  have hsmall : 2*(q:Int) ∣ (rootMod q:Int) := by
    rw [padded]
    exact ⟨13,by grind⟩
  have h26a : Cong (rootMod q:Int) (26*w.a) (26*z.a) := padded q ▸ smulC 26 ha
  have h26x : Cong (rootMod q:Int) (26*w.x) (26*z.x) := padded q ▸ smulC 26 hx
  have h26y : Cong (rootMod q:Int) (26*w.y) (26*z.y) := padded q ▸ smulC 26 hy
  refine ⟨chainC (symmC (mulC hL hL)) (chainC h.1 hR0),
    chainC (symmC (mulC hM hM)) (chainC h.2.1 hR1),
    chainC (symmC (subC hM hL)) (chainC h.2.2.1 h26a),
    chainC (symmC (downC hsmall (addC hM hL))) (chainC h.2.2.2.1 (smulC 2 hb)),
    chainC (symmC (addC (smulAt 3 hL) (smulAt 2 hT))) (chainC h.2.2.2.2.1 h26x),
    chainC (symmC (subC (smulAt 3 hT) (smulAt 2 hL))) (chainC h.2.2.2.2.2.1 h26y),
    chainC (symmC (doubledNormC hx hy)) (chainC h.2.2.2.2.2.2.1 hN0),?_⟩
  exact chainC (symmC (doubledNormC (addC hx (smulAt 3 ha)) (subC hy (smulAt 2 ha))))
    (chainC h.2.2.2.2.2.2.2 hN1)

theorem transport_labels {q : Nat} {c : Input} {w z : Label} (h : AgreeAt q w z) :
    At q c w → At q c z :=
  transport (selfC _ _) (selfC _ _) (selfC _ _) (selfC _ _) (selfC _ _) h

private theorem cutNormalize {q : Nat} {c : Input} {w : Label} (h : At q c w) :
    At q (reduceInput q c) (reduceLabel q w) :=
  transport (residueC _ _) (residueC _ _) (residueC _ _) (residueC _ _) (residueC _ _)
    ⟨residueC _ _,residueC _ _,residueC _ _,residueC _ _,residueC _ _,residueC _ _⟩ h

private theorem read_digit {d q raw digit : Int} (hd : d ≠ 0)
    (h : Cong (d*q) raw (d*digit)) : d ∣ raw ∧ Cong q (raw/d) digit := by
  obtain ⟨k,hk⟩ := cong_iff_dvd.mp h
  have he : raw = d*(digit+q*k) := by grind
  refine ⟨⟨digit+q*k,he⟩,cong_iff_dvd.mpr ?_⟩
  rw [Int.ediv_eq_of_eq_mul_right hd he]
  exact ⟨k,by omega⟩

theorem project_member {q : Nat} {c : Input} {w : Label} (hq : 0 < q) (h : At q c w) :
    (w.L%(rootMod q:Int),w.M%(rootMod q:Int)) ∈ shortlist q (reduceInput q c) := by
  let z := reduceLabel q w
  let b := reduceInput q c
  have hz : At q b z := cutNormalize h
  have hdA : Cong (26*(q:Int)) (z.M-z.L) (26*z.a) := (padded q).symm ▸ hz.2.2.1
  have hdX : Cong (26*(q:Int)) (3*z.L+2*b.trace) (26*z.x) := (padded q).symm ▸ hz.2.2.2.2.1
  have hdY : Cong (26*(q:Int)) (3*b.trace-2*z.L) (26*z.y) := (padded q).symm ▸ hz.2.2.2.2.2.1
  obtain ⟨ha,haD⟩ := read_digit (by decide) hdA
  obtain ⟨hb,_⟩ := read_digit (by decide) hz.2.2.2.1
  obtain ⟨hx,hxD⟩ := read_digit (by decide) hdX
  obtain ⟨hy,hyD⟩ := read_digit (by decide) hdY
  have hp : 0 < (rootMod q:Int) := Int.natCast_pos.mpr (Nat.mul_pos (by decide) hq)
  have hL : 0 ≤ z.L ∧ z.L < (rootMod q:Int) :=
    ⟨Int.emod_nonneg _ (Int.ne_of_gt hp),Int.emod_lt_of_pos _ hp⟩
  have hM : 0 ≤ z.M ∧ z.M < (rootMod q:Int) :=
    ⟨Int.emod_nonneg _ (Int.ne_of_gt hp),Int.emod_lt_of_pos _ hp⟩
  change (z.L,z.M) ∈ shortlist q b
  apply mem_shortlist.mpr
  refine ⟨mem_squareLabels.mpr ⟨hL.1,hL.2,hz.1⟩,mem_squareLabels.mpr ⟨hM.1,hM.2,hz.2.1⟩,
    ⟨ha,hb,hx,hy⟩,?_⟩
  exact ⟨chainC (doubledNormC hxD hyD) hz.2.2.2.2.2.2.1,
    chainC (doubledNormC (addC hxD (smulAt 3 haD)) (subC hyD (smulAt 2 haD)))
      hz.2.2.2.2.2.2.2⟩

/-- A passing canonical pair determines the missing quotient digits.
The equations 26/2 here retain signed root labels. -/
theorem lift_member {q : Nat} {c : Input} {L M : Int}
    (h : (L,M) ∈ shortlist q (reduceInput q c)) :
    ∃ w : Label, w.L = L ∧ w.M = M ∧ At q c w := by
  let b := reduceInput q c
  have hh := mem_shortlist.mp h
  obtain ⟨ha,hb,hx,hy⟩ := hh.2.2.1
  obtain ⟨a,hA⟩ := ha
  obtain ⟨v,hB⟩ := hb
  obtain ⟨x,hX⟩ := hx
  obtain ⟨y,hY⟩ := hy
  have hQa : aAt L M = a := Int.ediv_eq_of_eq_mul_right (by decide) hA
  have hQx : xAt L b.trace = x := Int.ediv_eq_of_eq_mul_right (by decide) hX
  have hQy : yAt L b.trace = y := Int.ediv_eq_of_eq_mul_right (by decide) hY
  have hNorm := hh.2.2.2
  change norms (2*(q:Int)) b L M at hNorm
  unfold norms at hNorm
  rw [hQa,hQx,hQy] at hNorm
  let w := Label.mk L M a v x y
  have hLocal : At q b w :=
    ⟨(mem_squareLabels.mp hh.1).2.2,(mem_squareLabels.mp hh.2.1).2.2,
      congrArg (fun n : Int => n%(rootMod q:Int)) hA,
      congrArg (fun n : Int => n%(2*(q:Int))) hB,
      congrArg (fun n : Int => n%(rootMod q:Int)) hX,
      congrArg (fun n : Int => n%(rootMod q:Int)) hY,hNorm⟩
  refine ⟨w,rfl,rfl,?_⟩
  exact transport (symmC (residueC _ _)) (symmC (residueC _ _)) (symmC (residueC _ _))
    (symmC (residueC _ _)) (symmC (residueC _ _)) ⟨rfl,rfl,rfl,rfl,rfl,rfl⟩ hLocal

private theorem split_scaled {q1 q2 : Nat} {a b c : Int} (hc : 0 ≤ c) :
    Cong (c*(q1.lcm q2:Int)) a b ↔ Cong (c*(q1:Int)) a b ∧ Cong (c*(q2:Int)) a b := by
  have hl : ((Int.lcm (c*(q1:Int)) (c*(q2:Int))):Int) = c*(q1.lcm q2:Int) := by
    rw [Int.lcm_mul_left]
    simp [Int.lcm_eq_natAbs_lcm_natAbs,Int.natAbs_of_nonneg hc,Int.natCast_mul]
  rw [cong_iff_dvd,cong_iff_dvd,cong_iff_dvd,← hl,Int.coe_lcm_dvd_iff]

theorem at_lcm_iff (q1 q2 : Nat) (c : Input) (w : Label) :
    At (q1.lcm q2) c w ↔ At q1 c w ∧ At q2 c w := by
  simp only [At,padded,split_scaled (by decide : 0 ≤ (26:Int)),split_scaled (by decide : 0 ≤ (2:Int))]
  grind

def Compatible (q1 q2 : Nat) (w z : Label) : Prop :=
  let p : Int := Int.gcd (rootMod q1:Int) (rootMod q2:Int)
  let n : Int := q1.gcd q2
  Cong p w.L z.L ∧ Cong p w.M z.M ∧ Cong n w.a z.a ∧
    Cong n w.b z.b ∧ Cong n w.x z.x ∧ Cong n w.y z.y

private theorem common_iff {m n a b : Int} :
    (∃ z : Int, Cong m z a ∧ Cong n z b) ↔ Cong (Int.gcd m n:Int) a b := by
  simp only [cong_iff_dvd]
  rw [ClippedCRT.compatible_iff]
  rw [show b-a = -(a-b) by omega,Int.dvd_neg]

/-- No independent sign choices after the join. All six coordinates
must match their common modulus to admit a combined lift. -/
theorem glue_iff {q1 q2 : Nat} {c : Input} {w z : Label} :
    (∃ v : Label, AgreeAt q1 v w ∧ AgreeAt q2 v z ∧ At (q1.lcm q2) c v) ↔
      At q1 c w ∧ At q2 c z ∧ Compatible q1 q2 w z := by
  constructor
  · rintro ⟨v,hw,hz,hv⟩
    obtain ⟨h1,h2⟩ := (at_lcm_iff q1 q2 c v).mp hv
    refine ⟨transport_labels hw h1,transport_labels hz h2,?_⟩
    obtain ⟨hL,hM,ha,hb,hx,hy⟩ := hw
    obtain ⟨jL,jM,ja,jb,jx,jy⟩ := hz
    exact ⟨common_iff.mp ⟨v.L,hL,jL⟩, common_iff.mp ⟨v.M,hM,jM⟩,
      common_iff.mp ⟨v.a,ha,ja⟩,common_iff.mp ⟨v.b,hb,jb⟩,
      common_iff.mp ⟨v.x,hx,jx⟩,common_iff.mp ⟨v.y,hy,jy⟩⟩
  · rintro ⟨h1,h2,hcompat⟩
    obtain ⟨hL,hM,ha,hb,hx,hy⟩ := hcompat
    obtain ⟨L,L1,L2⟩ := (common_iff (m := (rootMod q1:Int)) (n := (rootMod q2:Int))).mpr hL
    obtain ⟨M,M1,M2⟩ := (common_iff (m := (rootMod q1:Int)) (n := (rootMod q2:Int))).mpr hM
    obtain ⟨a,a1,a2⟩ := (common_iff (m := (q1:Int)) (n := (q2:Int))).mpr ha
    obtain ⟨b,b1,b2⟩ := (common_iff (m := (q1:Int)) (n := (q2:Int))).mpr hb
    obtain ⟨x,x1,x2⟩ := (common_iff (m := (q1:Int)) (n := (q2:Int))).mpr hx
    obtain ⟨y,y1,y2⟩ := (common_iff (m := (q1:Int)) (n := (q2:Int))).mpr hy
    let v := Label.mk L M a b x y
    refine ⟨v,⟨L1,M1,a1,b1,x1,y1⟩,⟨L2,M2,a2,b2,x2,y2⟩,(at_lcm_iff q1 q2 c v).mpr ?_⟩
    exact ⟨transport_labels ⟨symmC L1,symmC M1,symmC a1,symmC b1,symmC x1,symmC y1⟩ h1,
      transport_labels ⟨symmC L2,symmC M2,symmC a2,symmC b2,symmC x2,symmC y2⟩ h2⟩

private theorem cancel_scaled {n c a b : Int} (hc : c ≠ 0)
    (h : Cong (c*n) (c*a) (c*b)) : Cong n a b := by
  apply cong_iff_dvd.mpr
  have hd := cong_iff_dvd.mp h
  rw [← Int.mul_sub] at hd
  exact Int.dvd_of_mul_dvd_mul_left hc hd

/-- Once the signed root labels and trace agree, the four quotient digits
are forced. The factors 26 and 2 cancel only at their padded precision. -/
theorem digits_forced {q : Nat} {c : Input} {w z : Label}
    (hw : At q c w) (hz : At q c z)
    (hl : Cong (rootMod q:Int) w.L z.L) (hm : Cong (rootMod q:Int) w.M z.M) :
    AgreeAt q w z := by
  have hs : 2*(q:Int) ∣ (rootMod q:Int) := by rw [padded]; exact ⟨13,by grind⟩
  have ha := chainC (symmC hw.2.2.1) (chainC (subC hm hl) hz.2.2.1)
  have hb := chainC (symmC hw.2.2.2.1) (chainC (downC hs (addC hm hl)) hz.2.2.2.1)
  have hx := chainC (symmC hw.2.2.2.2.1)
    (chainC (addC (smulAt 3 hl) (selfC _ _)) hz.2.2.2.2.1)
  have hy := chainC (symmC hw.2.2.2.2.2.1)
    (chainC (subC (selfC _ _) (smulAt 2 hl)) hz.2.2.2.2.2.1)
  rw [padded] at ha hx hy
  exact ⟨hl,hm,cancel_scaled (by decide) ha,cancel_scaled (by decide) hb,
    cancel_scaled (by decide) hx,cancel_scaled (by decide) hy⟩

theorem at_dvd {p q : Nat} {c : Input} {w : Label} (hp : p ∣ q)
    (h : At q c w) : At p c w := by
  have hn : (p:Int) ∣ (q:Int) := Int.ofNat_dvd.mpr hp
  have h26 : (rootMod p:Int) ∣ (rootMod q:Int) := by
    rw [padded,padded]
    exact Int.mul_dvd_mul (Int.dvd_refl 26) hn
  have h2 : 2*(p:Int) ∣ 2*(q:Int) := Int.mul_dvd_mul (Int.dvd_refl 2) hn
  exact ⟨downC h26 h.1,downC h26 h.2.1,downC h26 h.2.2.1,downC h2 h.2.2.2.1,
    downC h26 h.2.2.2.2.1,downC h26 h.2.2.2.2.2.1,downC h2 h.2.2.2.2.2.2.1,
    downC h2 h.2.2.2.2.2.2.2⟩

private theorem gcd_padded (q1 q2 : Nat) :
    (Int.gcd (rootMod q1:Int) (rootMod q2:Int):Int) = (rootMod (q1.gcd q2):Int) := by
  rw [padded,padded,padded,Int.gcd_mul_left]
  simp [Int.gcd_eq_natAbs_gcd_natAbs,Int.natCast_mul]

/-- The overlap can be indexed by the two signed root labels instead
of all six digits. The quotient overlap is a consequence of the test. -/
theorem compatible_iff_root_labels {q1 q2 : Nat} {c : Input} {w z : Label}
    (hw : At q1 c w) (hz : At q2 c z) :
    Compatible q1 q2 w z ↔
      Cong (rootMod (q1.gcd q2):Int) w.L z.L ∧ Cong (rootMod (q1.gcd q2):Int) w.M z.M := by
  unfold Compatible
  rw [gcd_padded]
  constructor
  · exact fun h => ⟨h.1,h.2.1⟩
  · rintro ⟨hl,hm⟩
    exact digits_forced (at_dvd (Nat.gcd_dvd_left _ _) hw) (at_dvd (Nat.gcd_dvd_right _ _) hz) hl hm

private theorem root_mod_dvd {p q : Nat} (h : p ∣ q) : (rootMod p:Int) ∣ (rootMod q:Int) := by
  rw [padded,padded]
  exact Int.mul_dvd_mul (Int.dvd_refl 26) (Int.ofNat_dvd.mpr h)

/-- Membership at the large modulus is exactly membership of the two
projections of the same signed pair. No large square-label table is needed. -/
theorem shortlist_lcm_iff {q1 q2 : Nat} (h1 : 0 < q1) (h2 : 0 < q2)
    (c : Input) (L M : Int) :
    (L%(rootMod (q1.lcm q2):Int),M%(rootMod (q1.lcm q2):Int)) ∈
        shortlist (q1.lcm q2) (reduceInput (q1.lcm q2) c) ↔
    (L%(rootMod q1:Int),M%(rootMod q1:Int)) ∈ shortlist q1 (reduceInput q1 c) ∧
    (L%(rootMod q2:Int),M%(rootMod q2:Int)) ∈ shortlist q2 (reduceInput q2 c) := by
  have hDiv1 := root_mod_dvd (Nat.dvd_lcm_left q1 q2)
  have hDiv2 := root_mod_dvd (Nat.dvd_lcm_right q1 q2)
  constructor
  · intro h
    obtain ⟨w,hL,hM,hw⟩ := lift_member h
    obtain ⟨hw1,hw2⟩ := (at_lcm_iff q1 q2 c w).mp hw
    have p1 := project_member h1 hw1
    have p2 := project_member h2 hw2
    rw [hL,hM,Int.emod_emod_of_dvd _ hDiv1,Int.emod_emod_of_dvd _ hDiv1] at p1
    rw [hL,hM,Int.emod_emod_of_dvd _ hDiv2,Int.emod_emod_of_dvd _ hDiv2] at p2
    exact ⟨p1,p2⟩
  · rintro ⟨x1,x2⟩
    obtain ⟨w,wL,wM,hw⟩ := lift_member x1
    obtain ⟨z,zL,zM,hz⟩ := lift_member x2
    have hg1 := root_mod_dvd (Nat.gcd_dvd_left q1 q2)
    have hg2 := root_mod_dvd (Nat.gcd_dvd_right q1 q2)
    have hg : Compatible q1 q2 w z := (compatible_iff_root_labels hw hz).mpr (by
      constructor
      · unfold Cong
        rw [wL,zL,Int.emod_emod_of_dvd _ hg1,Int.emod_emod_of_dvd _ hg2]
      · unfold Cong
        rw [wM,zM,Int.emod_emod_of_dvd _ hg1,Int.emod_emod_of_dvd _ hg2])
    obtain ⟨v,hv1,hv2,hv⟩ := glue_iff.mpr ⟨hw,hz,hg⟩
    have lp1 : Cong (rootMod q1:Int) v.L L := by
      have h := hv1.1
      rw [wL] at h
      exact chainC h (symmC (residueC _ _))
    have lp2 : Cong (rootMod q2:Int) v.L L := by
      have h := hv2.1
      rw [zL] at h
      exact chainC h (symmC (residueC _ _))
    have mp1 : Cong (rootMod q1:Int) v.M M := by
      have h := hv1.2.1
      rw [wM] at h
      exact chainC h (symmC (residueC _ _))
    have mp2 : Cong (rootMod q2:Int) v.M M := by
      have h := hv2.2.1
      rw [zM] at h
      exact chainC h (symmC (residueC _ _))
    have hL : Cong (rootMod (q1.lcm q2):Int) v.L L := by
      rw [padded,split_scaled (by decide : 0 ≤ (26:Int)),← padded,← padded]
      exact ⟨lp1,lp2⟩
    have hM : Cong (rootMod (q1.lcm q2):Int) v.M M := by
      rw [padded,split_scaled (by decide : 0 ≤ (26:Int)),← padded,← padded]
      exact ⟨mp1,mp2⟩
    have hFinal := project_member (Nat.lcm_pos h1 h2) hv
    unfold Cong at hL hM
    rwa [hL,hM] at hFinal

def bucketKey (q1 q2 : Nat) (w : Label) : Int × Int :=
  (w.L%(rootMod (q1.gcd q2):Int),w.M%(rootMod (q1.gcd q2):Int))

theorem bucketKey_iff {q1 q2 : Nat} {c : Input} {w z : Label}
    (hw : At q1 c w) (hz : At q2 c z) :
    bucketKey q1 q2 w = bucketKey q1 q2 z ↔ Compatible q1 q2 w z := by
  rw [compatible_iff_root_labels hw hz]
  constructor
  · intro h
    exact ⟨congrArg Prod.fst h,congrArg Prod.snd h⟩
  · rintro ⟨hl,hm⟩
    unfold bucketKey
    exact Prod.ext hl hm

private theorem split_unscaled {q1 q2 : Nat} {a b : Int} :
    Cong (q1.lcm q2:Int) a b ↔ Cong (q1:Int) a b ∧ Cong (q2:Int) a b := by
  simpa only [Int.one_mul] using
    (split_scaled (q1 := q1) (q2 := q2) (a := a) (b := b) (by decide : 0 ≤ (1:Int)))

theorem agree_lcm_iff {q1 q2 : Nat} {v v' : Label} :
    AgreeAt (q1.lcm q2) v v' ↔ AgreeAt q1 v v' ∧ AgreeAt q2 v v' := by
  simp only [AgreeAt,padded,split_scaled (by decide : 0 ≤ (26:Int)),split_unscaled]
  grind

theorem unique_canonical_glue {q1 q2 : Nat} {w z v v' : Label}
    (h1 : AgreeAt q1 v w) (h1' : AgreeAt q1 v' w)
    (h2 : AgreeAt q2 v z) (h2' : AgreeAt q2 v' z) :
    reduceLabel (q1.lcm q2) v = reduceLabel (q1.lcm q2) v' := by
  have chain {q : Nat} {u v w : Label} (h : AgreeAt q u w) (g : AgreeAt q v w) :
      AgreeAt q u v := by
    obtain ⟨a,b,c,d,e,f⟩ := h
    obtain ⟨a',b',c',d',e',f'⟩ := g
    exact ⟨chainC a (symmC a'),chainC b (symmC b'),chainC c (symmC c'),
      chainC d (symmC d'),chainC e (symmC e'),chainC f (symmC f')⟩
  obtain ⟨a,b,c,d,e,f⟩ := agree_lcm_iff.mpr ⟨chain h1 h1',chain h2 h2'⟩
  unfold Cong at a b c d e f
  unfold reduceLabel
  rw [a,b,c,d,e,f]

end SignedDigitCRT

#print axioms SignedDigitCRT.project_eq
#print axioms SignedDigitCRT.project_member
#print axioms SignedDigitCRT.lift_member
#print axioms SignedDigitCRT.at_lcm_iff
#print axioms SignedDigitCRT.glue_iff
#print axioms SignedDigitCRT.digits_forced
#print axioms SignedDigitCRT.at_dvd
#print axioms SignedDigitCRT.compatible_iff_root_labels
#print axioms SignedDigitCRT.shortlist_lcm_iff
#print axioms SignedDigitCRT.bucketKey_iff
#print axioms SignedDigitCRT.agree_lcm_iff
#print axioms SignedDigitCRT.unique_canonical_glue
