import SumDiff

namespace EvenHalfGap

def SumDiff.even (z : SumDiff) : Prop := z.dx%2=0 ∧ z.dy%2=0 ∧ z.sx%2=0 ∧ z.sy%2=0

instance (z : SumDiff) : Decidable z.even := by
  unfold SumDiff.even
  infer_instance

instance (z : SumDiff) : Decidable z.odd := by
  unfold SumDiff.odd
  infer_instance

theorem SumDiff.odd_not_even {z : SumDiff} (h : z.odd) : ¬ z.even := by
  intro he
  have odd := h.1
  have even := he.1
  omega

private theorem square_mod_two (x : Int) : (x*x)%2=x%2 := by
  rw [Int.mul_emod x x 2]
  have h : x%2=0 ∨ x%2=1 := by omega
  rcases h with h | h <;> simp [h]

/-- Any even dot product of a signed pair's difference and sum forces a common
parity across all four coordinates. -/
theorem SignedPair.parity_split (p : SignedPair) (hg : p.gap%2=0) :
    p.sumDiff.even ∨ p.sumDiff.odd := by
  let z := p.sumDiff
  have hx : z.dx%2=z.sx%2 := by
    change (p.u.x-p.v.x)%2=(p.u.x+p.v.x)%2
    omega
  have hy : z.dy%2=z.sy%2 := by
    change (p.u.y-p.v.y)%2=(p.u.y+p.v.y)%2
    omega
  have dx : (z.dx*z.sx)%2=z.dx%2 := by
    rw [Int.mul_emod z.dx z.sx 2,← hx,← Int.mul_emod z.dx z.dx 2,square_mod_two]
  have dy : (z.dy*z.sy)%2=z.dy%2 := by
    rw [Int.mul_emod z.dy z.sy 2,← hy,← Int.mul_emod z.dy z.dy 2,square_mod_two]
  have even : z.dot%2=0 := by rw [p.dot_sumDiff,hg]
  unfold SumDiff.dot at even
  rw [Int.add_emod,dx,dy] at even
  have same : z.dx%2=z.dy%2 := by omega
  change z.even ∨ z.odd
  by_cases h : z.dx%2=0
  · exact Or.inl ⟨h,by omega,by omega,by omega⟩
  · exact Or.inr ⟨by omega,by omega,by omega,by omega⟩

/-- In the even chart D=2(a,b) and S=2(d,−c). -/
def Matrix.evenSumDiff (m : Matrix) : SumDiff := ⟨2*m.a,2*m.b,2*m.d,-(2*m.c)⟩

def SumDiff.toEvenMatrix (z : SumDiff) : Matrix :=
  ⟨z.dx/2,z.dy/2,-(z.sy/2),z.sx/2⟩

def Matrix.evenPair (m : Matrix) : SignedPair :=
  ⟨⟨m.d+m.a,m.b-m.c⟩,⟨m.d-m.a,-m.c-m.b⟩⟩

theorem Matrix.evenSumDiff_even (m : Matrix) : m.evenSumDiff.even := by
  simp [Matrix.evenSumDiff,SumDiff.even]

theorem Matrix.evenPair_sumDiff (m : Matrix) : m.evenPair.sumDiff=m.evenSumDiff := by
  apply SumDiff.ext <;> simp only [Matrix.evenPair,Matrix.evenSumDiff,SignedPair.sumDiff] <;> omega

theorem Matrix.evenPair_via_sumDiff (m : Matrix) : m.evenPair=m.evenSumDiff.toPair := by
  have h := congrArg SumDiff.toPair m.evenPair_sumDiff
  rw [m.evenPair.toPair_sumDiff] at h
  exact h

theorem Matrix.toEven_after (m : Matrix) : m.evenSumDiff.toEvenMatrix=m := by
  apply Matrix.ext <;> simp only [Matrix.evenSumDiff,SumDiff.toEvenMatrix] <;> omega

theorem SumDiff.even_after (z : SumDiff) (he : z.even) : z.toEvenMatrix.evenSumDiff=z := by
  obtain ⟨hdx,hdy,hsx,hsy⟩ := he
  apply SumDiff.ext <;> simp only [Matrix.evenSumDiff,SumDiff.toEvenMatrix] <;> omega

theorem Matrix.even_dot (m : Matrix) : m.evenSumDiff.dot=4*m.det := by
  simp only [Matrix.evenSumDiff,SumDiff.dot,Matrix.det,Int.mul_neg,Int.mul_assoc,
    Int.mul_left_comm m.a 2,Int.mul_left_comm m.b 2]
  omega

