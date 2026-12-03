import OriginalSquareclass

namespace NativeTransfer34
open SquareclassTransfer OriginalSquareclass

theorem label34 {n u v : Nat}
    (hr : n = 82+7*u^2) (hs : n = 26+42*v^2) : AtLabel n 2 2 := by
  have h : n = 34+(1*u)^2+(6*v)^2 :=
    weightedTransferNat (a := 1) (b := 6) (m := 7)
      (r := 82) (s := 26) (A := 7) (B := 42)
      (by decide) (by decide) (by decide) (by decide) (by decide) hr hs
  exact ⟨1*u,6*v,h⟩

theorem arbitrarilyLarge (N : Nat) :
    ∃ n u v : Nat, N ≤ n ∧ 0 < u ∧ 0 < v ∧
      n = 82+7*u^2 ∧ n = 26+42*v^2 ∧ AtLabel n 2 2 := by
  induction N with
  | zero => exact ⟨194,4,2,by decide,by decide,by decide,by decide,by decide,
                    label34 (u := 4) (v := 2) (by decide) (by decide)⟩
  | succ N ih =>
    obtain ⟨n,u,v,hN,hu,hv,hr,hs,_⟩ := ih
    let u' := (step u v).1
    let v' := (step u v).2
    let n' := 82+7*u'^2
    have hnorm : u'^2 + 6*v^2 = u^2 + 6*v'^2 := step_norm u v
    have hs' : n' = 26+42*v'^2 := by
      dsimp only [n']
      omega
    obtain ⟨hup,hvp⟩ := step_increases hu hv
    have hsq := Nat.pow_lt_pow_left hup (by decide : (2 : Nat) ≠ 0)
    have hlt : n < n' := by
      change u^2 < u'^2 at hsq
      dsimp only [n']
      omega
    exact ⟨n',u',v',by omega,Nat.lt_trans hu hup,Nat.lt_trans hv hvp,rfl,hs',
            label34 rfl hs'⟩

#print axioms NativeTransfer34.label34
#print axioms NativeTransfer34.arbitrarilyLarge
end NativeTransfer34
