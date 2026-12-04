import A303656Menu
import OddInertNorm

namespace A303656Sparse

open A303656Menu InertPrime3557 FreshnessLock3557

/-- Trial division includes exactly the possible small proper divisors. -/
def primeTrial (p : Nat) : Bool :=
  decide (2≤p) && (List.range (isqrt p+1)).all
    (fun d => decide (d<2 ∨ p%d≠0))

theorem primeTrial_correct (p : Nat) : primeTrial p=true ↔ IsPrime p := by
  simp only [primeTrial,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range]
  constructor
  · rintro ⟨hp,hsmall⟩
    refine ⟨hp,?_⟩
    intro d hd
    by_cases h1 : d=1
    · exact Or.inl h1
    by_cases h2 : d=p
    · exact Or.inr h2
    obtain ⟨b,hb⟩ := hd
    have hdpos : 0<d := by
      by_cases h : d=0
      · simp [h] at hb
        omega
      · omega
    have hbpos : 0<b := by
      by_cases h : b=0
      · simp [h] at hb
        omega
      · omega
    have hb1 : b≠1 := by
      intro h
      apply h2
      simpa [h] using hb.symm
    have excludes (s : Nat) (hmin : 2≤s) (hle : s*s≤p) (hs : s∣p) : False := by
      have hlt : s<isqrt p+1 := Nat.lt_succ_of_le ((square_cutoff p s).mp hle)
      exact ((hsmall s hlt).resolve_left (by omega)) (Nat.mod_eq_zero_of_dvd hs)
    rcases Nat.le_total d b with h | h
    · exact (excludes d (by omega) (hb ▸ Nat.mul_le_mul_left d h) ⟨b,hb⟩).elim
    · have hb' : p=b*d := hb.trans (Nat.mul_comm _ _)
      exact (excludes b (by omega) (hb' ▸ Nat.mul_le_mul_left b h) ⟨d,hb'⟩).elim
  · rintro ⟨hp,hp'⟩
    refine ⟨hp,?_⟩
    intro d hlt
    by_cases hmin : d<2
    · exact Or.inl hmin
    · refine Or.inr ?_
      intro hmod
      rcases hp' d (Nat.dvd_of_mod_eq_zero hmod) with h | h
      · omega
      · have hs := (square_cutoff p d).mpr (by omega)
        rw [h] at hs
        have hh := Nat.mul_lt_mul_of_pos_left (show 1<p by omega) (show 0<p by omega)
        rw [Nat.mul_one] at hh
        omega

/-- Check exact depth by repeated exact division, without constructing powers. -/
def depthTrial (p : Nat) : Nat → Nat → Bool
  | 0,n => decide (n%p≠0)
  | e+1,n => if n%p=0 then depthTrial p e (n/p) else false

theorem depthTrial_correct {p : Nat} (hp : 0<p) (e n : Nat) :
    depthTrial p e n=true ↔ ExactPow p e n := by
  induction e generalizing n with
  | zero => simp [depthTrial,ExactPow,Nat.dvd_iff_mod_eq_zero,Nat.mod_one]
  | succ e ih =>
    by_cases h : n%p=0
    · have hdiv : p*(n/p)=n := Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)
      have reduce (k : Nat) : p^(k+1)∣n ↔ p^k∣n/p := by
        have he : p^(k+1)∣n ↔ p*p^k∣p*(n/p) := by
          rw [hdiv,Nat.pow_succ,Nat.mul_comm (p^k) p]
        exact he.trans ⟨Nat.dvd_of_mul_dvd_mul_left hp,Nat.mul_dvd_mul_left _⟩
      simpa only [depthTrial,if_pos h,ExactPow,reduce] using ih (n/p)
    · have hno : ¬ ExactPow p (e+1) n :=
        fun hd => h (Nat.mod_eq_zero_of_dvd (Nat.dvd_of_pow_dvd (by omega) hd.1))
      simp [depthTrial,h,hno]

structure Assignment where
  label : Label
  prime : Nat
  depth : Nat
  deriving DecidableEq, Repr

def signedResidual (n : Int) (cd : Label) : Int :=
  n-(shift cd:Int)

/-- The two exponents are bound literally. A genuine inert certificate has
    a positive signed residual and an exact positive odd valuation. -/
