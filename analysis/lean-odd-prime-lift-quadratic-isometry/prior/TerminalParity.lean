import Std

namespace TerminalParity

/-- Exact signed divisibility depth. Zero is never a witness at finite
    depth. The base need not be prime for this predicate. -/
abbrev Depth (p : Int) (e : Nat) (x : Int) : Prop :=
  p^e∣x ∧ ¬ p^(e+1)∣x

theorem pow_dvd_of_le (p : Int) {e f : Nat} (h : e≤f) : p^e∣p^f := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le h
  rw [Int.pow_add]
  exact Int.dvd_mul_right _ _

theorem dvd_transfer {m x y : Int} (hd : m∣x-y) : (m∣x) ↔ (m∣y) := by
  constructor
  · intro h
    have h' := Int.dvd_sub h hd
    rwa [show x-(x-y)=y by omega] at h'
  · intro h
    have h' := Int.dvd_add hd h
    rwa [Int.sub_add_cancel] at h'

theorem depth_transfer {p x y : Int} {e : Nat} (h : p^(e+1)∣x-y) :
    Depth p e x ↔ Depth p e y :=
  and_congr (dvd_transfer (Int.dvd_trans (pow_dvd_of_le p (by omega)) h))
    (not_congr (dvd_transfer h))

theorem depth_of_same_residue {p x y : Int} {e : Nat} (h : x%(p^(e+1))=y%(p^(e+1)))
    (hd : Depth p e y) : Depth p e x :=
  (depth_transfer (Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h))).mpr hd

theorem depth_unique {p x : Int} {a b : Nat} (ha : Depth p a x) (hb : Depth p b x) : a=b := by
  by_cases hab : a<b
  · exact False.elim (ha.2 (Int.dvd_trans (pow_dvd_of_le p (by omega)) hb.1))
  · by_cases hba : b<a
    · exact False.elim (hb.2 (Int.dvd_trans (pow_dvd_of_le p (by omega)) ha.1))
    · omega

theorem frozen_depth {p x c : Int} {s τ : Nat} (ht : τ<s)
    (hc : Depth p τ c) (h : p^s∣x-c) : Depth p τ x :=
  (depth_transfer (Int.dvd_trans (pow_dvd_of_le p (by omega)) h)).mpr hc

theorem scale_depth {p x : Int} (hp : p≠0) (s e : Nat) :
    Depth p (s+e) (p^s*x) ↔ Depth p e x := by
  have cancel (a : Nat) : p^s*p^a∣p^s*x ↔ p^a∣x :=
    ⟨Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero hp),
      fun h => Int.mul_dvd_mul (Int.dvd_refl _) h⟩
  simp only [Depth,Nat.add_assoc,Int.pow_add p s, cancel]

/-- A p-adic isometry expressed through congruences at finite depths. -/
def Isometry (p : Nat) (Q : Nat → Int) : Prop :=
  ∀ e u v : Nat, ((p:Int)^e∣Q u-Q v) ↔ ((p:Int)^e∣(u:Int)-v)

private theorem nodup_subset_length {xs ys : List Nat} (hx : xs.Nodup)
    (h : ∀ a∈xs, a∈ys) : xs.length≤ys.length := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons a xs ih =>
    have hax := List.nodup_cons.mp hx
    have hay := h a List.mem_cons_self
    have hb (b : Nat) (hb : b∈xs) : b∈ys.erase a := by
      have hne : b≠a := fun he => hax.1 (he ▸ hb)
      exact (List.mem_erase_of_ne hne).mpr (h b (List.mem_cons_of_mem _ hb))
    have hlen := ih hax.2 hb
    rw [List.length_erase_of_mem hay] at hlen
    have hp : 0<ys.length := List.length_pos_iff.mpr (List.ne_nil_of_mem hay)
    simp only [List.length_cons]
    omega

/-- The injectivity half of a congruence isometry already suffices for
    surjectivity on the positive block q,...,2q-1. -/
