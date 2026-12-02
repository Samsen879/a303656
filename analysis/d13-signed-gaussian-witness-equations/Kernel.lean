import GateTable

namespace D13Gate19

open RouteKernel

/-- The original height and square equalities at s = 1, in subtraction-free form. -/
structure Equations (F G N H sigma A u k T L M : Nat) : Prop where
  quotient : k * (F*u) = N
  height : T + 13*H*(F*u) = G*k
  leftSquare : L*L + T*T = sigma
  rightSquare : M*M + T*T = sigma + 52*A

/-- The descriptor is computed from the original equations by reducing modulo its modulus. -/
structure Coefficients (gate : Gate) (F invF G N H sigma A : Nat) : Prop where
  modulus : 1 < gate.prime
  inverseF : (F*invF) % gate.prime = 1
  inverseCoefficient : gate.invCoeff = (G*N*invF) % gate.prime
  linearCoefficient : gate.linearCoeff = (13*H*F) % gate.prime
  left : gate.leftConstant = sigma % gate.prime
  right : gate.rightConstant = (sigma+52*A) % gate.prime

/-- Subtract a residue without truncation by adding one modulus first. -/
theorem modular_difference {p x y z : Nat} (hp : 0 < p) (h : x + y = z) :
    (z % p + p - y % p) % p = x % p := by
  rw [← h, Nat.add_mod_eq_sub]
  have hy := Nat.mod_lt y hp
  by_cases hs : x % p + y % p < p
  · rw [if_pos hs, Nat.sub_zero]
    have he : x % p + y % p + p - y % p = x % p + p := by omega
    rw [he, Nat.add_mod_right, Nat.mod_mod]
  · rw [if_neg hs]
    have he : x % p + y % p - p + p - y % p = x % p := by omega
    rw [he, Nat.mod_mod]

private theorem mod_mul_unit {p x y : Nat} (hy : y % p = 1) :
    (x*y) % p = x % p := by
  rw [Nat.mul_mod, hy, Nat.mul_one, Nat.mod_mod]

private theorem square_mem {p n : Nat} (hp : 0 < p) :
    (n*n) % p ∈ (List.range p).map (fun v => v*v % p) :=
  List.mem_map.mpr ⟨n % p, List.mem_range.mpr (Nat.mod_lt n hp), (Nat.mul_mod n n p).symm⟩

/-- The exact D13 equalities imply acceptance whenever the descriptor has matching data
and an inverse entry for the input residue. -/
theorem accepts_of_equations {gate : Gate} {F invF G N H sigma A u k T L M invU : Nat}
    (hc : Coefficients gate F invF G N H sigma A)
    (hcheck : gate.checkInverses = true)
    (hentry : (u % gate.prime, invU) ∈ gate.entries)
    (he : Equations F G N H sigma A u k T L M) :
    u % gate.prime ∈ gate.residues := by
  let p := gate.prime
  have hp : 0 < p := Nat.lt_trans (by decide) hc.modulus
  have hall := List.all_eq_true.mp (Bool.and_eq_true_iff.mp hcheck).2
  have hinv : (u*invU) % p = 1 := by
    have hh : ((u % p)*invU) % p = 1 := beq_iff_eq.mp (hall _ hentry)
    rwa [Nat.mod_mul_mod] at hh
  have hleft : (gate.invCoeff*invU) % p = (G*k) % p := by
    rw [hc.inverseCoefficient]
    change (((G*N*invF) % p)*invU) % p = (G*k) % p
    rw [Nat.mod_mul_mod, ← he.quotient]
    have hprod : G*(k*(F*u))*invF*invU = (G*k*(F*invF))*(u*invU) := by ac_rfl
    rw [hprod, mod_mul_unit hinv, mod_mul_unit hc.inverseF]
  have hright : (gate.linearCoeff*(u % p)) % p = (13*H*(F*u)) % p := by
    rw [hc.linearCoefficient]
    change (((13*H*F) % p)*(u % p)) % p = (13*H*(F*u)) % p
    rw [Nat.mod_mul_mod, Nat.mul_mod_mod, Nat.mul_assoc (13*H) F u]
  have ht : ((gate.invCoeff*invU) % p + p - (gate.linearCoeff*(u % p)) % p) % p =
      T % p := by
    rw [hleft, hright]
    exact modular_difference hp he.height
  apply List.mem_map.mpr
  refine ⟨(u % p, invU), List.mem_filter.mpr ⟨hentry, ?_⟩, rfl⟩
  dsimp only
  rw [ht, Nat.mul_mod_mod, Nat.mod_mul_mod, hc.left, hc.right]
  exact Bool.and_eq_true_iff.mpr
    ⟨List.contains_iff_mem.mpr (by rw [modular_difference hp he.leftSquare]; exact square_mem hp),
     List.contains_iff_mem.mpr (by rw [modular_difference hp he.rightSquare]; exact square_mem hp)⟩

end D13Gate19