theorem Matrix.even_squares (m : Matrix) : m.evenSumDiff.squares=4*m.frob := by
  simp only [Matrix.evenSumDiff,SumDiff.squares,Matrix.frob,Int.neg_mul,Int.mul_neg,
    Int.neg_neg,Int.mul_assoc,Int.mul_left_comm m.a 2,Int.mul_left_comm m.b 2,
    Int.mul_left_comm m.c 2,Int.mul_left_comm m.d 2]
  omega

/-- The rows of an odd-chart matrix have their odd entry in the same column. -/
def Matrix.sameSupport (m : Matrix) : Prop :=
  (m.a%2=1 ∧ m.b%2=0 ∧ m.c%2=1 ∧ m.d%2=0) ∨
  (m.a%2=0 ∧ m.b%2=1 ∧ m.c%2=0 ∧ m.d%2=1)

instance (m : Matrix) : Decidable m.sameSupport := by
  unfold Matrix.sameSupport
  infer_instance

theorem Matrix.odd_of_support (m : Matrix) (h : m.sameSupport) : m.sumDiff.odd := by
  unfold Matrix.sameSupport at h
  change (m.a+m.b)%2=1 ∧ (m.a-m.b)%2=1 ∧ (m.d-m.c)%2=1 ∧ (m.d+m.c)%2=1
  rcases h with ⟨a,b,c,d⟩ | ⟨a,b,c,d⟩ <;>
    exact ⟨by omega,by omega,by omega,by omega⟩

theorem Matrix.support_of_odd (m : Matrix) (h : m.sumDiff.odd) (e : m.det%2=0) :
    m.sameSupport := by
  have ha : (m.a+m.b)%2=1 := h.1
  have hc : (m.d+m.c)%2=1 := h.2.2.2
  have hd : ((m.a%2)*(m.d%2)-(m.b%2)*(m.c%2))%2=0 := by
    unfold Matrix.det at e
    rw [Int.sub_emod (m.a*m.d) (m.b*m.c) 2,Int.mul_emod m.a m.d 2,
      Int.mul_emod m.b m.c 2] at e
    rw [Int.sub_emod (m.a%2*(m.d%2)) (m.b%2*(m.c%2)) 2]
    exact e
  by_cases ae : m.a%2=0
  · have bo : m.b%2=1 := by omega
    simp only [ae,bo,Int.zero_mul,Int.one_mul,Int.zero_sub] at hd
    have ce : m.c%2=0 := by omega
    exact Or.inr ⟨ae,bo,ce,by omega⟩
  · have ao : m.a%2=1 := by omega
    have be : m.b%2=0 := by omega
    simp only [ao,be,Int.one_mul,Int.zero_mul,Int.sub_zero,Int.emod_emod] at hd
    exact Or.inl ⟨ao,be,by omega,hd⟩

theorem Matrix.support_iff_odd (m : Matrix) (even : m.det%2=0) :
    m.sameSupport ↔ m.sumDiff.odd :=
  ⟨m.odd_of_support,fun ho => m.support_of_odd ho even⟩

