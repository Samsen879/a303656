import PeriodicWheel

namespace SharedWheel

open SparseWheel

def lift (g r : Nat) (z : Int) : Int := (r : Int)+(g : Int)*z

def lower (g r : Nat) (lo : Int) : Int := -((r-lo)/(g : Int))

def upper (g r : Nat) (hi : Int) : Int := (hi-r)/(g : Int)

/-- The signed, inclusive interval transports to ceilings and floors. -/
theorem endpoint_iff {g r : Nat} {lo hi z : Int} (hg : 0 < g) :
    (lo ≤ lift g r z ∧ lift g r z ≤ hi) ↔ lower g r lo ≤ z ∧ z ≤ upper g r hi := by
  have hgi : (0 : Int) < g := by omega
  have hl := Int.le_ediv_iff_mul_le (a := -z) (b := (r : Int)-lo) hgi
  have hu := Int.le_ediv_iff_mul_le (a := z) (b := hi-(r : Int)) hgi
  rw [Int.neg_mul, Int.mul_comm z (g : Int)] at hl
  rw [Int.mul_comm z (g : Int)] at hu
  unfold lift lower upper
  omega

theorem lift_address {g r : Nat} {z : Int} (hg : 0 < g) (hr : r < g) :
    residue g (lift g r z) = r ∧ lift g r z / (g : Int) = z := by
  have hgi : (g : Int) ≠ 0 := by omega
  have hmod : (r : Int)%(g : Int) = r := Int.emod_eq_of_lt (by omega) (by omega)
  have hdiv : (r : Int)/(g : Int) = 0 := Int.ediv_eq_zero_of_lt (by omega) (by omega)
  simp [residue, lift, Int.add_mul_ediv_left _ _ hgi, hmod, hdiv]

theorem lift_reconstruct {g : Nat} {x : Int} (hg : 0 < g) :
    lift g (residue g x) (x/(g : Int)) = x := by
  unfold lift residue
  rw [Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))]
  exact Int.emod_add_mul_ediv x g

/-- The canonical image makes the quotient literally (x-r)/g. -/
theorem lift_quotient {g r : Nat} {z : Int} (hg : 0 < g) :
    (lift g r z-(r : Int))/(g : Int) = z := by
  have he : lift g r z-(r : Int) = (g : Int)*z := by unfold lift; omega
  rw [he, Int.mul_comm, Int.mul_ediv_cancel _ (show (g : Int) ≠ 0 by omega)]

/-- Canonical remainder at the original modulus factors through the same bucket. -/
theorem residue_lift {g d r : Nat} {z : Int} (hg : 0 < g) (hd : 0 < d) (hr : r < g) :
    residue (g*d) (lift g r z) = r+g*residue d z := by
  have hgi : (0 : Int) < g := by omega
  have hdi : (0 : Int) < d := by omega
  have hq0 : 0 ≤ z%(d : Int) := Int.emod_nonneg _ (by omega)
  have hqd : z%(d : Int) < d := Int.emod_lt_of_pos _ hdi
  have hprod := Int.mul_le_mul_of_nonneg_left (show z%(d : Int)+1 ≤ d by omega)
    (show (0 : Int) ≤ g by omega)
  rw [Int.mul_add, Int.mul_one] at hprod
  have h0 : 0 ≤ (r : Int)+(g : Int)*(z%(d : Int)) :=
    Int.add_nonneg (by omega) (Int.mul_nonneg (by omega) hq0)
  have hm : ((r : Int)+(g : Int)*z)%((g : Int)*(d : Int)) =
      (r : Int)+(g : Int)*(z%(d : Int)) := by
    have hs : ((g : Int)*z)%((g : Int)*(d : Int)) =
        ((g : Int)*(z%(d : Int)))%((g : Int)*(d : Int)) := by
      rw [Int.mul_emod_mul_of_pos _ _ hgi, Int.mul_emod_mul_of_pos _ _ hgi, Int.emod_emod]
    rw [Int.emod_add_cancel_left.mpr hs, Int.emod_eq_of_lt h0 (by omega)]
  unfold residue lift
  rw [Int.natCast_mul, hm]
  have hn : ((r+g*(z%(d : Int)).toNat : Nat) : Int) =
      (r : Int)+(g : Int)*(z%(d : Int)) := by
    rw [Int.natCast_add, Int.natCast_mul, Int.toNat_of_nonneg hq0]
  rw [← hn]
  exact Int.toNat_natCast _

