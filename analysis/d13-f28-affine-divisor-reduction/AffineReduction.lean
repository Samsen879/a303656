
namespace D13TopCert

abbrev affineStep := add
abbrev affineMul := mulAux

def reducePoint (m : Nat) (pt : Point) : Point :=
  pt.map (fun xy => (xy.1 % m, xy.2 % m))

def Canonical (n : Nat) : Point → Prop
  | none => True
  | some (x,y) => x < n ∧ y < n

private abbrev Cong (p a b : Nat) : Prop := a%p = b%p

private theorem cong_add {p a a' b b' : Nat}
    (ha : Cong p a a') (hb : Cong p b b') : Cong p (a+b) (a'+b') := by
  change (a+b)%p = (a'+b')%p
  rw [Nat.add_mod a b, Nat.add_mod a' b', ha, hb]

private theorem cong_mul {p a a' b b' : Nat}
    (ha : Cong p a a') (hb : Cong p b b') : Cong p (a*b) (a'*b') := by
  change (a*b)%p = (a'*b')%p
  rw [Nat.mul_mod a b, Nat.mul_mod a' b', ha, hb]

private theorem cong_sub {p a a' b b' : Nat}
    (ha : Cong p a a') (hb : Cong p b b') (h : b ≤ a) (h' : b' ≤ a') :
    Cong p (a-b) (a'-b') := by
  apply Int.ofNat_inj.mp
  have hai : (a : Int) % (p : Int) = (a' : Int) % (p : Int) := by
    simpa only [← Int.natCast_emod] using congrArg (fun z : Nat => (z : Int)) ha
  have hbi : (b : Int) % (p : Int) = (b' : Int) % (p : Int) := by
    simpa only [← Int.natCast_emod] using congrArg (fun z : Nat => (z : Int)) hb
  simp only [Int.natCast_emod, Int.ofNat_sub h, Int.ofNat_sub h']
  rw [Int.sub_emod (a : Int) b p, Int.sub_emod (a' : Int) b' p, hai, hbi]

private theorem cong_repr (p x : Nat) : Cong p x (x%p) :=
  (Nat.mod_mod _ _).symm

private theorem cong_mod {p n a b : Nat} (hd : p ∣ n) (h : Cong p a b) :
    Cong p (a%n) (b%p) :=
  (Nat.mod_mod_of_dvd _ hd).trans (h.trans (Nat.mod_mod _ _).symm)

private theorem cong_mod_exact {p n a b : Nat} (hd : p ∣ n) (h : Cong p a b) :
    (a%n)%p = b%p :=
  (Nat.mod_mod_of_dvd _ hd).trans h

private theorem cong_modulus {p n : Nat} (hd : p ∣ n) : Cong p n p := by
  change n%p = p%p
  rw [Nat.mod_eq_zero_of_dvd hd, Nat.mod_self]

private theorem offset_cong {p n x y : Nat} (hd : p∣n) (hp : 0 < p) (hy : y ≤ n) :
    Cong p (x+n-y) (x%p+p-y%p) :=
  cong_sub (cong_add (cong_repr _ _) (cong_modulus hd)) (cong_repr _ _)
    (by omega) (by have := Nat.mod_lt y hp; omega)

/-- The original inverse witness stays a unit at every nontrivial divisor. -/
private theorem slope_reduces {p n num num' den den' s : Nat} {is rest : List Nat}
    (hd : p ∣ n) (hp : 1 < p)
    (hNum : Cong p num num') (hDen : Cong p den den')
    (ok : slope n num den is = some (s,rest)) :
    den'%p ≠ 0 ∧
      slope p num' den' (is.map (·%p)) = some (s%p,rest.map (·%p)) := by
  cases is with
  | nil => cases ok
  | cons inv tail =>
    by_cases hUnit : inv < n ∧ den*inv%n = 1
    · have hEval : slope n num den (inv::tail) = some (num*inv%n,tail) := by
        simp [slope, hUnit.1, hUnit.2]
      rw [hEval] at ok
      cases ok
      have hInv : den'*(inv%p)%p = 1 := by
        rw [← cong_mul hDen (cong_repr p inv), ← Nat.mod_mod_of_dvd (den*inv) hd,
          hUnit.2, Nat.mod_eq_of_lt hp]
      have hNZ : den'%p ≠ 0 := by
        intro hz
        rw [Nat.mul_mod, hz, Nat.zero_mul, Nat.zero_mod] at hInv
        contradiction
      have hNumInv : (num*inv%n)%p = num'*(inv%p)%p :=
        cong_mod_exact hd (cong_mul hNum (cong_repr p inv))
      exact ⟨hNZ, by simp [slope, Nat.mod_lt inv (by omega : 0 < p), hInv, hNumInv]⟩
    · have hFail : slope n num den (inv::tail) = none := by
        simp [slope, hUnit]
      rw [hFail] at ok
      cases ok

private def coords (n x y u s : Nat) : Point :=
  let z := (s*s+2*n-x-u)%n
  some (z, (s*(x+n-z)+n-y)%n)

private theorem coords_canonical {n x y u s : Nat} (hn : 0 < n) :
    Canonical n (coords n x y u s) :=
  ⟨Nat.mod_lt _ hn, Nat.mod_lt _ hn⟩

private theorem coords_reduce {p n x y u s : Nat} (hd : p ∣ n) (hp : 0 < p)
    (hx : x < n) (hy : y < n) (hu : u < n) :
    reducePoint p (coords n x y u s) = coords p (x%p) (y%p) (u%p) (s%p) := by
  have hx' := Nat.mod_lt x hp
  have hy' := Nat.mod_lt y hp
  have hu' := Nat.mod_lt u hp
  let z := (s*s+2*n-x-u)%n
  let zp := ((s%p)*(s%p)+2*p-x%p-u%p)%p
  have hz : z%p = zp :=
    cong_mod_exact hd
      (cong_sub (cong_sub
        (cong_add (cong_mul (cong_repr p s) (cong_repr p s)) (cong_mul rfl (cong_modulus hd)))
        (cong_repr p x) (by omega) (by omega))
        (cong_repr p u) (by omega) (by omega))
  have hzn : z < n := Nat.mod_lt _ (by omega)
  have hzp : zp < p := Nat.mod_lt _ hp
  have hXY : Cong p (x+n-z) (x%p+p-zp) := by
    apply cong_sub (cong_add (cong_repr p x) (cong_modulus hd))
    · exact hz.trans (Nat.mod_eq_of_lt hzp).symm
    · omega
    · omega
  have hw : (s*(x+n-z)+n-y)%n%p = ((s%p)*(x%p+p-zp)+p-y%p)%p :=
    cong_mod_exact hd
      (cong_sub (cong_add (cong_mul (cong_repr p s) hXY) (cong_modulus hd))
        (cong_repr _ _) (by omega) (by omega))
  change some (z%p, (s*(x+n-z)+n-y)%n%p) =
    some (zp, ((s%p)*(x%p+p-zp)+p-y%p)%p)
  rw [hz, hw]

/-- Evaluate the same successful affine step modulo any divisor bigger than one.
The branch and the precise consumed inverse prefix are preserved. -/
theorem checked_step_reduces {p n a : Nat} {P Q out : Point} {invs rest : List Nat}
    (hd : p∣n) (hp : 1 < p) (hP : Canonical n P) (hQ : Canonical n Q)
    (ok : affineStep n a P Q invs = some (out,rest)) :
    Canonical n out ∧
    affineStep p (a%p) (reducePoint p P) (reducePoint p Q) (invs.map (·%p)) =
      some (reducePoint p out, rest.map (·%p)) := by
  have hp0 : 0 < p := by omega
  cases P with
  | none =>
    change some (Q,invs) = some (out,rest) at ok
    cases ok
    exact ⟨hQ, rfl⟩
  | some pt =>
    cases Q with
    | none =>
      change some (some pt,invs) = some (out,rest) at ok
      cases ok
      exact ⟨hP, rfl⟩
    | some qt =>
      obtain ⟨x,y⟩ := pt
      obtain ⟨u,v⟩ := qt
      obtain ⟨hx,hy⟩ := hP
      obtain ⟨hu,hv⟩ := hQ
      have hn : 0 < n := by omega
      by_cases hxEq : x = u
      · subst u
        by_cases hOpp : (y+v)%n = 0
        · have hEval : affineStep n a (some (x,y)) (some (x,v)) invs = some (none,invs) := by
            simp [affineStep, add, hOpp]
          rw [hEval] at ok
          cases ok
          have he : (y%p+v%p)%p = 0 :=
            (cong_mod_exact hd (cong_add (cong_repr p y) (cong_repr p v))).symm.trans
              (by rw [hOpp,Nat.zero_mod])
          exact ⟨True.intro, by simp [affineStep, add, reducePoint, he]⟩
        · by_cases hyEq : y = v
          · subst v
            cases hSlope : slope n (3*x*x+a) (2*y%n) invs with
            | none =>
              simp [affineStep, add, hOpp, hSlope] at ok
            | some pair =>
              obtain ⟨s, tail⟩ := pair
              have hEval : affineStep n a (some (x,y)) (some (x,y)) invs =
                  some (coords n x y x s, tail) := by
                simp [affineStep, add, hOpp, hSlope, coords]
              rw [hEval] at ok
              cases ok
              have hNum : Cong p (3*x*x+a) (3*(x%p)*(x%p)+a%p) :=
                cong_add (cong_mul (cong_mul rfl (cong_repr p x)) (cong_repr p x)) (cong_repr p a)
              have hDen : Cong p (2*y%n) (2*(y%p)%p) :=
                cong_mod hd (cong_mul rfl (cong_repr p y))
              obtain ⟨hNZ, hReduced⟩ := slope_reduces hd hp hNum hDen hSlope
              have hNotOpp : (y+y)%p ≠ 0 := by
                rw [Nat.mod_mod, Nat.mul_mod_mod, Nat.two_mul] at hNZ
                exact hNZ
              rw [Nat.mul_mod_mod] at hReduced
              refine ⟨coords_canonical hn, ?_⟩
              rw [coords_reduce hd hp0 hx hy hx]
              simp [affineStep, add, reducePoint, hNotOpp, hReduced, coords]
          · simp [affineStep, add, hOpp, hyEq] at ok
      · cases hSlope : slope n (v+n-y) ((u+n-x)%n) invs with
        | none =>
          simp [affineStep, add, hxEq, hSlope] at ok
        | some pair =>
          obtain ⟨s, tail⟩ := pair
          have hEval : affineStep n a (some (x,y)) (some (u,v)) invs =
              some (coords n x y u s, tail) := by
            simp [affineStep, add, hxEq, hSlope, coords]
          rw [hEval] at ok
          cases ok
          have hNum : Cong p (v+n-y) (v%p+p-y%p) :=
            offset_cong hd hp0 (Nat.le_of_lt hy)
          have hDen : Cong p ((u+n-x)%n) ((u%p+p-x%p)%p) :=
            cong_mod hd (offset_cong hd hp0 (Nat.le_of_lt hx))
          obtain ⟨hNZ, hReduced⟩ := slope_reduces hd hp hNum hDen hSlope
          have hDistinct : x%p ≠ u%p := by
            intro he
            have hZero : u%p+p-x%p = p := by omega
            apply hNZ
            rw [hZero, Nat.mod_self, Nat.zero_mod]
          refine ⟨coords_canonical hn, ?_⟩
          rw [coords_reduce hd hp0 hx hy hu]
          simp [affineStep, add, reducePoint, hDistinct, hReduced, coords]

/-- All successful steps on the fixed binary scalar trace descend, with
the same number of witnesses consumed. -/
theorem checked_mul_reduces {p n a fuel k : Nat} {P out : Point} {invs rest : List Nat}
    (hd : p∣n) (hp : 1 < p) (hP : Canonical n P)
    (ok : affineMul fuel n a k P invs = some (out,rest)) :
    Canonical n out ∧
    affineMul fuel p (a%p) k (reducePoint p P) (invs.map (·%p)) =
      some (reducePoint p out, rest.map (·%p)) := by
  induction fuel generalizing k invs out rest with
  | zero => cases ok
  | succ fuel ih =>
    by_cases hk : k = 0
    · subst k
      change some (none,invs) = some (out,rest) at ok
      cases ok
      exact ⟨True.intro,rfl⟩
    cases hh : affineMul fuel n a (k/2) P invs with
    | none => simp [affineMul, mulAux, hk, hh] at ok
    | some part =>
      obtain ⟨half,tail⟩ := part
      obtain ⟨hHalf, hh'⟩ := ih hh
      cases ht : affineStep n a half half tail with
      | none => simp [affineMul, mulAux, hk, hh, ht] at ok
      | some pair =>
        obtain ⟨twice,suffix⟩ := pair
        obtain ⟨hTwice, ht'⟩ := checked_step_reduces hd hp hHalf hHalf ht
        by_cases he : k%2 = 0
        · have hEval : affineMul (fuel+1) n a k P invs = some (twice,suffix) := by
            simp [affineMul, mulAux, hk, hh, ht, he]
          rw [hEval] at ok
          cases ok
          exact ⟨hTwice, by simp [affineMul, mulAux, hk, hh', ht', he]⟩
        · have hEval : affineMul (fuel+1) n a k P invs = affineStep n a twice P suffix := by
            simp [affineMul, mulAux, hk, hh, ht, he]
          rw [hEval] at ok
          obtain ⟨hFinal, hf'⟩ := checked_step_reduces hd hp hTwice hP ok
          exact ⟨hFinal, by simp [affineMul, mulAux, hk, hh', ht', he, hf']⟩

private theorem cong_pow {p a b : Nat} (h : Cong p a b) (k : Nat) :
    Cong p (a^k) (b^k) := by
  change a^k%p = b^k%p
  rw [Nat.pow_mod a k, Nat.pow_mod b k, h]

def AffineOnCurve (p a b x y : Nat) : Prop :=
  y^2%p = (x^3+a*x+b)%p

/-- The hypotheses for interpreting an accepted row over a prime field of
characteristic p. Operation reduction itself works for every divisor p > 1. -/
structure ReducedRow (r : Row) (inverses : List Nat) (p : Nat) : Prop where
  charCoprime : p.Coprime 6
  discriminantNonzero : (4*(r.a%p)^3+27*(r.b%p)^2)%p ≠ 0
  pointOnCurve : AffineOnCurve p (r.a%p) (r.b%p) (r.x%p) (r.y%p)
  pointAffine : reducePoint p (some (r.x,r.y)) ≠ none
  scalarInfinity : affineMul (Nat.log2 r.q+2) p (r.a%p) r.q
    (reducePoint p (some (r.x,r.y))) (inverses.map (·%p)) = some (none,[])

theorem checked_row_reduces {r : Row} {inverses : List Nat} {p : Nat}
    (hd : p∣r.n) (hp : 1 < p) (ok : checkRow r inverses = true) :
    ReducedRow r inverses p := by
  have facts := ok
  simp only [checkRow, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at facts
  have hChar : r.n.Coprime 6 := by grind only
  have hDisc : Nat.gcd (4*r.a^3+27*r.b^2) r.n = 1 := by grind only
  have hP : Canonical r.n (some (r.x,r.y)) := by
    change r.x < r.n ∧ r.y < r.n
    grind only
  have hCurve : AffineOnCurve r.n r.a r.b r.x r.y := by
    unfold AffineOnCurve
    grind only
  have hRun : affineMul (Nat.log2 r.q+2) r.n r.a r.q (some (r.x,r.y)) inverses =
      some (none,[]) := by exact facts.2
  have hD : Cong p (4*r.a^3+27*r.b^2) (4*(r.a%p)^3+27*(r.b%p)^2) :=
    cong_add (cong_mul rfl (cong_pow (cong_repr p r.a) 3))
      (cong_mul rfl (cong_pow (cong_repr p r.b) 2))
  have hCurveP : AffineOnCurve p (r.a%p) (r.b%p) (r.x%p) (r.y%p) := by
    unfold AffineOnCurve at hCurve ⊢
    have hR := cong_add
      (cong_add (cong_pow (cong_repr p r.x) 3)
        (cong_mul (cong_repr p r.a) (cong_repr p r.x))) (cong_repr p r.b)
    exact (cong_mod_exact hd (cong_pow (cong_repr p r.y) 2)).symm.trans
      ((congrArg (·%p) hCurve).trans (cong_mod_exact hd hR))
  refine ⟨hChar.coprime_dvd_left hd, ?_, hCurveP, by simp [reducePoint], ?_⟩
  · intro hz
    have hDvd := Nat.dvd_of_mod_eq_zero (hD.trans hz)
    have hOne := Nat.dvd_gcd hDvd hd
    rw [hDisc] at hOne
    have := Nat.dvd_one.mp hOne
    omega
  · simpa only [reducePoint, Option.map_none, List.map_nil] using
      (checked_mul_reduces hd hp hP hRun).2

/-- Exact order for prime annihilators in a cyclic sequence. The shift law
is supplied by ordinary group multiples; it is independent of curve arithmetic. -/
theorem prime_annihilator_exact {X : Type} (seq : Nat → X) (id : X)
    (hZero : seq 0 = id)
    (hShift : ∀ a b, seq b = id → seq (a+b) = seq a)
    (hNonidentity : seq 1 ≠ id)
    {q : Nat} (hPrime : ∀ d, d∣q → d = 1 ∨ d = q)
    (hKill : seq q = id) (k : Nat) :
    seq k = id ↔ q∣k := by
  have repeatShift (a b : Nat) (hb : seq b = id) (c : Nat) :
      seq (a+b*c) = seq a := by
    induction c with
    | zero => simp
    | succ c ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc, hShift _ b hb, ih]
  have gcdKill (a b : Nat) (ha : seq a = id) (hb : seq b = id) :
      seq (a.gcd b) = id := by
    induction a using Nat.strongRecOn generalizing b with
    | ind a ih =>
      by_cases hz : a = 0
      · simpa only [hz,Nat.gcd_zero_left] using hb
      · have hRem : seq (b%a) = id :=
          (repeatShift (b%a) a ha (b/a)).symm.trans (by rwa [Nat.mod_add_div])
        rw [Nat.gcd_rec]
        exact ih (b%a) (Nat.mod_lt _ (by omega)) a hRem ha
  constructor
  · intro hk
    rcases hPrime (q.gcd k) (Nat.gcd_dvd_left _ _) with hOne | hQ
    · exact False.elim (hNonidentity (hOne ▸ gcdKill q k hKill hk))
    · exact hQ ▸ Nat.gcd_dvd_right q k
  · rintro ⟨c,hc⟩
    rw [hc, ← Nat.zero_add (q*c), repeatShift 0 q hKill, hZero]

end D13TopCert
