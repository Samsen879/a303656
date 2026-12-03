import Std

namespace ClippedCRT

structure Progression where
  residue : Int
  step : Int
  lo : Int
  hi : Int

def Progression.Contains (p : Progression) (x : Int) : Prop :=
  p.lo ≤ x ∧ x ≤ p.hi ∧ p.step ∣ x - p.residue

private theorem nat_bezout (a : Nat) : ∀ b : Nat, ∃ u v : Int,
    (Nat.gcd a b : Int) = (a : Int) * u + (b : Int) * v := by
  induction a using Nat.strongRecOn with
  | ind a ih =>
    intro b
    by_cases ha : a = 0
    · subst a
      exact ⟨0, 1, by simp⟩
    · obtain ⟨u,v,h⟩ := ih (b%a) (Nat.mod_lt b (Nat.pos_of_ne_zero ha)) a
      have he := congrArg (fun x : Nat => (x : Int)) (Nat.mod_add_div b a)
      simp only [Int.natCast_add,Int.natCast_mul] at he
      have hrem : (↑(b%a) : Int) = (b : Int) - (a : Int) * (↑(b/a) : Int) := by omega
      refine ⟨v - (↑(b/a) : Int)*u, u, ?_⟩
      rw [Nat.gcd_rec,h,hrem]
      simp only [Int.sub_mul,Int.mul_sub,Int.mul_assoc]
      omega

/-- The certificate search is complete for every pair of signed moduli. -/
theorem bezout (m n : Int) : ∃ u v : Int, (Int.gcd m n : Int) = m*u+n*v := by
  obtain ⟨u,v,h⟩ := nat_bezout m.natAbs n.natAbs
  obtain ⟨j,hj⟩ := Int.dvd_natAbs_self (a := m)
  obtain ⟨k,hk⟩ := Int.dvd_natAbs_self (a := n)
  exact ⟨j*u,k*v,by simpa only [hj,hk,Int.mul_assoc] using h⟩

theorem compatible_iff (a b m n : Int) :
    (∃ z : Int, m ∣ z-a ∧ n ∣ z-b) ↔ (Int.gcd m n : Int) ∣ b-a := by
  constructor
  · rintro ⟨z,hm,hn⟩
    have h := Int.dvd_sub (Int.dvd_trans (Int.gcd_dvd_left _ _) hm)
      (Int.dvd_trans (Int.gcd_dvd_right _ _) hn)
    rwa [show (z-a)-(z-b) = b-a by omega] at h
  · rintro ⟨t,ht⟩
    obtain ⟨u,v,h⟩ := bezout m n
    rw [h,Int.add_mul] at ht
    refine ⟨a+(m*u)*t,⟨u*t,by rw [← Int.mul_assoc]; omega⟩,⟨-(v*t),?_⟩⟩
    rw [Int.mul_neg,← Int.mul_assoc]
    omega

/-- A verified common root and the canonical LCM describe exactly the join. -/
theorem congruences_iff {a b m n z x : Int}
    (ha : m ∣ z-a) (hb : n ∣ z-b) :
    (m ∣ x-a ∧ n ∣ x-b) ↔ (Int.lcm m n : Int) ∣ x-z := by
  rw [Int.coe_lcm_dvd_iff]
  constructor
  · rintro ⟨hx,hy⟩
    exact ⟨by simpa [show (x-a)-(z-a) = x-z by omega] using Int.dvd_sub hx ha,
      by simpa [show (x-b)-(z-b) = x-z by omega] using Int.dvd_sub hy hb⟩
  · rintro ⟨hx,hy⟩
    exact ⟨by simpa [show (x-z)+(z-a) = x-a by omega] using Int.dvd_add hx ha,
      by simpa [show (x-z)+(z-b) = x-b by omega] using Int.dvd_add hy hb⟩

def lowIndex (r d lo : Int) : Int := -((r-lo)/d)
def highIndex (r d hi : Int) : Int := (hi-r)/d

theorem signed_clip_iff {r d lo hi j : Int} (hd : 0 < d) :
    (lowIndex r d lo ≤ j ∧ j ≤ highIndex r d hi) ↔
    (lo ≤ r+d*j ∧ r+d*j ≤ hi) := by
  have hlow : lowIndex r d lo ≤ j ↔ lo ≤ r+d*j := by
    unfold lowIndex
    rw [show (-((r-lo)/d) ≤ j) ↔ (-j ≤ (r-lo)/d) by omega]
    rw [Int.le_ediv_iff_mul_le hd,Int.neg_mul,Int.mul_comm j d]
    omega
  have hhigh : j ≤ highIndex r d hi ↔ r+d*j ≤ hi := by
    unfold highIndex
    rw [Int.le_ediv_iff_mul_le hd,Int.mul_comm j d]
    omega
  rw [hlow,hhigh]

