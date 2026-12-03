import SignedDigitCRT

namespace FiniteSignedJoin

open SignedDigitCRT JointReceiverCut

/-- A finite frontier covers the canonical reductions of all admissible labels.
Its generators can be sparse enumerators or separate algebraic certificates. -/
def Covers (c : Input) (q : Nat) (xs : List Label) : Prop :=
  ∀ w, At q c w → ∃ v ∈ xs, AgreeAt q w v

def Exact (c : Input) (q : Nat) (xs : List Label) : Prop :=
  Covers c q xs ∧ ∀ v ∈ xs, At q c v

private theorem agree_trans {q : Nat} {a b c : Label}
    (h : AgreeAt q a b) (g : AgreeAt q b c) : AgreeAt q a c :=
  ⟨h.1.trans g.1,h.2.1.trans g.2.1,h.2.2.1.trans g.2.2.1,
    h.2.2.2.1.trans g.2.2.2.1,h.2.2.2.2.1.trans g.2.2.2.2.1,
    h.2.2.2.2.2.trans g.2.2.2.2.2⟩

private theorem agree_symm {q : Nat} {a b : Label} (h : AgreeAt q a b) :
    AgreeAt q b a :=
  ⟨h.1.symm,h.2.1.symm,h.2.2.1.symm,h.2.2.2.1.symm,h.2.2.2.2.1.symm,h.2.2.2.2.2.symm⟩

private theorem key_of_agree {p q : Nat} {a b u : Label}
    (h : AgreeAt p u a) (g : AgreeAt q u b) : bucketKey p q a = bucketKey p q b := by
  have reduce {n m : Nat} (d : n ∣ m) {x y : Int}
      (hxy : Cong (rootMod m:Int) x y) : Cong (rootMod n:Int) x y := by
    apply cong_iff_dvd.mpr
    exact Int.dvd_trans (Int.ofNat_dvd.mpr (Nat.mul_dvd_mul_left 26 d)) (cong_iff_dvd.mp hxy)
  have left := Nat.gcd_dvd_left p q
  have right := Nat.gcd_dvd_right p q
  exact Prod.ext ((reduce left h.1).symm.trans (reduce right g.1))
    ((reduce left h.2.1).symm.trans (reduce right g.2.1))

/-- Tests only the supplied keys. It can terminate immediately on an empty frontier. -/
def hasMatch (p q : Nat) (xs ys : List Label) : Bool :=
  xs.any fun x => ys.any fun y => decide (bucketKey p q x = bucketKey p q y)

theorem hasMatch_iff {p q : Nat} {xs ys : List Label} :
    hasMatch p q xs ys = true ↔
      ∃ x ∈ xs, ∃ y ∈ ys, bucketKey p q x = bucketKey p q y := by
  simp [hasMatch, List.any_eq_true]

theorem no_match_empty {c : Input} {p q : Nat} {xs ys : List Label}
    (hx : Covers c p xs) (hy : Covers c q ys) (h : hasMatch p q xs ys = false) :
    Covers c (p.lcm q) [] := by
  intro w hw
  obtain ⟨hp,hq⟩ := (at_lcm_iff p q c w).mp hw
  obtain ⟨x,hx,ha⟩ := hx w hp
  obtain ⟨y,hy,hb⟩ := hy w hq
  have yes := hasMatch_iff.mpr ⟨x,hx,y,hy,key_of_agree ha hb⟩
  simp [h] at yes

theorem match_iff_survives {c : Input} {p q : Nat} {xs ys : List Label}
    (hx : Exact c p xs) (hy : Exact c q ys) :
    hasMatch p q xs ys = true ↔ ∃ w, At (p.lcm q) c w := by
  constructor
  · intro h
    obtain ⟨x,hx',y,hy',hk⟩ := hasMatch_iff.mp h
    have hu := hx.2 x hx'
    have hv := hy.2 y hy'
    obtain ⟨w,_,_,hw⟩ := glue_iff.mpr ⟨hu,hv,(bucketKey_iff hu hv).mp hk⟩
    exact ⟨w,hw⟩
  · rintro ⟨w,hw⟩
    obtain ⟨hp,hq⟩ := (at_lcm_iff p q c w).mp hw
    obtain ⟨x,hx',ha⟩ := hx.1 w hp
    obtain ⟨y,hy',hb⟩ := hy.1 w hq
    exact hasMatch_iff.mpr ⟨x,hx',y,hy',key_of_agree ha hb⟩

/-- To check a nonempty merge, provide one output for each matching pair and
check every output row. The search for such rows is external to this lemma. -/
structure Merge (c : Input) (p q : Nat) (xs ys zs : List Label) : Prop where
  lifts : ∀ x ∈ xs, ∀ y ∈ ys, bucketKey p q x = bucketKey p q y →
    ∃ z ∈ zs, AgreeAt p z x ∧ AgreeAt q z y
  sound : ∀ z ∈ zs, At (p.lcm q) c z

