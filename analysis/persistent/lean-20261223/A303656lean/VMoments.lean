module

public import A303656lean.T9

/-! Lane V §§4.3–4.4. Explicit moment inputs for the full integer sequence. All windows use [X,2X] and denominator X. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Finset

def progression (u : ℕ → ℝ) (q : ℕ+) (a : ZMod q.val) (n : ℕ) :=
  u n * bit ((n : ZMod q.val) = a)

def FirstAt (u : ℕ → ℝ) (q : ℕ+) : Prop :=
  ∀ a, Tendsto (empirical (progression u q a)) atTop (𝓝 (residue q a / q.val))

def First : Prop := ∀ q, FirstAt W q

def Second : Prop := Tendsto (empirical (fun n => (W n)^2)) atTop (𝓝 C)

def profile (q : ℕ+) (n : ℕ) := Local.f q.val n

variable {u : ℕ → ℝ} {q d : ℕ+} {c : ℝ}

theorem empirical_mixed (u : ℕ → ℝ) (q : ℕ+) (X : ℕ) :
    empirical (fun n => u n * profile q n) X =
      ∑ a, empirical (progression u q a) X * residue q a := by
  simp only [empirical,div_mul_eq_mul_div,← sum_div_by,sum_mul]
  rw [sum_comm]
  congr 1
  apply sum_congr rfl
  intro n _
  rw [sum_eq_single (n : ZMod q.val)]
  · rw [progression,residue_nat,bit,ite_eq_left rfl,mul_one,profile]
  · intro a _ h
    simp [progression,bit,Ne.symm h]
  exact fun he => (he (mem_univ _)).elim

theorem first_mixed (h : FirstAt u q) :
    Tendsto (empirical (fun n => u n * profile q n)) atTop (𝓝 (second q)) := by
  have he : second q = ∑ a, residue q a / q.val * residue q a := by
    refine (proj_integral q (fun a => (residue q a)^2)).trans ?_
    rw [avg,ZMod.card,sum_div_by]
    exact sum_congr rfl fun _ _ => by ring
  rw [he]
  have ht := tendsto_finsetSum (univ : Finset (ZMod q.val))
    fun a _ => (h a).mul_const (residue q a)
  exact ht.congr (fun X => (empirical_mixed u q X).symm)

theorem second_periodic (q : ℕ+) :
    Tendsto (empirical (fun n => (profile q n)^2)) atTop (𝓝 (second q)) := by
  have h := periodic q (fun a => (residue q a)^2)
  simp only [residue_nat] at h
  exact h

theorem expand_error (u : ℕ → ℝ) (q : ℕ+) (X : ℕ) :
    empirical (errorAt u q) X = empirical (fun n => (u n)^2) X -
      2 * empirical (fun n => u n * profile q n) X +
        empirical (fun n => (profile q n)^2) X := by
  simp only [empirical,errorAt,profile,sub_sq,mul_assoc,sum_add_distrib,sum_sub_distrib,
    ← mul_sum,add_div,sub_div,mul_div_assoc]

theorem error_iff_second (h : FirstAt u q) (c : ℝ) :
    Tendsto (empirical (errorAt u q)) atTop (𝓝 (c - second q)) ↔
      Tendsto (empirical (fun n => (u n)^2)) atTop (𝓝 c) := by
  have hm := (first_mixed h).const_mul 2
  have hp := second_periodic q
  constructor
  · intro he
    have ht := (he.sub hp).add hm
    rw [show c - second q - second q + 2 * second q = c by ring] at ht
    exact ht.congr (fun X => by rw [expand_error]; ring)
  intro he
  have ht := (he.sub hm).add hp
  rw [show c - 2 * second q + second q = c - second q by ring] at ht
  exact ht.congr (fun X => (expand_error u q X).symm)

theorem first_profile (hd : d.val ∣ q.val) : FirstAt (profile q) d := by
  intro a
  let g (r : ZMod d.val) := bit (r = a)
  have hp := periodic q (fun i => residue q i * g (Grid.red hd i))
  have hr (x : Zhat) : Grid.red hd (proj q x) = proj d x := x.property d q hd
  simp only [residue_nat,Grid.red_nat,hr] at hp
  have he : (∫ x, residue q (proj q x) * g (proj d x) ∂H) = residue d a / d.val := by
    change (∫ x, finite q x * g (proj d x) ∂H) = _
    rw [test_dvd hd,← test_eq d]
    refine (proj_integral d (fun i => residue d i * g i)).trans ?_
    rw [avg,ZMod.card,sum_eq_single a]
    · simp [g,bit]
    · exact fun b _ hn => by simp [g,bit,hn]
    exact fun hn => (hn (mem_univ a)).elim
  rw [he] at hp
  exact hp

theorem profile_error (hd : d.val ∣ q.val) :
    Tendsto (empirical (errorAt (profile q) d)) atTop (𝓝 (second q - second d)) :=
  (error_iff_second (first_profile hd) (second q)).mpr (second_periodic q)

theorem I3_iff_second (h : First) : I3 ↔ Second := by
  rw [I3_iff]
  exact ⟨fun he => (error_iff_second (h 1) C).mp (he 1),
    fun he q => (error_iff_second (h q) C).mpr he⟩

theorem V_by_moments (h₁ : First) (h₂ : Second) : V :=
  V_from_I3 ((I3_iff_second h₁).mpr h₂)

theorem from_inputs {B : ℝ} (hB : Tail.PrimeTail B) (h₁ : First) (h₂ : Second)
    (old : OldCertificate) (tail : TailCondition) : DensityZero :=
  Tail.from_tail hB ((I3_iff_second h₁).mpr h₂) old tail

end AC.Limit