def indexInterval (lo hi : Int) : List Int :=
  (List.range (hi-lo+1).toNat).map (fun i : Nat => lo+(i : Int))

theorem mem_indexInterval {lo hi j : Int} :
    j ∈ indexInterval lo hi ↔ lo ≤ j ∧ j ≤ hi := by
  simp only [indexInterval,List.mem_map,List.mem_range]
  constructor
  · rintro ⟨i,hi,rfl⟩
    omega
  · intro h
    exact ⟨(j-lo).toNat,by omega,by omega⟩

private theorem nodup_map {α β : Type} {xs : List α} (f : α → β)
    (inj : ∀ a b, f a = f b → a = b) (h : xs.Nodup) : (xs.map f).Nodup :=
  List.Pairwise.map f (fun a b hne he => hne (inj a b he)) h

private theorem nodup_indexInterval (lo hi : Int) : (indexInterval lo hi).Nodup :=
  nodup_map _ (fun a b h => by omega) List.nodup_range

def clip (r d lo hi : Int) : List Int :=
  (indexInterval (lowIndex r d lo) (highIndex r d hi)).map (fun j => r+d*j)


theorem clip_length (r d lo hi : Int) :
    (clip r d lo hi).length = (highIndex r d hi-lowIndex r d lo+1).toNat := by
  simp [clip,indexInterval]

theorem clip_empty_iff {r d lo hi : Int} :
    clip r d lo hi = [] ↔ highIndex r d hi < lowIndex r d lo := by
  rw [← List.length_eq_zero_iff,clip_length]
  omega

theorem mem_clip_iff {r d lo hi x : Int} (hd : 0 < d) :
    x ∈ clip r d lo hi ↔ lo ≤ x ∧ x ≤ hi ∧ d ∣ x-r := by
  simp only [clip,List.mem_map,mem_indexInterval,signed_clip_iff hd]
  constructor
  · rintro ⟨j,⟨hlo,hhi⟩,rfl⟩
    exact ⟨hlo,hhi,j,by omega⟩
  · rintro ⟨hlo,hhi,j,hj⟩
    have he : r+d*j = x := by omega
    exact ⟨j,he.symm ▸ ⟨hlo,hhi⟩,he⟩

theorem clip_nodup {r d lo hi : Int} (hd : 0 < d) : (clip r d lo hi).Nodup :=
  nodup_map _ (fun a b h => Int.eq_of_mul_eq_mul_left (by omega : d ≠ 0) (Int.add_left_cancel h))
    (nodup_indexInterval _ _)

def Progression.points (p : Progression) : List Int :=
  if p.step = 0 then
    if p.lo ≤ p.residue ∧ p.residue ≤ p.hi then [p.residue] else []
  else
    clip p.residue (p.step.natAbs : Int) p.lo p.hi

theorem Progression.mem_points {p : Progression} {x : Int} :
    x ∈ p.points ↔ p.Contains x := by
  by_cases hz : p.step = 0
  · rw [Progression.points,if_pos hz]
    simp only [Progression.Contains,hz,Int.zero_dvd]
    by_cases hb : p.lo ≤ p.residue ∧ p.residue ≤ p.hi
    · rw [if_pos hb,List.mem_singleton]
      constructor
      · rintro rfl
        exact ⟨hb.1,hb.2,by omega⟩
      · intro h
        omega
    · rw [if_neg hb]
      simp only [List.not_mem_nil,false_iff]
      omega
  · have hd : (0 : Int) < (p.step.natAbs : Int) := by
      exact Int.ofNat_lt.mpr (Int.natAbs_pos.2 hz)
    simp only [Progression.points,Progression.Contains,hz,if_false,mem_clip_iff hd,
      Int.natAbs_dvd]

theorem Progression.points_nodup (p : Progression) : p.points.Nodup := by
  unfold Progression.points
  split
  · split <;> simp
  · rename_i hz
    exact clip_nodup (Int.ofNat_lt.mpr (Int.natAbs_pos.2 hz))

inductive Certificate where
  | incompatible
  | root (z : Int)

def Certificate.Valid (p q : Progression) : Certificate → Prop
  | .incompatible => ¬ (Int.gcd p.step q.step : Int) ∣ q.residue-p.residue
  | .root z => p.step ∣ z-p.residue ∧ q.step ∣ z-q.residue

def check (p q : Progression) : Certificate → Bool
  | .incompatible => decide (¬ (Int.gcd p.step q.step : Int) ∣ q.residue-p.residue)
  | .root z => decide (p.step ∣ z-p.residue ∧ q.step ∣ z-q.residue)

