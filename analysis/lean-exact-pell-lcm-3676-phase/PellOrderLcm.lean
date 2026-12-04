import NativePellOrder

namespace PellOrderLcm

open MatrixPowerLift NativePellOrder

theorem modIdentity_entries (m : Int) (A : Mat2) :
    Mat2.ModIdentity m A ↔
      (m∣A.a-1) ∧ (m∣A.b) ∧ (m∣A.c) ∧ (m∣A.d-1) := by
  constructor
  · rintro ⟨B,h⟩
    rw [h]
    exact ⟨⟨B.a,by simp [Mat2.add,Mat2.scale,Mat2.ident] <;> omega⟩,
      ⟨B.b,by simp [Mat2.add,Mat2.scale,Mat2.ident] <;> omega⟩,
      ⟨B.c,by simp [Mat2.add,Mat2.scale,Mat2.ident] <;> omega⟩,
      ⟨B.d,by simp [Mat2.add,Mat2.scale,Mat2.ident] <;> omega⟩⟩
  · rintro ⟨⟨a,ha⟩,⟨b,hb⟩,⟨c,hc⟩,⟨d,hd⟩⟩
    refine ⟨⟨a,b,c,d⟩,?_⟩
    apply Mat2.eq_of_entries <;> simp only [Mat2.add,Mat2.scale,Mat2.ident] <;> omega

theorem lcm_dvd_int (m n : Nat) (x : Int) :
    ((Nat.lcm m n:Int)∣x) ↔ ((m:Int)∣x) ∧ ((n:Int)∣x) := by
  simp only [Int.ofNat_dvd_left,Nat.lcm_dvd_iff]

/-- The exact matrix congruence at a common modulus is the intersection
    of its two full entrywise congruences. -/
theorem returns_lcm (T : Mat2) (m n j : Nat) :
    Returns T (Nat.lcm m n:Int) j ↔ Returns T (m:Int) j ∧ Returns T (n:Int) j := by
  simp only [Returns,modIdentity_entries,lcm_dvd_int]
  constructor
  · rintro ⟨⟨a,b⟩,⟨c,d⟩,⟨e,f⟩,g,h⟩
    exact ⟨⟨a,c,e,g⟩,b,d,f,h⟩
  · rintro ⟨⟨a,c,e,g⟩,b,d,f,h⟩
    exact ⟨⟨a,b⟩,⟨c,d⟩,⟨e,f⟩,g,h⟩

theorem returns_multiple {T : Mat2} {m : Int} {k : Nat} (hk : Returns T m k)
    {j : Nat} (hj : k∣j) : Returns T m j := by
  obtain ⟨r,rfl⟩ := hj
  induction r with
  | zero => exact returns_zero _ _
  | succ r ih =>
    rw [Nat.mul_succ,Nat.add_comm]
    exact (returns_shift hk _).mpr ih

/-- A least positive return gives the exact set of all returning indices. -/
theorem exact_of_fundamental {T : Mat2} {m : Int} {k : Nat} (hk : FundamentalOrder T m k)
    (j : Nat) : Returns T m j ↔ k∣j := by
  constructor
  · intro hj
    apply Nat.dvd_of_mod_eq_zero
    have hd := returns_multiple hk.2.1 (Nat.dvd_mul_right k (j/k))
    have he : k*(j/k)+j%k=j := (Nat.add_comm _ _).trans (Nat.mod_add_div j k)
    have h := returns_shift hd (j%k)
    rw [he] at h
    by_cases hz : j%k=0
    · exact hz
    · have hlt := Nat.mod_lt j hk.1
      have hle := hk.2.2 (j%k) (by omega) (h.mp hj)
      omega
  · exact returns_multiple hk.2.1

theorem fundamental_of_exact {T : Mat2} {m : Int} {k : Nat} (hk : 0<k)
    (h : ∀ j, Returns T m j ↔ k∣j) : FundamentalOrder T m k :=
  ⟨hk,(h k).mpr (Nat.dvd_refl _),fun j hj hret => Nat.le_of_dvd hj ((h j).mp hret)⟩

/-- Exact orders at nonnegative integer moduli combine by lcm without
    a coprimality assumption. -/
theorem fundamental_lcm {T : Mat2} {m n k l : Nat}
    (hm : FundamentalOrder T (m:Int) k) (hn : FundamentalOrder T (n:Int) l) :
    FundamentalOrder T (Nat.lcm m n:Int) (Nat.lcm k l) := by
  apply fundamental_of_exact (Nat.lcm_pos hm.1 hn.1)
  intro j
  rw [returns_lcm,exact_of_fundamental hm,exact_of_fundamental hn,Nat.lcm_dvd_iff]

def lcmList : List Nat → Nat
  | [] => 1
  | d::ds => Nat.lcm d (lcmList ds)

theorem lcmList_dvd (ds : List Nat) (m : Nat) :
    lcmList ds∣m ↔ ∀ d∈ds, d∣m := by
  induction ds with
  | nil => simp [lcmList]
  | cons d ds ih => simp [lcmList,Nat.lcm_dvd_iff,ih]

theorem lcmList_pos (ds : List Nat) (h : ∀ d∈ds, 0<d) : 0<lcmList ds := by
  induction ds with
  | nil => decide
  | cons d ds ih =>
    exact Nat.lcm_pos (h d List.mem_cons_self)
      (ih fun e he => h e (List.mem_cons_of_mem _ he))