def bucket (g r : Nat) (xs : List Nat) : List Nat :=
  (xs.filter (fun a => a%g == r)).map (· / g)

theorem mem_bucket_iff {g r y : Nat} {xs : List Nat} (hg : 0 < g) (hr : r < g) :
    y ∈ bucket g r xs ↔ r+g*y ∈ xs := by
  simp only [bucket, List.mem_map, List.mem_filter, beq_iff_eq]
  constructor
  · rintro ⟨a, ⟨ha, hm⟩, rfl⟩
    rwa [← hm, Nat.mod_add_div]
  · intro hx
    have ha := SparseWheel.lifted_address (k := y) hg hr
    rw [Nat.add_comm, Nat.mul_comm] at ha
    exact ⟨_, ⟨hx, ha.2⟩, ha.1⟩

theorem bucket_canonical {g d r : Nat} {xs : List Nat} (hg : 0 < g) (hr : r < g)
    (hx : Canonical (g*d) xs) : Canonical d (bucket g r xs) := by
  intro y hy
  have hh := hx _ ((mem_bucket_iff hg hr).mp hy)
  exact (Nat.mul_lt_mul_left hg).mp (by omega)

theorem bucket_nodup {g r : Nat} {xs : List Nat} (hx : xs.Nodup) :
    (bucket g r xs).Nodup := by
  unfold bucket
  apply List.pairwise_map.mpr
  refine List.Pairwise.imp_of_mem ?_ (hx.sublist List.filter_sublist)
  intro a b ha hb hn he
  obtain ⟨_, hma⟩ := List.mem_filter.mp ha
  obtain ⟨_, hmb⟩ := List.mem_filter.mp hb
  have h₁ := Nat.mod_add_div a g
  have h₂ := Nat.mod_add_div b g
  rw [beq_iff_eq] at hma hmb
  rw [hma, he] at h₁
  rw [hmb] at h₂
  exact hn (h₁.symm.trans h₂)

private def distinct : List Nat → List Nat
  | [] => []
  | a::as =>
    let tail := distinct as
    if tail.contains a then tail else a::tail

private theorem mem_distinct {r : Nat} {xs : List Nat} : r ∈ distinct xs ↔ r ∈ xs := by
  induction xs generalizing r with
  | nil => rfl
  | cons a as ih =>
    by_cases h : a ∈ distinct as
    · have ha := (ih (r := a)).mp h
      simp only [distinct, List.contains_iff_mem.mpr h, if_true, ih, List.mem_cons]
      exact ⟨Or.inr, fun hh => hh.elim (fun eq => eq ▸ ha) id⟩
    · have hb : (distinct as).contains a = false := by
        cases he : (distinct as).contains a
        · rfl
        · exact (h (List.contains_iff_mem.mp he)).elim
      simp only [distinct, hb, Bool.false_eq_true, if_false, List.mem_cons, ih]

private theorem distinct_nodup (xs : List Nat) : (distinct xs).Nodup := by
  induction xs with
  | nil => exact List.nodup_nil
  | cons a as ih =>
    change (if (distinct as).contains a = true then distinct as else a::distinct as).Nodup
    split
    · exact ih
    · rename_i h
      exact List.nodup_cons.mpr ⟨fun hm => h (List.contains_iff_mem.mpr hm), ih⟩

/-- Enumerate only bucket keys appearing in both tables. -/
def matchingKeys (g : Nat) (xs ys : List Nat) : List Nat :=
  (distinct (xs.map (· % g))).filter (fun r => (ys.map (· % g)).contains r)

theorem mem_matchingKeys {g r : Nat} {xs ys : List Nat} :
    r ∈ matchingKeys g xs ys ↔
      (∃ a ∈ xs, a%g = r) ∧ (∃ b ∈ ys, b%g = r) := by
  simp only [matchingKeys, List.mem_filter, mem_distinct, List.contains_iff_mem, List.mem_map]

theorem matchingKeys_nodup (g : Nat) (xs ys : List Nat) : (matchingKeys g xs ys).Nodup :=
  (distinct_nodup _).sublist List.filter_sublist

private def signedRange (lo hi : Int) : List Int :=
  (List.range (hi+1-lo).toNat).map (fun i : Nat => lo+i)

