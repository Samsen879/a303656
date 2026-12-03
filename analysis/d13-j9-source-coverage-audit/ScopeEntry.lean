import Std

namespace ScopeEntry

/-- Cancel the excluded factor and split the remainder using the actual stock gcd. -/
theorem canonical_split {e k N F P R C : Nat}
    (hF : 0 < F) (hQuot : e*k = N) (hStock : N = F*(P*R)*C)
    (hMark : F ∣ e) (hExcluded : e.Coprime C)
    (hPF : P.Coprime F) (hPR : P.Coprime R) :
    ∃ u, u ∣ R ∧ e = F*(e.gcd P)*u := by
  have hDiv : e ∣ F*(P*R)*C := ⟨k, hStock.symm.trans hQuot.symm⟩
  have hStrip := (Nat.dvd_mul_gcd_iff_dvd_mul (k := e) (n := F*(P*R)) (m := C)).mpr hDiv
  change Nat.gcd e C = 1 at hExcluded
  rw [hExcluded,Nat.mul_one] at hStrip
  have hEq : e = F*(e/F) := (Nat.mul_div_cancel' hMark).symm
  have hRest : e/F ∣ P*R := by
    have h := hStrip
    conv at h => lhs; rw [hEq]
    exact (Nat.mul_dvd_mul_iff_left hF).mp h
  have hSplit : e/F = (e/F).gcd P * (e/F).gcd R := by
    rw [← hPR.gcd_mul, Nat.gcd_eq_left_iff_dvd.mpr hRest]
  have hG : e.gcd P = (e/F).gcd P := by
    have hUpper := Nat.gcd_mul_left_dvd_mul_gcd P F (e/F)
    have hUnit : F.gcd P = 1 := hPF.symm
    rw [hUnit,Nat.one_mul,← hEq] at hUpper
    have hLower : e/F ∣ e := Nat.div_dvd_of_dvd hMark
    exact Nat.dvd_antisymm hUpper (Nat.gcd_dvd_gcd_of_dvd_left P hLower)
  refine ⟨(e/F).gcd R,Nat.gcd_dvd_right _ _,?_⟩
  calc
    e = F*(e/F) := hEq
    _ = F*((e/F).gcd P * (e/F).gcd R) := congrArg (F*·) hSplit
    _ = F*(e.gcd P)*(e/F).gcd R := by rw [hG,Nat.mul_assoc]

theorem exact_height {low high E u : Nat} (hE : 0 < E) :
    low ≤ E*u ∧ E*u ≤ high ↔ (low+E-1)/E ≤ u ∧ u ≤ high/E := by
  rw [Nat.div_le_iff_le_mul hE,Nat.le_div_iff_mul_le hE,Nat.mul_comm u E]
  omega

/-- The square floor is sufficient for the two-factor cutoff. A single floor gives a looser bound. -/
theorem cap_from_residual_floor {s u F floor high : Nat} (hF : 0 < F) (hfloor : 0 < floor)
    (hu : floor ≤ u) (hheight : F*s*u ≤ high) : s ≤ high/(F*floor) := by
  apply (Nat.le_div_iff_mul_le (Nat.mul_pos hF hfloor)).mpr
  calc
    s*(F*floor) = (F*s)*floor := by ac_rfl
    _ ≤ (F*s)*u := Nat.mul_le_mul_left _ hu
    _ ≤ high := hheight

structure Packet where
  value : Nat
  divisors : List Nat

def localComplete (cap : Nat) (p : Packet) : Prop :=
  ∀ d, 0 < d → d ≤ cap → d ∣ p.value → d ∈ p.divisors

def boundedMenu (cap : Nat) : List Packet → List Nat
  | [] => [1]
  | p::ps => p.divisors.flatMap fun a =>
      ((boundedMenu cap ps).map (a*·)).filter (fun v => decide (v ≤ cap))

def stockProduct : List Packet → Nat
  | [] => 1
  | p::ps => p.value * stockProduct ps

theorem menu_complete {cap : Nat} {ps : List Packet}
    (hc : ∀ p ∈ ps, localComplete cap p)
    {d : Nat} (hd : 0 < d) (hb : d ≤ cap) (hm : d ∣ stockProduct ps) :
    d ∈ boundedMenu cap ps := by
  induction ps generalizing d with
  | nil => exact List.mem_singleton.mpr (Nat.dvd_one.mp hm)
  | cons p ps ih =>
    have h : d ∣ p.value * stockProduct ps := hm
    obtain ⟨a,b,ha,hb',hab⟩ := Nat.dvd_mul.mp h
    have haq : 0 < a := Nat.pos_of_dvd_of_pos (hab ▸ Nat.dvd_mul_right a b) hd
    have hbq : 0 < b := Nat.pos_of_dvd_of_pos (hab ▸ Nat.dvd_mul_left b a) hd
    have haCap : a ≤ cap := Nat.le_trans (Nat.le_of_dvd hd (hab ▸ Nat.dvd_mul_right a b)) hb
    have hbCap : b ≤ cap := Nat.le_trans (Nat.le_of_dvd hd (hab ▸ Nat.dvd_mul_left b a)) hb
    have hA := hc p List.mem_cons_self a haq haCap ha
    have hB := ih (fun q hq => hc q (List.mem_cons_of_mem _ hq)) hbq hbCap hb'
    apply List.mem_flatMap.mpr
    refine ⟨a,hA,List.mem_filter.mpr ⟨?_,decide_eq_true hb⟩⟩
    exact List.mem_map.mpr ⟨b,hB,hab⟩

def signedPhase9 (e : Nat) : Prop :=
  (e % 96 = 1 ∧ e % 1162261467 = 390121420) ∨
  (e % 96 = 17 ∧ e % 1162261467 = 772140047)

instance (e : Nat) : Decidable (signedPhase9 e) := by
  unfold signedPhase9
  infer_instance

def signedKeys (menu : List Nat) : List (Nat × Nat) :=
  menu.flatMap (fun s => [(s,1),(s,17)])

/-- This entry point takes the source's exact branch, height, phase and a separate low-s guard. -/
theorem routed_key {e k N F P R C low high cap : Nat} {menu : List Nat}
    (hF : 0 < F) (he : 0 < e) (hQuot : e*k = N) (hStock : N = F*(P*R)*C)
    (hMark : F ∣ e) (hExcluded : e.Coprime C)
    (hPF : P.Coprime F) (hPR : P.Coprime R)
    (hMenu : ∀ d, 0 < d → d ≤ cap → d ∣ P → d ∈ menu)
    (hLow : e.gcd P ≤ cap) (hHeight : low ≤ e ∧ e ≤ high) (hPhase : signedPhase9 e) :
    ∃ s tag u, (s,tag) ∈ signedKeys menu ∧ s = e.gcd P ∧ u ∣ R ∧
      e = (F*s)*u ∧ (low+F*s-1)/(F*s) ≤ u ∧ u ≤ high/(F*s) ∧ e % 96 = tag := by
  obtain ⟨u,hu,hSplit⟩ := canonical_split hF hQuot hStock hMark hExcluded hPF hPR
  have hs := Nat.gcd_pos_of_pos_left P he
  have hKnown := hMenu (e.gcd P) hs hLow (Nat.gcd_dvd_right _ _)
  have hDen : 0 < F*(e.gcd P) := Nat.mul_pos hF hs
  have huBox := (exact_height (low := low) (high := high) (u := u) hDen).mp
    ⟨hSplit ▸ hHeight.1,hSplit ▸ hHeight.2⟩
  rcases hPhase with ⟨h1,_⟩ | ⟨h17,_⟩
  · exact ⟨e.gcd P,1,u,List.mem_flatMap.mpr ⟨_,hKnown,by simp⟩,rfl,hu,hSplit,huBox.1,huBox.2,h1⟩
  · exact ⟨e.gcd P,17,u,List.mem_flatMap.mpr ⟨_,hKnown,by simp⟩,rfl,hu,hSplit,huBox.1,huBox.2,h17⟩

end ScopeEntry