theorem positive_block_onto {q : Nat} (hq : 0<q) {Q : Nat → Int}
    (hi : ∀ u v : Nat, (q:Int)∣Q u-Q v → (q:Int)∣(u:Int)-v)
    {a : Int} (ha : 0≤a) (haq : a<(q:Int)) :
    ∃ t : Nat, 0<t ∧ Q t%(q:Int)=a := by
  have hqi : (0:Int)<(q:Int) := Int.ofNat_lt.mpr hq
  let f (u : Nat) : Nat := (Q (q+u)%(q:Int)).toNat
  let ys := (List.range q).map f
  have hf (u : Nat) : (f u:Int)=Q (q+u)%(q:Int) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (Int.ne_of_gt hqi))
  have hfsub (u : Nat) : f u∈List.range q := by
    apply List.mem_range.mpr
    apply Int.ofNat_lt.mp
    rw [hf]
    exact Int.emod_lt_of_pos _ hqi
  have fy : ys.Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp_of_mem (fun {u v} hu hv hne he => hne (by
      have h := (hf u).symm.trans ((congrArg Int.ofNat he).trans (hf v))
      have hd := hi (q+u) (q+v)
        (Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h))
      rw [show ((q+u:Nat):Int)-((q+v:Nat):Int)=(u:Int)-v by
        simp only [Int.natCast_add]; omega] at hd
      have hm := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd hd)
      have hu' : (u:Int)<(q:Int) := Int.ofNat_lt.mpr (List.mem_range.mp hu)
      have hv' : (v:Int)<(q:Int) := Int.ofNat_lt.mpr (List.mem_range.mp hv)
      rw [Int.emod_eq_of_lt (Int.natCast_nonneg _) hu',
        Int.emod_eq_of_lt (Int.natCast_nonneg _) hv'] at hm
      exact Int.ofNat_inj.mp hm)) List.nodup_range
  have hat := Int.toNat_of_nonneg ha
  have haa : a.toNat∈List.range q := by
    apply List.mem_range.mpr
    exact Int.ofNat_lt.mp (hat ▸ haq)
  by_cases hmem : a.toNat∈ys
  · obtain ⟨u,_,he⟩ := List.mem_map.mp hmem
    exact ⟨q+u,by omega,(hf u).symm.trans ((congrArg Int.ofNat he).trans hat)⟩
  · have hx : (a.toNat::ys).Nodup := List.nodup_cons.mpr ⟨hmem,fy⟩
    have hsub (b : Nat) (hb : b∈a.toNat::ys) : b∈List.range q := by
      rcases List.mem_cons.mp hb with rfl | hb
      · exact haa
      · obtain ⟨u,_,rfl⟩ := List.mem_map.mp hb
        exact hfsub u
    have hlen := nodup_subset_length hx hsub
    simp only [List.length_cons,ys,List.length_map,List.length_range] at hlen
    omega

theorem isometry_hits {p : Nat} (hp : 2≤p) {Q : Nat → Int} (hi : Isometry p Q)
    (e : Nat) {a : Int} (ha : 0≤a) (haq : a<(p:Int)^e) :
    ∃ t : Nat, 0<t ∧ Q t%(p:Int)^e=a := by
  have hq : 0<p^e := Nat.pow_pos (by omega)
  simp only [← Int.natCast_pow] at haq ⊢
  apply positive_block_onto hq _ ha haq
  intro u v h
  exact (hi e u v).mp (by simpa only [Int.natCast_pow] using h)

private theorem one_depth {p : Nat} (hp : 2≤p) : Depth (p:Int) 0 1 := by
  rw [Depth,Int.pow_zero,Int.pow_one]
  refine ⟨Int.one_dvd _,?_⟩
  intro h
  have hle := Int.le_of_dvd (by decide : (0:Int)<1) h
  omega

private theorem base_depth {p : Nat} (hp : 2≤p) : Depth (p:Int) 1 (p:Int) := by
  refine ⟨(by rw [Int.pow_one]; exact Int.dvd_refl _),?_⟩
  intro h
  have hpos : (0:Int)<p := by omega
  have hp1 : (1:Int)<p := by omega
  have hlt : (p:Int)<(p:Int)^2 := by
    have h := Int.mul_lt_mul_of_pos_left hp1 hpos
    simpa only [Int.mul_one,Int.pow_succ,Int.pow_one,Int.pow_zero,Int.one_mul] using h
  exact (Int.not_le_of_gt hlt) (Int.le_of_dvd hpos h)

/-- A saturated residual admits the required odd depth one digit or two
    digits beyond the truncation, according to the truncation parity. -/
theorem scaled_odd {p s : Nat} (hp : 2≤p) {Q : Nat → Int} (hi : Isometry p Q) :
    ∃ t e : Nat, 0<t ∧ e%2=1 ∧ Depth (p:Int) e ((p:Int)^s*Q t) := by
  have hp0 : (p:Int)≠0 := by omega
  by_cases hs : s%2=1
  · obtain ⟨t,ht,hQ⟩ := isometry_hits hp hi 1 (a:=1) (by decide) (by
      rw [Int.pow_one]
      omega)
    have h1 : (1:Int)%(p:Int)^1=1 := by
      apply Int.emod_eq_of_lt (by decide)
      rw [Int.pow_one]
      omega
    have hdepth := depth_of_same_residue (e:=0) (hQ.trans h1.symm) (one_depth hp)
    exact ⟨t,s,ht,hs,by simpa only [Nat.add_zero] using (scale_depth hp0 s 0).mpr hdepth⟩
  · have hlt : (p:Int)<(p:Int)^2 := by
      have h := Int.mul_lt_mul_of_pos_left (show (1:Int)<p by omega) (show (0:Int)<p by omega)
      simpa only [Int.mul_one,Int.pow_succ,Int.pow_one,Int.pow_zero,Int.one_mul] using h
    obtain ⟨t,ht,hQ⟩ := isometry_hits hp hi 2 (a:=p) (Int.natCast_nonneg _) hlt
    have h1 : (p:Int)%(p:Int)^2=(p:Int) := Int.emod_eq_of_lt (Int.natCast_nonneg _) hlt
    have hdepth := depth_of_same_residue (e:=1) (hQ.trans h1.symm) (base_depth hp)
    exact ⟨t,s+1,ht,by omega,(scale_depth hp0 s 1).mpr hdepth⟩

