import RouteKernel
import PrimeSupport

namespace D13FactorRoute

open RouteKernel PrimewiseOrder ReceiptFold

def LargePrimeFactors (u bound : Nat) : Prop :=
  ∀ p, IsPrime p → p∣u → bound ≤ p

/-- The strict cube cut counts repeated prime factors as separate factors. -/
theorem at_most_two_primes {u bound : Nat} (hPos : 1 < u)
    (hCube : u < bound*bound*bound) (large : LargePrimeFactors u bound) :
    IsPrime u ∨ ∃ p q, IsPrime p ∧ IsPrime q ∧ u=p*q := by
  obtain ⟨p,hp,v,hv⟩ := prime_factor_exists u hPos
  by_cases hvOne : v=1
  · left
    rw [hv,hvOne,Nat.mul_one]
    exact hp
  have hvPos : 1 < v := by
    by_cases hz : v=0
    · rw [hz,Nat.mul_zero] at hv
      omega
    · omega
  obtain ⟨q,hq,w,hw⟩ := prime_factor_exists v hvPos
  by_cases hwOne : w=1
  · exact Or.inr ⟨p,q,hp,hq,by rw [hv,hw,hwOne,Nat.mul_one]⟩
  have hwPos : 1 < w := by
    by_cases hz : w=0
    · rw [hz,Nat.mul_zero] at hw
      omega
    · omega
  obtain ⟨r,hr,t,ht⟩ := prime_factor_exists w hwPos
  have hTriple : p*q*r∣u := ⟨t, by rw [hv,hw,ht]; ac_rfl⟩
  have hP : p∣u := ⟨v,hv⟩
  have hQ : q∣u := ⟨p*w, by rw [hv,hw]; ac_rfl⟩
  have hR : r∣u := ⟨p*q*t, by rw [hv,hw,ht]; ac_rfl⟩
  have hLe := Nat.mul_le_mul (Nat.mul_le_mul (large p hp hP) (large q hq hQ)) (large r hr hR)
  have hU := Nat.le_of_dvd (by omega : 0 < u) hTriple
  omega

theorem prime_divides_list_factor {p : Nat} (hp : IsPrime p) {xs : List Nat}
    (h : p∣exactProduct xs) : ∃ y ∈ xs, p∣y := by
  induction xs with
  | nil =>
    have := Nat.dvd_one.mp h
    have := hp.1
    omega
  | cons y ys ih =>
    rcases prime_divides_mul hp h with hy | hs
    · exact ⟨y,List.mem_cons_self,hy⟩
    · obtain ⟨z,hz,hDiv⟩ := ih hs
      exact ⟨z,List.mem_cons_of_mem _ hz,hDiv⟩

theorem orderFloor_le_of_residue {bound m p : Nat} (hm : 1 < m)
    (hb : bound ≤ p) (hMod : p%m = 1%m) :
    orderFloor bound m ≤ p := by
  have hRep := Nat.mod_add_div p m
  rw [hMod,Nat.mod_eq_of_lt hm] at hRep
  have hlt : bound+m-2 < m*(p/m+1) := by
    rw [Nat.mul_add,Nat.mul_one]
    omega
  have hDiv : (bound+m-2)/m < p/m+1 :=
    (Nat.div_lt_iff_lt_mul (by omega : 0 < m)).mpr (by rwa [Nat.mul_comm (p/m+1) m])
  unfold orderFloor
  rw [← hRep]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (by omega)) _

theorem product_residue_at_gcd {p q m n : Nat} (hp : p%m = 1%m) (hq : q%n = 1%n) :
    (p*q)%(m.gcd n) = 1%(m.gcd n) := by
  let g := m.gcd n
  have hm : g∣m := Nat.gcd_dvd_left m n
  have hn : g∣n := Nat.gcd_dvd_right m n
  have hp' : p%g=1%g := by
    rw [← Nat.mod_mod_of_dvd p hm, hp, Nat.mod_mod_of_dvd 1 hm]
  have hq' : q%g=1%g := by
    rw [← Nat.mod_mod_of_dvd q hn, hq, Nat.mod_mod_of_dvd 1 hn]
  change (p*q)%g = 1%g
  rw [Nat.mul_mod p q,hp',hq',← Nat.mul_mod 1 1,Nat.one_mul]

def pairEntry (bound : Nat) (i j : Nat × Nat) : Route :=
  ⟨[i.1,j.1],i.2.gcd j.2,orderFloor bound i.2 * orderFloor bound j.2⟩

/-- The original ordered list encodes unordered pairs with repetition. -/
theorem pair_entry_mem_either {bound : Nat} {orders : List (Nat × Nat)} {i j : Nat × Nat}
    (hi : i∈orders) (hj : j∈orders) :
    pairEntry bound i j ∈ pairRoutes bound orders ∨
      pairEntry bound j i ∈ pairRoutes bound orders := by
  induction orders with
  | nil => cases hi
  | cons a rest ih =>
    rcases List.mem_cons.mp hi with h | hi'
    · subst i
      exact Or.inl (List.mem_append.mpr (Or.inl
        (List.mem_map_of_mem (f := pairEntry bound a) hj)))
    · rcases List.mem_cons.mp hj with h | hj'
      · subst j
        exact Or.inr (List.mem_append.mpr (Or.inl
          (List.mem_map_of_mem (f := pairEntry bound a) hi)))
      · rcases ih hi' hj' with h | h
        · exact Or.inl (List.mem_append.mpr (Or.inr h))
        · exact Or.inr (List.mem_append.mpr (Or.inr h))

theorem mem_eq_of_label_eq {X : Type} (label : X → Nat) {xs : List X} {a b : X}
    (h : (xs.map label).Nodup) (ha : a∈xs) (hb : b∈xs) (he : label a=label b) :
    a=b := by
  induction xs with
  | nil => cases ha
  | cons x xs ih =>
    have hh := List.nodup_cons.mp h
    rcases List.mem_cons.mp ha with hA | hA <;>
      rcases List.mem_cons.mp hb with hB | hB
    · exact hA.trans hB.symm
    · subst a
      exact False.elim (hh.1 (he.symm ▸ List.mem_map_of_mem hB))
    · subst b
      exact False.elim (hh.1 (he ▸ List.mem_map_of_mem hA))
    · exact ih hh.2 hA hB

end D13FactorRoute
