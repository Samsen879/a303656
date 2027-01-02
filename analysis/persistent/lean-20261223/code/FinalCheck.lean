import A303656lean.AlmostAll

/-! Read the conclusions without the packaging propositions.
Run lake env lean code/FinalCheck.lean from the Lake project root. -/

open AC AC.Limit Finset Filter Topology MeasureTheory
open scoped Classical

#check (show
  ∀ (x y : ℝ), 2 ≤ y → y ≤ x →
    (((Nat.primesLE ⌊x⌋₊).filter fun p =>
      ¬ p ∣ 5 ∧ ∀ l ∈ (orderOf (5 : ZMod p)).primeFactors, (l:ℝ) ≤ y).card:ℝ) ≤
      12800 * x * Real.log y / (Real.log x)^2
  from @AC.Tail.weak_count)

#check (show
  ∀ n (s : Finset ℕ),
    (∀ p ∈ s, p.Prime ∧ n + 5 < p ∧ AC.Tail.Smooth n (Local.axis p 5)) →
    ∑ p ∈ s, 1/(p:ℝ) ≤ 38400
  from AC.Tail.primeTail)

#check (show
  (MemLp limit 2 H ∧ (∫ x, limit x ∂H) = Real.pi ∧
    (∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))) ∧
    Tendsto (fun j => eLpNorm (fun x => along j x - limit x) 2 H) atTop (𝓝 0)) ∧
  ({x | limit x = 0} =ᵐ[H] ⋃ q : ℕ+, {x | Local.f q.val (proj q x).val = 0})
  from AC.Tail.A2_unconditional)

#check (show
  (∀ᵐ x ∂H, 0 < limit x) ↔ ∀ q : ℕ, 0 < q → ∀ a : ZMod q, 0 < Local.f q a.val
  from AC.Tail.POS_iff_LP_unconditional)

#check (show
  ∀ (q : ℕ+) (a : ZMod q.val),
    Tendsto (fun X : ℕ =>
      (∑ n ∈ Icc X (2*X), W n * bit ((n : ZMod q.val) = a)) / X)
      atTop (𝓝 (Local.f q.val a.val / q.val))
  from AC.Limit.first_W)

#check (show
  Corr.Chamizo2022 → Tendsto
    (fun X : ℕ => (∑ n ∈ Icc X (2*X), (W n)^2) / X)
    atTop (𝓝 (∫ x, (limit x)^2 ∂H))
  from AC.Limit.second_of_Chamizo)

-- Use the same DecidablePred as countOn for a definitional type check.
#check (show
  Corr.Chamizo2022 →
  let S := fun n : ℕ => 1 < n ∧ ¬ ∃ a b c d : ℕ, n = a^2+b^2+3^c+5^d
  limsup (fun X : ℕ =>
    ((@Finset.filter ℕ S (fun _ => Classical.propDecidable _) (Icc X (2*X))).card:ℝ) / X)
    atTop ≤ H.real {x | limit x = 0}
  from AC.Limit.V_of_Chamizo)

#check (show
  Corr.Chamizo2022 → (∀ c V z, Avoids c V z) →
  let S := fun n : ℕ => 1 < n ∧ ¬ ∃ a b c d : ℕ, n = a^2+b^2+3^c+5^d
  Tendsto (fun N : ℕ =>
    ((@Finset.filter ℕ S (fun _ => Classical.propDecidable _) (Icc 1 N)).card:ℝ) / N)
    atTop (𝓝 0)
  from AC.density_zero_of_NoCover)

#check (show
  ∀ (A : ℝ), 0 < A →
  (∀ x m : ℕ, 1 ≤ m → m ≤ x → |Corr.E x m| ≤ A * (x:ℝ)^(3/4:ℝ)) →
  (∀ q : ℕ, 0 < q → ∀ a : ZMod q, 0 < Local.f q a.val) →
  let S := fun n : ℕ => 1 < n ∧ ¬ ∃ a b c d : ℕ, n = a^2+b^2+3^c+5^d
  Tendsto (fun N : ℕ =>
    ((@Finset.filter ℕ S (fun _ => Classical.propDecidable _) (Icc 1 N)).card:ℝ) / N)
    atTop (𝓝 0)
  from @AC.density_zero_of_uniform)

-- The only external analytic estimate, expanded through all four branches.
-- V audit, p. 7 (E1), with the admissible exponent 7/64.
#check (show
  (∀ ε : ℝ, 0 < ε → ∃ A : ℝ, 0 < A ∧ ∀ x m : ℕ, 1 ≤ x → 1 ≤ m →
    let b := (m:ℝ)
    let t := (x:ℝ)
    let k := m.factorization 2
    let main := 8 * |(2:ℝ)^(k+1) - 3| *
      (∑ d ∈ (m / 2^k).divisors, (d:ℝ)) / b
    let S := ∑ i ∈ range (x+1), (r2 i:ℝ)*r2 (i+m)
    let R :=
      if b^(117/64:ℝ) ≤ t then t^(2/3:ℝ)
      else if b^(89/64:ℝ) ≤ t then b^(39/128:ℝ) * t^(1/2:ℝ)
      else if b ≤ t then b^(7/96:ℝ) * t^(2/3:ℝ)
      else b^(13/32:ℝ) * t^(1/3:ℝ)
    b^(-ε) * |S - t*main| ≤ A * R) →
  (∀ V : Panel, (∀ p ∈ V, 10^7 < p.val) → ∀ c z, let O := initial (10^7)
    oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000) →
  (∀ V : Panel, (∀ p ∈ V, 10^7 < p.val) → bill V schedC periodWeight < 44/1000) →
  let S := fun n : ℕ => 1 < n ∧ ¬ ∃ a b c d : ℕ, n = a^2+b^2+3^c+5^d
  Tendsto (fun N : ℕ =>
    ((@Finset.filter ℕ S (fun _ => Classical.propDecidable _) (Icc 1 N)).card:ℝ) / N)
    atTop (𝓝 0)
  from AC.density_zero)
