import Std

namespace InertNonresidue

/-- A finite, repetition-free set closed under f has cardinality divisible
    by four when f⁴ is the identity and f² fixes no element. -/
theorem four_cycles (f : Nat → Nat) (l : List Nat) (hn : l.Nodup)
    (hc : ∀ x ∈ l, f x ∈ l)
    (h4 : ∀ x ∈ l, f (f (f (f x))) = x)
    (h2 : ∀ x ∈ l, f (f x) ≠ x) : l.length % 4 = 0 := by
  let n := l.length
  have he : l.length=n := rfl
  clear_value n
  induction n using Nat.strongRecOn generalizing l with
  | ind n ih =>
    cases l with
    | nil => decide
    | cons a tail =>
      let l := a :: tail
      change l.Nodup at hn
      change l.length=n at he
      change ∀ x ∈ l, f x ∈ l at hc
      change ∀ x ∈ l, f (f (f (f x))) = x at h4
      change ∀ x ∈ l, f (f x) ≠ x at h2
      let b := f a
      let c := f b
      let d := f c
      have ha : a ∈ l := List.mem_cons_self
      have hb : b ∈ l := hc a ha
      have hcm : c ∈ l := hc b hb
      have hd : d ∈ l := hc c hcm
      have hab : f a=b := rfl
      have hbc : f b=c := rfl
      have hcd : f c=d := rfl
      have hda : f d=a := h4 a ha
      have hca : c≠a := h2 a ha
      have hdb : d≠b := h2 b hb
      have hba : b≠a := by grind
      have hda' : d≠a := by grind
      have hcb : c≠b := by grind
      have hdc : d≠c := by grind
      let rest := (((l.erase a).erase b).erase c).erase d
      have restN : rest.Nodup := (((hn.erase a).erase b).erase c).erase d
      have members (x : Nat) :
          x ∈ rest ↔ x≠d ∧ x≠c ∧ x≠b ∧ x≠a ∧ x∈l := by
        simp only [rest,List.Nodup.mem_erase_iff (((hn.erase a).erase b).erase c),
          List.Nodup.mem_erase_iff ((hn.erase a).erase b),
          List.Nodup.mem_erase_iff (hn.erase a),List.Nodup.mem_erase_iff hn]
      have bmem : b∈l.erase a := (List.mem_erase_of_ne hba).mpr hb
      have cmem : c∈(l.erase a).erase b :=
        (List.mem_erase_of_ne hcb).mpr ((List.mem_erase_of_ne hca).mpr hcm)
      have dmem : d∈((l.erase a).erase b).erase c :=
        (List.mem_erase_of_ne hdc).mpr
          ((List.mem_erase_of_ne hdb).mpr ((List.mem_erase_of_ne hda').mpr hd))
      have length_eq : rest.length=n-4 := by
        change ((((l.erase a).erase b).erase c).erase d).length=n-4
        rw [List.length_erase_of_mem dmem,List.length_erase_of_mem cmem,
          List.length_erase_of_mem bmem,List.length_erase_of_mem ha,he]
        omega
      have len4 : 4≤n := by
        have hlen : 0 < (((l.erase a).erase b).erase c).length := List.length_pos_of_mem dmem
        rw [List.length_erase_of_mem cmem,List.length_erase_of_mem bmem,
          List.length_erase_of_mem ha,he] at hlen
        omega
      have inject {x y : Nat} (hx : x∈l) (hy : y∈l) (h : f x=f y) : x=y := by
        have h' := congrArg (fun z => f (f (f z))) h
        simpa only [h4 x hx,h4 y hy] using h'
      have closed (x : Nat) (hx : x∈rest) : f x∈rest := by
        obtain ⟨hxd,hxc,hxb,hxa,hxl⟩ := (members x).mp hx
        apply (members (f x)).mpr
        exact ⟨fun h => hxc (inject hxl hcm (h.trans hcd.symm)),
          fun h => hxb (inject hxl hb (h.trans hbc.symm)),
          fun h => hxa (inject hxl ha (h.trans hab.symm)),
          fun h => hxd (inject hxl hd (h.trans hda.symm)),hc x hxl⟩
      have hsmall : rest.length<n := by omega
      have hrest := ih rest.length hsmall rest restN closed
        (fun x hx => h4 x ((members x).mp hx).2.2.2.2)
        (fun x hx => h2 x ((members x).mp hx).2.2.2.2) rfl
      change l.length % 4 = 0
      omega

private theorem mod_mul_congr {m a b c d : Int} (ha : a%m=c%m) (hb : b%m=d%m) :
    (a*b)%m=(c*d)%m := by
  rw [Int.mul_emod a b m,ha,hb,← Int.mul_emod]

/-- A square root of −1 would partition the nonzero residues into four-cycles.
    Primality is unnecessary for this nonresidue assertion. -/
theorem no_root_neg_one {p : Nat} (h4 : p%4=3) (a : Int) :
    (a*a)%(p:Int) ≠ (-1)%(p:Int) := by
  intro hsq
  have hp : 0<(p:Int) := by omega
  let f (x : Nat) := ((a*(x:Int))%(p:Int)).toNat
  let l := List.range' 1 (p-1)
  have mem (x : Nat) : x∈l ↔ 0<x ∧ x<p := by
    simp only [l,List.mem_range'_1]
    omega
  have fcast (x : Nat) : (f x:Int)=(a*(x:Int))%(p:Int) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have twice (x : Nat) (hx : x∈l) : (f (f x):Int)=(p:Int)-(x:Int) := by
    have ⟨hx₀,hxp⟩ := (mem x).mp hx
    calc
      (f (f x):Int) = (a*(a*(x:Int)))%(p:Int) := by
        rw [fcast,fcast]
        exact mod_mul_congr rfl (Int.emod_emod _ _)
      _ = ((-1)*(x:Int))%(p:Int) := by
        rw [← Int.mul_assoc]
        exact mod_mul_congr hsq rfl
      _ = (p:Int)-(x:Int) := by
        rw [Int.neg_one_mul,Int.neg_emod_eq_sub_emod]
        exact Int.emod_eq_of_lt (by omega) (by omega)
  have closed (x : Nat) (hx : x∈l) : f x∈l := by
    have hlt := Int.emod_lt_of_pos (a*(x:Int)) hp
    have hxc := fcast x
    have ⟨hx₀,hxp⟩ := (mem x).mp hx
    have hpos : 0<f x := by
      by_cases h : f x=0
      · have hz : f 0=0 := by simp [f]
        have ht := twice x hx
        rw [h,hz] at ht
        omega
      · omega
    exact (mem _).mpr ⟨hpos,by omega⟩
  have repeats (x : Nat) (hx : x∈l) : f (f (f (f x)))=x := by
    have ht := twice x hx
    have ht' := twice (f (f x)) (closed _ (closed _ hx))
    omega
  have free (x : Nat) (hx : x∈l) : f (f x)≠x := by
    intro h
    have ht := twice x hx
    rw [h] at ht
    omega
  have hcard := four_cycles f l (List.nodup_range' _) closed repeats free
  simp only [l,List.length_range'] at hcard
  omega

end InertNonresidue

#print axioms InertNonresidue.four_cycles
#print axioms InertNonresidue.no_root_neg_one
