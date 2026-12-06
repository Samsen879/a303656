import ImprovedPanel3665
import PellPrimePower
import DoubleClock3634

namespace RepairDigits3665

open SplitReflection3557 FreshnessLock3557 NestedSplit3557 PellBinary3557
open PellPeriodLocks PellPrimePower CongruenceJoin UniformOddDepth OddInertNorm
open A303656Menu Native3660 OrderBox ImprovedPanel3665

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

structure Mark where
  label : Label
  lock : Lock
  h : Nat
  phase : Nat
  shift_eq : lock.shift=(shift label:Int)
  depth_one : lock.depth=1
  shift_le : lock.shift≤10

def Mark.step (w : Mark) : Nat := 2*w.h*w.lock.prime

structure LocalChecked (w : Mark) (i : Nat) : Prop where
  phase : i%w.h=w.phase
  zero : i%w.lock.prime=0
  returnModPrime : MatrixReturn (w.lock.prime:Int) (2*w.h)
  fit : w.lock.Fits (height (orbit i))

def CheckedAt (w : Mark) (e H : Nat) : Prop :=
  ∃ i, LocalChecked w i ∧ w.step∣H ∧ e%w.step=i%w.step

def Holds (w : Mark) (j : Nat) : Prop :=
  let R := height (orbit j)-(shift w.label:Int)
  j%w.h=w.phase ∧ j%w.lock.prime=0 ∧ 0<R ∧
  R%(w.lock.prime:Int)^2=w.lock.residue ∧ Depth (w.lock.prime:Int) 1 R ∧ ¬ TwoSquares R

private theorem mod_project {a b n d : Nat} (h : a%n=b%n) (hd : d∣n) : a%d=b%d := by
  have he := congrArg (fun x : Nat => x%d) h
  simpa only [Nat.mod_mod_of_dvd _ hd] using he

/-- One true zero-digit local read transfers across a checked full matrix
    return lifted from the prime to the prime square. -/
theorem mark_transfer {w : Mark} {e H j : Nat}
    (hw : CheckedAt w e H) (hj : j%H=e%H) : Holds w j := by
  obtain ⟨i,hi,hd,he⟩ := hw
  have hj' := (mod_project hj hd).trans he
  have hreturn : MatrixReturn ((w.lock.prime:Int)^2) w.step :=
    return_lift (p:=w.lock.prime) (r:=1) (by decide)
      (by simpa only [Int.pow_one] using hi.returnModPrime)
  have hf : w.lock.Fits (height (orbit j)) := by
    have h := height_residue_of_index_congr (s:=w.lock.shift) hreturn hj'
    simpa only [Lock.Fits,Lock.modulus,w.depth_one,Int.natCast_pow] using
      h.trans (show (height (orbit i)-w.lock.shift)%(w.lock.prime:Int)^2=w.lock.residue by
        simpa only [Lock.Fits,Lock.modulus,w.depth_one,Int.natCast_pow] using hi.fit)
  have hpos : 0<height (orbit j)-w.lock.shift := by
    have h74 := DoubleClock3634.height_ge74 j
    have h10 := w.shift_le
    omega
  have hdepth := w.lock.depth_of_fits hf
  have ht : w.h∣w.step :=
    Nat.dvd_trans (Nat.dvd_mul_left w.h 2) (Nat.dvd_mul_right _ _)
  have hp : w.lock.prime∣w.step := Nat.dvd_mul_left _ _
  unfold Holds
  rw [← w.shift_eq]
  refine ⟨(mod_project hj' ht).trans hi.phase,(mod_project hj' hp).trans hi.zero,hpos,
    ?_,w.depth_one ▸ hdepth,odd_integer_depth (Int.le_of_lt hpos)
      w.lock.isPrime w.lock.inert w.lock.odd hdepth⟩
  simpa only [Lock.Fits,Lock.modulus,w.depth_one,Int.natCast_pow] using hf

private theorem add_reduced_mod {x : Int} {s d : Nat} (hs : 0<s) (h : d∣s) :
    (((x%(s:Int)).toNat+s:Nat):Int)%(d:Int)=x%(d:Int) := by
  have hsd : (d:Int)∣(s:Int) := Int.natCast_dvd_natCast.mpr h
  have hs0 : (s:Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hs)
  rw [Int.natCast_add,Int.toNat_of_nonneg (Int.emod_nonneg _ hs0),
    Int.add_emod,Int.emod_eq_zero_of_dvd hsd,Int.add_zero,Int.emod_emod,
    Int.emod_emod_of_dvd _ hsd]

/-- Normalize a signed generalized-CRT solution and add one common step
    to obtain a positive natural index. -/
