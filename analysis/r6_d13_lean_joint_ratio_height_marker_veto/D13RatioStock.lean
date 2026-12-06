import D13Ratio

namespace D13RatioStock

open D13Ratio

set_option maxRecDepth 35000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def B : Int := 3^92378
def C : Int := 3^22610
def A : Int := (B-C)/2
def S : Int := (B+C)/2

def stock : List Nat :=
  [1,2,3,4,6,8,9,12,16,17,18,19,24,27,34,36,38,48,51,54,57,68,72,76,
   102,108,114,136,144,152,153,171,204,216,228,272,304,306,323,342,408,
   432,456,459,513,612,646,684,816,912,918,969,1026,1224,1292,1368,1836,
   1938,2052,2448,2584,2736,2907,3672,3876,4104,5168,5814,7344,7752,
   8208,8721,11628,15504,17442,23256,34884,46512,69768,139536]

def prod (xs : List Nat) : Nat := xs.foldl (· * ·) 1

def rows : List (Nat × Nat) :=
  stock.foldl (fun previous n =>
    let den := prod ((previous.filter (fun r => n % r.1 == 0)).map Prod.snd)
    (n,(3^n-1)/den)::previous) []

def phi (n : Nat) : Nat :=
  ((rows.find? (fun e => e.1==n)).getD (0,0)).2

def aur (n : Nat) : Nat :=
  Nat.gcd (phi n) (3^(n/6)+1+3^((n/6+1)/2))

def origA : Nat :=
  8*((prod ([3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,
    2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342].map phi)*
    aur 918*aur 1026)/(4*19*19441*25480398173*647*806238245474547206594600647))

def origD : Nat :=
  (3^13*23676985187207678801*prod ([272,304,816,2448,2736,8208,139536].map phi))/
    (1155979998277555969873265235621575441*5641553)

def x : Int := (origA : Int)*307
def d : Int := (origD : Int)/577
def K : Int := A/x
def t : Int := S/d
def P : Int := (13*x)^2+t^2
def Q : Int := (13*d)^2+K^2
def M : Int := P*Q
def I : Int := 2*(K*t-169*x*d)

def combined : Int :=
  9916739671282203558080504146943400666258839747871858951229671208387429343616
def pm : Int :=
  2346476609267549013969691140719200747552580990909629648961433519835802739049
def mm : Int :=
  4951926668522032237688495081802441177410532083407652951724065367064067735997

theorem literal :
    x*K=A ∧ 577*d=origD ∧ d*t=S ∧ P%73=69 ∧ Q%73=46 ∧
    P%combined=pm ∧ M%combined=mm ∧ I%338=40 ∧
    B<7*B/5 ∧ (7*B/5)^2≤2*B^2+25 ∧ (13*B)^2<M ∧ M≤169*(7*B/5)^2 := by
  decide +kernel

theorem reject_native {X Y U D E L R : Int} (trace : X+Y=26*U)
    (mark : Shell 73 1 (U^2-(3:Int)^20748)) :
    ¬ PhysicalRows P Q X Y D E L R := by
  have h : U^2%73=1 := by
    have q := mark.1
    rw [Int.pow_one] at q
    have same := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd q)
    exact same.trans (by decide +kernel)
  exact reject_rows73 literal.2.2.2.1 literal.2.2.2.2.1 trace h

def ex (j : Fin 7) : Nat := #[20748,45220,13260,184756,15708,20020,12540][j.val]!
def markPrime (i : Fin 7) : Int := #[73,1181,29,5501,53,956353,5301533][i.val]!
def inert (i : Fin 6) : Int := #[7,11,19,23,31,101399][i.val]!
def wanted (i j : Fin 7) : Nat :=
  let b := (i.val+1) &&& (j.val+1)
  if Bool.xor (b.testBit 0) (Bool.xor (b.testBit 1) (b.testBit 2)) then 1 else 0

def mr (i : Fin 7) : Int :=
  #[2602,117572,481,4725592,1755,63482398154,12092915198846][i.val]!
def ms (i : Fin 7) : Int :=
  #[2753,1277215,386,25535435,1080,851128662481,16013336951269][i.val]!
def mz (i : Fin 7) : Int :=
  #[0,680179,90,559595,1170,204435051768,634298535706][i.val]!
def ir (i : Fin 6) : Int := #[1,1,1,1,1,1][i.val]!
def is (i : Fin 6) : Int := #[48,79,310,112,854,9922636875][i.val]!
def iu (i : Fin 6) : Int := #[0,31,248,513,883,1963448680][i.val]!
def iz (i : Fin 6) : Int := #[16,6,101,62,294,4696339578][i.val]!

def Local (m M r s u : Int) : Prop :=
  (r*s)%m=M%m ∧ (r+s-26*u)%m=0
