import SignedStockWindow

namespace CommonStockRecovery

/-- A divisor of a unit against the other argument is still a unit. -/
private theorem gcd_one_of_right_dvd {a b c : Int}
    (h : Int.gcd a b = 1) (hc : c ∣ b) : Int.gcd a c = 1 := by
  apply Nat.dvd_one.mp
  rw [← h]
  exact Int.gcd_dvd_gcd_of_dvd_right a hc

private theorem gcd_one_of_left_dvd {a b c : Int}
    (h : Int.gcd a b = 1) (hc : c ∣ a) : Int.gcd c b = 1 := by
  apply Nat.dvd_one.mp
  rw [← h]
  exact Int.gcd_dvd_gcd_of_dvd_left b hc

/-- The full-product identity holds for any linear trace coefficient
which is a unit against the full product. -/
theorem trace_gcd_full {d t k : Int} (hd : d ≠ 0) (hk : Int.gcd k (d*t) = 1) :
    (Int.gcd ((t-k*d)*(t-k*d)) (d*t) : Int) =
      (Int.gcd d t : Int)*(Int.gcd d t : Int) := by
  let g : Int := (Int.gcd d t : Int)
  have hgN : 0 < Int.gcd d t := Int.gcd_pos_iff.mpr (Or.inl hd)
  have hg : 0 < g := Int.ofNat_lt.mpr hgN
  obtain ⟨a,ha⟩ := Int.gcd_dvd_left d t
  obtain ⟨b,hb⟩ := Int.gcd_dvd_right d t
  change d = g*a at ha
  change t = g*b at hb
  have hab : Int.gcd a b = 1 := by
    have h : (Int.gcd d t : Int) = g*(Int.gcd a b : Int) := by
      rw [ha,hb,Int.gcd_mul_left,Int.natCast_mul]
      rw [Int.natAbs_of_nonneg (Int.le_of_lt hg)]
    have hm : g*(Int.gcd a b : Int) = g*1 := h.symm.trans (Int.mul_one g).symm
    exact Int.ofNat_inj.mp (Int.eq_of_mul_eq_mul_left (Int.ne_of_gt hg) hm)
  have hbd : b ∣ d*t := ⟨d*g,by rw [hb]; ac_rfl⟩
  have hkb := gcd_one_of_right_dvd hk hbd
  have hka : Int.gcd b k = 1 := (Int.gcd_comm _ _).trans hkb
  have hba : Int.gcd b a = 1 := (Int.gcd_comm _ _).trans hab
  have hA : Int.gcd (b-k*a) a = 1 := by rwa [Int.gcd_sub_mul_right_left]
  have hB : Int.gcd (b-k*a) b = 1 := by
    rw [Int.gcd_comm,Int.gcd_sub_left_right_of_dvd (k*a) (Int.dvd_refl b)]
    exact (Int.gcd_mul_right_right_of_gcd_eq_one hka).trans hba
  have hAB : Int.gcd (b-k*a) (a*b) = 1 :=
    (Int.gcd_mul_right_right_of_gcd_eq_one hA).trans hB
  have hSq : Int.gcd ((b-k*a)*(b-k*a)) (a*b) = 1 := by
    simpa [Int.pow_succ] using (Int.gcd_pow_left_of_gcd_eq_one (k := 2) hAB)
  have htrace : t-k*d = g*(b-k*a) := by rw [ha,hb]; grind
  have hprod : d*t = (g*g)*(a*b) := by rw [ha,hb]; ac_rfl
  change (Int.gcd ((t-k*d)*(t-k*d)) (d*t) : Int) = g*g
  rw [htrace,hprod,show (g*(b-k*a))*(g*(b-k*a)) = (g*g)*((b-k*a)*(b-k*a)) by ac_rfl,
    Int.gcd_mul_left,hSq,Nat.mul_one,Int.natAbs_of_nonneg (Int.mul_nonneg (Int.le_of_lt hg) (Int.le_of_lt hg))]

