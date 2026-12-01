import Std

namespace LiteralU

def stock : List Nat :=
  [1, 2, 3, 4, 6, 8, 9, 12, 16, 17, 18, 19, 24, 27, 34, 36, 38, 48, 51,
   54, 57, 68, 72, 76, 102, 108, 114, 136, 144, 152, 153, 171, 204, 216, 228,
   272, 304, 306, 323, 342, 408, 432, 456, 459, 513, 612, 646, 684, 816, 912,
   918, 969, 1026, 1224, 1292, 1368, 1836, 1938, 2052, 2448, 2584, 2736,
   2907, 3672, 3876, 4104, 5168, 5814, 7344, 7752, 8208, 8721, 11628, 15504,
   17442, 23256, 34884, 46512, 69768, 139536]

def rangeBound : Nat := 373

def prod (xs : List Nat) : Nat := xs.foldl (· * ·) 1

def rows : List (Nat × Nat) :=
  stock.foldl (fun previous n =>
    let d := prod ((previous.filter (fun r => n % r.1 == 0)).map Prod.snd)
    (n, (3^n - 1) / d) :: previous) []

def phi (n : Nat) : Nat :=
  match rows.find? (fun r => r.1 == n) with
  | some r => r.2
  | none => 0

def leftOrders : List Nat :=
  [3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,684,
   969,1368,1836,2052,2907,3672,7752,8721,23256]

def rightOrders : List Nat := [272,304,816,2448,2736,8208,139536]

def aur (n : Nat) (plus : Bool) : Nat :=
  let a := 3^(n/6) + 1
  let b := 3^((n/6+1)/2)
  Nat.gcd (phi n) (if plus then a+b else a-b)

def aa : Nat :=
  2 * 3^21088 * 956353 * 18445783 * prod (leftOrders.map phi) *
    (aur 918 true * aur 1026 false * aur 5814 false * aur 17442 true)

def ddNumerator : Nat :=
  23676985187207678801 * prod (rightOrders.map phi)

def ddDenominator : Nat := 1155979998277555969873265235621575441

def dd : Nat := ddNumerator / ddDenominator

def B : Nat := 3^92378
def C : Nat := 3^22610
def bb : Nat := (B-C)/(2*aa)
def ee : Nat := (B+C)/(2*dd)
def numerator : Nat := aa^2 + bb^2 + dd^2 + ee^2
def U : Nat := numerator/2

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def checkDivisors (n : Nat) : Bool :=
  decide (0 < n ∧ n < (rangeBound+1)^2) &&
    (List.range rangeBound).all (fun i =>
      if n % (i+1) = 0 then stock.contains (i+1) && stock.contains (n/(i+1))
      else true)

theorem stock_checked : stock.all checkDivisors = true := by decide +kernel

theorem divisor_in_stock {n d : Nat} (hn : n ∈ stock) (hd : d ∣ n) : d ∈ stock := by
  have ck := List.all_eq_true.mp stock_checked n hn
  unfold checkDivisors at ck
  have ⟨bounds, pairs⟩ := Bool.and_eq_true_iff.mp ck
  have ⟨positive, bound⟩ := of_decide_eq_true bounds
  have pair (a : Nat) (ha : 0 < a) (hb : a ≤ rangeBound) (div : a ∣ n) :
      a ∈ stock ∧ n/a ∈ stock := by
    have hm : a-1 ∈ List.range rangeBound := List.mem_range.mpr (by omega)
    have ok := List.all_eq_true.mp pairs (a-1) hm
    have succ : a-1+1 = a := by omega
    rw [succ, if_pos (Nat.mod_eq_zero_of_dvd div)] at ok
    have ⟨left, right⟩ := Bool.and_eq_true_iff.mp ok
    exact ⟨List.contains_iff_mem.mp left, List.contains_iff_mem.mp right⟩
  obtain ⟨e, eq⟩ := hd
  have factPos : 0 < d*e := eq ▸ positive
  have dp : 0 < d := Nat.pos_of_ne_zero (by intro h; simp [h] at factPos)
  have ep : 0 < e := Nat.pos_of_ne_zero (by intro h; simp [h] at factPos)
  by_cases small : d ≤ rangeBound
  · exact (pair d dp small ⟨e, eq⟩).1
  · have es : e ≤ rangeBound := by
      by_cases ok : e ≤ rangeBound
      · exact ok
      · have h := Nat.mul_le_mul (show rangeBound+1 ≤ d by omega)
            (show rangeBound+1 ≤ e by omega)
        rw [← Nat.pow_two, ← eq] at h
        omega
    have x := (pair e ep es ⟨d, eq.trans (Nat.mul_comm d e)⟩).2
    rwa [eq, Nat.mul_div_left d ep] at x

