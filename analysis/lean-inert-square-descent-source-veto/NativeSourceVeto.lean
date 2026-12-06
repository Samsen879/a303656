import InertSquareDescent
import NativeTransfer34

namespace NativeSourceVeto
open InertSquareDescent SquareclassTransfer

theorem anisotropic_of_residues {p : Nat} (hp : 0 < p)
    (h : ∀ x y : Fin p, (x.val^2+y.val^2)%p = 0 → x.val = 0 ∧ y.val = 0) :
    Anisotropic p := by
  intro x y hsum
  have hred := squareSumReduction p x y
  obtain ⟨hx,hy⟩ := h ⟨x%p,Nat.mod_lt x hp⟩ ⟨y%p,Nat.mod_lt y hp⟩
    (hred.symm.trans (Nat.mod_eq_zero_of_dvd hsum))
  exact ⟨Nat.dvd_of_mod_eq_zero hx,Nat.dvd_of_mod_eq_zero hy⟩

theorem anisotropic3 : Anisotropic 3 := anisotropic_of_residues (by decide) (by decide)
theorem anisotropic7 : Anisotropic 7 := anisotropic_of_residues (by decide) (by decide)

theorem not_seven_square {u : Nat} (hu : 0 < u) : ¬ TwoSquares (7*u^2) := by
  simpa only [Nat.mul_one] using
    (no_square_sum_of_inverse (p := 7) (k := 1) (inv := 1)
      (by decide) anisotropic7 (by decide) u hu)

theorem not_fortytwo_square {v : Nat} (hv : 0 < v) : ¬ TwoSquares (42*v^2) :=
  no_square_sum_of_inverse (p := 7) (k := 6) (inv := 6)
    (by decide) anisotropic7 (by decide) v hv

theorem not_three_square {u : Nat} (hu : 0 < u) : ¬ TwoSquares (3*u^2) := by
  simpa only [Nat.mul_one] using
    (no_square_sum_of_inverse (p := 3) (k := 1) (inv := 1)
      (by decide) anisotropic3 (by decide) u hu)

theorem not_six_square {v : Nat} (hv : 0 < v) : ¬ TwoSquares (6*v^2) :=
  no_square_sum_of_inverse (p := 3) (k := 2) (inv := 2)
    (by decide) anisotropic3 (by decide) v hv

/-- The same two source vetoes work at any labels with exact 7/42 residuals. -/
theorem source_veto_742 {n u v c₁ d₁ c₂ d₂ : Nat}
    (hu : 0 < u) (hv : 0 < v)
    (hr : n = shift c₁ d₁+7*u^2) (hs : n = shift c₂ d₂+42*v^2) :
    ¬AtLabel n c₁ d₁ ∧ ¬AtLabel n c₂ d₂ :=
  ⟨missesLabel (hr.trans (Nat.add_comm _ _)) (not_seven_square hu),
   missesLabel (hs.trans (Nat.add_comm _ _)) (not_fortytwo_square hv)⟩

theorem layer28_sources {n u v : Nat} (hu : 0 < u) (hv : 0 < v)
    (hr : n = 4+7*u^2) (hs : n = 32+42*v^2) :
    ¬AtLabel n 1 0 ∧ ¬AtLabel n 3 1 :=
  source_veto_742 hu hv hr hs

theorem layer34_sources {n u v : Nat} (hu : 0 < u) (hv : 0 < v)
    (hr : n = 82+7*u^2) (hs : n = 26+42*v^2) :
    ¬AtLabel n 4 0 ∧ ¬AtLabel n 0 2 :=
  source_veto_742 hu hv hr hs

theorem orbit28_sources (j : Nat) :
    ¬AtLabel (OriginalSquareclass.target j) 1 0 ∧
    ¬AtLabel (OriginalSquareclass.target j) 3 1 :=
  layer28_sources (OriginalSquareclass.orbit_pos j).1 (OriginalSquareclass.orbit_pos j).2
    (OriginalSquareclass.orbit_source_rows j).1 (OriginalSquareclass.orbit_source_rows j).2

