import PellOrderLcm
import PellPrimePower
import A303656Sparse

namespace Native3676

open NativePellOrder PellOrderLcm PellBinary3557 PellPeriodLocks PellPrimePower
open SplitReflection3557 FreshnessLock3557 NestedSplit3557 OddInertNorm InertPrime3557

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

def p : Nat := 4446926947
def h : Nat := 2223463473
def a : Nat := 1982023284
def reflected : Nat := h-1-a
def k : Nat := 17794482
def J : Nat := 21303273738657963871406136
def L : Nat := 58648119272133496437784914
def M : Nat := lcmList ([3,47,89,709].map nativeModulus)

theorem exact_full_order : FundamentalOrder T (M:Int) k := by
  have hs (d : Nat) (hd : d∈[3,47,89,709]) : 2≤d := by
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
    rcases hd with rfl | rfl | rfl | rfl <;> decide
  have ho := fundamental_native_list [3,47,89,709] hs
  have hk : lcmList ([3,47,89,709].map (fun d => 2*d))=k := by decide
  rw [hk] at ho
  exact ho

theorem modulus_pos : 0<M := by
  apply lcmList_pos
  intro d hd
  obtain ⟨m,hm,rfl⟩ := List.mem_map.mp hd
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hm
  rcases hm with rfl | rfl | rfl | rfl <;> exact nativeModulus_pos (by decide)

theorem return_exact (j : Nat) : MatrixReturn (M:Int) j ↔ k∣j :=
  (return_iff_matrix _ _).trans (exact_of_fundamental exact_full_order j)

theorem order_cuts : 2*3*47*89*709=k ∧ ¬ 9∣k ∧ ¬ 11∣k ∧ ¬ 53∣k := by decide

theorem crt_certificate :
    0<J ∧ J<L ∧ J%k=0 ∧ J%h=a ∧ J%297=21 ∧ J%p=0 ∧
      Nat.lcm (Nat.lcm (Nat.lcm k h) 297) p=L := by decide

theorem seed_digits :
    (height (orbit J)-6)%(p:Int)^2=1194898582*(p:Int) ∧
    (height (orbit J)-10)%(1187:Int)^2=20*1187 := by
  constructor
  · exact height_read (m:=19775159271954740809) (s:=6) (n:=J) (fuel:=85)
      (a:=6630784924196749039) (b:=668201671566282852) (by decide) (by decide)
  · exact height_read (m:=1408969) (s:=10) (n:=J) (fuel:=85)
      (a:=211104) (b:=613089) (by decide) (by decide)

theorem actual_progression (r : Nat) :
    let j := J+L*r
    0<j ∧ MatrixReturn (M:Int) j ∧
    0<height (orbit j)-6 ∧ 0<height (orbit j)-10 ∧
    (height (orbit j)-6)%(p:Int)^2=1194898582*(p:Int) ∧
    (height (orbit j)-10)%(1187:Int)^2=20*1187 ∧
    Depth (p:Int) 1 (height (orbit j)-6) ∧ Depth 1187 1 (height (orbit j)-10) := by
  let j := J+L*r
  have h6 : MatrixReturn ((p:Int)^2) L :=
    matrix_return_of_coeff (fuel:=86) (by decide) (by decide)
  have h10 : MatrixReturn ((1187:Int)^2) L :=
    matrix_return_of_coeff (fuel:=86) (by decide) (by decide)
  have hm : j%L=J%L := Nat.add_mul_mod_self_left J L r
  have d6 := (height_residue_of_index_congr (s:=6) h6 hm).trans seed_digits.1
  have d10 := (height_residue_of_index_congr (s:=10) h10 hm).trans seed_digits.2
  have hd6 : (1194898582*(p:Int))%(p:Int)^2=1194898582*(p:Int) := by decide
  have hd10 : (20*1187:Int)%(1187:Int)^2=20*1187 := by decide
  have e6 : Depth (p:Int) 1 (height (orbit j)-6) :=
    (depth_congr (n:=1) (d6.trans hd6.symm)).mpr (by decide)
  have e10 : Depth 1187 1 (height (orbit j)-10) :=
    (depth_congr (n:=1) (d10.trans hd10.symm)).mpr (by decide)
  have hp := height_mono (Nat.zero_le j)
  have h74 : (74:Int)≤height (orbit 0) := by decide
  have h6pos : 0<height (orbit j)-6 := by omega
  have h10pos : 0<height (orbit j)-10 := by omega
  have hk : k∣j := Nat.dvd_add (by decide : k∣J)
    (Nat.dvd_trans (by decide : k∣L) (Nat.dvd_mul_right _ _))
  exact ⟨Nat.lt_of_lt_of_le (by decide : 0<J) (Nat.le_add_right _ _),
    (return_exact j).mpr hk,h6pos,h10pos,d6,d10,e6,e10⟩

