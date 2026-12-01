import Descent
import LiteralD13Anchor

namespace LiteralD13Descent

open D13Descent
open LiteralD13Anchor (a b d e u U)
open LiteralU (B C)

set_option maxRecDepth 25000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def A : Int := ((B : Int)-C)/2
def S : Int := ((B : Int)+C)/2
def swappedA : Rat := ((b : Int) : Rat)/13
def swappedS : Rat := 13*(a : Rat)

private theorem anchor_data :
    (a : Int)*b=A ∧ (d : Int)*e=S ∧ A%2=0 ∧ S%2=1 ∧
      ¬ (13 : Int) ∣ S ∧ ¬ (13 : Int) ∣ (b : Int) := by
  decide +kernel

theorem anchor_trace_swap :
    trace swappedA swappedS d e = (U : Rat) ∧
    swappedA*swappedS = (A : Rat) ∧
    ¬ Integral swappedA ∧
    ¬ ((pMinus swappedA swappedS d e).integral ∧
       (pPlus swappedA swappedS d e).integral) := by
  obtain ⟨left,right,even,odd,unit,denom⟩ := anchor_data
  have sw : trace swappedA swappedS d e = trace a b d e ∧ swappedA*swappedS = (a : Rat)*b := by
    simpa only [swappedA,swappedS,Rat.intCast_natCast] using swap_trace a b d e
  have t := LiteralD13Anchor.gaussian.2.2.2.2
  rw [← LiteralD13Anchor.u_cast] at t
  have cast := congrArg (fun i : Int => (i : Rat)) t
  simp only [Rat.intCast_mul,Rat.intCast_add,Rat.intCast_pow,Rat.intCast_ofNat,
    Rat.intCast_natCast] at cast
  have trace0 : trace a b d e = (U : Rat) := by
    unfold trace
    grind
  have prod : swappedA*swappedS = (A : Rat) := by
    have q := congrArg (fun i : Int => (i : Rat)) left
    simp only [Rat.intCast_mul, Rat.intCast_natCast] at q
    exact sw.2.trans q
  have fail : ¬ Integral swappedA :=
    fun h => denom ((divide13_integral (b : Int)).mp h)
  have bp : 0 < b := LiteralD13Anchor.integer_inputs.2.2.2.1
  have positive : 0 < swappedA := by
    unfold swappedA
    have br : 0 < (b : Rat) := by exact_mod_cast bp
    simp only [Rat.intCast_natCast]
    grind
  refine ⟨sw.1.trans trace0,prod,fail,?_⟩
  intro both
  obtain ⟨a',_,_,_,ha',_,_⟩ :=
    (integral_outputs_iff swappedA swappedS A S d e positive prod right unit even odd).mp both
  exact fail ⟨a',ha'⟩

end LiteralD13Descent

#print axioms LiteralD13Descent.anchor_trace_swap
