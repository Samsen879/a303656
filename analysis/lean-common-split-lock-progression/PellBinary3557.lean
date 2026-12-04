import NestedSplit3557

namespace PellBinary3557

open SplitReflection3557 FreshnessLock3557 NestedSplit3557

/-- Coordinates of the matrix a I + b U, with U²=15 I. -/
private def act (c v : Pair) : Pair :=
  (c.1*v.1+3*c.2*v.2,5*c.2*v.1+c.1*v.2)

private def combine (c d : Pair) : Pair :=
  (c.1*d.1+15*c.2*d.2,c.1*d.2+c.2*d.1)

private theorem act_combine (c d v : Pair) : act (combine c d) v=act d (act c v) := by
  apply Prod.ext <;> simp only [act,combine] <;> grind

private theorem red_act_congr {m : Int} {a b c d : Pair}
    (ha : red m a=red m b) (hc : red m c=red m d) :
    red m (act a c)=red m (act b d) := by
  have hmul {x y z w : Int} (hx : x%m=y%m) (hz : z%m=w%m) :
      (x*z)%m=(y*w)%m := by
    rw [Int.mul_emod x z m,hx,hz,← Int.mul_emod]
  have hadd {x y z w : Int} (hx : x%m=y%m) (hz : z%m=w%m) :
      (x+z)%m=(y+w)%m := by
    rw [Int.add_emod x z m,hx,hz,← Int.add_emod]
  have ha₁ := congrArg Prod.fst ha
  have ha₂ := congrArg Prod.snd ha
  have hc₁ := congrArg Prod.fst hc
  have hc₂ := congrArg Prod.snd hc
  exact Prod.ext
    (hadd (hmul ha₁ hc₁) (hmul (hmul rfl ha₂) hc₂))
    (hadd (hmul (hmul rfl ha₂) hc₁) (hmul ha₁ hc₂))

private theorem red_idem (m : Int) (p : Pair) : red m (red m p)=red m p :=
  Prod.ext (Int.emod_emod _ _) (Int.emod_emod _ _)

private def Represents (m : Int) (n : Nat) (c : Pair) : Prop :=
  ∀ v : Pair, red m (act c v)=red m (walk step n v)

private theorem represents_zero (m : Int) : Represents m 0 (red m (1,0)) := by
  intro v
  rw [red_act_congr (red_idem m (1,0)) rfl]
  simp [act,walk]

private theorem represents_one (m : Int) : Represents m 1 (red m (4,1)) := by
  intro v
  rw [red_act_congr (red_idem m (4,1)) rfl]
  simp [act,walk,step]

private theorem represents_add {m : Int} {i j : Nat} {a b : Pair}
    (hi : Represents m i a) (hj : Represents m j b) :
    Represents m (i+j) (red m (combine a b)) := by
  intro v
  rw [red_act_congr (red_idem m (combine a b)) rfl, act_combine,
    red_act_congr rfl (hi v),hj,walk_add]

/-- A logarithmic modular evaluation with an explicit bit-length cap. -/
def coeff (m : Int) : Nat → Nat → Pair
  | 0,_ => red m (1,0)
  | fuel+1,n =>
    let h := coeff m fuel (n/2)
    let sq := red m (combine h h)
    if n%2=0 then sq else red m (combine sq (red m (4,1)))

private theorem coeff_rep (m : Int) (fuel n : Nat) (hn : n<2^fuel) :
    Represents m n (coeff m fuel n) := by
  induction fuel generalizing n with
  | zero =>
    have hz : n=0 := by simp at hn; omega
    subst n
    exact represents_zero m
  | succ fuel ih =>
    have hbase : n/2<2^fuel := by
      rw [Nat.pow_succ] at hn
      omega
    have ht := represents_add (ih (n/2) hbase) (ih (n/2) hbase)
    by_cases h : n%2=0
    · have he : n/2+n/2=n := by omega
      simpa only [coeff,if_pos h,he] using ht
    · have he : n/2+n/2+1=n := by omega
      have hstep := represents_add ht (represents_one m)
      simpa only [coeff,if_neg h,he] using hstep

theorem matrix_return_of_coeff {m : Int} {n fuel : Nat} (hn : n<2^fuel)
    (hc : coeff m fuel n=(1,0)) : MatrixReturn m n := by
  have h := coeff_rep m fuel n hn
  rw [hc] at h
  constructor
  · rw [walk_red,← h]
    rfl
  · rw [walk_red,← h]
    rfl

theorem ordered_return_of_coeff {m : Int} {n fuel : Nat} (hn : n<2^fuel)
    (hc : coeff m fuel n=(1,0)) :
    walk (modStep m) n (red m (1,1))=red m (1,1) := by
  have h := coeff_rep m fuel n hn
  rw [hc] at h
  rw [walk_red]
  exact (h (1,1)).symm

theorem first_column_read {m : Int} {n fuel : Nat} {a b : Int}
    (hn : n<2^fuel) (hc : coeff m fuel n=(a,b)) :
    (walk (modStep m) n (red m (1,0))).1=a%m := by
  have h := coeff_rep m fuel n hn
  rw [hc] at h
  rw [walk_red]
  simpa [act,red] using congrArg Prod.fst (h (1,0)).symm

theorem height_read {m s : Int} {n fuel : Nat} {a b : Int}
    (hn : n<2^fuel) (hc : coeff m fuel n=(a,b)) :
    (height (orbit n)-s)%m=(70*((a+3*b)*(a+3*b))+4-s)%m := by
  have h := coeff_rep m fuel n hn
  rw [hc] at h
  have ht := congrArg Prod.fst (h (1,1)).symm
  simpa [height,act] using (residue_height (s:=s) ht)

end PellBinary3557

#print axioms PellBinary3557.matrix_return_of_coeff
#print axioms PellBinary3557.ordered_return_of_coeff
#print axioms PellBinary3557.height_read

#print axioms PellBinary3557.first_column_read
