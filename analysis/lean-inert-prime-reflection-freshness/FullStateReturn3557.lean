import FreshWitness3557

namespace FullStateReturn3557

open SplitReflection3557 FreshnessLock3557 FreshWitness3557 InertPrime3557

/-- An elementary pigeonhole principle preserving the order of the indices. -/
private theorem collision (n : Nat) (f : Nat → Nat) (bound : ∀ i, i≤n → f i<n) :
    ∃ i j, i<j ∧ j≤n ∧ f i=f j := by
  induction n generalizing f with
  | zero => have := bound 0 (by omega); omega
  | succ n ih =>
    let pivot := f (n+1)
    by_cases h : ∃ i, i≤n ∧ f i=pivot
    · obtain ⟨i,hi,he⟩ := h
      exact ⟨i,n+1,by omega,Nat.le_refl _,he⟩
    have hp : pivot<n+1 := bound (n+1) (Nat.le_refl _)
    let compress := fun i => if f i<pivot then f i else f i-1
    have reduced (i : Nat) (hi : i≤n) : compress i<n := by
      have hib := bound i (by omega)
      have hin : f i ≠ pivot := fun he => h ⟨i,hi,he⟩
      by_cases hc : f i<pivot
      · simp only [compress,if_pos hc]
        omega
      · have hlt : pivot<f i := by omega
        simp only [compress,if_neg hc]
        omega
    obtain ⟨i,j,hij,hj,he⟩ := ih compress reduced
    have hni : f i ≠ pivot := fun hi => h ⟨i,by omega,hi⟩
    have hnj : f j ≠ pivot := fun he => h ⟨j,hj,he⟩
    refine ⟨i,j,hij,by omega,?_⟩
    by_cases hi : f i<pivot <;> by_cases hj' : f j<pivot <;>
      simp only [compress,hi,hj',if_true,if_false] at he <;> omega

private theorem mul_reduce (a x m : Int) : (a*(x%m))%m=(a*x)%m := by
  rw [Int.mul_emod a (x%m) m, Int.emod_emod, ← Int.mul_emod]

private theorem inverse_on_reduced (m : Int) (p : Pair) :
    modBack m (red m p)=red m (back p) := by
  apply Prod.ext
  · change (4*(p.1%m)-3*(p.2%m))%m=(4*p.1-3*p.2)%m
    rw [Int.sub_emod (4*(p.1%m)) (3*(p.2%m)) m,
      mul_reduce,mul_reduce,← Int.sub_emod]
  · change (4*(p.2%m)-5*(p.1%m))%m=(4*p.2-5*p.1)%m
    rw [Int.sub_emod (4*(p.2%m)) (5*(p.1%m)) m,
      mul_reduce,mul_reduce,← Int.sub_emod]

private theorem cancel_red (m : Int) (i : Nat) (p q : Pair)
    (h : red m (walk step i p)=red m (walk step i q)) : red m p=red m q := by
  induction i with
  | zero => exact h
  | succ i ih =>
    apply ih
    have hc := congrArg (modBack m) h
    simpa only [walk, inverse_on_reduced, back_step] using hc

/-- The native step has a positive full-state return for every positive
    modulus, with a verified (non-minimal) search bound m². -/
theorem full_state_return (m : Int) (hm : 0<m) :
    ∃ h : Nat, h≤m.toNat*m.toNat ∧ Returns m h := by
  let M := m.toNat
  have hmCast : (M:Int)=m := Int.toNat_of_nonneg (by omega)
  have hM : 0<M := by omega
  let x (i : Nat) := ((orbit i).1%m).toNat
  let y (i : Nat) := ((orbit i).2%m).toNat
  let enc (i : Nat) := x i + M*y i
  have xc (i : Nat) : (x i:Int)=(orbit i).1%m :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have yc (i : Nat) : (y i:Int)=(orbit i).2%m :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have xb (i : Nat) : x i<M := by
    have hc : (x i:Int)<(M:Int) := by rw [xc,hmCast]; exact Int.emod_lt_of_pos _ hm
    exact_mod_cast hc
  have yb (i : Nat) : y i<M := by
    have hc : (y i:Int)<(M:Int) := by rw [yc,hmCast]; exact Int.emod_lt_of_pos _ hm
    exact_mod_cast hc
  have enc_bound (i : Nat) : enc i<M*M := by
    have hi : x i+M*y i<M*(y i+1) := by rw [Nat.mul_succ]; have := xb i; omega
    exact Nat.lt_of_lt_of_le hi (Nat.mul_le_mul_left _ (by have := yb i; omega))
  have enc_mod (i : Nat) : enc i%M=x i := by
    simp only [enc,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (xb i)]
  have enc_div (i : Nat) : enc i/M=y i := by
    change (x i + M*y i)/M=y i
    rw [Nat.add_mul_div_left _ _ hM,Nat.div_eq_of_lt (xb i),Nat.zero_add]
  obtain ⟨i,j,hij,hj,henc⟩ := collision (M*M) enc (fun i _ => enc_bound i)
  have hx : x i=x j := by rw [← enc_mod i,← enc_mod j,henc]
  have hy : y i=y j := by rw [← enc_div i,← enc_div j,henc]
  have horb : red m (orbit i)=red m (orbit j) := by
    apply Prod.ext
    · rw [red,red,← xc i,← xc j,hx]
    · rw [red,red,← yc i,← yc j,hy]
  let h := j-i
  have hsum : j=h+i := by omega
  have hre : red m (walk step i (1,1))=red m (walk step i (orbit h)) := by
    calc
      _ = red m (orbit j) := horb
      _ = _ := by rw [hsum,orbit,walk_add]; rfl
  have hbase := cancel_red m i (1,1) (orbit h) hre
  have hh : h≤M*M := Nat.le_trans (Nat.sub_le _ _) hj
  refine ⟨h,hh,by omega,?_⟩
  rw [walk_red]
  exact hbase.symm

theorem return_supply (m : Int) (hm : 0<m) :
    ∃ h : Nat, Returns m h := by
  obtain ⟨h,_,hr⟩ := full_state_return m hm
  exact ⟨h,hr⟩

/-- Closure with only the original arithmetic and progression hypotheses. -/
theorem fresh_from_original_square {s R : Int} {e k : Nat} (forbidden : List Nat)
    (h32 : 32<s) (hR : R*R=15*(s-4)*(s-32))
    (hs : s<height (orbit e)) (hk : 0<k) :
    ∃ i p n h : Nat, IsPrime p ∧ p%4=3 ∧ n%2=1 ∧ p∉forbidden ∧ 0<h ∧
      ∀ r : Nat, 0<height (orbit (e+k*(i+h*r)))-s ∧
        Depth (p:Int) n (height (orbit (e+k*(i+h*r)))-s) :=
  fresh_from_square forbidden h32 hR hs hk return_supply

theorem modulus_one : Returns 1 1 := ⟨by decide,by decide⟩

end FullStateReturn3557

#print axioms FullStateReturn3557.full_state_return
#print axioms FullStateReturn3557.return_supply
#print axioms FullStateReturn3557.fresh_from_original_square
#print axioms FullStateReturn3557.modulus_one
