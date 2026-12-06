import ScopeEntry

namespace HighOnePrime

/-- Primality expressed through positive natural divisors, requiring only Std. -/
def Prime (p : Nat) : Prop :=
  1 < p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

theorem prime_factor {n : Nat} (hn : 1 < n) : ∃ p, Prime p ∧ p ∣ n := by
  classical
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ d, d ∣ n ∧ 1 < d ∧ d < n
    · obtain ⟨d, hd, hd1, hdn⟩ := h
      obtain ⟨p, hp, hpd⟩ := ih d hdn hd1
      exact ⟨p, hp, Nat.dvd_trans hpd hd⟩
    · refine ⟨n, ⟨hn, ?_⟩, Nat.dvd_refl _⟩
      intro d hd
      have hpos := Nat.pos_of_dvd_of_pos hd (by omega : 0 < n)
      have hle := Nat.le_of_dvd (by omega : 0 < n) hd
      by_cases heq : d = 1 ∨ d = n
      · exact heq
      · exact False.elim (h ⟨d, hd, by omega, by omega⟩)

theorem prime_below_square_floor {p R B : Nat} (hR : p ∣ R) (hp : 1 < p)
    (hTop : p < B*B) (hFloor : ∀ t, Prime t → t ∣ R → B ≤ t) : Prime p := by
  refine ⟨hp, ?_⟩
  intro a ha
  by_cases h : a = 1 ∨ a = p
  · exact h
  · have hpos := Nat.pos_of_dvd_of_pos ha (by omega : 0 < p)
    have hle := Nat.le_of_dvd (by omega : 0 < p) ha
    obtain ⟨b, hb⟩ := ha
    have hb1 : 1 < b := by
      by_cases hzero : b = 0
      · simp [hzero] at hb
        omega
      by_cases hone : b = 1
      · simp [hone] at hb
        omega
      omega
    have haR : a ∣ R := Nat.dvd_trans ⟨b, hb⟩ hR
    have hbR : b ∣ R := Nat.dvd_trans ⟨a, hb.trans (Nat.mul_comm _ _)⟩ hR
    obtain ⟨q, hq, hqa⟩ := prime_factor (by omega : 1 < a)
    obtain ⟨r, hr, hrb⟩ := prime_factor hb1
    have hBa := Nat.le_trans (hFloor q hq (Nat.dvd_trans hqa haR)) (Nat.le_of_dvd hpos hqa)
    have hBb := Nat.le_trans (hFloor r hr (Nat.dvd_trans hrb hbR))
      (Nat.le_of_dvd (by omega : 0 < b) hrb)
    have hprod := Nat.mul_le_mul hBa hBb
    omega

structure Block where
  label : Nat
  value : Nat
  order : Nat

def product : List Block → Nat
  | [] => 1
  | b :: bs => b.value * product bs

theorem prime_owner {p : Nat} {bs : List Block} (hp : Prime p) (hd : p ∣ product bs) :
    ∃ b ∈ bs, p ∣ b.value := by
  induction bs with
  | nil =>
    have := Nat.dvd_one.mp hd
    have := hp.1
    omega
  | cons b bs ih =>
    obtain ⟨d, t, hdb, hts, heq⟩ := Nat.dvd_mul.mp
      (show p ∣ b.value * product bs from hd)
    rcases hp.2 d (heq ▸ Nat.dvd_mul_right d t) with h | h
    · have ht : t = p := by simpa [h] using heq
      obtain ⟨c, hc, hpc⟩ := ih (ht ▸ hts)
      exact ⟨c, List.mem_cons_of_mem _ hc, hpc⟩
    · exact ⟨b, List.mem_cons_self, h ▸ hdb⟩

theorem owners_equal {p : Nat} {a b : Block} (hp : Prime p)
    (ha : p ∣ a.value) (hb : p ∣ b.value)
    (hSep : a ≠ b → a.value.Coprime b.value) : a = b := by
  by_cases h : a = b
  · exact h
  have hG := Nat.dvd_gcd ha hb
  rw [show a.value.gcd b.value = 1 from hSep h] at hG
  have := Nat.dvd_one.mp hG
  have := hp.1
  omega

structure Source where
  F : Nat
  P : Nat
  C : Nat
  B : Nat
  blocks : List Block
  lowE : Nat
  highE : Nat
  lowK : Nat
  highK : Nat
  H : Nat
  g : Nat
  sigma : Int
  A : Int

def Source.R (c : Source) : Nat := product c.blocks
def Source.N (c : Source) : Nat := c.F*(c.P*c.R)*c.C
def Source.cutoff (c : Source) : Nat := c.highE/(c.F*(c.B*c.B))
def Source.wide (c : Source) : Nat := c.highE/(c.F*c.B)

def Trace (c : Source) (e k : Nat) : Int := (c.g : Int)*k - 13*(c.H : Int)*e