private theorem mem_signedRange {lo hi z : Int} : z ∈ signedRange lo hi ↔ lo ≤ z ∧ z ≤ hi := by
  simp only [signedRange, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨i, hi', rfl⟩
    omega
  · rintro ⟨hl, hu⟩
    obtain ⟨i,rfl⟩ := Int.exists_add_of_le hl
    exact ⟨i, by omega, rfl⟩

/-- Modulus one is handled without a spurious inverse equation modulo one. -/
def quotientJoin (m q inv : Nat) (lo hi : Int) (xs ys : List Nat) : List Int :=
  if q = 1 then
    if m = 1 then
      if xs.contains 0 && ys.contains 0 then signedRange lo hi else []
    else periodicJoin 1 m 1 lo hi ys xs
  else periodicJoin m q inv lo hi xs ys

theorem mem_quotientJoin {m q inv : Nat} {lo hi z : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : q = 1 ∨ m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) :
    z ∈ quotientJoin m q inv lo hi xs ys ↔
      lo ≤ z ∧ z ≤ hi ∧ residue m z ∈ xs ∧ residue q z ∈ ys := by
  by_cases hq1 : q = 1
  · subst q
    rw [quotientJoin, if_pos rfl]
    by_cases hm1 : m = 1
    · subst m
      rw [if_pos rfl]
      by_cases h : (xs.contains 0 && ys.contains 0) = true
      · have h' := Bool.and_eq_true_iff.mp h
        rw [if_pos h]
        simp [mem_signedRange, residue, List.contains_iff_mem.mp h'.1,
          List.contains_iff_mem.mp h'.2]
      · rw [if_neg h]
        have h' : ¬ (0 ∈ xs ∧ 0 ∈ ys) := by
          rintro ⟨hx0, hy0⟩
          exact h (Bool.and_eq_true_iff.mpr
            ⟨List.contains_iff_mem.mpr hx0, List.contains_iff_mem.mpr hy0⟩)
        have hz0 : residue 1 z = 0 := by simp [residue]
        simp only [List.not_mem_nil, false_iff, hz0]
        exact fun hr => h' hr.2.2
    · rw [if_neg hm1, mem_periodicJoin_iff (by decide : 0 < 1) hm
        (by simpa using Nat.mod_eq_of_lt (show 1 < m by omega)) hy hx]
      exact and_congr_right (fun _ => and_congr_right (fun _ => and_comm))
  · rw [quotientJoin, if_neg hq1, mem_periodicJoin_iff hm hq (hInv.resolve_left hq1) hx hy]

theorem quotientJoin_nodup {m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : q = 1 ∨ m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (quotientJoin m q inv lo hi xs ys).Nodup := by
  by_cases hq1 : q = 1
  · subst q
    rw [quotientJoin, if_pos rfl]
    by_cases hm1 : m = 1
    · subst m
      rw [if_pos rfl]
      split
      · unfold signedRange
        exact List.pairwise_map.mpr (List.nodup_range.imp (fun hne he => hne (by omega)))
      · exact List.nodup_nil
    · rw [if_neg hm1]
      exact periodicJoin_nodup (by decide : 0 < 1) hm
        (by simpa using Nat.mod_eq_of_lt (show 1 < m by omega)) hy hx hny hnx
  · rw [quotientJoin, if_neg hq1]
    exact periodicJoin_nodup hm hq (hInv.resolve_left hq1) hx hy hnx hny

private theorem key_lt {g r : Nat} {xs ys : List Nat}
    (hg : 0 < g) (hr : r ∈ matchingKeys g xs ys) : r < g := by
  obtain ⟨⟨a, _, rfl⟩, _⟩ := mem_matchingKeys.mp hr
  exact Nat.mod_lt _ hg

private theorem lift_bucket {g d r : Nat} {z : Int} {xs : List Nat}
    (hg : 0 < g) (hd : 0 < d) (hr : r < g) :
    residue d z ∈ bucket g r xs ↔ residue (g*d) (lift g r z) ∈ xs := by
  rw [mem_bucket_iff hg hr, residue_lift hg hd hr]

/-- Any common solution has equal original residues after reduction to the shared modulus. -/
theorem shared_residue {g m q : Nat} {x : Int}
    (hg : 0 < g) (hm : 0 < m) (hq : 0 < q) :
    residue (g*m) x % g = residue (g*q) x % g := by
  have hr : residue g x < g := by
    unfold residue
    have h := Int.emod_lt_of_pos x (show (0 : Int) < g by omega)
    omega
  conv =>
    lhs
    rw [← lift_reconstruct hg (x := x), residue_lift hg hm hr, Nat.add_mul_mod_self_left]
  conv =>
    rhs
    rw [← lift_reconstruct hg (x := x), residue_lift hg hq hr, Nat.add_mul_mod_self_left]

private def factoredJoin (g m q inv : Nat) (lo hi : Int) (xs ys : List Nat) : List Int :=
  (matchingKeys g xs ys).flatMap fun r =>
    (quotientJoin m q inv (lower g r lo) (upper g r hi) (bucket g r xs) (bucket g r ys)).map (lift g r)

private theorem mem_factoredJoin {g m q inv : Nat} {lo hi x : Int} {xs ys : List Nat}
    (hg : 0 < g) (hm : 0 < m) (hq : 0 < q) (hInv : q = 1 ∨ m*inv%q = 1)
    (hx : Canonical (g*m) xs) (hy : Canonical (g*q) ys) :
    x ∈ factoredJoin g m q inv lo hi xs ys ↔
      lo ≤ x ∧ x ≤ hi ∧ residue (g*m) x ∈ xs ∧ residue (g*q) x ∈ ys := by
  simp only [factoredJoin, List.mem_flatMap, List.mem_map]
  constructor
  · rintro ⟨r,hk,z,hz,rfl⟩
    have hr := key_lt hg hk
    obtain ⟨hl,hu,hL,hR⟩ :=
      (mem_quotientJoin hm hq hInv (bucket_canonical hg hr hx) (bucket_canonical hg hr hy)).mp hz
    exact ⟨((endpoint_iff hg).mpr ⟨hl,hu⟩).1, ((endpoint_iff hg).mpr ⟨hl,hu⟩).2,
      (lift_bucket hg hm hr).mp hL, (lift_bucket hg hq hr).mp hR⟩
  · rintro ⟨hl,hu,hL,hR⟩
    let r := residue g x
    let z := x/(g : Int)
    have hre : lift g r z = x := lift_reconstruct hg
    have hr : r < g := by
      unfold r residue
      have h := Int.emod_lt_of_pos x (show (0 : Int) < g by omega)
      omega
    have hL' : residue m z ∈ bucket g r xs :=
      (lift_bucket hg hm hr).mpr (hre ▸ hL)
    have hR' : residue q z ∈ bucket g r ys :=
      (lift_bucket hg hq hr).mpr (hre ▸ hR)
    have pick {s : List Nat} {v : Nat} (hv : v ∈ bucket g r s) : ∃ a ∈ s, a%g = r := by
      obtain ⟨a,ha,_⟩ := List.mem_map.mp hv
      have h := List.mem_filter.mp ha
      exact ⟨a,h.1,beq_iff_eq.mp h.2⟩
    have hk : r ∈ matchingKeys g xs ys := mem_matchingKeys.mpr ⟨pick hL', pick hR'⟩
    have hwin : lo ≤ lift g r z ∧ lift g r z ≤ hi := by rw [hre]; exact ⟨hl,hu⟩
    obtain ⟨hl',hu'⟩ := (endpoint_iff hg).mp hwin
    exact ⟨r,hk,z,(mem_quotientJoin hm hq hInv (bucket_canonical hg hr hx)
      (bucket_canonical hg hr hy)).mpr ⟨hl',hu',hL',hR'⟩,hre⟩

/-- Distinct canonical bucket labels cannot represent the same signed address. -/
theorem lift_injective {g r s : Nat} {z w : Int} (hg : 0 < g) (hr : r < g) (hs : s < g)
    (he : lift g r z = lift g s w) : r = s ∧ z = w := by
  have h₁ := lift_address (z := z) hg hr
  have h₂ := lift_address (z := w) hg hs
  rw [he] at h₁
  exact ⟨h₁.1.symm.trans h₂.1, h₁.2.symm.trans h₂.2⟩

private theorem factoredJoin_nodup {g m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hg : 0 < g) (hm : 0 < m) (hq : 0 < q) (hInv : q = 1 ∨ m*inv%q = 1)
    (hx : Canonical (g*m) xs) (hy : Canonical (g*q) ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (factoredJoin g m q inv lo hi xs ys).Nodup := by
  unfold factoredJoin
  apply List.pairwise_flatMap.mpr
  constructor
  · intro r hr'
    have hr := key_lt hg hr'
    apply List.pairwise_map.mpr
    exact (quotientJoin_nodup hm hq hInv (bucket_canonical hg hr hx) (bucket_canonical hg hr hy)
      (bucket_nodup hnx) (bucket_nodup hny)).imp (fun hne he =>
        hne (lift_injective hg hr hr he).2)
  · refine List.Pairwise.imp_of_mem ?_ (matchingKeys_nodup g xs ys)
    intro r s hr hs hne x hx' y hy' he
    obtain ⟨z, _, rfl⟩ := List.mem_map.mp hx'
    obtain ⟨w, _, rfl⟩ := List.mem_map.mp hy'
    exact hne (lift_injective hg (key_lt hg hr) (key_lt hg hs) he).1

def sharedJoin (M N inv : Nat) (lo hi : Int) (xs ys : List Nat) : List Int :=
  let g := M.gcd N
  factoredJoin g (M/g) (N/g) inv lo hi xs ys

/-- Empty intersection of the key tables rules out the join on every window. -/
theorem sharedJoin_empty_of_keys {M N inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (h : matchingKeys (M.gcd N) xs ys = []) : sharedJoin M N inv lo hi xs ys = [] := by
  simp [sharedJoin, factoredJoin, h]

/-- A populated gcd-one bucket recovers the previous one-bucket wheel. -/
theorem sharedJoin_gcd_one {M N inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hg : M.gcd N = 1) (hk : matchingKeys 1 xs ys = [0]) :
    sharedJoin M N inv lo hi xs ys = quotientJoin M N inv lo hi xs ys := by
  have hLift : lift 1 0 = id := by funext z; simp [lift]
  have hb (s : List Nat) : bucket 1 0 s = s := by
    have hf : (fun a : Nat => a%1 == 0) = fun _ => true := by
      funext a
      rw [Nat.mod_one]
      rfl
    simp [bucket, hf]
  simp [sharedJoin, factoredJoin, hg, hk, hb, lower, upper, hLift]

theorem gcd_quotients {M N : Nat} (hM : 0 < M) (hN : 0 < N) :
    let g := M.gcd N
    0 < g ∧ 0 < M/g ∧ 0 < N/g ∧ g*(M/g) = M ∧ g*(N/g) = N ∧ (M/g).gcd (N/g) = 1 := by
  dsimp
  have hg := Nat.gcd_pos_of_pos_left N hM
  have eM := Nat.mul_div_cancel' (Nat.gcd_dvd_left M N)
  have eN := Nat.mul_div_cancel' (Nat.gcd_dvd_right M N)
  exact ⟨hg, Nat.div_pos (Nat.le_of_dvd hM (Nat.gcd_dvd_left M N)) hg,
    Nat.div_pos (Nat.le_of_dvd hN (Nat.gcd_dvd_right M N)) hg, eM, eN,
    Nat.gcd_div_gcd_div_gcd_of_pos_left hM⟩

/-- Exact membership in an arbitrary signed inclusive window with shared moduli. -/
theorem mem_sharedJoin {M N inv : Nat} {lo hi x : Int} {xs ys : List Nat}
    (hM : 0 < M) (hN : 0 < N)
    (hInv : N/(M.gcd N) = 1 ∨ (M/(M.gcd N))*inv%(N/(M.gcd N)) = 1)
    (hx : Canonical M xs) (hy : Canonical N ys) :
    x ∈ sharedJoin M N inv lo hi xs ys ↔
      lo ≤ x ∧ x ≤ hi ∧ residue M x ∈ xs ∧ residue N x ∈ ys := by
  obtain ⟨hg,hm,hq,eM,eN,_⟩ := gcd_quotients hM hN
  have hx' : Canonical (M.gcd N*(M/(M.gcd N))) xs := by rw [eM]; exact hx
  have hy' : Canonical (M.gcd N*(N/(M.gcd N))) ys := by rw [eN]; exact hy
  simpa only [sharedJoin, eM, eN] using
    (mem_factoredJoin hg hm hq hInv hx' hy' (x := x) (lo := lo) (hi := hi))

theorem sharedJoin_nodup {M N inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hM : 0 < M) (hN : 0 < N)
    (hInv : N/(M.gcd N) = 1 ∨ (M/(M.gcd N))*inv%(N/(M.gcd N)) = 1)
    (hx : Canonical M xs) (hy : Canonical N ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (sharedJoin M N inv lo hi xs ys).Nodup := by
  obtain ⟨hg,hm,hq,eM,eN,_⟩ := gcd_quotients hM hN
  have hx' : Canonical (M.gcd N*(M/(M.gcd N))) xs := by rw [eM]; exact hx
  have hy' : Canonical (M.gcd N*(N/(M.gcd N))) ys := by rw [eN]; exact hy
  exact factoredJoin_nodup hg hm hq hInv hx' hy' hnx hny

/-- Exact size of the period blocks and the clipped tail from #3051. -/
theorem periodLifts_length (p width : Nat) (rs : List Nat) :
    (periodLifts p width rs).length =
      (width/p)*rs.length + (rs.filter (fun r => decide (r < width%p))).length := by
  simp only [periodLifts, List.length_append, List.length_flatMap, List.length_map,
    List.map_const', List.length_range, List.sum_replicate_nat]

/-- The count formula also holds when #3051 directly evaluates a short clip. -/
theorem periodicPrefix_length {m q inv width : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : m*inv%q = 1) (hx : Canonical m xs) (hy : Canonical q ys)
    (hnx : xs.Nodup) (hny : ys.Nodup) :
    let p := m*q
    let rs := join m q inv p xs ys
    (periodicPrefix m q inv width xs ys).length =
      (width/p)*rs.length + (rs.filter (fun r => decide (r < width%p))).length := by
  dsimp
  let p := m*q
  let rs := join m q inv p xs ys
  have hp : 0 < p := Nat.mul_pos hm hq
  have hrc : Canonical p rs := fun r hr =>
    ((mem_join_iff hm hq hInv (Nat.le_refl p) hx hy).mp hr).1
  have hrn : rs.Nodup := join_nodup hm hq hInv (Nat.le_refl p) hx hy hnx hny
  have hp1 := periodicPrefix_nodup hm hq hInv (width := width) hx hy hnx hny
  have hp2 := periodLifts_nodup (width := width) hp hrc hrn
  have hMem (i : Nat) : i ∈ periodicPrefix m q inv width xs ys ↔ i ∈ periodLifts p width rs := by
    rw [mem_periodicPrefix_iff hm hq hInv hx hy, mem_periodLifts_iff hp hrc]
    change _ ↔ _ ∧ i%p ∈ join m q inv p xs ys
    rw [mem_join_iff hm hq hInv (Nat.le_refl p) hx hy]
    rw [Nat.mod_mod_of_dvd i (Nat.dvd_mul_right m q), Nat.mod_mod_of_dvd i (Nat.dvd_mul_left q m)]
    have hlt : i%p < p := Nat.mod_lt _ hp
    simp only [hlt, true_and]
  have hPerm : List.Perm (periodicPrefix m q inv width xs ys) (periodLifts p width rs) :=
    List.perm_iff_count.mpr (fun i => by
      by_cases hi : i ∈ periodicPrefix m q inv width xs ys
      · simp only [hp1.count, hp2.count, if_pos hi, if_pos ((hMem i).mp hi)]
      · simp only [hp1.count, hp2.count, if_neg hi, if_neg (fun h => hi ((hMem i).mpr h))])
  exact hPerm.length_eq.trans (periodLifts_length p width rs)

/-- Signed counts use the period translated to the lower inclusive endpoint. -/
theorem periodicJoin_length {m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : m*inv%q = 1) (hx : Canonical m xs) (hy : Canonical q ys)
    (hnx : xs.Nodup) (hny : ys.Nodup) :
    let p := m*q
    let width := (hi+1-lo).toNat
    let rs := join m q inv p (translate m (residue m lo) xs) (translate q (residue q lo) ys)
    (periodicJoin m q inv lo hi xs ys).length =
      (width/p)*rs.length + (rs.filter (fun r => decide (r < width%p))).length := by
  simp only [periodicJoin, List.length_map]
  exact periodicPrefix_length hm hq hInv (translate_range hm hx) (translate_range hq hy)
    (translate_nodup hm hx hnx) (translate_nodup hq hy hny)

/-- Since the lifts preserve list lengths, the total count sums the bucket counts. -/
theorem sharedJoin_length_sum (M N inv : Nat) (lo hi : Int) (xs ys : List Nat) :
    let g := M.gcd N
    (sharedJoin M N inv lo hi xs ys).length =
      ((matchingKeys g xs ys).map fun r =>
        (quotientJoin (M/g) (N/g) inv (lower g r lo) (upper g r hi)
          (bucket g r xs) (bucket g r ys)).length).sum := by
  simp only [sharedJoin, factoredJoin, List.length_flatMap, List.length_map]

end SharedWheel