theorem positive_crt {k H e : Nat} (hk : 0<k) (hH : 0<H) (hc : Nat.gcd k H∣e) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ j%H=e%H := by
  have hc' : Compatible k H 0 (e:Int) := by
    change (Nat.gcd k H:Int)∣(e:Int)-0
    rw [Int.sub_zero]
    exact Int.natCast_dvd_natCast.mpr hc
  let s := Nat.lcm k H
  let x := joinSeed k H 0 (e:Int)
  let j := (x%(s:Int)).toNat+s
  have hs := Nat.lcm_pos hk hH
  obtain ⟨h1,h2⟩ := joinSeed_spec hc'
  have hj1 := (add_reduced_mod (x:=x) hs (Nat.dvd_lcm_left k H)).trans h1
  have hj2 := (add_reduced_mod (x:=x) hs (Nat.dvd_lcm_right k H)).trans h2
  refine ⟨j,Nat.lt_of_lt_of_le hs (Nat.le_add_left _ _),?_,Int.ofNat_inj.mp hj2⟩
  exact Int.natCast_dvd_natCast.mp (Int.dvd_of_emod_eq_zero (hj1.trans (Int.zero_emod _)))

theorem join_three {m : Int} {k H e : Nat} {a b c : Mark}
    (hk : 0<k) (hH : 0<H) (hc : Nat.gcd k H∣e) (hm : MatrixReturn m k)
    (ha : CheckedAt a e H) (hb : CheckedAt b e H) (hd : CheckedAt c e H) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧ Holds a j ∧ Holds b j ∧ Holds c j := by
  obtain ⟨j,hj,hk',he⟩ := positive_crt hk hH hc
  exact ⟨j,hj,hk',return_at_multiple hm hk',mark_transfer ha he,
    mark_transfer hb he,mark_transfer hd he⟩

def two211 : Mark :=
  ⟨(0,0),
    ⟨2,211,1,92*211,(A303656Sparse.primeTrial_correct 211).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,106,56,rfl,rfl,by decide⟩

private theorem local_two211 : LocalChecked two211 32916 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=8) (by decide) (by decide)
  · have h := height_read (m:=44521) (s:=2) (n:=32916) (fuel:=16)
      (a:=25569) (b:=9990) (by decide) (by decide)
    exact h

def two179 : Mark :=
  ⟨(0,0),
    ⟨2,179,1,37*179,(A303656Sparse.primeTrial_correct 179).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,89,32,rfl,rfl,by decide⟩

private theorem local_two179 : LocalChecked two179 5728 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=8) (by decide) (by decide)
  · have h := height_read (m:=32041) (s:=2) (n:=5728) (fuel:=13)
      (a:=23374) (b:=6295) (by decide) (by decide)
    exact h

def six23Mark : Mark :=
  ⟨(0,1),
    ⟨6,23,1,6*23,(A303656Sparse.primeTrial_correct 23).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,12,4,rfl,rfl,by decide⟩

private theorem local_six23Mark : LocalChecked six23Mark 184 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=5) (by decide) (by decide)
  · have h := height_read (m:=529) (s:=6) (n:=184) (fuel:=8)
      (a:=264) (b:=493) (by decide) (by decide)
    exact h

def ten107 : Mark :=
  ⟨(2,0),
    ⟨10,107,1,13*107,(A303656Sparse.primeTrial_correct 107).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,27,1,rfl,rfl,by decide⟩

private theorem local_ten107 : LocalChecked ten107 2782 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=6) (by decide) (by decide)
  · have h := height_read (m:=11449) (s:=10) (n:=2782) (fuel:=12)
      (a:=2457) (b:=11341) (by decide) (by decide)
    exact h

def six107Mark : Mark :=
  ⟨(0,1),
    ⟨6,107,1,16*107,(A303656Sparse.primeTrial_correct 107).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,27,18,rfl,rfl,by decide⟩

private theorem local_six107Mark : LocalChecked six107Mark 3852 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=6) (by decide) (by decide)
  · have h := height_read (m:=11449) (s:=6) (n:=3852) (fuel:=12)
      (a:=5724) (b:=646) (by decide) (by decide)
    exact h

def ten283 : Mark :=
  ⟨(2,0),
    ⟨10,283,1,122*283,(A303656Sparse.primeTrial_correct 283).mp (by decide),
      by decide,by decide,by decide,by decide,by decide⟩,141,42,rfl,rfl,by decide⟩

private theorem local_ten283 : LocalChecked ten283 11886 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact matrix_return_of_coeff (fuel:=9) (by decide) (by decide)
  · have h := height_read (m:=80089) (s:=10) (n:=11886) (fuel:=14)
      (a:=37313) (b:=43606) (by decide) (by decide)
    exact h


private def first211Parts : List Part := [⟨8,[]⟩,⟨27,[⟨3,0⟩]⟩,⟨53,[⟨53,0⟩]⟩,⟨211,[]⟩,⟨23,[]⟩,⟨107,[]⟩]

