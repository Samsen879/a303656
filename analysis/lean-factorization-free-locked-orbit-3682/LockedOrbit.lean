import CongruenceJoin

namespace LockedOrbit

open CongruenceJoin

/-- A coordinate chart for powers of one ambient cyclic generator.
    The value at 0 is the identity. No multiplication API is needed. -/
def ExactCycle {α : Type} (read : Int → α) (N : Nat) : Prop :=
  ∀ x y : Int, read x=read y ↔ (N:Int)∣x-y

/-- Existence of a locked scalar address in the inner cyclic group. -/
def InnerHit (n g F : Nat) (J b : Int) : Prop :=
  ∃ j : Int, (F:Int)∣j-J ∧ (n:Int)∣(g:Int)*j-b

theorem linear_congruence (n A : Nat) (z : Int) :
    (∃ t : Int, (n:Int)∣(A:Int)*t-z) ↔ (Nat.gcd n A:Int)∣z := by
  let c := Nat.gcd n A
  constructor
  · rintro ⟨t,ht⟩
    have hn : (c:Int)∣(n:Int) := Int.natCast_dvd_natCast.mpr (Nat.gcd_dvd_left n A)
    have hA : (c:Int)∣(A:Int) := Int.natCast_dvd_natCast.mpr (Nat.gcd_dvd_right n A)
    have h := Int.dvd_sub (Int.dvd_mul_of_dvd_left hA (c:=t)) (Int.dvd_trans hn ht)
    rwa [show (A:Int)*t-((A:Int)*t-z)=z by omega] at h
  · rintro ⟨w,hw⟩
    have hcoeff := gcdCoeffs_spec n A
    change z=(Nat.gcd n A:Int)*w at hw
    rw [hcoeff] at hw
    refine ⟨(gcdCoeffs n A).2*w,-((gcdCoeffs n A).1*w),?_⟩
    rw [hw]
    grind

theorem locked_address_gcd (n g F : Nat) (J b : Int) :
    InnerHit n g F J b ↔ (Nat.gcd n (g*F):Int)∣b-(g:Int)*J := by
  rw [← linear_congruence]
  constructor
  · rintro ⟨j,⟨t,ht⟩,hj⟩
    refine ⟨t,?_⟩
    have he : (g:Int)*j-b=((g*F:Nat):Int)*t-(b-(g:Int)*J) := by
      rw [Int.natCast_mul]
      grind
    exact he ▸ hj
  · rintro ⟨t,ht⟩
    refine ⟨J+(F:Int)*t,⟨t,by omega⟩,?_⟩
    have he : (g:Int)*(J+(F:Int)*t)-b=((g*F:Nat):Int)*t-(b-(g:Int)*J) := by
      rw [Int.natCast_mul]
      grind
    exact he.symm ▸ ht

/-- The exact period of the map sending t to A*t in a cyclic group
    of order n, computed without finding any prime factors. -/
theorem annihilator {n : Nat} (hn : 0<n) (A t : Nat) :
    n∣A*t ↔ n/Nat.gcd n A∣t := by
  let c := Nat.gcd n A
  let q := n/c
  have hc : 0<c := Nat.gcd_pos_of_pos_left A hn
  have hqc : q*c=n := Nat.div_mul_cancel (Nat.gcd_dvd_left n A)
  rw [← Nat.dvd_gcd_mul_iff_dvd_mul]
  change n∣c*t ↔ q∣t
  rw [← hqc,Nat.mul_comm q c]
  exact ⟨Nat.dvd_of_mul_dvd_mul_left hc,Nat.mul_dvd_mul_left c⟩

private theorem quotient_power_test {n c : Nat} (hn : 0<n) (hc : c∣n) (z : Int) :
    ((n:Int)∣z*(n/c:Nat)) ↔ ((c:Int)∣z) := by
  have hcpos := Nat.pos_of_dvd_of_pos hc hn
  have hq := Nat.div_mul_cancel hc
  have hqpos : 0<n/c := Nat.pos_of_dvd_of_pos ⟨c,hq.symm⟩ hn
  have hqne : ((n/c:Nat):Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hqpos)
  have he : (n:Int)=(c:Int)*(n/c:Nat) := by
    exact_mod_cast (hq.symm.trans (Nat.mul_comm _ _))
  rw [he]
  exact ⟨Int.dvd_of_mul_dvd_mul_right hqne,fun hd => Int.mul_dvd_mul hd (Int.dvd_refl _)⟩

