import Std

namespace OrderBox

/-- A cap with greatest allowed exponent `maxDepth`. Its semantics needs
    no factorization or primality test. For a prime base it is a valuation cap. -/
structure Cap where
  base : Nat
  maxDepth : Nat
  deriving DecidableEq, Repr

def Cap.forbidden (c : Cap) : Nat := c.base^(c.maxDepth+1)

def Cap.Allows (c : Cap) (k : Nat) : Prop := ¬ c.forbidden∣k

theorem Cap.allows_iff (c : Cap) (k : Nat) :
    c.Allows k ↔ ∀ n : Nat, c.base^n∣k → n≤c.maxDepth := by
  constructor
  · intro hc n hn
    apply Nat.le_of_not_gt
    intro h
    exact hc (Nat.dvd_trans (Nat.pow_dvd_pow c.base (Nat.succ_le_of_lt h)) hn)
  · intro h hd
    have hh := h (c.maxDepth+1) hd
    omega

abbrev Box := List Cap

def Allows (b : Box) (k : Nat) : Prop := ∀ c∈b, c.Allows k

def Admitted (boxes : List Box) (k : Nat) : Prop := ∃ b∈boxes, Allows b k

def Hits (ds : List Nat) (k : Nat) : Prop := ∃ d∈ds, d∣k

def Reduction (d e : Nat) : Prop := ¬ d∣e ∧ ¬ e∣d

/-- Insert unless already covered by a divisor, otherwise drop its multiples. -/
def insert (d : Nat) (ds : List Nat) : List Nat :=
  if ds.any (fun e => decide (e∣d)) then ds
  else d::ds.filter (fun e => decide (¬ d∣e))

theorem hits_insert (d k : Nat) (ds : List Nat) :
    Hits (insert d ds) k ↔ d∣k ∨ Hits ds k := by
  unfold insert
  split
  · rename_i h
    obtain ⟨e,he,hed⟩ := List.any_eq_true.mp h
    constructor
    · exact Or.inr
    · rintro (hd | hh)
      · exact ⟨e,he,Nat.dvd_trans (of_decide_eq_true hed) hd⟩
      · exact hh
  · constructor
    · rintro ⟨e,he,hk⟩
      rcases List.mem_cons.mp he with rfl | he
      · exact Or.inl hk
      · exact Or.inr ⟨e,(List.mem_filter.mp he).1,hk⟩
    · rintro (hd | ⟨e,he,hk⟩)
      · exact ⟨d,List.mem_cons_self,hd⟩
      · by_cases hde : d∣e
        · exact ⟨d,List.mem_cons_self,Nat.dvd_trans hde hk⟩
        · exact ⟨e,List.mem_cons_of_mem _ (List.mem_filter.mpr ⟨he,decide_eq_true hde⟩),hk⟩

theorem insert_pairwise (d : Nat) {ds : List Nat} (hds : ds.Pairwise Reduction) :
    (insert d ds).Pairwise Reduction := by
  unfold insert
  split
  · exact hds
  · rename_i h
    apply List.pairwise_cons.mpr
    refine ⟨?_,hds.filter _⟩
    intro e he
    obtain ⟨hm,hn⟩ := List.mem_filter.mp he
    refine ⟨of_decide_eq_true hn,?_⟩
    intro hd
    exact h (List.any_eq_true.mpr ⟨e,hm,decide_eq_true hd⟩)

private theorem insert_subset {d e : Nat} {ds : List Nat} (h : e∈insert d ds) :
    e∈d::ds := by
  unfold insert at h
  split at h
  · exact List.mem_cons_of_mem _ h
  · rcases List.mem_cons.mp h with rfl | hm
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (List.mem_filter.mp hm).1

def minimize : List Nat → List Nat
  | [] => []
  | d::ds => insert d (minimize ds)

theorem hits_minimize (ds : List Nat) (k : Nat) : Hits (minimize ds) k ↔ Hits ds k := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    rw [minimize,hits_insert,ih]
    constructor
    · rintro (hd | ⟨e,he,hk⟩)
      · exact ⟨d,List.mem_cons_self,hd⟩
      · exact ⟨e,List.mem_cons_of_mem _ he,hk⟩
    · rintro ⟨e,he,hk⟩
      rcases List.mem_cons.mp he with rfl | he
      · exact Or.inl hk
      · exact Or.inr ⟨e,he,hk⟩