/-- Exact signed radicands. The upper root is chosen positive. -/
structure ExactReads (c : Source) (e k : Nat) (L M : Int) : Prop where
  trace_pos : 0 < Trace c e k
  lower_neg : L < 0
  upper_pos : 0 < M
  lower_square : L*L = c.sigma - Trace c e k * Trace c e k
  upper_square : M*M = L*L + 52*c.A
  lower_depth : (3^9 : Int) ∣ L
  lower_exact : ¬ (3^10 : Int) ∣ L
  sign : e % 96 = 1 ∨ e % 96 = 17

/-- The phase predicate can be the native signed 3^19 projection. The extra
    predicate carries upstream obligations unchanged through normalization. -/
structure Original (c : Source) (phase : Nat → Prop)
    (extra : Nat → Nat → Int → Int → Prop) (e k : Nat) (L M : Int) : Prop where
  e_pos : 0 < e
  quotient : e*k = c.N
  height_e : c.lowE ≤ e ∧ e ≤ c.highE
  height_k : 0 < k ∧ c.lowK ≤ k ∧ k ≤ c.highK
  reads : ExactReads c e k L M
  phase_ok : phase e
  extra_ok : extra e k L M
  marked : c.F ∣ e
  excluded : e.Coprime c.C
  high_s : c.cutoff < e.gcd c.P

structure StockFacts (c : Source) : Prop where
  F_pos : 0 < c.F
  B_pos : 0 < c.B
  known_mark : c.P.Coprime c.F
  known_residual : c.P.Coprime c.R
  excluded_stock : (c.F*c.P*c.R).Coprime c.C
  owners_separate : ∀ a ∈ c.blocks, ∀ b ∈ c.blocks, a ≠ b → a.value.Coprime b.value
  floor : ∀ p, Prime p → p ∣ c.R → c.B ≤ p
  order : ∀ b ∈ c.blocks, ∀ p, Prime p → p ∣ b.value → p % b.order = 1

theorem recovered_quotient {F s p P R C e k : Nat} (he : 0 < e)
    (hSplit : e = F*s*p) (hs : s ∣ P) (hp : p ∣ R)
    (hk : e*k = F*(P*R)*C) :
    k = (P/s)*(R/p)*C := by
  apply Nat.eq_of_mul_eq_mul_left he
  calc
    e*k = F*(P*R)*C := hk
    _ = F*((s*(P/s))*(p*(R/p)))*C := by
      rw [Nat.mul_div_cancel' hs, Nat.mul_div_cancel' hp]
    _ = (F*s*p)*((P/s)*(R/p)*C) := by ac_rfl
    _ = e*((P/s)*(R/p)*C) := by rw [hSplit]

/-- Above the two-factor cutoff, excluding the pure marked stock leaves one
    prime, with unique stock ownership. -/
theorem normalize {c : Source} {phase extra e k L M} (stock : StockFacts c)
    (h : Original c phase extra e k L M) (nonpure : e ≠ c.F*(e.gcd c.P)) :
    ∃ (p : Nat) (owner : Block),
      let s := e.gcd c.P
      let E := c.F*s
      s ∣ c.P ∧ s ≤ c.wide ∧ e = E*p ∧
      Prime p ∧ p ∣ c.R ∧ c.B ≤ p ∧ p < c.B*c.B ∧
      (c.lowE+E-1)/E ≤ p ∧ p ≤ c.highE/E ∧
      owner ∈ c.blocks ∧ p ∣ owner.value ∧ p % owner.order = 1 ∧
      (∀ b ∈ c.blocks, p ∣ b.value → b = owner) ∧
      k = (c.P/s)*(c.R/p)*c.C ∧
      (0 < k ∧ c.lowK ≤ k ∧ k ≤ c.highK) ∧
      ExactReads c (E*p) ((c.P/s)*(c.R/p)*c.C) L M ∧
      phase (E*p) ∧ extra (E*p) ((c.P/s)*(c.R/p)*c.C) L M := by
  obtain ⟨u, hu, hSplit⟩ := ScopeEntry.canonical_split stock.F_pos h.quotient rfl
    h.marked h.excluded stock.known_mark stock.known_residual
  have huPos : 0 < u := Nat.pos_of_dvd_of_pos ⟨c.F*(e.gcd c.P),
    hSplit.trans (Nat.mul_comm _ _)⟩ h.e_pos
  have huGt : 1 < u := by
    have hn : u ≠ 1 := by intro heq; exact nonpure (by simpa [heq] using hSplit)
    omega
  have hH : c.F*(e.gcd c.P)*u ≤ c.highE := hSplit ▸ h.height_e.2
  have hU : u < c.B*c.B := by
    by_cases hs : c.B*c.B ≤ u
    · have hc := ScopeEntry.cap_from_residual_floor stock.F_pos
        (Nat.mul_pos stock.B_pos stock.B_pos) hs hH
      exact False.elim (Nat.not_le_of_lt h.high_s hc)
    · omega
  have hp := prime_below_square_floor hu huGt hU stock.floor
  have hB := stock.floor u hp hu
  obtain ⟨b, hb, hpb⟩ := prime_owner hp hu
  have hS := Nat.gcd_dvd_right e c.P
  have hDen := Nat.mul_pos stock.F_pos (Nat.gcd_pos_of_pos_left c.P h.e_pos)
  have hBox := (ScopeEntry.exact_height hDen).mp
    ⟨hSplit ▸ h.height_e.1, hH⟩
  have hK := recovered_quotient h.e_pos hSplit hS hu h.quotient
  refine ⟨u, b, hS, ScopeEntry.cap_from_residual_floor stock.F_pos stock.B_pos hB hH,
    hSplit, hp, hu, hB, hU, hBox.1, hBox.2, hb, hpb, stock.order b hb u hp hpb,
    fun a ha hpa => owners_equal hp hpa hpb (stock.owners_separate a ha b hb), hK, h.height_k,
    ?_, ?_, ?_⟩
  · rw [← hSplit, ← hK]
    exact h.reads
  · rw [← hSplit]
    exact h.phase_ok
  · rw [← hSplit, ← hK]
    exact h.extra_ok

