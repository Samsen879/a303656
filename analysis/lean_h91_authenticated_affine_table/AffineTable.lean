import NestedParity

namespace AffineTable

open AffineCycle NestedParity

structure Row where
  intercept : Int
  slope : Int
  inverse : Int
  child : Class

def rowCheck (p : Int) (parent : Class) (r : Row) : Bool :=
  decide (Congr p (r.slope*r.inverse) 1) &&
  (decide (r.child.period = parent.period*p) &&
    decide (r.child.residue = parent.residue+parent.period*digit p r.intercept r.inverse))

def rowsCheck (p : Int) (parent : Class) : List Row → Bool
  | [] => true
  | r::rest => rowCheck p parent r && rowsCheck p r.child rest

def stepAt (parent : Class) (j : Int) : Int := parent.residue+parent.period*j

/-- Only residue-level truth and periodicity are needed from the source. -/
structure StepSource (v : Int → Nat) (p : Int) (d : Nat) (parent : Class) (row : Row) : Prop where
  periodic : ∀ j, d+1 ≤ v (stepAt parent j) ↔ d+1 ≤ v (stepAt parent (j%p))
  onResidues : ∀ j, 0 ≤ j → j < p →
    (d+1 ≤ v (stepAt parent j) ↔ Congr p (row.intercept+j*row.slope) 0)

def RowsSource (v : Int → Nat) (p : Int) (d : Nat) (parent : Class) : List Row → Prop
  | [] => True
  | r::rest => StepSource v p d parent r ∧ RowsSource v p (d+1) r.child rest

theorem step_source_iff {v : Int → Nat} {p : Int} {d : Nat} {parent : Class} {row : Row}
    (hp : 0 < p) (hs : StepSource v p d parent row) (j : Int) :
    d+1 ≤ v (stepAt parent j) ↔ Congr p (row.intercept+j*row.slope) 0 := by
  have hc : Congr p (row.intercept+(j%p)*row.slope) (row.intercept+j*row.slope) :=
    Congr.add rfl (Congr.mul (Int.emod_emod j p) rfl)
  exact (hs.periodic j).trans ((hs.onResidues _ (Int.emod_nonneg _ (by omega))
    (Int.emod_lt_of_pos j hp)).trans ⟨fun h => hc.symm.trans h,fun h => hc.trans h⟩)

theorem step_source_of_affine {v : Int → Nat} {p : Int} {d : Nat} {parent : Class} {row : Row}
    (h : ∀ j, d+1 ≤ v (stepAt parent j) ↔ Congr p (row.intercept+j*row.slope) 0) :
    StepSource v p d parent row := by
  refine ⟨?_,fun j _ _ => h j⟩
  intro j
  have hc : Congr p (row.intercept+(j%p)*row.slope) (row.intercept+j*row.slope) :=
    Congr.add rfl (Congr.mul (Int.emod_emod j p) rfl)
  exact (h j).trans ((show Congr p (row.intercept+j*row.slope) 0 ↔
    Congr p (row.intercept+(j%p)*row.slope) 0 from
    ⟨fun hh => hc.trans hh,fun hh => hc.symm.trans hh⟩).trans (h (j%p)).symm)

private theorem in_parent_coordinates {parent : Class} {x : Int} (hx : parent.contains x) :
    ∃ j : Int, x = stepAt parent j := by
  obtain ⟨j,h⟩ := congr_iff_dvd.mp hx
  exact ⟨j,by unfold stepAt; omega⟩

