import EvenCofinal3682
import ModPower3676
import PellOrderLcm
import PellPrimePower

namespace NativeLocked3682

open NativePellOrder PellOrderLcm PellPrimePower PellPeriodLocks PellBinary3557
open SplitReflection3557 FreshnessLock3557 NestedSplit3557
open NativePhase3676

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

def p : Nat := 65967792067
def P : Int := (p:Int)
def q : Nat := 698471
def n : Nat := 47223
def d : Nat := 1396942
def h : Nat := 32983896033
def a : Nat := 13230173604
def reflected : Nat := h-1-a
def g : Int := 6276056592
def eta : Int := 22265073452
def etaRef : Int := 21487662133
def k : Nat := 17794482
def J : Nat := 2653350205575810265335659678911410
def L : Nat := 3232445200968359312063734453531938
def M : Nat := lcmList ([3,47,89,709].map nativeModulus)
def expanded : Nat := Nat.lcm M (nativeModulus q)

private theorem readPow {base value : Int} {fuel e : Nat} (h1 : e<2^fuel)
    (h2 : modPow P base fuel e=value) : base^e%P=value :=
  (modPow_correct P base fuel e h1).symm.trans h2

theorem parameters : n=3^4*11*53 ∧ n*d=p-1 ∧ d=2*q ∧ h=n*q ∧ q*k=12428929637022 :=
  by decide

theorem base_order : FundamentalOrder T (M:Int) k := by
  have hu (m : Nat) (hm : m∈[3,47,89,709]) : 2≤m := by
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hm
    rcases hm with rfl | rfl | rfl | rfl <;> decide
  have hf := fundamental_native_list [3,47,89,709] hu
  have hK : lcmList ([3,47,89,709].map (fun t => 2*t))=k := by decide
  rwa [hK] at hf

theorem expanded_order : FundamentalOrder T (expanded:Int) (q*k) := by
  have hE := fundamental_lcm base_order (fundamental_native q (by decide))
  have hK : Nat.lcm k (2*q)=q*k := by decide
  rwa [hK] at hE

theorem base_returns (j : Nat) : MatrixReturn (M:Int) j ↔ k∣j :=
  (return_iff_matrix _ _).trans (exact_of_fundamental base_order j)

theorem expanded_returns (j : Nat) : MatrixReturn (expanded:Int) j ↔ q*k∣j :=
  (return_iff_matrix _ _).trans (exact_of_fundamental expanded_order j)

theorem cuts : 2*3*47*89*709∣k ∧ ¬ 9∣k ∧ ¬ 11∣k ∧ ¬ 53∣k ∧ ¬ q∣k ∧
    2*3*47*89*709∣q*k ∧ ¬ 9∣q*k ∧ ¬ 11∣q*k ∧ ¬ 53∣q*k := by decide

theorem split_place :
    (42014377112:Int)^2%P=15 ∧ (27475432874:Int)^2%P=(P-13)%P ∧
    (42014377116:Int)^2%P=g ∧ (7*60468883610:Int)%P=(27475432874-6:Int)%P ∧
    (eta*42014377116)%P=60468883610 ∧
    (etaRef*42014377116*60468883610)%P=1 := by decide

theorem scalar_period : (g^h)%P=1%P := by
  exact readPow (fuel:=35) (by decide) (by decide)

theorem ambient_power : (g^(n*d))%P=1%P := by
  exact readPow (fuel:=36) (by decide) (by decide)

theorem scalar_addresses : (g^a)%P=eta ∧ (g^reflected)%P=etaRef := by
  exact ⟨readPow (fuel:=34) (by decide) (by decide),
    readPow (fuel:=35) (by decide) (by decide)⟩

theorem exterior_reads : (eta^n)%P=59546265497 ∧ (etaRef^n)%P=40606047864 := by
  exact ⟨readPow (fuel:=16) (by decide) (by decide),readPow (fuel:=16) (by decide) (by decide)⟩

/-- A check of the source's inner projector and its power test at the
    matching orientation, independent of any exterior factor search. -/