theorem minimize_pairwise (ds : List Nat) : (minimize ds).Pairwise Reduction := by
  induction ds with
  | nil => exact List.Pairwise.nil
  | cons d ds ih => exact insert_pairwise d ih

theorem minimize_subset {ds : List Nat} {d : Nat} (h : d∈minimize ds) : d∈ds := by
  induction ds with
  | nil => exact h
  | cons e ds ih =>
    rcases List.mem_cons.mp (insert_subset h) with rfl | hm
    · exact List.mem_cons_self
    · exact List.mem_cons_of_mem _ (ih hm)

def join (ds es : List Nat) : List Nat := ds.flatMap fun d => es.map fun e => Nat.lcm d e

theorem mem_join {ds es : List Nat} {f : Nat} :
    f∈join ds es ↔ ∃ d∈ds, ∃ e∈es, Nat.lcm d e=f := by
  simp only [join,List.mem_flatMap,List.mem_map]

theorem hits_join (ds es : List Nat) (k : Nat) : Hits (join ds es) k ↔ Hits ds k ∧ Hits es k := by
  constructor
  · rintro ⟨f,hf,hk⟩
    obtain ⟨d,hd,e,he,rfl⟩ := mem_join.mp hf
    exact ⟨⟨d,hd,(Nat.lcm_dvd_iff.mp hk).1⟩,⟨e,he,(Nat.lcm_dvd_iff.mp hk).2⟩⟩
  · rintro ⟨⟨d,hd,hdk⟩,⟨e,he,hek⟩⟩
    exact ⟨_,mem_join.mpr ⟨d,hd,e,he,rfl⟩,Nat.lcm_dvd_iff.mpr ⟨hdk,hek⟩⟩

/-- A list of order boxes compiles by joining with one box and minimizing
    at each step. The empty union admits no order. -/
def compile : List Box → List Nat
  | [] => [1]
  | b::bs => minimize (join (b.map Cap.forbidden) (compile bs))

theorem hits_caps (b : Box) (k : Nat) : Hits (b.map Cap.forbidden) k ↔ ¬ Allows b k := by
  simp only [Hits,List.mem_map,Allows,Cap.Allows]
  constructor
  · rintro ⟨_,⟨c,hc,rfl⟩,hd⟩ ha
    exact ha c hc hd
  · classical
    intro h
    apply Classical.byContradiction
    intro hn
    apply h
    intro c hc hd
    exact hn ⟨_,⟨c,hc,rfl⟩,hd⟩

/-- Both directions hold at every order, and therefore in particular for k>0. -/
theorem compile_correct (bs : List Box) (k : Nat) :
    Hits (compile bs) k ↔ ¬ Admitted bs k := by
  induction bs with
  | nil => simp [compile,Hits,Admitted]
  | cons b bs ih =>
    rw [compile,hits_minimize,hits_join,hits_caps,ih]
    simp only [Admitted,List.mem_cons]
    constructor
    · rintro ⟨hb,hbs⟩ ⟨c,hc,ha⟩
      rcases hc with rfl | hc
      · exact hb ha
      · exact hbs ⟨c,hc,ha⟩
    · intro h
      exact ⟨fun ha => h ⟨b,Or.inl rfl,ha⟩,
        fun ⟨c,hc,ha⟩ => h ⟨c,Or.inr hc,ha⟩⟩

theorem compile_pairwise (bs : List Box) : (compile bs).Pairwise Reduction := by
  cases bs with
  | nil => simp [compile]
  | cons b bs => exact minimize_pairwise _

/-- Whether f is exactly an lcm formed from one failed cap in each box. -/
def ChoiceLCM : List Box → Nat → Prop
  | [], f => f=1
  | b::bs, f => ∃ c∈b, ∃ d, ChoiceLCM bs d ∧ Nat.lcm c.forbidden d=f

theorem compile_provenance {bs : List Box} {f : Nat} (hf : f∈compile bs) : ChoiceLCM bs f := by
  induction bs generalizing f with
  | nil => simpa [compile,ChoiceLCM] using hf
  | cons b bs ih =>
    change f∈minimize (join (b.map Cap.forbidden) (compile bs)) at hf
    obtain ⟨x,hx,d,hd,heq⟩ := mem_join.mp (minimize_subset hf)
    obtain ⟨c,hc,hcx⟩ := List.mem_map.mp hx
    exact ⟨c,hc,d,ih hd,by rw [hcx,heq]⟩