def Valid (n : Int) (cd : Label) (a : Assignment) : Prop :=
  cd=a.label ∧ 0<signedResidual n cd ∧ a.prime%4=3 ∧ a.depth%2=1 ∧
    IsPrime a.prime ∧ Depth (a.prime:Int) a.depth (signedResidual n cd)

def verify (n : Int) (cd : Label) (a : Assignment) : Bool :=
  if cd=a.label then
    let r := signedResidual n cd
    if 0<r ∧ a.prime%4=3 ∧ a.depth%2=1 then
      if depthTrial a.prime a.depth r.natAbs then primeTrial a.prime else false
    else false
  else false

theorem verify_correct (n : Int) (cd : Label) (a : Assignment) :
    verify n cd a=true ↔ Valid n cd a := by
  by_cases hk : cd=a.label
  · subst cd
    by_cases hb : 0<signedResidual n a.label ∧ a.prime%4=3 ∧ a.depth%2=1
    · have hp : 0<a.prime := by have := hb.2.1; omega
      have hd := (depthTrial_correct hp a.depth (signedResidual n a.label).natAbs).trans
        (OddInertNorm.depth_iff_natAbs (signedResidual n a.label) a.prime a.depth).symm
      have split (x y : Bool) : (if x then y else false)=true ↔ x=true ∧ y=true := by
        cases x <;> cases y <;> decide
      unfold verify
      rw [if_pos (rfl : a.label=a.label),if_pos hb,split,hd,primeTrial_correct]
      constructor
      · rintro ⟨hdepth,hprime⟩
        exact ⟨rfl,hb.1,hb.2.1,hb.2.2,hprime,hdepth⟩
      · rintro ⟨_,_,_,_,hprime,hdepth⟩
        exact ⟨hdepth,hprime⟩
    · constructor
      · intro h
        simp [verify,hb] at h
      · intro h
        exact (hb ⟨h.2.1,h.2.2.1,h.2.2.2.1⟩).elim
  · simp [verify,Valid,hk]

theorem valid_legal {n : Int} {cd : Label} {a : Assignment} (h : Valid n cd a) :
    (shift cd:Int)≤n := by
  have hh := h.2.1
  unfold signedResidual at hh
  omega

theorem valid_on_menu {n : Nat} {cd : Label} {a : Assignment} (h : Valid (n:Int) cd a) :
    cd∈menu n := mem_menu.mpr (Int.ofNat_le.mp (valid_legal h))

theorem valid_rejects_signed {n : Int} {cd : Label} {a : Assignment}
    (h : Valid n cd a) : ¬ ∃ x y : Int, n=x*x+y*y+(shift cd:Int) := by
  obtain ⟨_,hp,hi,ho,hpprime,hd⟩ := h
  intro hrepr
  apply OddInertNorm.odd_integer_depth (Int.le_of_lt hp) hpprime hi ho hd
  obtain ⟨x,y,hxy⟩ := hrepr
  exact ⟨x,y,by unfold signedResidual; omega⟩

theorem valid_rejects_row {n : Nat} {cd : Label} {a : Assignment}
    (h : Valid (n:Int) cd a) : rowPass n cd=false := by
  cases hrow : rowPass n cd with
  | false => rfl
  | true =>
    obtain ⟨x,y,hxy⟩ := (rowPass_correct n cd).mp hrow
    have hx : (n:Int)=(x:Int)*(x:Int)+(y:Int)*(y:Int)+(shift cd:Int) := by
      exact_mod_cast hxy
    exact (valid_rejects_signed h ⟨(x:Int),(y:Int),hx⟩).elim

theorem zero_row {n : Int} {cd : Label} (h : signedResidual n cd=0) :
    OddInertNorm.TwoSquares (signedResidual n cd) ∧ ∀ a, verify n cd a=false := by
  refine ⟨by rw [h]; exact ⟨0,0,rfl⟩,?_⟩
  intro a
  cases he : verify n cd a with
  | false => rfl
  | true =>
    have hp := ((verify_correct n cd a).mp he).2.1
    rw [h] at hp
    omega

theorem negative_row {n : Int} {cd : Label} (h : signedResidual n cd<0) :
    ∀ a, verify n cd a=false := by
  intro a
  cases he : verify n cd a with
  | false => rfl
  | true =>
    have hp := ((verify_correct n cd a).mp he).2.1
    omega

/-- Return the first supplied reason that actually verifies for this row. -/
def findReason (n : Int) (cd : Label) (assignments : List Assignment) : Option Assignment :=
  assignments.find? (verify n cd)