/-- A unitary stock block holds the entire square of the part of g
supported on that block. This applies even when g also has support in N. -/
theorem unitary_gcd_square {g H N : Int} (hHN : Int.gcd H N = 1)
    (hg : g*g ∣ H*N) :
    (Int.gcd (g*g) H : Int) = (Int.gcd g H : Int)*(Int.gcd g H : Int) := by
  obtain ⟨a,b,ha,hb,hab⟩ :=
    Int.dvd_mul.mp (Int.dvd_trans (Int.dvd_mul_right g g) hg)
  have hba := gcd_one_of_right_dvd hHN hb
  have hbb : Int.gcd (b*b) H = 1 := by
    simpa [Int.pow_succ] using (Int.gcd_pow_left_of_gcd_eq_one (k := 2)
      ((Int.gcd_comm _ _).trans hba))
  have han := gcd_one_of_left_dvd hHN ha
  have haa : Int.gcd (a*a) N = 1 := by
    simpa [Int.pow_succ] using (Int.gcd_pow_left_of_gcd_eq_one (k := 2) han)
  have hdiv : a*a ∣ H*N :=
    Int.dvd_trans (Int.mul_dvd_mul ⟨b,hab.symm⟩ ⟨b,hab.symm⟩) hg
  have hs : a*a ∣ H := by
    have hh := Int.dvd_mul_gcd_iff_dvd_mul.mpr hdiv
    rwa [haa,Int.natCast_one,Int.mul_one] at hh
  rw [← hab,show (a*b)*(a*b) = (a*a)*(b*b) by ac_rfl,
    Int.gcd_mul_left_left_of_gcd_eq_one hbb,
    Int.gcd_eq_natAbs_left_iff_dvd.mpr hs,
    Int.gcd_mul_left_left_of_gcd_eq_one ((Int.gcd_comm _ _).trans hba),
    Int.gcd_eq_natAbs_left_iff_dvd.mpr ha,Int.natAbs_mul,Int.natCast_mul]

def commonStock (d t H : Int) : Int := Int.gcd (Int.gcd d t : Int) H

/-- The nonunitary guard, proved directly from exact input and unitary stock.
Neither a list of prime factors nor a coprime raw factor split is assumed. -/
theorem trace_gcd_stock {d t H N k : Int} (hd : d ≠ 0) (hH : 0 < H)
    (hdt : d*t = H*N) (hHN : Int.gcd H N = 1) (hk : Int.gcd k (d*t) = 1) :
    (Int.gcd ((t-k*d)*(t-k*d)) H : Int) = commonStock d t H * commonStock d t H := by
  let T := t-k*d
  let g : Int := (Int.gcd d t : Int)
  have hG : (Int.gcd (T*T) (d*t) : Int) = g*g := trace_gcd_full hd hk
  have hgs : g*g ∣ H*N := by rw [← hdt,← hG]; exact Int.gcd_dvd_right _ _
  have hHS : (Int.gcd (d*t) H : Int) = H := by rw [hdt,Int.gcd_mul_right_left,Int.natAbs_of_nonneg (Int.le_of_lt hH)]
  change (Int.gcd (T*T) H : Int) = commonStock d t H * commonStock d t H
  calc
    (Int.gcd (T*T) H : Int) = Int.gcd (T*T) (Int.gcd (d*t) H : Int) := by rw [hHS]
    _ = Int.gcd (Int.gcd (T*T) (d*t) : Int) H := by rw [Int.gcd_assoc]
    _ = Int.gcd (g*g) H := by rw [hG]
    _ = commonStock d t H * commonStock d t H := unitary_gcd_square hHN hgs

/-- Only a unit on the stock block is needed. CRT changes the coefficient
off the stock so that the full-product lemma applies, while keeping the stock gcd. -/
theorem trace_gcd_stock_of_stock_unit {d t H N k : Int} (hd : d ≠ 0) (hH : 0 < H)
    (hdt : d*t = H*N) (hHN : Int.gcd H N = 1) (hk : Int.gcd k H = 1) :
    (Int.gcd ((t-k*d)*(t-k*d)) H : Int) = commonStock d t H * commonStock d t H := by
  obtain ⟨k₁,hkh,hkn⟩ := (ClippedCRT.compatible_iff k 1 H N).mpr (by
    rw [hHN,Int.natCast_one]
    exact Int.one_dvd _)
  have hgH : Int.gcd k₁ H = 1 := by
    obtain ⟨j,hj⟩ := hkh
    rw [show k₁ = H*j+k by omega,Int.gcd_mul_left_add_left]
    exact hk
  have hgN : Int.gcd k₁ N = 1 := by
    obtain ⟨j,hj⟩ := hkn
    rw [show k₁ = N*j+1 by omega,Int.gcd_mul_left_add_left]
    simp
  have hgs : Int.gcd k₁ (d*t) = 1 := by
    rw [hdt,Int.gcd_mul_right_right_of_gcd_eq_one hgH,hgN]
  let u := t-k*d
  let v := t-k₁*d
  have he : H ∣ (v*v)-(u*u) := by
    have hdiff : H ∣ v-u := by
      rw [show v-u = -(k₁-k)*d by dsimp [v,u]; grind]
      exact Int.dvd_mul_of_dvd_left (Int.dvd_neg.mpr hkh)
    rw [show v*v-u*u = (v-u)*(v+u) by grind]
    exact Int.dvd_mul_of_dvd_left hdiff
  have heq := Int.gcd_sub_right_left_of_dvd (v*v) he
  rw [show v*v-(v*v-u*u) = u*u by omega] at heq
  change (Int.gcd (u*u) H : Int) = _
  rw [heq]
  exact trace_gcd_stock hd hH hdt hHN hgs