/-- Any selected lcm is covered by the compiler at that very order. -/
theorem choice_hits {bs : List Box} {f : Nat} (hf : ChoiceLCM bs f) : Hits (compile bs) f := by
  induction bs generalizing f with
  | nil =>
    change f=1 at hf
    subst f
    exact ⟨1,List.mem_cons_self,Nat.dvd_refl _⟩
  | cons b bs ih =>
    obtain ⟨c,hc,d,hd,rfl⟩ := hf
    obtain ⟨e,he,hed⟩ := ih hd
    rw [compile,hits_minimize,hits_join]
    exact ⟨⟨_,List.mem_map_of_mem hc,Nat.dvd_lcm_left _ _⟩,
      ⟨e,he,Nat.dvd_trans hed (Nat.dvd_lcm_right _ _)⟩⟩

private theorem eq_of_mem_dvd {ds : List Nat} (h : ds.Pairwise Reduction)
    {a b : Nat} (ha : a∈ds) (hb : b∈ds) (hab : a∣b) : a=b := by
  induction ds with
  | nil => exact False.elim (List.not_mem_nil ha)
  | cons d ds ih =>
    obtain ⟨hh,ht⟩ := List.pairwise_cons.mp h
    rcases List.mem_cons.mp ha with had | ham
    · rcases List.mem_cons.mp hb with hbd | hbm
      · exact had.trans hbd.symm
      · exact False.elim ((hh b hbm).1 (had ▸ hab))
    · rcases List.mem_cons.mp hb with hbd | hbm
      · exact False.elim ((hh a ham).2 (hbd ▸ hab))
      · exact ih ht ham hbm

/-- The compiler returns exactly the divisibility-minimal blocked orders. -/
theorem compile_minimal (bs : List Box) (d : Nat) :
    d∈compile bs ↔
      (¬ Admitted bs d) ∧ (∀ e, e∣d → (¬ Admitted bs e) → e=d) := by
  constructor
  · intro hd
    refine ⟨(compile_correct bs d).mp ⟨d,hd,Nat.dvd_refl _⟩,?_⟩
    intro e he hbad
    obtain ⟨f,hf,hfe⟩ := (compile_correct bs e).mpr hbad
    have hfd := Nat.dvd_trans hfe he
    have h := eq_of_mem_dvd (compile_pairwise bs) hf hd hfd
    subst f
    exact Nat.dvd_antisymm he hfe
  · rintro ⟨hbad,hmin⟩
    obtain ⟨e,he,hed⟩ := (compile_correct bs d).mpr hbad
    have hd := hmin e hed ((compile_correct bs e).mp ⟨e,he,Nat.dvd_refl _⟩)
    simpa only [hd] using he

/-- The selected lcms themselves have exactly the same minimal elements. -/
theorem compile_minimal_lcm (bs : List Box) (f : Nat) :
    f∈compile bs ↔ ChoiceLCM bs f ∧
      ∀ e, ChoiceLCM bs e → e∣f → e=f := by
  constructor
  · intro hf
    refine ⟨compile_provenance hf,?_⟩
    intro e he hef
    obtain ⟨d,hd,hde⟩ := choice_hits he
    have hdf := eq_of_mem_dvd (compile_pairwise bs) hd hf (Nat.dvd_trans hde hef)
    rw [hdf] at hde
    exact Nat.dvd_antisymm hef hde
  · rintro ⟨hf,hmin⟩
    obtain ⟨e,he,hef⟩ := choice_hits hf
    have h := hmin e (compile_provenance he) hef
    simpa only [h] using he

theorem empty_union : compile []=[1] := rfl

theorem unconstrained_box : compile [[]]=[] := rfl

/-- Shared factors require lcm. Also exercises duplicate and dominated caps. -/
theorem shared_factor_control :
    compile [[⟨2,0⟩,⟨2,0⟩,⟨2,1⟩],[⟨2,1⟩]]=[4] ∧ ¬ (8∣(4:Nat)) := by decide

end OrderBox

#print axioms OrderBox.Cap.allows_iff
#print axioms OrderBox.hits_minimize
#print axioms OrderBox.compile_correct
#print axioms OrderBox.compile_pairwise
#print axioms OrderBox.compile_provenance
#print axioms OrderBox.compile_minimal
#print axioms OrderBox.compile_minimal_lcm
#print axioms OrderBox.shared_factor_control