/-- J is one quarter of the gap, so the original half-gap H is 2J. -/
abbrev Gap (J : Int) := {p : SignedPair // p.gap=4*J}
abbrev EvenVectors (J : Int) := {p : SignedPair // p.gap=4*J ∧ p.sumDiff.even}
abbrev OddVectors (J : Int) := {p : SignedPair // p.gap=4*J ∧ p.sumDiff.odd}
abbrev EvenMatrix (J : Int) := {m : Matrix // m.det=J}
abbrev OddMatrix (J : Int) := {m : Matrix // m.det=2*J ∧ m.sameSupport}

theorem parity_partition {J : Int} (p : Gap J) :
    (p.val.sumDiff.even ∨ p.val.sumDiff.odd) ∧ ¬(p.val.sumDiff.even ∧ p.val.sumDiff.odd) := by
  refine ⟨p.val.parity_split (by rw [p.property]; omega),?_⟩
  intro both
  exact SumDiff.odd_not_even both.2 both.1

theorem even_half_gap_parameter (H : Int) (even : H%2=0) (p : SignedPair) :
    p.gap=2*H ↔ p.gap=4*(H/2) := by omega

def evenForward {J : Int} (p : EvenVectors J) : EvenMatrix J := by
  let z := p.val.sumDiff
  have hm := z.toEvenMatrix.even_dot
  rw [z.even_after p.property.2,p.val.dot_sumDiff,p.property.1] at hm
  exact ⟨z.toEvenMatrix,by omega⟩

def evenInverse {J : Int} (m : EvenMatrix J) : EvenVectors J := by
  have hp := m.val.evenPair.dot_sumDiff
  rw [m.val.evenPair_sumDiff,m.val.even_dot,m.property] at hp
  exact ⟨m.val.evenPair,hp.symm,by rw [m.val.evenPair_sumDiff]; exact m.val.evenSumDiff_even⟩

theorem even_inverse_forward {J : Int} (p : EvenVectors J) : evenInverse (evenForward p)=p := by
  apply Subtype.ext
  change p.val.sumDiff.toEvenMatrix.evenPair=p.val
  rw [Matrix.evenPair_via_sumDiff,SumDiff.even_after _ p.property.2,p.val.toPair_sumDiff]

theorem even_forward_inverse {J : Int} (m : EvenMatrix J) : evenForward (evenInverse m)=m := by
  apply Subtype.ext
  change m.val.evenPair.sumDiff.toEvenMatrix=m.val
  rw [m.val.evenPair_sumDiff,m.val.toEven_after]

def oddForward {J : Int} (p : OddVectors J) : OddMatrix J := by
  let z := p.val.sumDiff
  have back : z.toMatrix.sumDiff=z := z.sumDiff_toMatrix p.property.2
  have h := z.toMatrix.dot_sumDiff
  rw [back,p.val.dot_sumDiff,p.property.1] at h
  have d : z.toMatrix.det=2*J := by omega
  exact ⟨z.toMatrix,d,Matrix.support_of_odd _ (back.symm ▸ p.property.2) (by rw [d]; omega)⟩

def oddInverse {J : Int} (m : OddMatrix J) : OddVectors J := by
  let z := m.val.sumDiff
  have ho := m.val.odd_of_support m.property.2
  have back := z.sumDiff_toPair ho
  have h := z.toPair.dot_sumDiff
  rw [back,m.val.dot_sumDiff,m.property.1] at h
  exact ⟨z.toPair,by omega,back.symm ▸ ho⟩

theorem odd_inverse_forward {J : Int} (p : OddVectors J) : oddInverse (oddForward p)=p := by
  apply Subtype.ext
  change p.val.sumDiff.toMatrix.sumDiff.toPair=p.val
  rw [SumDiff.sumDiff_toMatrix _ p.property.2,p.val.toPair_sumDiff]

theorem odd_forward_inverse {J : Int} (m : OddMatrix J) : oddForward (oddInverse m)=m := by
  apply Subtype.ext
  change m.val.sumDiff.toPair.sumDiff.toMatrix=m.val
  rw [SumDiff.sumDiff_toPair _ (m.val.odd_of_support m.property.2),m.val.toMatrix_sumDiff]

def toCharts {J : Int} (p : Gap J) : Sum (EvenMatrix J) (OddMatrix J) :=
  if he : p.val.sumDiff.even then .inl (evenForward ⟨p.val,p.property,he⟩)
  else .inr (oddForward ⟨p.val,p.property,(parity_partition p).1.resolve_left he⟩)

def fromCharts {J : Int} : Sum (EvenMatrix J) (OddMatrix J) → Gap J
  | .inl m => ⟨(evenInverse m).val,(evenInverse m).property.1⟩
  | .inr m => ⟨(oddInverse m).val,(oddInverse m).property.1⟩

theorem from_toCharts {J : Int} (p : Gap J) : fromCharts (toCharts p)=p := by
  unfold toCharts
  by_cases he : p.val.sumDiff.even
  · rw [dif_pos he]
    apply Subtype.ext
    exact congrArg (fun x : EvenVectors J => x.val) (even_inverse_forward (⟨p.val,p.property,he⟩ : EvenVectors J))
  · rw [dif_neg he]
    apply Subtype.ext
    exact congrArg (fun x : OddVectors J => x.val) (odd_inverse_forward
      (⟨p.val,p.property,(parity_partition p).1.resolve_left he⟩ : OddVectors J))

theorem to_fromCharts {J : Int} (bucket : Sum (EvenMatrix J) (OddMatrix J)) :
    toCharts (fromCharts bucket)=bucket := by
  cases bucket with
  | inl m =>
    unfold toCharts fromCharts
    rw [dif_pos (evenInverse m).property.2]
    exact congrArg Sum.inl (even_forward_inverse m)
  | inr m =>
    unfold toCharts fromCharts
    rw [dif_neg (SumDiff.odd_not_even (oddInverse m).property.2)]
    exact congrArg Sum.inr (odd_forward_inverse m)

end EvenHalfGap