theorem support_guard {d t H a : Int} :
    a ∣ commonStock d t H ↔ a ∣ d ∧ a ∣ t ∧ a ∣ H := by
  simp only [commonStock,Int.dvd_coe_gcd_iff,and_assoc]

/-- All exact valuation cuts, including exponent zero, expressed by powers
so the theorem has no dependence on a valuation API or on primality. -/
theorem power_guard {p T H c : Int} (h : (Int.gcd (T*T) H : Int) = c*c) (e : Nat) :
    p^e ∣ c ↔ p^e ∣ T ∧ p^(e+e) ∣ H := by
  have sq (x y : Int) : x*x ∣ y*y ↔ x ∣ y := by
    simpa [Int.pow_succ] using (Int.pow_dvd_pow_iff (a := x) (b := y) (by decide : 2 ≠ 0))
  calc
    p^e ∣ c ↔ p^e*p^e ∣ c*c := (sq _ _).symm
    _ ↔ p^e ∣ T ∧ p^(e+e) ∣ H := by rw [← h,Int.dvd_coe_gcd_iff,sq,Int.pow_add]

theorem peel_from_guard {d t H k : Int} (hH : 0 < H)
    (h : (Int.gcd ((t-k*d)*(t-k*d)) H : Int) =
      commonStock d t H * commonStock d t H) :
    let c := commonStock d t H
    0 < c ∧ ∃ d₁ t₁ H₁ : Int, d = c*d₁ ∧ t = c*t₁ ∧ H = (c*c)*H₁ ∧
      t-k*d = c*(t₁-k*d₁) ∧ Int.gcd (t₁-k*d₁) H₁ = 1 := by
  let c := commonStock d t H
  have hc : 0 < c := Int.ofNat_lt.mpr (Int.gcd_pos_iff.mpr (Or.inr (Int.ne_of_gt hH)))
  have hh : c*c ∣ H := by
    rw [← h]
    exact Int.gcd_dvd_right _ _
  obtain ⟨d₁,hd⟩ := (support_guard.mp (Int.dvd_refl c)).1
  obtain ⟨t₁,ht⟩ := (support_guard.mp (Int.dvd_refl c)).2.1
  obtain ⟨H₁,hH₁⟩ := hh
  have hT : t-k*d = c*(t₁-k*d₁) := by rw [hd,ht]; grind
  have hpos := Int.mul_pos hc hc
  change (Int.gcd ((t-k*d)*(t-k*d)) H : Int) = c*c at h
  rw [hT,hH₁,show (c*(t₁-k*d₁))*(c*(t₁-k*d₁)) = (c*c)*((t₁-k*d₁)*(t₁-k*d₁)) by ac_rfl,
    Int.gcd_mul_left,Int.natCast_mul,Int.natAbs_of_nonneg (Int.le_of_lt hpos)] at h
  have hsq : Int.gcd ((t₁-k*d₁)*(t₁-k*d₁)) H₁ = 1 :=
    Int.ofNat_inj.mp (Int.eq_of_mul_eq_mul_left (Int.ne_of_gt hpos)
      (h.trans (Int.mul_one (c*c)).symm))
  refine ⟨hc,d₁,t₁,H₁,hd,ht,hH₁,hT,Nat.dvd_one.mp ?_⟩
  rw [← hsq]
  exact Int.gcd_dvd_gcd_mul_right_left _ _ _