theorem findReason_sound {n : Int} {cd : Label} {assignments : List Assignment}
    {a : Assignment} (h : findReason n cd assignments=some a) :
    a∈assignments ∧ Valid n cd a :=
  ⟨List.mem_of_find?_eq_some h,(verify_correct n cd a).mp (List.find?_some h)⟩

theorem findReason_complete (n : Int) (cd : Label) (assignments : List Assignment) :
    (findReason n cd assignments).isSome ↔ ∃ a ∈ assignments, Valid n cd a := by
  simp only [findReason,List.find?_isSome,verify_correct]

def verifyRows (n : Int) (rows : List Label) (assignments : List Assignment) : Bool :=
  rows.all (fun cd => (findReason n cd assignments).isSome)

theorem verifyRows_correct (n : Int) (rows : List Label) (assignments : List Assignment) :
    verifyRows n rows assignments=true ↔ ∀ cd ∈ rows, ∃ a ∈ assignments, Valid n cd a := by
  simp only [verifyRows,List.all_eq_true,findReason_complete]

/-- Every requested row in an accepted natural-target batch is both
    legal in the original menu and excluded. -/
theorem verifyRows_sound {n : Nat} {rows : List Label} {assignments : List Assignment}
    (h : verifyRows (n:Int) rows assignments=true) :
    ∀ cd ∈ rows, cd∈menu n ∧ rowPass n cd=false := by
  intro cd hcd
  obtain ⟨a,_,hv⟩ := (verifyRows_correct (n:Int) rows assignments).mp h cd hcd
  exact ⟨valid_on_menu hv,valid_rejects_row hv⟩

def keepUncertified (n : Int) (rows : List Label) (assignments : List Assignment) : List Label :=
  rows.filter (fun cd => !(findReason n cd assignments).isSome)

theorem keepUncertified_preserves (n : Nat) (rows : List Label) (assignments : List Assignment) :
    checkRows n (keepUncertified (n:Int) rows assignments)=checkRows n rows := by
  apply Bool.eq_iff_iff.mpr
  simp only [checkRows_correct]
  constructor
  · rintro ⟨cd,hcd,hr⟩
    exact ⟨cd,(List.mem_filter.mp hcd).1,hr⟩
  · rintro ⟨cd,hcd,hr⟩
    have hn : (findReason (n:Int) cd assignments).isSome=false := by
      cases hh : (findReason (n:Int) cd assignments).isSome with
      | false => rfl
      | true =>
        obtain ⟨a,_,hv⟩ := (findReason_complete (n:Int) cd assignments).mp hh
        exact (valid_rejects_signed hv (by
          obtain ⟨x,y,hxy⟩ := hr
          exact ⟨(x:Int),(y:Int),by exact_mod_cast hxy⟩)).elim
    exact ⟨cd,List.mem_filter.mpr ⟨hcd,by simp [hn]⟩,hr⟩

/-- A whole-menu conclusion additionally needs coverage of every legal row.
    Neither the executable batch verifier nor this proof constructs the menu. -/
theorem no_representation_if_covered (n : Nat) (rows : List Label)
    (assignments : List Assignment) (cover : ∀ cd, shift cd≤n → cd∈rows)
    (verified : verifyRows (n:Int) rows assignments=true) : ¬ Represents n := by
  rw [← check_correct,check,checkRows_correct]
  rintro ⟨cd,hcd,hr⟩
  have hf := (verifyRows_sound verified cd (cover cd (mem_menu.mp hcd))).2
  have ht := (rowPass_correct n cd).mpr hr
  rw [hf] at ht
  cases ht

end A303656Sparse

#print axioms A303656Sparse.primeTrial_correct
#print axioms A303656Sparse.depthTrial_correct
#print axioms A303656Sparse.verify_correct
#print axioms A303656Sparse.valid_on_menu
#print axioms A303656Sparse.valid_rejects_signed
#print axioms A303656Sparse.zero_row
#print axioms A303656Sparse.negative_row
#print axioms A303656Sparse.findReason_sound
#print axioms A303656Sparse.findReason_complete
#print axioms A303656Sparse.verifyRows_correct
#print axioms A303656Sparse.verifyRows_sound
#print axioms A303656Sparse.keepUncertified_preserves
#print axioms A303656Sparse.no_representation_if_covered
