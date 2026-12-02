import CertKernel

namespace D13TopCert

private theorem nodup_map_on {X Y : Type} (f : X → Y) {xs : List X}
    (h : xs.Nodup)
    (hinj : ∀ x ∈ xs, ∀ y ∈ xs, f x = f y → x = y) : (xs.map f).Nodup := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hNot,hTail⟩ := List.nodup_cons.mp h
    apply List.nodup_cons.mpr
    refine ⟨?_, ih hTail ?_⟩
    · intro hm
      obtain ⟨y,hy,he⟩ := List.mem_map.mp hm
      have hEq := hinj y (List.mem_cons_of_mem _ hy) x List.mem_cons_self he
      exact hNot (hEq ▸ hy)
    · intro y hy z hz he
      exact hinj y (List.mem_cons_of_mem _ hy) z (List.mem_cons_of_mem _ hz) he

private theorem length_le_of_nodup_subset {X : Type} [BEq X] [LawfulBEq X]
    {xs ys : List X} (h : xs.Nodup)
    (hSub : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hNot,hTail⟩ := List.nodup_cons.mp h
    have hx : x ∈ ys := hSub x List.mem_cons_self
    have hPos : 0 < ys.length := List.length_pos_of_mem hx
    have hBound := ih (ys := ys.erase x) hTail (by
      intro y hy
      have hne : y ≠ x := by
        intro eq
        exact hNot (eq ▸ hy)
      exact (List.mem_erase_of_ne hne).mpr (hSub y (List.mem_cons_of_mem _ hy)))
    rw [List.length_erase_of_mem hx] at hBound
    simp only [List.length_cons]
    omega

/-- A prime annihilator and shift cancellation force q different points
in any list containing all the multiples below q. -/
theorem order_le_of_cover {X : Type} [BEq X] [LawfulBEq X]
    (f : Nat → X) (id : X) (xs : List X)
    (hz : f 0 = id) (hCancel : ∀ i j, f (i+j) = f i ↔ f j = id)
    (hOne : f 1 ≠ id) {q : Nat}
    (hPrime : ∀ d, d∣q → d=1 ∨ d=q)
    (hKill : f q = id) (hCover : ∀ k, k < q → f k ∈ xs) :
    q ≤ xs.length := by
  have hOrder := prime_annihilator_exact f id hz
    (fun i j => (hCancel i j).mpr) hOne hPrime hKill
  have hIncreasing {i j : Nat} (hle : i ≤ j) (hj : j < q) (he : f i = f j) : i = j := by
    have hSub : f (j-i) = id := (hCancel i (j-i)).mp (by
      rw [Nat.add_sub_of_le hle]
      exact he.symm)
    have hDiv := (hOrder (j-i)).mp hSub
    by_cases h : i = j
    · exact h
    · have hp : 0 < j-i := by omega
      have hq := Nat.le_of_dvd hp hDiv
      omega
  let orbit := (List.range q).map f
  have hN : orbit.Nodup :=
    nodup_map_on f List.nodup_range (by
      intro i hi j hj he
      rcases Nat.le_total i j with h | h
      · exact hIncreasing h (List.mem_range.mp hj) he
      · exact (hIncreasing h (List.mem_range.mp hi) he.symm).symm)
  have hC : ∀ y ∈ orbit, y ∈ xs := by
    intro y hy
    obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hy
    exact hCover k (List.mem_range.mp hk)
  simpa only [orbit, List.length_map, List.length_range] using length_le_of_nodup_subset hN hC

/-- Infinity, or a canonical pair satisfying the reduced Weierstrass equation. -/
def IsCurvePoint (p a b : Nat) : Point → Prop
  | none => True
  | some (x,y) => x < p ∧ y < p ∧ AffineOnCurve p a b x y

private def decode (p i : Nat) : Point :=
  some (i/p, i%p)

private def affineIndices (p a b : Nat) : List Nat :=
  (List.range (p*p)).filter (fun i => (i%p)^2%p == ((i/p)^3+a*(i/p)+b)%p)

/-- Exact finite enumeration. Encode (x,y) as p*x+y. -/
def curvePoints (p a b : Nat) : List Point :=
  none :: (affineIndices p a b).map (decode p)

theorem curvePoints_nodup (p a b : Nat) : (curvePoints p a b).Nodup := by
  apply List.nodup_cons.mpr
  constructor
  · intro h
    obtain ⟨i,_,hi⟩ := List.mem_map.mp h
    cases hi
  · have hIndices : (affineIndices p a b).Nodup :=
      List.Pairwise.filter _ List.nodup_range
    exact nodup_map_on (decode p) hIndices (by
      intro i _ j _ he
      have hp : (i/p,i%p) = (j/p,j%p) := Option.some.inj he
      have hd : i/p = j/p := congrArg Prod.fst hp
      have hm : i%p = j%p := congrArg Prod.snd hp
      calc
        i = i%p + p*(i/p) := (Nat.mod_add_div i p).symm
        _ = j%p + p*(j/p) := by rw [hd, hm]
        _ = j := Nat.mod_add_div j p)

theorem mem_curvePoints_iff {p a b : Nat} (hp : 0 < p) (P : Point) :
    P ∈ curvePoints p a b ↔ IsCurvePoint p a b P := by
  cases P with
  | none => simp [curvePoints, IsCurvePoint]
  | some xy =>
    obtain ⟨x,y⟩ := xy
    simp only [curvePoints, List.mem_cons, Option.some_ne_none, false_or, IsCurvePoint]
    constructor
    · intro h
      obtain ⟨i, hi, he⟩ := List.mem_map.mp h
      have hi' := List.mem_filter.mp hi
      have hib : i < p*p := List.mem_range.mp hi'.1
      have he' : (i/p,i%p) = (x,y) := Option.some.inj he
      have hx : i/p = x := congrArg Prod.fst he'
      have hy : i%p = y := congrArg Prod.snd he'
      rw [← hx, ← hy]
      exact ⟨(Nat.div_lt_iff_lt_mul hp).mpr hib, Nat.mod_lt _ hp, beq_iff_eq.mp hi'.2⟩
    · rintro ⟨hx,hy,hEq⟩
      have hX : (p*x+y)/p = x := by rw [Nat.mul_add_div hp, Nat.div_eq_of_lt hy, Nat.add_zero]
      have hY : (p*x+y)%p = y := by rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hy]
      have hI : p*x+y < p*p := by
        have hMul := Nat.mul_le_mul_left p (show x+1 ≤ p by omega)
        rw [Nat.mul_add, Nat.mul_one] at hMul
        omega
      apply List.mem_map.mpr
      refine ⟨p*x+y, List.mem_filter.mpr ⟨List.mem_range.mpr hI, ?_⟩, ?_⟩
      · apply beq_iff_eq.mpr
        rwa [hX,hY]
      · simp [decode,hX,hY]

/-- A one-sided integer Hasse inequality gives the exact row bound. -/
theorem count_le_from_squared_excess {count p u : Nat}
    (hP : p ≤ u*u)
    (hH : (count-(p+1))*(count-(p+1)) ≤ 4*p) :
    count ≤ (u+1)^2 := by
  let d := count-(p+1)
  have hD : d ≤ 2*u := by
    by_cases h : d ≤ 2*u
    · exact h
    · have hLo := Nat.mul_le_mul (show 2*u+1 ≤ d by omega) (show 2*u+1 ≤ d by omega)
      have hHi : 4*p ≤ (2*u)*(2*u) := by
        have hProd := Nat.mul_le_mul_left 4 hP
        have hEq : 4*(u*u) = (2*u)*(2*u) := by grind only
        simpa only [hEq] using hProd
      have hGap : (2*u)*(2*u) < (2*u+1)*(2*u+1) := by
        rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        omega
      change d*d ≤ 4*p at hH
      omega
  have hE : count ≤ p+1+2*u := by dsimp [d] at hD; omega
  calc
    count ≤ u*u+1+2*u := by omega
    _ = (u+1)^2 := by grind only

end D13TopCert