/-- Given the exact order H of the inner step, the locked coset is
    precisely the kernel test with exponent H/gcd(H,F). -/
theorem locked_coset_power {n g H : Nat} (hn : 0<n) (hH : 0<H)
    (order : ∀ t : Nat, n∣g*t ↔ H∣t) (F : Nat) (J b : Int) :
    InnerHit n g F J b ↔
      (n:Int)∣(b-(g:Int)*J)*(H/Nat.gcd H F:Nat) := by
  have he (t : Nat) : (n/Nat.gcd n (g*F))∣t ↔ (H/Nat.gcd H F)∣t := by
    rw [← annihilator hn,← annihilator hH,Nat.mul_assoc,order]
  have hc : n/Nat.gcd n (g*F)=H/Nat.gcd H F :=
    Nat.dvd_antisymm ((he _).mpr (Nat.dvd_refl _)) ((he _).mp (Nat.dvd_refl _))
  rw [locked_address_gcd,← hc,quotient_power_test hn (Nat.gcd_dvd_left _ _)]

theorem exterior_power {α : Type} {read : Int → α} {n d : Nat}
    (hn : 0<n) (hchart : ExactCycle read (n*d)) (b : Int) :
    read (b*(n:Int))=read 0 ↔ (d:Int)∣b := by
  have hne : (n:Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hn)
  rw [hchart,Int.sub_zero,Int.natCast_mul,Int.mul_comm (n:Int) (d:Int)]
  exact ⟨Int.dvd_of_mul_dvd_mul_right hne,fun h => Int.mul_dvd_mul h (Int.dvd_refl _)⟩

theorem projected_power {α : Type} {read : Int → α} {n d g H : Nat}
    (hn : 0<n) (hd : 0<d) (hH : 0<H) (hchart : ExactCycle read (n*d))
    (order : ∀ t : Nat, n∣g*t ↔ H∣t) (F : Nat) (J b : Int) :
    InnerHit n g F J b ↔
      read (((b-(g:Int)*J)*(d:Int))*(H/Nat.gcd H F:Nat))=read 0 := by
  have hdne : (d:Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hd)
  rw [locked_coset_power hn hH order,hchart,Int.sub_zero,Int.natCast_mul]
  rw [show (b-(g:Int)*J)*(d:Int)*(H/Nat.gcd H F:Nat)=
    (b-(g:Int)*J)*(H/Nat.gcd H F:Nat)*(d:Int) by ac_rfl]
  exact ⟨fun h => Int.mul_dvd_mul h (Int.dvd_refl _),Int.dvd_of_mul_dvd_mul_right hdne⟩

/-- A coprime exterior zero lock leaves the existing overlap unchanged. -/
theorem exterior_does_not_enlarge_overlap {D Z d : Nat} (hd : Nat.gcd D d=1) :
    Nat.gcd D (Nat.lcm Z d)=Nat.gcd D Z := by
  apply Nat.dvd_antisymm
  · have h := Nat.gcd_dvd_gcd_of_dvd_right D (Nat.lcm_dvd_mul Z d)
    rwa [Nat.gcd_mul_left_right_of_gcd_eq_one hd] at h
  · exact Nat.gcd_dvd_gcd_of_dvd_right D (Nat.dvd_lcm_left Z d)

theorem lcm_coprime {n F d : Nat} (hn : Nat.gcd n d=1) (hF : Nat.gcd F d=1) :
    Nat.gcd (Nat.lcm n F) d=1 := by
  apply Nat.dvd_one.mp
  have h := Nat.gcd_dvd_gcd_of_dvd_left d (Nat.lcm_dvd_mul n F)
  rwa [Nat.gcd_mul_right_left_of_gcd_eq_one hn,hF] at h

private theorem add_reduced_mod {x : Int} {s d : Nat} (hs : 0<s) (h : d∣s) :
    (((x%(s:Int)).toNat+s:Nat):Int)%(d:Int)=x%(d:Int) := by
  have hd : (d:Int)∣(s:Int) := Int.natCast_dvd_natCast.mpr h
  have hs0 : (s:Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hs)
  rw [Int.natCast_add,Int.toNat_of_nonneg (Int.emod_nonneg _ hs0),
    Int.add_emod,Int.emod_eq_zero_of_dvd hd,Int.add_zero,Int.emod_emod,
    Int.emod_emod_of_dvd _ hd]