def proper (n : Nat) : List Nat :=
  stock.filter (fun d => decide (d < n ∧ d ∣ n))

theorem proper_spec {n : Nat} (hn : n ∈ stock) :
    (proper n).Nodup ∧ ∀ d, d ∈ proper n ↔ 0 < d ∧ d < n ∧ d ∣ n := by
  refine ⟨List.Nodup.sublist List.filter_sublist (by decide), ?_⟩
  intro d
  simp only [proper, List.mem_filter, decide_eq_true_eq]
  constructor
  · rintro ⟨_, lt, dvd⟩
    refine ⟨Nat.pos_of_ne_zero ?_, lt, dvd⟩
    intro h
    have := Nat.eq_zero_of_zero_dvd (h ▸ dvd)
    omega
  · rintro ⟨_, lt, dvd⟩
    exact ⟨divisor_in_stock hn dvd, lt, dvd⟩

/-- Certify the exact (unrounded) multiplicative identity for every row. -/
theorem factor_checks :
    stock.all (fun n => decide (3^n-1 = phi n * prod ((proper n).map phi))) = true := by
  decide +kernel

theorem exact_factor {n : Nat} (hn : n ∈ stock) :
    3^n-1 = phi n * prod ((proper n).map phi) :=
  of_decide_eq_true (List.all_eq_true.mp factor_checks n hn)

def QuotientRecurrence (f : Nat → Nat) : Prop :=
  ∀ n, n ∈ stock → f n = (3^n-1)/prod ((proper n).map f)

theorem phi_recurrence : QuotientRecurrence phi := by
  intro n hn
  have h := exact_factor hn
  rw [h]
  apply Eq.symm
  apply (Nat.mul_div_left _)
  apply Nat.pos_of_ne_zero
  intro z
  rw [z, Nat.mul_zero] at h
  have t : 1 < 3^n :=
    (Nat.pow_lt_pow_right (by decide) (show 0 < n from
      (of_decide_eq_true (Bool.and_eq_true_iff.mp
        (List.all_eq_true.mp stock_checked n hn)).1).1) : 3^0 < 3^n)
  omega

theorem recurrence_unique (f : Nat → Nat) (h : QuotientRecurrence f) :
    ∀ n, n ∈ stock → f n = phi n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro hn
    have mapped : (proper n).map f = (proper n).map phi :=
      List.map_congr_left (fun d hd =>
        let spec := (proper_spec hn).2 d |>.mp hd
        ih d spec.2.1 (divisor_in_stock hn spec.2.2))
    rw [h n hn, phi_recurrence n hn, mapped]

theorem input_support :
    (leftOrders ++ rightOrders ++ [918,1026,5814,17442]).all stock.contains = true := by
  decide +kernel

theorem exact_quotients :
    0 < aa ∧ 0 < dd ∧ ddNumerator % ddDenominator = 0 ∧
    (B-C) % (2*aa) = 0 ∧ (B+C) % (2*dd) = 0 ∧ numerator % 2 = 0 := by
  decide +kernel

theorem signed_subtractions :
    C ≤ B ∧
    3^((1026/6+1)/2) ≤ 3^(1026/6) + 1 ∧
    3^((5814/6+1)/2) ≤ 3^(5814/6) + 1 := by
  decide +kernel

theorem height : 25+B^2 < 25+U^2 ∧ 25+U^2 ≤ 2*(25+B^2) := by
  decide +kernel

theorem positive : B < U := by decide +kernel

theorem heads : U%64 = 27 ∧ U%3 = 2 := by decide +kernel

theorem wrong_denominator_remainder :
    ddNumerator % (ddDenominator + 1) = 282561595884458528464018640850905069 := by
  decide +kernel

end LiteralU

#print axioms LiteralU.proper_spec
#print axioms LiteralU.factor_checks
#print axioms LiteralU.recurrence_unique
#print axioms LiteralU.exact_quotients
#print axioms LiteralU.height
#print axioms LiteralU.heads
#print axioms LiteralU.wrong_denominator_remainder