private instance (c : Input) (q : Nat) (w : Label) : Decidable (At q c w) := by
  unfold At
  infer_instance

private instance (q : Nat) (w v : Label) : Decidable (AgreeAt q w v) := by
  unfold AgreeAt
  infer_instance

/-- Check a supplied merge using only its finite frontiers. -/
def checkMerge (c : Input) (p q : Nat) (xs ys zs : List Label) : Bool :=
  zs.all (fun z => decide (At (p.lcm q) c z)) &&
  xs.all (fun x => ys.all (fun y =>
    if bucketKey p q x = bucketKey p q y then
      zs.any (fun z => decide (AgreeAt p z x ∧ AgreeAt q z y))
    else true))

theorem checkMerge_iff {c : Input} {p q : Nat} {xs ys zs : List Label} :
    checkMerge c p q xs ys zs = true ↔ Merge c p q xs ys zs := by
  simp only [checkMerge,Bool.and_eq_true,List.all_eq_true,decide_eq_true_eq]
  constructor
  · rintro ⟨hs,hm⟩
    refine ⟨?_,hs⟩
    intro x hx y hy hk
    simpa only [if_pos hk,List.any_eq_true,decide_eq_true_eq] using hm x hx y hy
  · intro hm
    refine ⟨hm.sound,?_⟩
    intro x hx y hy
    by_cases hk : bucketKey p q x = bucketKey p q y
    · simpa only [if_pos hk,List.any_eq_true,decide_eq_true_eq] using hm.lifts x hx y hy hk
    · simp [hk]

theorem empty_merge {c : Input} {p q : Nat} {xs ys : List Label}
    (h : hasMatch p q xs ys = false) : Merge c p q xs ys [] := by
  constructor
  · intro x hx y hy hk
    have yes := hasMatch_iff.mpr ⟨x,hx,y,hy,hk⟩
    simp [h] at yes
  · intro z hz
    exact (List.not_mem_nil hz).elim

theorem merge_exact {c : Input} {p q : Nat} {xs ys zs : List Label}
    (hx : Covers c p xs) (hy : Covers c q ys) (hm : Merge c p q xs ys zs) :
    Exact c (p.lcm q) zs := by
  refine ⟨?_,hm.sound⟩
  intro w hw
  obtain ⟨hp,hq⟩ := (at_lcm_iff p q c w).mp hw
  obtain ⟨x,hx,ha⟩ := hx w hp
  obtain ⟨y,hy,hb⟩ := hy w hq
  obtain ⟨z,hz,za,zb⟩ := hm.lifts x hx y hy (key_of_agree ha hb)
  exact ⟨z,hz,agree_lcm_iff.mpr
    ⟨agree_trans ha (agree_symm za),agree_trans hb (agree_symm zb)⟩⟩

def period (base : Nat) (depths : List Nat) : Nat :=
  depths.foldl Nat.lcm base

theorem period_iff (c : Input) (w : Label) (base : Nat) (depths : List Nat) :
    At (period base depths) c w ↔ At base c w ∧ ∀ q ∈ depths, At q c w := by
  induction depths generalizing base with
  | nil => simp [period]
  | cons q qs ih =>
    change At (period (base.lcm q) qs) c w ↔ _
    rw [ih,at_lcm_iff]
    simp only [List.mem_cons]
    constructor
    · rintro ⟨⟨hb,hq⟩,ht⟩
      refine ⟨hb,?_⟩
      rintro r (rfl | hr)
      · exact hq
      · exact ht r hr
    · rintro ⟨hb,hh⟩
      exact ⟨⟨hb,hh q (Or.inl rfl)⟩,fun r hr => hh r (Or.inr hr)⟩

inductive Chain (c : Input) : Nat → List Label → List Nat → List Label → Prop where
  | done : Chain c p xs [] xs
  | step : Exact c q ys → Merge c p q xs ys zs →
      Chain c (p.lcm q) zs rest out → Chain c p xs (q::rest) out

theorem chain_exact {c : Input} {p : Nat} {xs zs : List Label} {qs : List Nat}
    (hx : Exact c p xs) (h : Chain c p xs qs zs) :
    Exact c (period p qs) zs := by
  induction h with
  | done => exact hx
  | step hy hm _ ih => exact ih (merge_exact hx.1 hy.1 hm)