private theorem positive_crt {D Z : Nat} {a b : Int} (hD : 0<D) (hZ : 0<Z)
    (hc : Compatible D Z a b) :
    ∃ j : Nat, 0<j ∧ (D:Int)∣(j:Int)-a ∧ (Z:Int)∣(j:Int)-b := by
  let s := Nat.lcm D Z
  let x := joinSeed D Z a b
  let j := (x%(s:Int)).toNat+s
  have hs := Nat.lcm_pos hD hZ
  obtain ⟨h1,h2⟩ := joinSeed_spec hc
  exact ⟨j,Nat.lt_of_lt_of_le hs (Nat.le_add_left _ _),
    (congruent_iff_dvd _ _ _).mp ((add_reduced_mod (x:=x) hs (Nat.dvd_lcm_left D Z)).trans h1),
    (congruent_iff_dvd _ _ _).mp ((add_reduced_mod (x:=x) hs (Nat.dvd_lcm_right D Z)).trans h2)⟩

/-- Assemble a positive locked index after adjoining a coprime exterior
    zero. The original overlap has to divide the old lock clock and its
    prescribed address, so it is paid at every compatible inside index. -/
theorem positive_locked_join {α : Type} {read : Int → α} {n d g F Z : Nat} {J b : Int}
    (hn : 0<n) (hd : 0<d) (hF : 0<F) (hZ : 0<Z)
    (hchart : ExactCycle read (n*d)) (hnd : Nat.gcd n d=1)
    (hdF : Nat.gcd F d=1)
    (hpayF : Nat.gcd (Nat.lcm n F) Z∣F)
    (hpayJ : (Nat.gcd (Nat.lcm n F) Z:Int)∣J)
    (houtside : read (b*(n:Int))=read 0) (hinner : InnerHit n g F J b) :
    ∃ j : Nat, 0<j ∧ (F:Int)∣(j:Int)-J ∧ Z∣j ∧ d∣j ∧ read ((g:Int)*j)=read b := by
  obtain ⟨a,ha,hga⟩ := hinner
  let D := Nat.lcm n F
  let W := Nat.lcm Z d
  let C := Nat.gcd D Z
  have hDC : Nat.gcd D d=1 := lcm_coprime hnd hdF
  have hCW : Nat.gcd D W=C := exterior_does_not_enlarge_overlap hDC
  have hCa : (C:Int)∣a := by
    have h := Int.dvd_add (Int.dvd_trans (Int.natCast_dvd_natCast.mpr hpayF) ha) hpayJ
    rwa [Int.sub_add_cancel] at h
  have hc : Compatible D W a 0 := by
    change (Nat.gcd D W:Int)∣0-a
    rw [hCW,Int.zero_sub]
    exact Int.dvd_neg.mpr hCa
  obtain ⟨j,hj,hjD,hjW⟩ := positive_crt (Nat.lcm_pos hn hF) (Nat.lcm_pos hZ hd) hc
  rw [Int.sub_zero] at hjW
  have hjz := Nat.dvd_trans (Nat.dvd_lcm_left Z d) (Int.natCast_dvd_natCast.mp hjW)
  have hjd := Nat.dvd_trans (Nat.dvd_lcm_right Z d) (Int.natCast_dvd_natCast.mp hjW)
  have hjF : (F:Int)∣(j:Int)-a :=
    Int.dvd_trans (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_right n F)) hjD
  have hJF := Int.dvd_add hjF ha
  rw [show (j:Int)-a+(a-J)=(j:Int)-J by omega] at hJF
  have hjn : (n:Int)∣(j:Int)-a :=
    Int.dvd_trans (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_left n F)) hjD
  have hin := Int.dvd_add (Int.dvd_mul_of_dvd_right hjn (b:=g)) hga
  rw [show (g:Int)*((j:Int)-a)+((g:Int)*a-b)=(g:Int)*j-b by grind] at hin
  have hb := (exterior_power hn hchart b).mp houtside
  have hex := Int.dvd_sub (Int.dvd_mul_of_dvd_right (Int.natCast_dvd_natCast.mpr hjd) (b:=g)) hb
  refine ⟨j,hj,hJF,hjz,hjd,(hchart _ _).mpr ?_⟩
  have hprod : Nat.lcm n d=n*d := Nat.lcm_eq_mul_iff.mpr (Or.inr (Or.inr hnd))
  rw [← hprod]
  exact Int.ofNat_dvd_left.mpr (Nat.lcm_dvd (Int.ofNat_dvd_left.mp hin) (Int.ofNat_dvd_left.mp hex))

