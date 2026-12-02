import StockCover

namespace RouteKernel

structure Gate where
  prime : Nat
  invCoeff : Nat
  linearCoeff : Nat
  leftConstant : Nat
  rightConstant : Nat
  inverses : List Nat

def Gate.entries (g : Gate) : List (Nat × Nat) :=
  (List.range' 1 (g.prime - 1)).zip g.inverses

def Gate.checkInverses (g : Gate) : Bool :=
  (g.inverses.length == g.prime - 1) &&
    g.entries.all (fun (u, inv) => (u * inv) % g.prime == 1)

def Gate.residues (g : Gate) : List Nat :=
  let p := g.prime
  let squares := (List.range p).map fun v => v*v % p
  (g.entries.filter fun (u, inv) =>
    let t := (g.invCoeff * inv % p + p - g.linearCoeff * u % p) % p
    let sq := t*t % p
    squares.contains ((g.leftConstant + p - sq) % p) &&
      squares.contains ((g.rightConstant + p - sq) % p)).map Prod.fst

structure Route where
  edge : List Nat
  modulus : Nat
  floor : Nat
  deriving Repr, DecidableEq

/-- First possible value at least the threshold congruent to 1 modulo the supplied order. -/
def orderFloor (threshold order : Nat) : Nat :=
  1 + order * ((threshold + order - 2) / order)

def pairRoutes (threshold : Nat) : List (Nat × Nat) → List Route
  | [] => []
  | i :: rest =>
    ((i :: rest).map fun j =>
      ⟨[i.1, j.1], Nat.gcd i.2 j.2, orderFloor threshold i.2 * orderFloor threshold j.2⟩)
      ++ pairRoutes threshold rest

def routes (threshold : Nat) (stockOrders : List (Nat × Nat)) : List Route :=
  (stockOrders.map fun (i, m) => ⟨[i], m, orderFloor threshold m⟩) ++
    pairRoutes threshold stockOrders

def gatesAt (gates : List (Nat × List Nat)) (a b x : Nat) : Bool :=
  gates.all fun (m, residues) => residues.contains ((a + b*x) % m)

def routeAt (route : Route) (a b x : Nat) : Bool :=
  (a + b*x) % route.modulus == 1 % route.modulus

def compatibleLanes (period a b : Nat) (gates : List (Nat × List Nat)) (route : Route) : List Nat :=
  (List.range period).filter fun x => gatesAt gates a b x && routeAt route a b x

def incidence (period a b : Nat) (gates : List (Nat × List Nat)) (rules : List Route) :
    List (List Nat) :=
  rules.map (compatibleLanes period a b gates)

def checkIncidence (period a b : Nat) (gates : List (Nat × List Nat)) (rules : List Route)
    (submitted : List (List Nat)) : Bool :=
  decide (incidence period a b gates rules = submitted)

theorem checkIncidence_iff (period a b : Nat) (gates : List (Nat × List Nat)) (rules : List Route)
    (submitted : List (List Nat)) :
    checkIncidence period a b gates rules submitted = true ↔
      incidence period a b gates rules = submitted := by
  simp [checkIncidence]

def projectEdges (rules : List Route) (rows : List (List Nat)) : List (List Nat) :=
  ((rules.zip rows).filter fun row => ! row.2.isEmpty).map fun row => row.1.edge

def laneUnion (period : Nat) (rows : List (List Nat)) : List Nat :=
  (List.range period).filter fun x => rows.any (fun row => row.contains x)

theorem affine_mod_period (a b period x m : Nat) (h : m ∣ b * period) :
    (a + b*x) % m = (a + b*(x % period)) % m := by
  obtain ⟨k, hk⟩ := h
  have hSplit : a + b*x = a + b*(x % period) + m*(k*(x/period)) := by
    calc
      a + b*x = a + b*(x % period + period*(x/period)) := by rw [Nat.mod_add_div]
      _ = a + b*(x % period) + m*(k*(x/period)) := by
        rw [Nat.mul_add, ← Nat.add_assoc, ← Nat.mul_assoc b period, hk, Nat.mul_assoc]
  rw [hSplit, Nat.add_mul_mod_self_left]

/-- Replacing any matching index by its finite representative preserves every listed read. -/
theorem index_projects (period a b x : Nat) (gates : List (Nat × List Nat)) (rule : Route)
    (hPos : 0 < period) (hGateMod : ∀ g ∈ gates, g.1 ∣ b*period)
    (hRuleMod : rule.modulus ∣ b*period)
    (hGate : gatesAt gates a b x = true) (hRule : routeAt rule a b x = true) :
    x % period ∈ compatibleLanes period a b gates rule := by
  apply List.mem_filter.mpr
  refine ⟨List.mem_range.mpr (Nat.mod_lt _ hPos), Bool.and_eq_true_iff.mpr ⟨?_, ?_⟩⟩
  · apply List.all_eq_true.mpr
    intro row hRow
    change row.2.contains ((a+b*(x%period)) % row.1) = true
    rw [← affine_mod_period a b period x row.1 (hGateMod row hRow)]
    exact List.all_eq_true.mp hGate row hRow
  · unfold routeAt at hRule ⊢
    rwa [← affine_mod_period a b period x rule.modulus hRuleMod]

end RouteKernel