/-- Validation pins the unique affine child, including the residue and period. -/
theorem checked_row {p : Int} {parent : Class} {row : Row} {v : Int → Nat} {d : Nat}
    (hp : 0 < p) (hm : 0 < parent.period) (hCheck : rowCheck p parent row = true)
    (hSource : StepSource v p d parent row) :
    Refines parent row.child ∧ 0 < row.child.period ∧
      (∀ x, parent.contains x → (row.child.contains x ↔ d+1 ≤ v x)) := by
  simp only [rowCheck,Bool.and_eq_true_iff,decide_eq_true_eq] at hCheck
  obtain ⟨hInv,hPeriod,hRes⟩ := hCheck
  refine ⟨⟨hm,hPeriod ▸ Int.dvd_mul_right _ _,?_⟩,
    hPeriod ▸ Int.mul_pos hm hp,?_⟩
  · apply congr_iff_dvd.mpr
    rw [hRes,show parent.residue+parent.period*digit p row.intercept row.inverse-
      parent.residue = parent.period*digit p row.intercept row.inverse by omega]
    exact Int.dvd_mul_right _ _
  · intro x hx
    obtain ⟨j,rfl⟩ := in_parent_coordinates hx
    rw [step_source_iff hp hSource, unit_affine_zero hInv]
    change Congr row.child.period (stepAt parent j) row.child.residue ↔
      Congr p j (-(row.intercept*row.inverse))
    rw [hPeriod,hRes]
    let k := digit p row.intercept row.inverse
    have he : stepAt parent j-(parent.residue+parent.period*k) = parent.period*(j-k) := by
      unfold stepAt
      grind
    change Congr (parent.period*p) (stepAt parent j) (parent.residue+parent.period*k) ↔ _
    rw [congr_iff_dvd,he,Int.mul_dvd_mul_iff_left (Int.ne_of_gt hm)]
    rw [← congr_iff_dvd]
    change j%p = k%p ↔ j%p = (-(row.intercept*row.inverse))%p
    unfold k digit
    rw [Int.emod_emod]

/-- Calibrated and Nested are constructed by folding the authenticated finite rows. -/
theorem checked_rows {p : Int} {parent : Class} {rows : List Row} {v : Int → Nat} {d : Nat}
    (hp : 0 < p) (hm : 0 < parent.period) (hCheck : rowsCheck p parent rows = true)
    (hSource : RowsSource v p d parent rows)
    (hRoot : ∀ x, parent.contains x → d ≤ v x) :
    Nested parent (rows.map Row.child) ∧ Calibrated v d parent (rows.map Row.child) := by
  induction rows generalizing parent d with
  | nil => exact ⟨hm,hRoot⟩
  | cons row rest ih =>
    have hBool := Bool.and_eq_true_iff.mp hCheck
    obtain ⟨hRef,hPos,hStep⟩ := checked_row hp hm hBool.1 hSource.1
    have hLower : ∀ x, row.child.contains x → d+1 ≤ v x :=
      fun x hx => (hStep x (refines_subset hRef hx)).mp hx
    obtain ⟨hNest,hCal⟩ := ih hPos hBool.2 hSource.2 hLower
    exact ⟨⟨hRef,hNest⟩, ⟨hRoot,hStep,hCal⟩⟩

/-- Stopping a finite table leaves exactly its terminal class unresolved. -/
theorem checked_stop {p : Int} {parent : Class} {rows : List Row} {v : Int → Nat} {d : Nat}
    (hp : 0 < p) (hm : 0 < parent.period) (hCheck : rowsCheck p parent rows = true)
    (hSource : RowsSource v p d parent rows)
    (hRoot : ∀ x, parent.contains x → d ≤ v x) (x : Int) :
    let verdict := classify d parent (rows.map Row.child) x
    (∀ e, verdict = .exact e → v x = e) ∧
      (verdict = .unresolved ↔ (terminal parent (rows.map Row.child)).contains x) ∧
      (verdict = .unresolved → d+rows.length ≤ v x) := by
  obtain ⟨hNest,hCal⟩ := checked_rows hp hm hCheck hSource hRoot
  have hV := (verdict_correct (x := x) hCal).2
  exact ⟨hV.1,unresolved_iff_terminal hNest,by simpa only [List.length_map] using hV.2⟩

structure Trace where
  residue : Int
  rows : List Row

structure PrimeTable where
  prime : Nat
  depth : Nat
  period : Int
  roots : List Int
  traces : List Trace

def PrimeTable.root (t : PrimeTable) (r : Int) : Class := ⟨r,t.period⟩

def PrimeTable.decode (t : PrimeTable) (tr : Trace) : Branch :=
  ⟨t.prime,t.depth,t.root tr.residue,tr.rows.map Row.child⟩