/-- If the exterior mark survives, every return which pays the exterior
    is blocked independently of the other phase locks. -/
theorem exterior_saturation_blocks {α : Type} {read : Int → α} {n d : Nat}
    (hn : 0<n) (hchart : ExactCycle read (n*d)) {g b : Int}
    (hbad : read (b*(n:Int))≠read 0) {j : Nat} (hjd : d∣j) :
    read (g*j)≠read b := by
  intro he
  have hp := (hchart _ _).mp he
  have hh : (d:Int)∣g*j-b :=
    Int.dvd_trans (Int.natCast_dvd_natCast.mpr (Nat.dvd_mul_left d n)) hp
  have h := Int.dvd_sub (Int.dvd_mul_of_dvd_right (Int.natCast_dvd_natCast.mpr hjd) (b:=g)) hh
  rw [show g*j-(g*j-b)=b by omega] at h
  exact hbad ((exterior_power hn hchart b).mpr h)

/-- Overlap-paid locks admit a positive simultaneous representative
    precisely when the two indicated power tests pass. -/
theorem locked_power_criterion {α : Type} {read : Int → α} {n d g H F Z : Nat} {J b : Int}
    (hn : 0<n) (hd : 0<d) (hH : 0<H) (hF : 0<F) (hZ : 0<Z)
    (hchart : ExactCycle read (n*d)) (order : ∀ t : Nat, n∣g*t ↔ H∣t)
    (hnd : Nat.gcd n d=1) (hdF : Nat.gcd F d=1)
    (hpayF : Nat.gcd (Nat.lcm n F) Z∣F)
    (hpayJ : (Nat.gcd (Nat.lcm n F) Z:Int)∣J) :
    (read (b*(n:Int))=read 0 ∧
       read (((b-(g:Int)*J)*(d:Int))*(H/Nat.gcd H F:Nat))=read 0) ↔
    ∃ j : Nat, 0<j ∧ (F:Int)∣(j:Int)-J ∧ Z∣j ∧ d∣j ∧ read ((g:Int)*j)=read b := by
  constructor
  · rintro ⟨ho,hi⟩
    exact positive_locked_join hn hd hF hZ hchart hnd hdF hpayF hpayJ ho
      ((projected_power hn hd hH hchart order F J b).mpr hi)
  · rintro ⟨j,_,hFj,_,hdj,hg⟩
    refine ⟨Classical.byContradiction (fun h => exterior_saturation_blocks hn hchart h hdj hg),?_⟩
    have h := (hchart _ _).mp hg
    have hnj : (n:Int)∣(g:Int)*j-b :=
      Int.dvd_trans (Int.natCast_dvd_natCast.mpr (Nat.dvd_mul_right n d)) h
    exact (projected_power hn hd hH hchart order F J b).mp ⟨j,hFj,hnj⟩

/-- A genuine instance of both power tests, the paid zero lock and the
    independently adjoined exterior zero. -/
theorem positive_test :
    ∃ j : Nat, 0<j ∧ (3:Int)∣(j:Int)-6 ∧ 6∣j ∧ 5∣j ∧ (j:Int)%45=15 := by
  have hchart : ExactCycle (fun z : Int => z%45) (9*5) :=
    fun x y => CongruenceJoin.congruent_iff_dvd 45 x y
  have horder (z : Nat) : 9∣1*z ↔ 9∣z := by simp
  have h := locked_power_criterion (g:=1) (F:=3) (Z:=6) (J:=6) (b:=15)
    (by decide) (by decide) (by decide) (by decide) (by decide) hchart
    horder (by decide) (by decide) (by decide) (by decide)
  simpa only [Int.natCast_one,Int.one_mul] using h.mp (by decide)

/-- Independence of the exterior zero needs its coprimality hypothesis. -/
theorem shared_exterior_control :
    Nat.gcd 9 (Nat.lcm 1 3)=3 ∧ Nat.gcd 9 1=1 := by decide

end LockedOrbit

#print axioms LockedOrbit.locked_address_gcd
#print axioms LockedOrbit.locked_coset_power
#print axioms LockedOrbit.exterior_power
#print axioms LockedOrbit.projected_power
#print axioms LockedOrbit.exterior_does_not_enlarge_overlap
#print axioms LockedOrbit.positive_locked_join
#print axioms LockedOrbit.exterior_saturation_blocks
#print axioms LockedOrbit.locked_power_criterion
#print axioms LockedOrbit.positive_test
