import PrimeSupport

namespace PrimewiseOrder

open ReceiptFold

private theorem prime_mod_cancel {p a b c : Nat} (hp : IsPrime p) (ha : ¬p∣a)
    (he : (a*b)%p = (a*c)%p) : b%p = c%p := by
  have ordered {x y : Nat} (hxy : y ≤ x) (h : (a*x)%p = (a*y)%p) : x%p = y%p := by
    have hn : p∣a*(x-y) := by
      rw [Nat.mul_sub_left_distrib]
      exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq h)
    have hd := (prime_divides_mul hp hn).resolve_left ha
    calc
      x%p = ((x-y)+y)%p := by rw [Nat.sub_add_cancel hxy]
      _ = y%p := by
        rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hd, Nat.zero_add, Nat.mod_mod]
  rcases Nat.le_total c b with h | h
  · exact ordered h he
  · exact (ordered h he.symm).symm

private theorem nodup_map_on {xs : List Nat} (f : Nat → Nat) (hN : xs.Nodup)
    (hInj : ∀ a∈xs, ∀ b∈xs, f a=f b → a=b) : (xs.map f).Nodup := by
  induction xs with
  | nil => simp
  | cons a tail ih =>
    have hN' := List.nodup_cons.mp hN
    apply List.nodup_cons.mpr
    refine ⟨?_, ih hN'.2 (by
      intro x hx y hy he
      exact hInj x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy) he)⟩
    intro h
    obtain ⟨x,hx,he⟩ := List.mem_map.mp h
    have hEq := hInj x (List.mem_cons_of_mem _ hx) a List.mem_cons_self he
    exact hN'.1 (hEq ▸ hx)

private theorem perm_of_nodup_subset_length {xs ys : List Nat}
    (hX : xs.Nodup) (hY : ys.Nodup) (hSub : ∀ x∈xs, x∈ys)
    (hLen : xs.length=ys.length) : xs.Perm ys := by
  induction xs generalizing ys with
  | nil =>
    have hy : ys.length = 0 := hLen.symm
    rw [List.eq_nil_of_length_eq_zero hy]
  | cons a tail ih =>
    have hN := List.nodup_cons.mp hX
    have ha := hSub a List.mem_cons_self
    have hPos := List.length_pos_of_mem ha
    apply List.cons_perm_iff_perm_erase.mpr
    refine ⟨ha,ih hN.2 (hY.erase a) ?_ ?_⟩
    · intro x hx
      have hNe : x ≠ a := fun e => hN.1 (e ▸ hx)
      exact (List.mem_erase_of_ne hNe).mpr (hSub x (List.mem_cons_of_mem _ hx))
    · rw [List.length_erase_of_mem ha]
      simp only [List.length_cons] at hLen
      omega

private theorem product_of_perm {xs ys : List Nat} (h : xs.Perm ys) :
    exactProduct xs = exactProduct ys := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp only [exactProduct, ih]
  | swap x y tail =>
    simp only [exactProduct]
    ac_rfl
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

private theorem product_times_mod (a p : Nat) (xs : List Nat) :
    exactProduct (xs.map (fun x => (a*x)%p)) %p =
      (a^xs.length*exactProduct xs)%p := by
  induction xs with
  | nil => rfl
  | cons x tail ih =>
    simp only [List.map_cons, exactProduct, List.length_cons]
    calc
      (a*x%p * exactProduct (tail.map (fun x => a*x%p)))%p =
          (a*x * (exactProduct (tail.map (fun x => a*x%p))%p))%p := by
        rw [Nat.mod_mul_mod,Nat.mul_mod_mod]
      _ = (a*x * (a^tail.length*exactProduct tail))%p := by
        rw [ih,Nat.mul_mod_mod]
      _ = (a^(tail.length+1)*(x*exactProduct tail))%p := by
        rw [Nat.pow_succ]
        congr 1
        ac_rfl

private theorem prime_dvd_product_factor {p : Nat} (hp : IsPrime p) {xs : List Nat}
    (h : p∣exactProduct xs) : ∃ x∈xs, p∣x := by
  induction xs with
  | nil =>
    have ht := Nat.dvd_one.mp h
    have hp' := hp.1
    omega
  | cons a tail ih =>
    rcases prime_divides_mul hp h with ha | ht
    · exact ⟨a,List.mem_cons_self,ha⟩
    · obtain ⟨x,hx,hd⟩ := ih ht
      exact ⟨x,List.mem_cons_of_mem _ hx,hd⟩

/-- Fermat proved by multiplying the permuted nonzero residue list. -/
theorem fermat_from_prime {a p : Nat} (hp : IsPrime p) (ha : ¬p∣a) :
    a^(p-1)%p=1 := by
  let xs := List.range' 1 (p-1)
  let f := fun x => a*x%p
  have hp' := hp.1
  have hPos : 0 < p := by omega
  have hRange {x : Nat} (hx : x∈xs) : 0 < x ∧ x < p := by
    have h := List.mem_range'_1.mp hx
    omega
  have hInj : ∀ x∈xs, ∀ y∈xs, f x=f y → x=y := by
    intro x hx y hy he
    have h := prime_mod_cancel hp ha he
    rwa [Nat.mod_eq_of_lt (hRange hx).2, Nat.mod_eq_of_lt (hRange hy).2] at h
  have hSub : ∀ y∈xs.map f, y∈xs := by
    intro y hy
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hy
    have hNZ : f x ≠ 0 := by
      intro hz
      have hd := (prime_divides_mul hp (Nat.dvd_of_mod_eq_zero hz)).resolve_left ha
      have h := Nat.le_of_dvd (hRange hx).1 hd
      have hLt := (hRange hx).2
      omega
    have hLt : f x < p := Nat.mod_lt _ hPos
    exact List.mem_range'_1.mpr ⟨by omega, by omega⟩
  have hN : xs.Nodup := List.nodup_range'
  have hPerm := perm_of_nodup_subset_length (nodup_map_on f hN hInj) hN hSub (List.length_map f)
  have hNot : ¬ p∣exactProduct xs := by
    intro hd
    obtain ⟨x,hx,hxd⟩ := prime_dvd_product_factor hp hd
    have he := Nat.le_of_dvd (hRange hx).1 hxd
    have hlt := (hRange hx).2
    omega
  have hPow := product_times_mod a p xs
  change exactProduct (xs.map f)%p = _ at hPow
  rw [product_of_perm hPerm] at hPow
  have hLen : xs.length=p-1 := List.length_range'
  have hc : (exactProduct xs * a^(p-1))%p = (exactProduct xs * 1)%p := by
    rw [Nat.mul_comm (exactProduct xs) _,Nat.mul_one,←hLen,←hPow]
  exact (prime_mod_cancel hp hNot hc).trans (Nat.mod_eq_of_lt hp')

end PrimewiseOrder