/-- Supply two modular residual precisions and the genuine strict error
bound to the previous checker. The received point determines positive
S-side factors, and their common-stock square is forced by the trace. -/
theorem bounded_recovery {P Q T V S W H N : Int}
    (hP : P ∣ SignedStockWindow.residual T V S)
    (hQ : Q ∣ SignedStockWindow.residual T V S)
    (hLow : -W ≤ SignedStockWindow.residual T V S)
    (hHigh : SignedStockWindow.residual T V S ≤ W) (hW : W < (Int.lcm P Q : Int))
    (hT : 0 < T) (hV : T < V) (h26 : 26 ∣ V-T) (h2 : 2 ∣ V+T)
    (hH : 0 < H) (hS : S = H*N) (hHN : Int.gcd H N = 1) (h13 : Int.gcd 13 H = 1) :
    ∃ d t : Int, 0 < d ∧ 0 < t ∧ T = t-13*d ∧ V = t+13*d ∧ d*t = S ∧
      (Int.gcd (T*T) H : Int) = commonStock d t H * commonStock d t H := by
  have he := SignedStockWindow.residual_zero hP hQ hLow hHigh hW
  obtain ⟨d,t,hd,ht,hTd,hVd,hdt⟩ := SignedStockWindow.reconstruct_S hT hV h26 h2 he
  refine ⟨d,t,hd,ht,hTd,hVd,hdt,?_⟩
  rw [hTd]
  exact trace_gcd_stock_of_stock_unit (Int.ne_of_gt hd) hH (hdt.trans hS) hHN h13

/-- Check a proposed peel using normalized residual data. On success the
exact raw factors force the same common-stock peel as the proposed scale. -/
theorem bounded_stock_lift {P Q T V S₁ W H H₁ N c : Int}
    (hP : P ∣ SignedStockWindow.residual T V S₁)
    (hQ : Q ∣ SignedStockWindow.residual T V S₁)
    (hLow : -W ≤ SignedStockWindow.residual T V S₁)
    (hHigh : SignedStockWindow.residual T V S₁ ≤ W) (hW : W < (Int.lcm P Q : Int))
    (hT : 0 < T) (hV : T < V) (h26 : 26 ∣ V-T) (h2 : 2 ∣ V+T)
    (hc : 0 < c) (hH : 0 < H) (hscale : H = (c*c)*H₁)
    (hS : (c*c)*S₁ = H*N) (hHN : Int.gcd H N = 1)
    (h13 : Int.gcd 13 H = 1) (hunit : Int.gcd T H₁ = 1) :
    ∃ d t : Int, 0 < d ∧ 0 < t ∧ c*T = t-13*d ∧ c*V = t+13*d ∧
      d*t = H*N ∧ commonStock d t H = c := by
  have he := SignedStockWindow.residual_zero hP hQ hLow hHigh hW
  obtain ⟨d₁,t₁,hd₁,ht₁,hTd,hVd,hdt⟩ := SignedStockWindow.reconstruct_S hT hV h26 h2 he
  have hp := SignedStockWindow.peel_form (d := c*d₁) (t := c*t₁) rfl rfl
  have hpS := hp.1.trans (congrArg ((c*c)* ·) hdt) |>.trans hS
  have hpT : c*T = c*t₁-13*(c*d₁) := by rw [hTd,← hp.2.1]
  have hpV : c*V = c*t₁+13*(c*d₁) := by rw [hVd,← hp.2.2]
  have hraw := trace_gcd_stock_of_stock_unit (Int.ne_of_gt (Int.mul_pos hc hd₁)) hH hpS hHN h13
  have hg : (Int.gcd ((c*T)*(c*T)) H : Int) = c*c :=
    SignedStockWindow.peeled_trace_gcd hc rfl hscale hunit
  rw [hpT,hraw] at hg
  refine ⟨c*d₁,c*t₁,Int.mul_pos hc hd₁,Int.mul_pos hc ht₁,hpT,hpV,hpS,?_⟩
  have hcn : 0 ≤ commonStock (c*d₁) (c*t₁) H := Int.natCast_nonneg _
  apply Int.dvd_antisymm hcn (Int.le_of_lt hc)
  · apply (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
    simp [Int.pow_succ,hg]
  · apply (Int.pow_dvd_pow_iff (by decide : 2 ≠ 0)).mp
    simp [Int.pow_succ,hg]

end CommonStockRecovery

#print axioms CommonStockRecovery.trace_gcd_full
#print axioms CommonStockRecovery.unitary_gcd_square
#print axioms CommonStockRecovery.trace_gcd_stock
#print axioms CommonStockRecovery.support_guard
#print axioms CommonStockRecovery.power_guard
#print axioms CommonStockRecovery.bounded_recovery
#print axioms CommonStockRecovery.peel_from_guard
#print axioms CommonStockRecovery.bounded_stock_lift
#print axioms CommonStockRecovery.trace_gcd_stock_of_stock_unit