private theorem first211_route {m : Int} {k : Nat} (hk : 0<k)
    (hm : MatrixReturn m k) (h3 : ¬ 3∣k) (h53 : ¬ 53∣k) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧
      Holds two211 j ∧ Holds six23Mark j ∧ Holds ten107 j := by
  have h : Nat.gcd k 5944614408∣3310871896 := by
    apply (caps_exact (ps:=first211Parts) (a:=3310871896) (by decide) k).mp
    change Allows [⟨3,0⟩,⟨53,0⟩] k
    intro c hc
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with rfl | rfl
    · exact h3
    · exact h53
  exact join_three hk (by decide : 0<5944614408) h hm
    ⟨32916,local_two211,by decide,by decide⟩
    ⟨184,local_six23Mark,by decide,by decide⟩
    ⟨2782,local_ten107,by decide,by decide⟩

private def first179Parts : List Part := [⟨8,[]⟩,⟨27,[⟨3,0⟩]⟩,⟨89,[⟨89,0⟩]⟩,⟨179,[]⟩,⟨23,[]⟩,⟨107,[]⟩]

private theorem first179_route {m : Int} {k : Nat} (hk : 0<k)
    (hm : MatrixReturn m k) (h3 : ¬ 3∣k) (h89 : ¬ 89∣k) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧
      Holds two179 j ∧ Holds six23Mark j ∧ Holds ten107 j := by
  have h : Nat.gcd k 8468537256∣2498623768 := by
    apply (caps_exact (ps:=first179Parts) (a:=2498623768) (by decide) k).mp
    change Allows [⟨3,0⟩,⟨89,0⟩] k
    intro c hc
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with rfl | rfl
    · exact h3
    · exact h89
  exact join_three hk (by decide : 0<8468537256) h hm
    ⟨5728,local_two179,by decide,by decide⟩
    ⟨184,local_six23Mark,by decide,by decide⟩
    ⟨2782,local_ten107,by decide,by decide⟩

private def second211Parts : List Part := [⟨4,[]⟩,⟨27,[⟨3,2⟩]⟩,⟨47,[⟨47,0⟩]⟩,⟨53,[⟨53,0⟩]⟩,⟨211,[]⟩,⟨107,[]⟩,⟨283,[]⟩]

private theorem second211_route {m : Int} {k : Nat} (hk : 0<k)
    (hm : MatrixReturn m k) (h27 : ¬ 27∣k) (h47 : ¬ 47∣k) (h53 : ¬ 53∣k) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧
      Holds two211 j ∧ Holds six107Mark j ∧ Holds ten283 j := by
  have h : Nat.gcd k 1718898179148∣1685316065652 := by
    apply (caps_exact (ps:=second211Parts) (a:=1685316065652) (by decide) k).mp
    change Allows [⟨3,2⟩,⟨47,0⟩,⟨53,0⟩] k
    intro c hc
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with rfl | rfl | rfl
    · exact h27
    · exact h47
    · exact h53
  exact join_three hk (by decide : 0<1718898179148) h hm
    ⟨32916,local_two211,by decide,by decide⟩
    ⟨3852,local_six107Mark,by decide,by decide⟩
    ⟨11886,local_ten283,by decide,by decide⟩

private def second179Parts : List Part := [⟨4,[]⟩,⟨27,[⟨3,2⟩]⟩,⟨47,[⟨47,0⟩]⟩,⟨89,[⟨89,0⟩]⟩,⟨179,[]⟩,⟨107,[]⟩,⟨283,[]⟩]

private theorem second179_route {m : Int} {k : Nat} (hk : 0<k)
    (hm : MatrixReturn m k) (h27 : ¬ 27∣k) (h47 : ¬ 47∣k) (h89 : ¬ 89∣k) :
    ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧
      Holds two179 j ∧ Holds six107Mark j ∧ Holds ten283 j := by
  have h : Nat.gcd k 2448695957436∣1498409136756 := by
    apply (caps_exact (ps:=second179Parts) (a:=1498409136756) (by decide) k).mp
    change Allows [⟨3,2⟩,⟨47,0⟩,⟨89,0⟩] k
    intro c hc
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hc
    rcases hc with rfl | rfl | rfl
    · exact h27
    · exact h47
    · exact h89
  exact join_three hk (by decide : 0<2448695957436) h hm
    ⟨5728,local_two179,by decide,by decide⟩
    ⟨3852,local_six107Mark,by decide,by decide⟩
    ⟨11886,local_ten283,by decide,by decide⟩

private theorem not89_of_53 {k : Nat} (h53 : 53∣k) (h2 : ¬ 4717∣k) : ¬ 89∣k := by
  intro h89
  exact h2 (show Nat.lcm 53 89∣k from Nat.lcm_dvd h53 h89)