def RatioAt (m P r z : Int) : Prop := z^2%m=((P%m)*r)%m

private theorem reduce {n q r : Int} (h : n%combined=r) (d : q∣combined) :
    n%q=r%q :=
  (Int.emod_emod_of_dvd n d).symm.trans (congrArg (fun w : Int => w%q) h)

theorem marked_local : ∀ i : Fin 7,
    Local ((markPrime i)^2) M (mr i) (ms i) 1 ∧
    (i≠0 → RatioAt ((markPrime i)^2) P (mr i) (mz i)) ∧
    ∀ j : Fin 7, Shell (markPrime i) (wanted i j) (1-(3:Int)^ex j) := by
  have small : ∀ i : Fin 7,
      Local ((markPrime i)^2) mm (mr i) (ms i) 1 ∧
      (i≠0 → RatioAt ((markPrime i)^2) pm (mr i) (mz i)) ∧
      ∀ j : Fin 7, Shell (markPrime i) (wanted i j) (1-(3:Int)^ex j) := by
    unfold Local RatioAt Shell
    decide +kernel
  intro i
  have md := (by decide : ∀ i : Fin 7, (markPrime i)^2∣combined) i
  simpa only [Local, RatioAt, reduce literal.2.2.2.2.2.1 md,
    reduce literal.2.2.2.2.2.2.1 md] using small i

theorem inert_local : ∀ i : Fin 6,
    Local ((inert i)^2) M (ir i) (is i) (iu i) ∧
    RatioAt ((inert i)^2) P (ir i) (iz i) ∧
    ∀ j : Fin 7, Shell (inert i) 0 ((iu i)^2-(3:Int)^ex j) := by
  have small : ∀ i : Fin 6,
      Local ((inert i)^2) mm (ir i) (is i) (iu i) ∧
      RatioAt ((inert i)^2) pm (ir i) (iz i) ∧
      ∀ j : Fin 7, Shell (inert i) 0 ((iu i)^2-(3:Int)^ex j) := by
    unfold Local RatioAt Shell
    decide +kernel
  intro i
  have md := (by decide : ∀ i : Fin 6, (inert i)^2∣combined) i
  simpa only [Local, RatioAt, reduce literal.2.2.2.2.2.1 md,
    reduce literal.2.2.2.2.2.2.1 md] using small i

theorem heads :
    Local 64896 M 1153 32829 1307 ∧ RatioAt 64896 P 1153 27283 ∧
    (338 : Int)∣5*(32829-1153)+12*I ∧ (338 : Int)∣-12*(32829-1153)+5*I ∧
    (1307:Int)%64=27 ∧ (1307:Int)%3=2 := by
  have md : (64896 : Int)∣combined := by decide
  have a := reduce literal.2.2.2.2.2.1 md
  have b := reduce literal.2.2.2.2.2.2.1 md
  have c := literal.2.2.2.2.2.2.2.1
  refine ⟨?_,?_,by omega,by omega,by decide,by decide⟩
  · unfold Local
    rw [b]
    decide +kernel
  · unfold RatioAt
    rw [a]
    decide +kernel

/-- The earlier literal nonunit 53 trace fibre passes its shell tests,
but an actual left factor in this class would have odd square product. -/
def oldX : Int := (origA : Int)*31621/75961
def oldP : Int := (13*oldX)^2+(S/(origD:Int))^2

theorem nonunit_control {Q X Y D E L R : Int} (r : X%148877=72504) :
    ¬ PhysicalRows oldP Q X Y D E L R := by
  have h : oldP%2809=1067 := by decide +kernel
  have e : (oldP*X)%2809=1908 := by
    rw [Int.mul_emod,h,show X%2809=2279 by omega]
    decide
  apply reject_nonunit53
  unfold Shell
  constructor <;> omega

theorem signed_controls :
    Lower (60813-312625) 74220=(338*(-1090),338*10038) ∧
    Upper (60813-312625) 74220 3588=(338*5534,338*12798) ∧
    ¬ Integral338 (Lower (312625-60813) 74220) ∧
    PhysicalRows 94717 113985 94717 113985 1 1 94717 113985 ∧
    (7 : Int)^2∣94717 ∧
    Lower (113985-94717) 19068=(338*962,338*(-402)) ∧
    Upper (113985-94717) 19068 2184=(338*4994,338*1278) := by
  unfold Lower Upper Integral338 PhysicalRows
  decide +kernel

end D13RatioStock

#print axioms D13RatioStock.literal
#print axioms D13RatioStock.reject_native
#print axioms D13RatioStock.marked_local
#print axioms D13RatioStock.inert_local
#print axioms D13RatioStock.heads
#print axioms D13RatioStock.nonunit_control

#print axioms D13RatioStock.signed_controls
