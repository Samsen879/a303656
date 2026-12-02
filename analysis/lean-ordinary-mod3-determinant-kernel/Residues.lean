import Physical

namespace Mod3Twist

def digits : List Int := [0,1,2]

def residues : List Matrix :=
  digits.flatMap (fun a => digits.flatMap (fun b => digits.flatMap (fun c =>
    digits.map (fun d => ⟨a,b,c,d⟩))))

theorem residues_exactly_once : residues.length = 81 ∧ residues.Nodup := by
  decide +kernel

private theorem digit_iff (x : Int) : x ∈ digits ↔ 0 ≤ x ∧ x < 3 := by
  simp only [digits,List.mem_cons,List.not_mem_nil,or_false]
  omega

theorem mem_residues (m : Matrix) :
    m ∈ residues ↔ (0 ≤ m.a ∧ m.a < 3) ∧ (0 ≤ m.b ∧ m.b < 3) ∧
      (0 ≤ m.c ∧ m.c < 3) ∧ (0 ≤ m.d ∧ m.d < 3) := by
  obtain ⟨a,b,c,d⟩ := m
  simp only [residues,List.mem_flatMap,List.mem_map,Matrix.mk.injEq,digit_iff]
  constructor
  · rintro ⟨a',ha,b',hb,c',hc,d',hd,rfl,rfl,rfl,rfl⟩
    exact ⟨ha,hb,hc,hd⟩
  · rintro ⟨ha,hb,hc,hd⟩
    exact ⟨a,ha,b,hb,c,hc,d,hd,rfl,rfl,rfl,rfl⟩

def Matrix.reduce3 (m : Matrix) : Matrix := ⟨m.a%3,m.b%3,m.c%3,m.d%3⟩

theorem Matrix.reduce3_mem (m : Matrix) : m.reduce3 ∈ residues := by
  apply (mem_residues _).mpr
  simp only [Matrix.reduce3]
  omega

private theorem mod_add {x y x' y' : Int} (hx : x%3=x'%3) (hy : y%3=y'%3) :
    (x+y)%3=(x'+y')%3 := by
  rw [Int.add_emod x y 3,Int.add_emod x' y' 3,hx,hy]

private theorem mod_mul {x y x' y' : Int} (hx : x%3=x'%3) (hy : y%3=y'%3) :
    (x*y)%3=(x'*y')%3 := by
  rw [Int.mul_emod x y 3,Int.mul_emod x' y' 3,hx,hy]

private theorem mod_sub {x y x' y' : Int} (hx : x%3=x'%3) (hy : y%3=y'%3) :
    (x-y)%3=(x'-y')%3 := by
  rw [Int.sub_emod x y 3,Int.sub_emod x' y' 3,hx,hy]

theorem Matrix.reduce3_preserves (m : Matrix) :
    m.reduce3.det%3=m.det%3 ∧ m.reduce3.frob%3=m.frob%3 := by
  have ha : m.reduce3.a%3=m.a%3 := Int.emod_emod m.a 3
  have hb : m.reduce3.b%3=m.b%3 := Int.emod_emod m.b 3
  have hc : m.reduce3.c%3=m.c%3 := Int.emod_emod m.c 3
  have hd : m.reduce3.d%3=m.d%3 := Int.emod_emod m.d 3
  exact ⟨mod_sub (mod_mul ha hd) (mod_mul hb hc),
    mod_add (mod_add (mod_add (mod_mul ha ha) (mod_mul hb hb)) (mod_mul hc hc)) (mod_mul hd hd)⟩

def normCount (H r : Int) : Nat :=
  residues.countP (fun m => m.det%3==H%3 && m.frob%3==r%3)

def normProfile (H : Int) : List Nat := digits.map (normCount H)

theorem rawProfiles :
    normProfile 0 = [1,16,16] ∧ normProfile 1 = [16,4,4] ∧ normProfile 2 = [16,4,4] := by
  decide +kernel

theorem normCount_table (H r : Int) :
    normCount H r =
      if H%3=0 then (if r%3=0 then 1 else 16) else (if r%3=0 then 16 else 4) := by
  have reduced : normCount H r = normCount (H%3) (r%3) := by
    simp only [normCount,Int.emod_emod]
  rw [reduced]
  have h : H%3=0 ∨ H%3=1 ∨ H%3=2 := by omega
  have v : r%3=0 ∨ r%3=1 ∨ r%3=2 := by omega
  rcases h with h | h | h <;> rcases v with v | v | v <;> rw [h,v] <;> decide +kernel

def classCount (H s j : Int) : Nat := normCount H (2*(j-s-H))

theorem classCount_nonsingular (H s j : Int) (h : H%3≠0) :
    classCount H s j =
      if j%3≠s%3 ∧ j%3≠(lowerShift s H)%3 then 16 else 4 := by
  have iffDistinguished : (2*(j-s-H))%3=0 ↔ j%3≠s%3 ∧ j%3≠(lowerShift s H)%3 := by
    have he : (2*(j-s-H))%3 = (2*(j%3-s%3-H%3))%3 :=
      mod_mul rfl (mod_sub (mod_sub (Int.emod_emod _ _).symm (Int.emod_emod _ _).symm)
        (Int.emod_emod _ _).symm)
    have ht : (lowerShift s H)%3 = (s%3+2*(H%3))%3 :=
      mod_add (Int.emod_emod _ _).symm (mod_mul rfl (Int.emod_emod _ _).symm)
    rw [he,ht]
    have hh : H%3=1 ∨ H%3=2 := by omega
    have hs : s%3=0 ∨ s%3=1 ∨ s%3=2 := by omega
    have hj : j%3=0 ∨ j%3=1 ∨ j%3=2 := by omega
    rcases hh with hh | hh <;> rcases hs with hs | hs | hs <;> rcases hj with hj | hj | hj <;>
      rw [hh,hs,hj] <;> decide
  simp only [classCount,normCount_table,h,if_false,iffDistinguished]

theorem classCount_singular (H s j : Int) (h : H%3=0) :
    classCount H s j = if j%3=s%3 then 1 else 16 := by
  have hz : (2*(j-s-H))%3=0 ↔ j%3=s%3 := by omega
  simp only [classCount,normCount_table,h,if_true,hz]

theorem physical_residue_reduced {H : Int} (odd : H%2=1) (s j : Int) (p : Gap H) :
    let m := (forward odd p).val.reduce3
    m ∈ residues ∧ m.det%3 = H%3 ∧
      (m.frob%3 = (2*(j-s-H))%3 ↔ (point s p)%3=j%3) := by
  have hm := (forward odd p).val.reduce3_preserves
  refine ⟨?_,?_,?_⟩
  · exact (forward odd p).val.reduce3_mem
  · exact hm.1.trans (congrArg (·%3) (forward odd p).property.1)
  · rw [hm.2,physical_residue odd s j p]

end Mod3Twist