def tableCheck (t : PrimeTable) : Bool :=
  decide (0 < t.prime ∧ 0 < t.period) &&
    (t.roots.all (fun r => decide (0 ≤ r ∧ r < t.period) &&
      t.traces.any (fun tr => decide (tr.residue = r))) &&
     t.traces.all (fun tr => decide (tr.residue ∈ t.roots) &&
      rowsCheck t.prime (t.root tr.residue) tr.rows))

theorem table_check_spec {t : PrimeTable} :
    tableCheck t = true ↔
      (0 < t.prime ∧ 0 < t.period) ∧
      (∀ r ∈ t.roots, (0 ≤ r ∧ r < t.period) ∧ ∃ tr ∈ t.traces, tr.residue = r) ∧
      (∀ tr ∈ t.traces, tr.residue ∈ t.roots ∧
        rowsCheck t.prime (t.root tr.residue) tr.rows = true) := by
  simp only [tableCheck,Bool.and_eq_true_iff,decide_eq_true_eq,List.all_eq_true,List.any_eq_true]

/-- Periodicity at the cut and a finite canonical-residue equivalence are the root source contract. -/
structure RootSource (v : Int → Nat) (t : PrimeTable) : Prop where
  periodic : ∀ x, t.depth ≤ v x ↔ t.depth ≤ v (x%t.period)
  onResidues : ∀ r, 0 ≤ r → r < t.period → (t.depth ≤ v r ↔ r ∈ t.roots)

theorem root_source_iff {t : PrimeTable} {v : Int → Nat} (hT : 0 < t.period)
    (hs : RootSource v t) (x : Int) : t.depth ≤ v x ↔ x%t.period ∈ t.roots :=
  (hs.periodic x).trans
    (hs.onResidues _ (Int.emod_nonneg _ (by omega)) (Int.emod_lt_of_pos _ hT))

/-- Deleting both a root and its trace still requires changing the authenticated root evidence. -/
theorem missing_root_breaks_source {t : PrimeTable} {v : Int → Nat} {r : Int}
    (hl : 0 ≤ r) (hu : r < t.period) (hv : t.depth ≤ v r) (hMiss : r ∉ t.roots) :
    ¬ RootSource v t := fun hs => hMiss ((hs.onResidues r hl hu).mp hv)

structure TableSource (v : Int → Nat) (allowed : Int → Prop) (t : PrimeTable) : Prop where
  roots : RootSource v t
  rows : ∀ tr ∈ t.traces, RowsSource v t.prime t.depth (t.root tr.residue) tr.rows
  shallowEven : ∀ x, allowed x → v x < t.depth → v x%2 = 0

/-- A validated trace gets its initial valuation bound from the finite root table. -/
theorem checked_trace {v : Int → Nat} {allowed : Int → Prop} {t : PrimeTable} {tr : Trace}
    (hCheck : tableCheck t = true) (hs : TableSource v allowed t) (hTr : tr ∈ t.traces) :
    let b := t.decode tr
    Nested b.root b.children ∧ Calibrated v b.depth b.root b.children := by
  obtain ⟨⟨hp,hT⟩,hRoots,hRows⟩ := table_check_spec.mp hCheck
  obtain ⟨hMem,hRowsChecked⟩ := hRows tr hTr
  have hCanon := (hRoots _ hMem).1
  refine checked_rows (by omega) hT hRowsChecked (hs.rows tr hTr) ?_
  intro x hx
  apply (root_source_iff hT hs.roots x).mpr
  have hRem : x%t.period = tr.residue :=
    Eq.trans (show x%t.period = tr.residue%t.period from hx) (Int.emod_eq_of_lt hCanon.1 hCanon.2)
  rwa [hRem]

/-- Cover every retained odd valuation by a decoded root trace. -/
theorem checked_table_covers {v : Int → Nat} {allowed : Int → Prop} {t : PrimeTable}
    (hCheck : tableCheck t = true) (hs : TableSource v allowed t) {x : Int}
    (hx : allowed x) (hOdd : v x%2 = 1) :
    ∃ tr ∈ t.traces, (t.root tr.residue).contains x := by
  obtain ⟨⟨_,hT⟩,hRoots,_⟩ := table_check_spec.mp hCheck
  have hd : t.depth ≤ v x := by
    by_cases h : t.depth ≤ v x
    · exact h
    · have he := hs.shallowEven x hx (by omega)
      omega
  have hMem := (root_source_iff hT hs.roots x).mp hd
  obtain ⟨tr,htr,hres⟩ := (hRoots _ hMem).2
  refine ⟨tr,htr,?_⟩
  change x%t.period = tr.residue%t.period
  rw [hres,Int.emod_emod]