def ActualRepair (m : Int) (k : Nat) (six ten : Mark) : Prop :=
  ∃ j : Nat, 0<j ∧ k∣j ∧ MatrixReturn m j ∧
    (Holds two211 j ∨ Holds two179 j) ∧ Holds six j ∧ Holds ten j

theorem actual23 {m : Int} {k : Nat} (hk : 0<k) (hm : MatrixReturn m k)
    (h3 : ¬ 3∣k) (h2 : ¬ 4717∣k) : ActualRepair m k six23Mark ten107 := by
  by_cases h53 : 53∣k
  · obtain ⟨j,hj,hd,hr,hw,h6,h10⟩ := first179_route hk hm h3 (not89_of_53 h53 h2)
    exact ⟨j,hj,hd,hr,Or.inr hw,h6,h10⟩
  · obtain ⟨j,hj,hd,hr,hw,h6,h10⟩ := first211_route hk hm h3 h53
    exact ⟨j,hj,hd,hr,Or.inl hw,h6,h10⟩

theorem actual107 {m : Int} {k : Nat} (hk : 0<k) (hm : MatrixReturn m k)
    (h27 : ¬ 27∣k) (h47 : ¬ 47∣k) (h2 : ¬ 4717∣k) :
    ActualRepair m k six107Mark ten283 := by
  by_cases h53 : 53∣k
  · obtain ⟨j,hj,hd,hr,hw,h6,h10⟩ := second179_route hk hm h27 h47 (not89_of_53 h53 h2)
    exact ⟨j,hj,hd,hr,Or.inr hw,h6,h10⟩
  · obtain ⟨j,hj,hd,hr,hw,h6,h10⟩ := second211_route hk hm h27 h47 h53
    exact ⟨j,hj,hd,hr,Or.inl hw,h6,h10⟩

/-- The actual isolated cylinder produces literal square-prime digits at
    a positive full-return index for any certified return modulus. -/
theorem actual_isolated {m : Int} {k : Nat} (hk : 0<k) (hm : MatrixReturn m k)
    (hd : 11891∣k) (hother : ¬ Hits [423,709,1551,4717] k) :
    ActualRepair m k six23Mark ten107 :=
  actual23 hk hm (missing_three_of_isolated hd (fun h => hother ⟨1551,by decide,h⟩))
    (fun h => hother ⟨4717,by decide,h⟩)

/-- Binary reads at the literal published index, independent of the
    representative chosen by the uniform CRT. -/
theorem literal_first :
    23782∣(529409247004:Nat) ∧
    (height (orbit 529409247004)-2)%(211:Int)^2=92*211 ∧
    (height (orbit 529409247004)-6)%(23:Int)^2=6*23 ∧
    (height (orbit 529409247004)-10)%(107:Int)^2=13*107 := by
  refine ⟨by decide,?_,?_,?_⟩
  · exact height_read (m:=44521) (s:=2) (n:=529409247004) (fuel:=39)
      (a:=25569) (b:=9990) (by decide) (by decide)
  · exact height_read (m:=529) (s:=6) (n:=529409247004) (fuel:=39)
      (a:=265) (b:=36) (by decide) (by decide)
  · exact height_read (m:=11449) (s:=10) (n:=529409247004) (fuel:=39)
      (a:=2457) (b:=11341) (by decide) (by decide)

/-- Binary reads at the literal published index, independent of the
    representative chosen by the uniform CRT. -/
theorem literal_second :
    4254∣(51533363260944:Nat) ∧
    12762∣(51533363260944:Nat) ∧
    (height (orbit 51533363260944)-2)%(211:Int)^2=92*211 ∧
    (height (orbit 51533363260944)-6)%(107:Int)^2=16*107 ∧
    (height (orbit 51533363260944)-10)%(283:Int)^2=122*283 := by
  refine ⟨by decide,by decide,?_,?_,?_⟩
  · exact height_read (m:=44521) (s:=2) (n:=51533363260944) (fuel:=46)
      (a:=25569) (b:=9990) (by decide) (by decide)
  · exact height_read (m:=11449) (s:=6) (n:=51533363260944) (fuel:=46)
      (a:=5724) (b:=646) (by decide) (by decide)
  · exact height_read (m:=80089) (s:=10) (n:=51533363260944) (fuel:=46)
      (a:=37313) (b:=43606) (by decide) (by decide)

end RepairDigits3665

#print axioms RepairDigits3665.mark_transfer
#print axioms RepairDigits3665.positive_crt
#print axioms RepairDigits3665.join_three
#print axioms RepairDigits3665.actual23
#print axioms RepairDigits3665.actual107
#print axioms RepairDigits3665.actual_isolated
#print axioms RepairDigits3665.literal_first
#print axioms RepairDigits3665.literal_second