theorem two_root_reads :
    (height (orbit a)-6)%(p:Int)=0 ∧ (height (orbit reflected)-6)%(p:Int)=0 := by
  constructor
  · exact height_read (m:=4446926947) (s:=6) (n:=a) (fuel:=31)
      (a:=181591153) (b:=2700624437) (by decide) (by decide)
  · exact height_read (m:=4446926947) (s:=6) (n:=reflected) (fuel:=28)
      (a:=1213388644) (b:=2356691940) (by decide) (by decide)

theorem phase_digits :
    (a%27,a%11,a%53,reflected%53)=(21,10,39,13) ∧
    (20514%106,20514%297,20514%53)=(56,21,3) := by decide

/-- The published index and required address agree at 27 and 11,
    while the index and its reflected phase both miss 53. -/
theorem lower_clock_control :
    (J%27,J%11,J%53)=(21,10,39) ∧
    (20514%27,20514%11,20514%53)=(21,10,3) := by decide

theorem excludes_two_addresses {j : Nat} (hj : j%106=56) :
    j%h≠a ∧ j%h≠reflected := by
  have hp : j%53=3 := by
    have hr := congrArg (fun x : Nat => x%53) hj
    change j%106%53=56%53 at hr
    rw [Nat.mod_mod_of_dvd _ (by decide : 53∣106)] at hr
    exact hr
  constructor
  · intro ha
    have hr := congrArg (fun x : Nat => x%53) ha
    change j%h%53=a%53 at hr
    rw [Nat.mod_mod_of_dvd _ (by decide : 53∣h),hp] at hr
    exact (by decide : (3:Nat)≠a%53) hr
  · intro ha
    have hr := congrArg (fun x : Nat => x%53) ha
    change j%h%53=reflected%53 at hr
    rw [Nat.mod_mod_of_dvd _ (by decide : 53∣h),hp] at hr
    exact (by decide : (3:Nat)≠reflected%53) hr

/-- Block the bounded square-root trial certificate into small kernel
    reductions. This uses the pinned prime as input. -/
private def trialGrid : Bool :=
  (List.range 261).all fun b =>
    (List.range 256).all fun r => decide (b*256+r<2 ∨ p%(b*256+r)≠0)

set_option maxHeartbeats 0 in
private theorem grid_checked : trialGrid=true := by decide

theorem native_prime : IsPrime p := by
  apply (A303656Sparse.primeTrial_correct p).mp
  simp only [A303656Sparse.primeTrial,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range]
  refine ⟨by decide,?_⟩
  intro d hd
  have hc : A303656Menu.isqrt p+1≤261*256 := by decide
  have hb : d/256∈List.range 261 := by
    apply List.mem_range.mpr
    omega
  have hr : d%256∈List.range 256 := List.mem_range.mpr (Nat.mod_lt _ (by decide))
  have q := List.all_eq_true.mp (List.all_eq_true.mp grid_checked _ hb) _ hr
  have hh := of_decide_eq_true q
  rw [Nat.mul_comm (d/256) 256,Nat.add_comm (256*(d/256)),Nat.mod_add_div] at hh
  exact hh

theorem actual_no_two_squares (r : Nat) :
    let j := J+L*r
    ¬ TwoSquares (height (orbit j)-6) ∧ ¬ TwoSquares (height (orbit j)-10) := by
  obtain ⟨_,_,h6,h10,_,_,e6,e10⟩ := actual_progression r
  exact ⟨odd_integer_depth (Int.le_of_lt h6) native_prime (by decide) (by decide) e6,
    odd_integer_depth (Int.le_of_lt h10) ((A303656Sparse.primeTrial_correct 1187).mp (by decide))
      (by decide) (by decide) e10⟩

end Native3676

#print axioms Native3676.exact_full_order
#print axioms Native3676.crt_certificate
#print axioms Native3676.actual_progression
#print axioms Native3676.two_root_reads
#print axioms Native3676.excludes_two_addresses
#print axioms Native3676.native_prime
#print axioms Native3676.actual_no_two_squares
#print axioms Native3676.lower_clock_control