theorem returns_lcmList (A : Mat2) (ds : List Nat) (j : Nat) :
    Returns A (lcmList ds:Int) j ↔ ∀ d∈ds, Returns A (d:Int) j := by
  induction ds with
  | nil => simp [lcmList,Returns,modIdentity_entries]
  | cons d ds ih => simp [lcmList,returns_lcm,ih]

theorem fundamental_one (A : Mat2) : FundamentalOrder A 1 1 := by
  apply fundamental_of_exact (by decide)
  intro j
  simp [Returns,modIdentity_entries]

def nativeModulus (m : Nat) : Nat := (y m).toNat

theorem nativeModulus_cast (m : Nat) : (nativeModulus m:Int)=y m :=
  Int.toNat_of_nonneg (signs m).2

theorem nativeModulus_pos {m : Nat} (hm : 0<m) : 0<nativeModulus m := by
  have hp := y_positive hm
  rw [← nativeModulus_cast m] at hp
  exact Int.ofNat_lt.mp hp

theorem fundamental_native (m : Nat) (hm : 2≤m) :
    FundamentalOrder T (nativeModulus m:Int) (2*m) := by
  rw [nativeModulus_cast]
  exact fundamental_order hm

/-- All supplied native moduli and their exact orders can be folded
    independently. -/
theorem fundamental_native_list (ds : List Nat) (h : ∀ d∈ds, 2≤d) :
    FundamentalOrder T (lcmList (ds.map nativeModulus):Int)
      (lcmList (ds.map (fun d => 2*d))) := by
  induction ds with
  | nil => exact fundamental_one _
  | cons d ds ih =>
    exact fundamental_lcm (fundamental_native d (h d List.mem_cons_self))
      (ih fun e he => h e (List.mem_cons_of_mem _ he))

def withLocals (m : Nat) (ds : List Nat) : Nat := lcmList (nativeModulus m::ds)

/-- A positive even target order 2m is preserved precisely when each
    additional local modulus independently accepts that return. -/
theorem withLocals_iff (m : Nat) (hm : 2≤m) (ds : List Nat) :
    FundamentalOrder T (withLocals m ds:Int) (2*m) ↔
      ∀ d∈ds, Returns T (d:Int) (2*m) := by
  constructor
  · intro h d hd
    exact (returns_lcmList _ _ _).mp h.2.1 d (List.mem_cons_of_mem _ hd)
  · intro h
    apply fundamental_of_exact (by omega)
    intro j
    rw [withLocals,lcmList,returns_lcm,exact_of_fundamental (fundamental_native m hm),
      returns_lcmList]
    exact ⟨And.left,fun hj => ⟨hj,fun d hd => returns_multiple (h d hd) hj⟩⟩

/-- Construct a positive modulus at any target even order at least four,
    with all requested positive local moduli dividing the result. -/
theorem realize_even (m : Nat) (hm : 2≤m) (ds : List Nat)
    (hpos : ∀ d∈ds, 0<d) (hret : ∀ d∈ds, Returns T (d:Int) (2*m)) :
    ∃ M : Nat, 0<M ∧ FundamentalOrder T (M:Int) (2*m) ∧ ∀ d∈ds, d∣M := by
  refine ⟨withLocals m ds,?_,(withLocals_iff m hm ds).mpr hret,?_⟩
  · exact Nat.lcm_pos (nativeModulus_pos (by omega)) (lcmList_pos ds hpos)
  · intro d hd
    exact (lcmList_dvd _ _).mp (Nat.dvd_refl _) d (List.mem_cons_of_mem _ hd)

/-- Native local factors attached to divisors of the half-order satisfy
    the independent local return condition automatically. -/
theorem realize_with_native_divisors (m : Nat) (hm : 2≤m) (cs : List Nat)
    (hc : ∀ d∈cs, 2≤d ∧ d∣m) :
    ∃ M : Nat, 0<M ∧ FundamentalOrder T (M:Int) (2*m) ∧
      ∀ d∈cs, nativeModulus d∣M := by
  have hp (n : Nat) (hn : n∈cs.map nativeModulus) : 0<n := by
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hn
    have h := (hc d hd).1
    exact nativeModulus_pos (by omega)
  have hr (n : Nat) (hn : n∈cs.map nativeModulus) : Returns T (n:Int) (2*m) := by
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hn
    exact (exact_of_fundamental (fundamental_native d (hc d hd).1) _).mpr
      (Nat.mul_dvd_mul_left 2 (hc d hd).2)
  obtain ⟨M,hM,hk,hdiv⟩ := realize_even m hm (cs.map nativeModulus) hp hr
  exact ⟨M,hM,hk,fun d hd => hdiv _ (List.mem_map_of_mem hd)⟩

/-- A requested local order 4 is incompatible with target order 6. -/
theorem incompatible_local_control :
    ¬ FundamentalOrder T (withLocals 3 [nativeModulus 2]:Int) 6 := by
  intro h
  have hl := ((withLocals_iff 3 (by decide) _).mp h) (nativeModulus 2) List.mem_cons_self
  have hd := (exact_of_fundamental (fundamental_native 2 (by decide)) 6).mp hl
  exact (by decide : ¬ (4:Nat)∣6) hd

end PellOrderLcm

#print axioms PellOrderLcm.returns_lcm
#print axioms PellOrderLcm.exact_of_fundamental
#print axioms PellOrderLcm.fundamental_lcm
#print axioms PellOrderLcm.returns_lcmList
#print axioms PellOrderLcm.fundamental_native_list
#print axioms PellOrderLcm.withLocals_iff
#print axioms PellOrderLcm.realize_even
#print axioms PellOrderLcm.realize_with_native_divisors
#print axioms PellOrderLcm.incompatible_local_control