theorem inside_read :
    (((eta*g^(h-20514))^d)^3)%P=1 := by
  have hi : (g^(h-20514))%P=4841433107 := readPow (fuel:=35) (by decide) (by decide)
  have hv : (eta*g^(h-20514))%P=(25490845255:Int)%P := by
    rw [Int.mul_emod eta (g^(h-20514)),hi]
    decide
  have hd : ((25490845255:Int)^d)%P=(54799288224:Int)%P :=
    (readPow (fuel:=21) (value:=54799288224) (by decide) (by decide)).trans (by decide)
  exact (pow_congr ((pow_congr hv d).trans hd) 3).trans (by decide)

def innerGenerator : Int := 7610598859

theorem inner_generator_read : (g^d)%P=innerGenerator :=
  readPow (fuel:=21) (by decide) (by decide)

private theorem returning_gcd (m x : Int) (i j : Nat) :
    (x^i)%m=1%m → (x^j)%m=1%m → (x^(Nat.gcd i j))%m=1%m := by
  induction i,j using Nat.gcd.induction with
  | H0 v => intro _ hv; simpa only [Nat.gcd_zero_left] using hv
  | H1 i j hi ih =>
    intro h1 h2
    rw [Nat.gcd_rec]
    exact ih ((pow_reduce h1 j).symm.trans h2) h1

private theorem inner_drop {c : Nat} (hc : c=3 ∨ c=11 ∨ c=53) :
    (innerGenerator^(n/c))%P≠1%P := by
  rcases hc with rfl | rfl | rfl
  · rw [readPow (fuel:=16) (value:=54799288224) (by decide) (by decide)]
    decide
  · rw [readPow (fuel:=16) (value:=28612000509) (by decide) (by decide)]
    decide
  · rw [readPow (fuel:=16) (value:=48446718057) (by decide) (by decide)]
    decide

/-- The projected generator has exact inner period 47223. Only the
    supported prime drops are needed for this check. -/
theorem exact_inner_order (j : Nat) : (innerGenerator^j)%P=1%P ↔ n∣j := by
  have hret : (innerGenerator^n)%P=1%P := readPow (fuel:=16) (by decide) (by decide)
  constructor
  · intro hj
    by_cases hd : n∣j
    · exact hd
    let v := Nat.gcd n j
    let u := n/v
    have h := returning_gcd P innerGenerator n j hret hj
    have huv : u*v=n := Nat.div_mul_cancel (Nat.gcd_dvd_left n j)
    have hun : u∣n := ⟨v,huv.symm⟩
    have hnpos : 0<n := by decide
    have hup := Nat.pos_of_dvd_of_pos hun hnpos
    have huv1 : 1<u := by
      by_cases he : u=1
      · rw [he,Nat.one_mul] at huv
        exact False.elim (hd (huv ▸ Nat.gcd_dvd_right n j))
      · omega
    have hs : u∣3^4*11^1*53^1 := by exact hun
    obtain ⟨c,hc,hcu⟩ := show ∃ c, (c=3 ∨ c=11 ∨ c=53) ∧ c∣u from by
      rcases EvenCofinal3682.supported_nontrivial huv1 hs with h3 | h11 | h53
      · exact ⟨3,Or.inl rfl,h3⟩
      · exact ⟨11,Or.inr (Or.inl rfl),h11⟩
      · exact ⟨53,Or.inr (Or.inr rfl),h53⟩
    have hcp : 0<c := by rcases hc with rfl | rfl | rfl <;> decide
    obtain ⟨w,hw⟩ := hcu
    have he : n=c*(v*w) := by rw [← huv,hw]; ac_rfl
    have hv : v∣n/c := by
      rw [he,Nat.mul_div_cancel_left _ hcp]
      exact Nat.dvd_mul_right _ _
    have hmod := pow_reduce h (n/c)
    rw [Nat.mod_eq_zero_of_dvd hv,Int.pow_zero] at hmod
    exact False.elim (inner_drop hc hmod)
  · intro hd
    rw [pow_reduce hret,Nat.mod_eq_zero_of_dvd hd,Int.pow_zero]

theorem phase_reads : (a%27,a%11,a%53,a%q,reflected%27,reflected%q)=
    (21,10,3,434393,5,264077) := by decide

/-- In any integer modular ring, paying an exterior divisor annihilates
    the projected generator on that component. One nonidentity mark
    power is therefore a certificate of failure at every such index. -/