theorem accept_iff {p q : Progression} {c : Certificate} :
    check p q c = true ↔ c.Valid p q := by
  cases c <;> simp [check,Certificate.Valid]

theorem certificate_exists (p q : Progression) : ∃ c : Certificate, check p q c = true := by
  by_cases h : (Int.gcd p.step q.step : Int) ∣ q.residue-p.residue
  · obtain ⟨z,hp,hq⟩ := (compatible_iff _ _ _ _).2 h
    exact ⟨.root z,accept_iff.2 ⟨hp,hq⟩⟩
  · exact ⟨.incompatible,accept_iff.2 h⟩

def joined (p q : Progression) (z : Int) : Progression :=
  ⟨z,(Int.lcm p.step q.step : Int),max p.lo q.lo,min p.hi q.hi⟩

def compose (p q : Progression) : Certificate → List Int
  | .incompatible => []
  | .root z => (joined p q z).points

/-- Both directions, including incompatibility, clipping and zero modulus. -/
theorem compose_exact {p q : Progression} {c : Certificate}
    (hc : check p q c = true) (x : Int) :
    x ∈ compose p q c ↔ p.Contains x ∧ q.Contains x := by
  cases c with
  | incompatible =>
    have h := accept_iff.1 hc
    simp only [compose,List.not_mem_nil,false_iff]
    intro hx
    exact h ((compatible_iff _ _ _ _).1 ⟨x,hx.1.2.2,hx.2.2.2⟩)
  | root z =>
    have h := accept_iff.1 hc
    simp only [compose,Progression.mem_points,Progression.Contains,joined,
      Int.max_le,Int.le_min,← congruences_iff h.1 h.2]
    constructor
    · rintro ⟨⟨hp,hq⟩,⟨hP,hQ⟩,mp,mq⟩
      exact ⟨⟨hp,hP,mp⟩,⟨hq,hQ,mq⟩⟩
    · rintro ⟨⟨hp,hP,mp⟩,⟨hq,hQ,mq⟩⟩
      exact ⟨⟨hp,hq⟩,⟨hP,hQ⟩,mp,mq⟩

theorem compose_nodup (p q : Progression) (c : Certificate) : (compose p q c).Nodup := by
  cases c with
  | incompatible => simp [compose]
  | root z => exact Progression.points_nodup _


/-- Failed evidence returns none. A certified empty intersection returns some []. -/
def checkedCompose (p q : Progression) (c : Certificate) : Option (List Int) :=
  if check p q c then some (compose p q c) else none

theorem checked_exact {p q : Progression} {c : Certificate} {xs : List Int}
    (h : checkedCompose p q c = some xs) :
    xs.Nodup ∧ ∀ x, x ∈ xs ↔ p.Contains x ∧ q.Contains x := by
  unfold checkedCompose at h
  split at h
  · rename_i hc
    have hxs := Option.some.inj h
    subst xs
    exact ⟨compose_nodup p q c,compose_exact hc⟩
  · contradiction

/-- The factors can be any signed integer weights attached to the exact indices. -/
def productOn (f : Int → Int) (xs : List Int) : Int :=
  (xs.map f).foldr Int.mul 1

private theorem product_append (f : Int → Int) (xs ys : List Int) :
    productOn f (xs++ys) = productOn f xs * productOn f ys := by
  induction xs with
  | nil => simp [productOn]
  | cons x xs ih =>
    change f x * productOn f (xs++ys) = (f x * productOn f xs)*productOn f ys
    rw [ih,Int.mul_assoc]

theorem product_dvd_of_subset {f : Int → Int} {xs ys : List Int}
    (hn : xs.Nodup) (hs : ∀ x ∈ xs, x ∈ ys) : productOn f xs ∣ productOn f ys := by
  induction xs generalizing ys with
  | nil => simp [productOn]
  | cons x xs ih =>
    obtain ⟨l,r,rfl⟩ := List.append_of_mem (hs x List.mem_cons_self)
    obtain ⟨hx,hrest⟩ := List.nodup_cons.1 hn
    have hsub : ∀ y ∈ xs, y ∈ l++r := by
      intro y hy
      have h := hs y (List.mem_cons_of_mem x hy)
      simp only [List.mem_append,List.mem_cons] at h ⊢
      rcases h with h | h | h
      · exact Or.inl h
      · exact False.elim (hx (h ▸ hy))
      · exact Or.inr h
    obtain ⟨k,hk⟩ := ih hrest hsub
    refine ⟨k,?_⟩
    calc
      productOn f (l++x::r) = productOn f l * (f x * productOn f r) := by
        rw [product_append]; rfl
      _ = f x * productOn f (l++r) := by rw [product_append,Int.mul_left_comm]
      _ = productOn f (x::xs)*k := by
        rw [hk]
        exact (Int.mul_assoc _ _ _).symm