def decode (tables : List PrimeTable) : List Branch :=
  tables.flatMap (fun t => t.traces.map t.decode)

def panelCheck (primes : List Nat) (tables : List PrimeTable) : Bool :=
  (tables.all (fun t => decide (t.prime ∈ primes) && tableCheck t)) &&
  (primes.all (fun p => tables.any (fun t => decide (t.prime = p))))

theorem panel_check_spec {primes : List Nat} {tables : List PrimeTable} :
    panelCheck primes tables = true ↔
      (∀ t ∈ tables, t.prime ∈ primes ∧ tableCheck t = true) ∧
      (∀ p ∈ primes, ∃ t ∈ tables, t.prime = p) := by
  simp only [panelCheck,Bool.and_eq_true_iff,decide_eq_true_eq,List.all_eq_true,List.any_eq_true]

/-- A finite panel check constructs the existing parity-count interface. -/
theorem checked_panel {v : Nat → Int → Nat} {allowed : Int → Prop}
    {primes : List Nat} {tables : List PrimeTable} {optimistic : List Int}
    (hCheck : panelCheck primes tables = true)
    (hSource : ∀ t ∈ tables, TableSource (v t.prime) allowed t)
    (hOpt : ∀ x ∈ optimistic, allowed x) :
    (∀ b ∈ decode tables, Nested b.root b.children) ∧
    Faithful v primes (decode tables) ∧ CoversOdd optimistic v primes (decode tables) := by
  obtain ⟨hTables,hPrimes⟩ := panel_check_spec.mp hCheck
  have hTrace (b : Branch) (hb : b ∈ decode tables) :
      Nested b.root b.children ∧ b.prime ∈ primes ∧ Calibrated (v b.prime) b.depth b.root b.children := by
    obtain ⟨t,ht,hb'⟩ := List.mem_flatMap.mp hb
    obtain ⟨tr,htr,rfl⟩ := List.mem_map.mp hb'
    obtain ⟨hPrime,hOK⟩ := hTables t ht
    obtain ⟨hn,hc⟩ := checked_trace hOK (hSource t ht) htr
    exact ⟨hn,hPrime,hc⟩
  refine ⟨fun b hb => (hTrace b hb).1,fun b hb => (hTrace b hb).2,?_⟩
  intro x hx p hp hOdd
  obtain ⟨t,ht,he⟩ := hPrimes p hp
  have hOdd' : v t.prime x%2 = 1 := by rwa [he]
  obtain ⟨tr,htr,hRoot⟩ := checked_table_covers (hTables t ht).2 (hSource t ht) (hOpt x hx) hOdd'
  exact ⟨t.decode tr,List.mem_flatMap.mpr ⟨t,ht,List.mem_map.mpr ⟨tr,htr,rfl⟩⟩,he,hRoot⟩

/-- The count bound is available directly from the finite table and residue contracts. -/
theorem checked_count {v : Nat → Int → Nat} {allowed : Int → Prop}
    {primes : List Nat} {tables : List PrimeTable} {optimistic : List Int}
    (hCheck : panelCheck primes tables = true)
    (hSource : ∀ t ∈ tables, TableSource (v t.prime) allowed t)
    (hOpt : ∀ x ∈ optimistic, allowed x) :
    let bs := decode tables
    optimistic.length-(oddUnion optimistic bs).length-(unresolvedOnly optimistic bs).length ≤
      (optimistic.filter (literal v primes)).length ∧
    (optimistic.filter (literal v primes)).length ≤ optimistic.length-(oddUnion optimistic bs).length := by
  have h := (checked_panel hCheck hSource hOpt).2
  exact literal_count_bounds h.1 h.2

end AffineTable