theorem modular_exterior_blocks {m G b : Int} {D N j : Nat}
    (hG : (G^(N*D))%m=1%m) (hbad : (b^N)%m≠1%m) (hj : D∣j) :
    (G^j)%m≠b%m := by
  rintro he
  obtain ⟨r,rfl⟩ := hj
  have hn := pow_congr he N
  rw [← Int.pow_mul,show (D*r)*N=(N*D)*r by ac_rfl,Int.pow_mul] at hn
  have h1 := pow_congr hG r
  rw [Int.one_pow] at h1
  exact hbad (hn.symm.trans h1)

theorem expanded_exterior_obstruction {j : Nat} (hj : MatrixReturn (expanded:Int) j) :
    (g^j)%P≠eta%P ∧ (g^j)%P≠etaRef%P := by
  have hd : d∣j := Nat.dvd_trans (by decide : d∣q*k) ((expanded_returns j).mp hj)
  refine ⟨modular_exterior_blocks ambient_power ?_ hd,modular_exterior_blocks ambient_power ?_ hd⟩
  · rw [exterior_reads.1]
    decide
  · rw [exterior_reads.2]
    decide

theorem literal_crt : 0<J ∧ J<L ∧ EvenCofinal3682.Locks k J ∧ J%h=a ∧ p∣J := by
  unfold EvenCofinal3682.Locks
  decide

theorem literal_scalar : (g^J)%P=eta := by
  rw [pow_reduce scalar_period,literal_crt.2.2.2.1]
  exact scalar_addresses.1

theorem literal_digits :
    (height (orbit J)-2)%(211:Int)^2=92*211 ∧
    (height (orbit J)-6)%(p:Int)^2=78060293*(p:Int) ∧
    (height (orbit J)-10)%(1187:Int)^2=236*1187 := by
  exact ⟨height_read (m:=44521) (s:=2) (n:=J) (fuel:=112)
      (a:=18952) (b:=34531) (by decide) (by decide),
    height_read (m:=4351749590194948132489) (s:=6) (n:=J) (fuel:=112)
      (a:=1627918444795005660146) (b:=3120084109541666563400) (by decide) (by decide),
    height_read (m:=1408969) (s:=10) (n:=J) (fuel:=112)
      (a:=1140525) (b:=490828) (by decide) (by decide)⟩

theorem literal_success :
    MatrixReturn (M:Int) J ∧ (g^J)%P=eta ∧
    Depth 211 1 (height (orbit J)-2) ∧
    Depth (p:Int) 1 (height (orbit J)-6) ∧
    Depth 1187 1 (height (orbit J)-10) := by
  have d2 : (92*211:Int)%(211:Int)^2=92*211 := by decide
  have d6 : (78060293*(p:Int))%(p:Int)^2=78060293*(p:Int) := by decide
  have d10 : (236*1187:Int)%(1187:Int)^2=236*1187 := by decide
  exact ⟨(base_returns J).mpr literal_crt.2.2.1.1,literal_scalar,
    (depth_congr (n:=1) (literal_digits.1.trans d2.symm)).mpr (by decide),
    (depth_congr (n:=1) (literal_digits.2.1.trans d6.symm)).mpr (by decide),
    (depth_congr (n:=1) (literal_digits.2.2.trans d10.symm)).mpr (by decide)⟩

/-- The native inside test passes, yet every full return of the larger
    original order misses both scalar orientations. -/
theorem inner_only_is_insufficient :
    (((eta*g^(h-20514))^d)^3)%P=1 ∧
      ∀ j, MatrixReturn (expanded:Int) j →
        (g^j)%P≠eta%P ∧ (g^j)%P≠etaRef%P :=
  ⟨inside_read,fun _ hj => expanded_exterior_obstruction hj⟩

end NativeLocked3682

#print axioms NativeLocked3682.base_order
#print axioms NativeLocked3682.expanded_order
#print axioms NativeLocked3682.inside_read
#print axioms NativeLocked3682.exterior_reads
#print axioms NativeLocked3682.expanded_exterior_obstruction
#print axioms NativeLocked3682.literal_success
#print axioms NativeLocked3682.inner_only_is_insufficient
#print axioms NativeLocked3682.exact_inner_order
