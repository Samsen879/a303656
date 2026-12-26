module

public import A303656lean.Windows
public import A303656lean.Cylinder
public import A303656lean.ModelExample

@[expose] public noncomputable section

namespace AC.Small

open AC.Limit MeasureTheory Filter Topology Finset
open scoped Classical

theorem profinite120 :
    H.real (cylinder 120 50) = 1/120 ∧
    (∀ x : Zhat, 0 < finite 120 x) ∧
    (∫ x, finite 120 x ∂H) = Real.pi ∧
    (∫ x, (finite 120 x)^2 ∂H) = Real.pi^2 * (107/96) := by
  refine ⟨?_,fun x => positive120 (proj 120 x).val,?_,?_⟩
  · rw [cylinder_mass]
    norm_num
  · rw [show (∫ x, finite 120 x ∂H) =
        avg (fun a : ZMod 120 => Real.pi * Local.F 120 a.val) from
        proj_integral 120 (fun a => Local.f 120 a.val),avg_mul,moments120.1,mul_one]
  · have e := proj_integral 120 (fun a => (Real.pi * Local.F 120 a.val)^2)
    refine e.trans ?_
    simp only [mul_pow,avg_mul]
    exact congrArg (Real.pi^2 * ·) moments120.2

def twoPoints (n : ℕ) := n = 3 ∨ n = 7

theorem sparse_window :
    windowOn twoPoints 2 = 1/2 ∧ limsup (windowOn twoPoints) atTop = 0 ∧
    Tendsto (rateOn twoPoints) atTop (𝓝 0) := by
  have h : Tendsto (windowOn twoPoints) atTop (𝓝 0) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_ge_atTop 8] with X hX
    have he : (Icc X (2*X)).filter twoPoints = ∅ := by
      ext i
      simp only [mem_filter,mem_Icc,twoPoints,notMem_empty,iff_false]
      omega
    simp only [windowOn,countOn,he,card_empty,Nat.cast_zero,zero_div]
  refine ⟨?_,h.limsup_eq,density_of_windows _ h.limsup_eq.le⟩
  have he : (Icc 2 (2*2)).filter twoPoints = {3} := by
    ext i
    simp only [mem_filter,mem_Icc,twoPoints,mem_singleton]
    omega
  rw [windowOn,countOn,he,card_singleton,Nat.cast_one,Nat.cast_ofNat]

end AC.Small