theorem panel_empty_local {c : Input} {p q : Nat} {qs : List Nat}
    (hq : q = p ∨ q ∈ qs) (h : Covers c q []) :
    Covers c (period p qs) [] := by
  intro w hw
  obtain ⟨hp,ht⟩ := (period_iff c w p qs).mp hw
  obtain ⟨v,hv,_⟩ := h w (hq.elim (fun e => e ▸ hp) (ht q))
  exact (List.not_mem_nil hv).elim

theorem panel_empty_pair {c : Input} {base p q : Nat} {qs : List Nat}
    (hp : p = base ∨ p ∈ qs) (hq : q = base ∨ q ∈ qs)
    {xs ys : List Label} (hx : Covers c p xs) (hy : Covers c q ys)
    (h : hasMatch p q xs ys = false) :
    Covers c (period base qs) [] := by
  intro w hw
  obtain ⟨hb,ht⟩ := (period_iff c w base qs).mp hw
  obtain ⟨v,hv,_⟩ := no_match_empty hx hy h w ((at_lcm_iff p q c w).mpr
    ⟨hp.elim (fun e => e ▸ hb) (ht p),hq.elim (fun e => e ▸ hb) (ht q)⟩)
  exact (List.not_mem_nil hv).elim

theorem empty_cover_iff {c : Input} {q : Nat} :
    Covers c q [] ↔ ¬ ∃ w, At q c w := by
  constructor
  · rintro h ⟨w,hw⟩
    obtain ⟨x,hx,_⟩ := h w hw
    exact List.not_mem_nil hx
  · exact fun h w hw => (h ⟨w,hw⟩).elim

/-- A physical or signed restriction can narrow the frontiers. Each list
must cover the reduction of every label allowed by the same restriction. -/
def ProjectedCover (P : Label → Prop) (q : Nat) (xs : List Label) : Prop :=
  ∀ w, P w → ∃ x ∈ xs, AgreeAt q w x

theorem reject_projected {P : Label → Prop} {p q : Nat} {xs ys : List Label}
    (hx : ProjectedCover P p xs) (hy : ProjectedCover P q ys)
    (h : hasMatch p q xs ys = false) : ¬ ∃ w, P w := by
  rintro ⟨w,hw⟩
  obtain ⟨x,hx,ha⟩ := hx w hw
  obtain ⟨y,hy,hb⟩ := hy w hw
  have yes := hasMatch_iff.mpr ⟨x,hx,y,hy,key_of_agree ha hb⟩
  simp [h] at yes

private def controlInput : Input := ⟨0,676,2704,26,104⟩
private def controlPlus : Label := ⟨26,52,1,39,3,-2⟩
private def controlMinus : Label := ⟨-26,52,3,13,-3,2⟩

theorem same_marginals_wrong_join :
    At 18 controlInput controlPlus ∧ At 45 controlInput controlMinus ∧
    hasMatch 18 45 [controlPlus] [controlMinus] = false ∧
    hasMatch 18 45 [controlPlus] [controlPlus] = true := by
  unfold At Cong controlInput controlPlus controlMinus
  decide

theorem merge_checker_control :
    checkMerge controlInput 18 45 [controlPlus] [controlPlus] [controlPlus] = true ∧
    checkMerge controlInput 18 45 [controlPlus] [controlPlus] [] = false ∧
    checkMerge controlInput 18 45 [controlPlus] [controlMinus] [] = true := by
  decide

/-- A second step cannot restore an empty first frontier. -/
theorem rejected_signed_constraints :
    ¬ ∃ w, (∀ q ∈ ([18,45,125] : List Nat), At q controlInput w) ∧
      AgreeAt 18 w controlPlus ∧ AgreeAt 45 w controlMinus := by
  apply reject_projected (xs := [controlPlus]) (ys := [controlMinus])
  · intro w h
    exact ⟨_,List.mem_cons_self,h.2.1⟩
  · intro w h
    exact ⟨_,List.mem_cons_self,h.2.2⟩
  · exact same_marginals_wrong_join.2.2.1

end FiniteSignedJoin

#print axioms FiniteSignedJoin.hasMatch_iff
#print axioms FiniteSignedJoin.no_match_empty
#print axioms FiniteSignedJoin.match_iff_survives
#print axioms FiniteSignedJoin.merge_exact
#print axioms FiniteSignedJoin.period_iff
#print axioms FiniteSignedJoin.chain_exact
#print axioms FiniteSignedJoin.panel_empty_local
#print axioms FiniteSignedJoin.panel_empty_pair
#print axioms FiniteSignedJoin.empty_cover_iff
#print axioms FiniteSignedJoin.reject_projected
#print axioms FiniteSignedJoin.same_marginals_wrong_join
#print axioms FiniteSignedJoin.rejected_signed_constraints
#print axioms FiniteSignedJoin.empty_merge
#print axioms FiniteSignedJoin.checkMerge_iff
#print axioms FiniteSignedJoin.merge_checker_control