theorem layer28_arbitrarilyLarge (N : Nat) :
    ∃ n u v : Nat, N ≤ n ∧ 0 < u ∧ 0 < v ∧
      n = 4+7*u^2 ∧ n = 32+42*v^2 ∧
      ¬AtLabel n 1 0 ∧ ¬AtLabel n 3 1 ∧ AtLabel n 1 2 ∧ AtLabel n 3 0 := by
  have bound (j : Nat) : j ≤ OriginalSquareclass.target j := by
    induction j with
    | zero => exact Nat.zero_le _
    | succ j ih =>
      have h := OriginalSquareclass.target_grows j
      omega
  let q := OriginalSquareclass.orbit N
  obtain ⟨hr,hs⟩ := OriginalSquareclass.orbit_source_rows N
  obtain ⟨hu,hv⟩ := OriginalSquareclass.orbit_pos N
  obtain ⟨f₁,f₂⟩ := orbit28_sources N
  obtain ⟨a₁,a₂⟩ := OriginalSquareclass.orbit_labels N
  exact ⟨OriginalSquareclass.target N,q.1,q.2,bound N,hu,hv,hr,hs,f₁,f₂,a₁,a₂⟩

theorem layer34_arbitrarilyLarge (N : Nat) :
    ∃ n u v : Nat, N ≤ n ∧ 0 < u ∧ 0 < v ∧
      n = 82+7*u^2 ∧ n = 26+42*v^2 ∧
      ¬AtLabel n 4 0 ∧ ¬AtLabel n 0 2 ∧ AtLabel n 2 2 := by
  obtain ⟨n,u,v,hN,hu,hv,hr,hs,ht⟩ := NativeTransfer34.arbitrarilyLarge N
  obtain ⟨f₁,f₂⟩ := layer34_sources hu hv hr hs
  exact ⟨n,u,v,hN,hu,hv,hr,hs,f₁,f₂,ht⟩

theorem layer36_sources_and_target {n u v : Nat}
    (hu : 0 < u) (hv : 0 < v)
    (hr : n = 4+3*u^2) (hs : n = 10+6*v^2) :
    ¬AtLabel n 1 0 ∧ ¬AtLabel n 2 0 ∧ AtLabel n 1 1 := by
  have ht : n = 8+(1*u)^2+(2*v)^2 :=
    weightedTransferNat (a := 1) (b := 2) (m := 3)
      (r := 4) (s := 10) (A := 3) (B := 6)
      (by decide) (by decide) (by decide) (by decide) (by decide) hr hs
  exact ⟨missesLabel (hr.trans (Nat.add_comm _ _)) (not_three_square hu),
    missesLabel (hs.trans (Nat.add_comm _ _)) (not_six_square hv), ⟨1*u,2*v,ht⟩⟩

theorem native16 : ¬AtLabel 16 1 0 ∧ ¬AtLabel 16 2 0 ∧ AtLabel 16 1 1 :=
  layer36_sources_and_target (u := 2) (v := 1)
    (by decide) (by decide) (by decide) (by decide)

theorem split5_control : ¬Anisotropic 5 ∧ TwoSquares (5*1*1^2) := by
  refine ⟨?_,⟨1,2,by decide⟩⟩
  intro h
  have this : 5 ∣ 1 := (h 1 2 (by decide)).1
  exact (by decide : ¬5 ∣ 1) this

theorem coefficient7_control : Anisotropic 7 ∧ 7 ∣ (7 : Nat) ∧ TwoSquares (7*7*1^2) :=
  ⟨anisotropic7,Nat.dvd_refl 7,⟨7,0,by decide⟩⟩

#print axioms InertSquareDescent.descend
#print axioms InertSquareDescent.no_square_sum
#print axioms InertSquareDescent.no_square_sum_of_inverse
#print axioms InertSquareDescent.no_square_sum_of_prime_product
#print axioms NativeSourceVeto.anisotropic3
#print axioms NativeSourceVeto.anisotropic7
#print axioms NativeSourceVeto.source_veto_742
#print axioms NativeSourceVeto.layer28_sources
#print axioms NativeSourceVeto.layer34_sources
#print axioms NativeSourceVeto.layer28_arbitrarilyLarge
#print axioms NativeSourceVeto.layer34_arbitrarilyLarge
#print axioms NativeSourceVeto.layer36_sources_and_target
#print axioms NativeSourceVeto.native16
#print axioms NativeSourceVeto.split5_control
#print axioms NativeSourceVeto.coefficient7_control

end NativeSourceVeto