theorem owner_dvd_product {b : Block} {bs : List Block} (h : b ∈ bs) :
    b.value ∣ product bs := by
  induction bs with
  | nil => simp at h
  | cons a as ih =>
    rcases List.mem_cons.mp h with rfl | hmem
    · exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_mul_left_of_dvd (ih hmem) _

/-- Reconstruct the exact source row from an owned prime and the original
    square and source data. The quotient is automatic by the two divisibilities. -/
theorem reconstruct {c : Source} {phase extra s p b L M} (stock : StockFacts c)
    (hs : s ∣ c.P) (hsHigh : c.cutoff < s) (hp : Prime p)
    (hb : b ∈ c.blocks) (hpb : p ∣ b.value)
    (hBox : (c.lowE+c.F*s-1)/(c.F*s) ≤ p ∧ p ≤ c.highE/(c.F*s))
    (hk : let k := (c.P/s)*(c.R/p)*c.C
      0 < k ∧ c.lowK ≤ k ∧ k ≤ c.highK)
    (hReads : ExactReads c (c.F*s*p) ((c.P/s)*(c.R/p)*c.C) L M)
    (hPhase : phase (c.F*s*p))
    (hExtra : extra (c.F*s*p) ((c.P/s)*(c.R/p)*c.C) L M) :
    Original c phase extra (c.F*s*p) ((c.P/s)*(c.R/p)*c.C) L M ∧
      c.F*s*p ≠ c.F*((c.F*s*p).gcd c.P) := by
  have hpR : p ∣ c.R := Nat.dvd_trans hpb (owner_dvd_product hb)
  have hExcluded := stock.excluded_stock.coprime_dvd_left
    (Nat.mul_dvd_mul (Nat.mul_dvd_mul (Nat.dvd_refl c.F) hs) hpR)
  have hpP : p.gcd c.P = 1 := by
    have hd := Nat.gcd_dvd_gcd_of_dvd_left c.P hpR
    rw [show c.R.gcd c.P = 1 from stock.known_residual.symm] at hd
    exact Nat.dvd_one.mp hd
  have hsGcd : s.gcd c.P = s := Nat.gcd_eq_left_iff_dvd.mpr hs
  have hGcd : (c.F*s*p).gcd c.P = s := by
    rw [Nat.gcd_mul_left_left_of_gcd_eq_one hpP,
        Nat.gcd_mul_right_left_of_gcd_eq_one stock.known_mark.symm, hsGcd]
  have hDen := Nat.mul_pos stock.F_pos (show 0 < s by omega)
  have hpPos : 0 < p := Nat.lt_trans (by decide) hp.1
  refine ⟨⟨Nat.mul_pos hDen hpPos, ?_, (ScopeEntry.exact_height hDen).mpr hBox,
    hk, hReads, hPhase, hExtra, ⟨s*p, by rw [Nat.mul_assoc]⟩, hExcluded,
    hGcd.symm ▸ hsHigh⟩, ?_⟩
  · unfold Source.N
    calc
      (c.F*s*p)*((c.P/s)*(c.R/p)*c.C)
        = c.F*((s*(c.P/s))*(p*(c.R/p)))*c.C := by ac_rfl
      _ = c.F*(c.P*c.R)*c.C := by
        rw [Nat.mul_div_cancel' hs, Nat.mul_div_cancel' hpR]
  · rw [hGcd]
    exact Nat.ne_of_gt (by simpa using Nat.mul_lt_mul_of_pos_left hp.1 hDen)

end HighOnePrime

#print axioms HighOnePrime.prime_factor
#print axioms HighOnePrime.prime_below_square_floor
#print axioms HighOnePrime.prime_owner
#print axioms HighOnePrime.owners_equal
#print axioms HighOnePrime.recovered_quotient
#print axioms HighOnePrime.normalize
#print axioms HighOnePrime.owner_dvd_product
#print axioms HighOnePrime.reconstruct