/-- The terminal test is exact. Below the truncation the depth is frozen.
    At or above it, the normalized quotient is the certified isometry. -/
theorem terminal_odd_iff {p s τ start stride : Nat} {R : Nat → Int} {c : Int}
    (hp : 2≤p) (hstride : 0<stride) (hc : Depth (p:Int) τ c)
    (htr : ∀ t, (p:Int)^s∣R (start+stride*t)-c)
    (hiso : s≤τ → Isometry p (fun t => R (start+stride*t)/(p:Int)^s)) :
    (∃ t e : Nat, 0<t ∧ 0<start+stride*t ∧ e%2=1 ∧
      Depth (p:Int) e (R (start+stride*t))) ↔ τ%2=1 ∨ s≤τ := by
  have hpos {t : Nat} (ht : 0<t) : 0<start+stride*t :=
    Nat.lt_of_lt_of_le (Nat.mul_pos hstride ht) (Nat.le_add_left _ _)
  by_cases hf : τ<s
  · constructor
    · rintro ⟨t,e,_,_,he,hde⟩
      have h := depth_unique hde (frozen_depth hf hc (htr t))
      exact Or.inl (h ▸ he)
    · rintro (hodd | hle)
      · exact ⟨1,τ,by decide,hpos (by decide),hodd,frozen_depth hf hc (htr 1)⟩
      · omega
  · have hle : s≤τ := by omega
    constructor
    · intro _
      exact Or.inr hle
    · intro _
      obtain ⟨t,e,ht,he,hd⟩ := scaled_odd hp (hiso hle)
      have hc' := Int.dvd_trans (pow_dvd_of_le (p:Int) hle) hc.1
      have hh := Int.dvd_add (htr t) hc'
      rw [Int.sub_add_cancel] at hh
      rw [Int.mul_ediv_cancel_of_dvd hh] at hd
      exact ⟨t,e,ht,hpos ht,he,hd⟩

theorem identity_isometry (p : Nat) : Isometry p (fun t => (t:Int)) := fun _ _ _ => Iff.rfl


/-- Exercises the lifting branch at the boundary s = tau. -/
theorem saturated_example :
    ∃ t e : Nat, 0<t ∧ 0<0+1*t ∧ e%2=1 ∧ Depth 3 e (9*((0+1*t:Nat):Int)) := by
  apply (terminal_odd_iff (p:=3) (s:=2) (τ:=2) (c:=9) (start:=0) (stride:=1)
    (R:=fun j => 9*j) (by decide) (by decide) (by decide) ?_ ?_).mpr (Or.inr (by decide))
  · intro t
    refine ⟨(t:Int)-1,?_⟩
    simp only [Nat.zero_add,Nat.one_mul]
    grind
  · intro _
    simpa [show (3:Int)^2=9 by decide] using identity_isometry 3

/-- Freezing an even terminal depth excludes every positive index. -/
theorem frozen_even_control :
    ¬ ∃ t e : Nat, 0<t ∧ 0<0+1*t ∧ e%2=1 ∧ Depth 3 e (9+27*((0+1*t:Nat):Int)) := by
  intro h
  have hr := (terminal_odd_iff (p:=3) (s:=3) (τ:=2) (c:=9) (start:=0) (stride:=1)
    (R:=fun j => 9+27*j) (by decide) (by decide) (by decide) ?_ ?_).mp h
  · omega
  · intro t
    refine ⟨t,?_⟩
    simp
    omega
  · intro hbad
    omega

/-- The odd-truncation lifting branch needs only the unit digit. -/
theorem odd_truncation_example :
    ∃ t e : Nat, 0<t ∧ e%2=1 ∧ Depth 3 e ((3:Int)*(t:Int)) :=
  scaled_odd (p:=3) (s:=1) (by decide) (identity_isometry 3)

end TerminalParity

#print axioms TerminalParity.positive_block_onto
#print axioms TerminalParity.isometry_hits
#print axioms TerminalParity.depth_unique
#print axioms TerminalParity.frozen_depth
#print axioms TerminalParity.scaled_odd
#print axioms TerminalParity.terminal_odd_iff
#print axioms TerminalParity.saturated_example
#print axioms TerminalParity.frozen_even_control
#print axioms TerminalParity.odd_truncation_example