private theorem gcd_residue (v m : Int) : Int.gcd (v%m) m = Int.gcd v m := by
  rw [Int.gcd_comm (v%m) m,Int.gcd_comm v m]
  apply Int.gcd_right_eq_iff.2
  intro c hc
  constructor
  · intro hr
    have h := Int.dvd_add (Int.dvd_trans hc (Int.dvd_self_sub_emod (x := v) (m := m))) hr
    rwa [show v-v%m+v%m = v by omega] at h
  · intro hv
    have h := Int.dvd_add (Int.dvd_trans hc (Int.dvd_emod_sub_self (x := v) (m := m))) hv
    rwa [show v%m-v+v = v%m by omega] at h

/-- The parent unit certificate transfers to the verified intersection. -/
theorem intersection_unit {p q : Progression} {c : Certificate}
    (hc : check p q c = true) (f : Int → Int) (m : Int)
    (hunit : Int.gcd (productOn f p.points % m) m = 1) :
    Int.gcd (productOn f (compose p q c) % m) m = 1 := by
  have hd : productOn f (compose p q c) ∣ productOn f p.points :=
    product_dvd_of_subset (compose_nodup p q c)
      (fun x hx => Progression.mem_points.2 ((compose_exact hc x).1 hx).1)
  rw [gcd_residue] at hunit ⊢
  exact Int.gcd_eq_one_iff.2 (fun z hz hm => Int.gcd_eq_one_iff.1 hunit z
    (Int.dvd_trans hz hd) hm)

def exampleLeft : Progression := ⟨2,6,-12,16⟩
def exampleRight : Progression := ⟨5,-9,-10,25⟩

theorem signed_control :
    check exampleLeft exampleRight (.root (-4)) = true ∧
    compose exampleLeft exampleRight (.root (-4)) = [-4,14] ∧
    compose {exampleLeft with hi := 13} exampleRight (.root (-4)) = [-4] ∧
    compose {exampleLeft with hi := -5} exampleRight (.root (-4)) = [] := by decide

theorem incompatible_control :
    check exampleLeft {exampleRight with residue := 4} .incompatible = true ∧
    check exampleLeft exampleRight .incompatible = false ∧
    check exampleLeft exampleRight (.root 2) = false ∧
    checkedCompose exampleLeft exampleRight .incompatible = none ∧
    checkedCompose exampleLeft {exampleRight with residue := 4} .incompatible = some [] := by decide

theorem degenerate_control :
    compose exampleLeft ⟨-4,0,-10,5⟩ (.root (-4)) = [-4] ∧
    compose exampleLeft ⟨-4,0,0,5⟩ (.root (-4)) = [] ∧
    compose {exampleLeft with lo := 20} exampleRight (.root (-4)) = [] := by decide

theorem unit_control :
    Int.gcd (productOn id (compose exampleLeft exampleRight (.root (-4))) % 9) 9 = 1 :=
  intersection_unit (by decide) id 9 (by decide)

/-- The overlap at 3 contributes twice to the concatenated tile product. -/
theorem overlapping_tiles_control :
    let left := clip 0 1 2 3
    let right := clip 0 1 3 4
    compose ⟨0,1,2,3⟩ ⟨0,1,3,4⟩ (.root 0) = [3] ∧
    productOn id (left++right) % 5 = 2 ∧
    productOn id (clip 0 1 2 4) % 5 = 4 ∧
    Int.gcd (productOn id (left++right) % 5) 5 = 1 := by decide

end ClippedCRT

#print axioms ClippedCRT.bezout
#print axioms ClippedCRT.compatible_iff
#print axioms ClippedCRT.congruences_iff
#print axioms ClippedCRT.signed_clip_iff
#print axioms ClippedCRT.mem_indexInterval
#print axioms ClippedCRT.clip_length
#print axioms ClippedCRT.clip_empty_iff
#print axioms ClippedCRT.mem_clip_iff
#print axioms ClippedCRT.clip_nodup
#print axioms ClippedCRT.Progression.mem_points
#print axioms ClippedCRT.Progression.points_nodup
#print axioms ClippedCRT.accept_iff
#print axioms ClippedCRT.certificate_exists
#print axioms ClippedCRT.compose_exact
#print axioms ClippedCRT.compose_nodup
#print axioms ClippedCRT.checked_exact
#print axioms ClippedCRT.product_dvd_of_subset
#print axioms ClippedCRT.intersection_unit
#print axioms ClippedCRT.signed_control
#print axioms ClippedCRT.incompatible_control
#print axioms ClippedCRT.degenerate_control
#print axioms ClippedCRT.unit_control
#print axioms ClippedCRT.overlapping_tiles_control
