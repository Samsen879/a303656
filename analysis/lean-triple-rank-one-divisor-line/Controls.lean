import Filtered

namespace RankOneLine.Controls

def shift (label : Nat × Nat) : Int := (3 : Int)^label.1+5^label.2

def ray : LineData :=
  ⟨⟨-1,-2,2,8⟩,⟨1,-1⟩,⟨1,0⟩,0,by decide +kernel,
    by unfold Gaps.Nontrivial; decide +kernel,
    by unfold Gaps.Certificate Gaps.Cross; decide +kernel⟩

def atom : LineData :=
  ⟨⟨1,2,2,8⟩,⟨1,1⟩,⟨1,0⟩,0,by decide +kernel,
    by unfold Gaps.Nontrivial; decide +kernel,
    by unfold Gaps.Certificate Gaps.Cross; decide +kernel⟩

theorem native_shifts :
    [(0,0),(1,1),(2,0)].map shift=[2,8,10] ∧ ray.gaps.h₁=10-8 ∧ ray.gaps.h₂=10-2 := by
  decide +kernel

theorem ray_vectors (k : Int) :
    ray.at k=⟨⟨k,k⟩,⟨k-1,k+1⟩,⟨k-2,k+2⟩⟩ := by
  apply Triple.ext <;> apply Vec.ext <;>
    simp [ray,LineData.at,tripleWithBase,line,affine,Vec.add,Vec.perp,Vec.scale] <;> omega

theorem ray_canonical (k : Int) : (ray.at k).Canonical ↔ 2≤k := by
  rw [ray_vectors]
  simp only [Triple.Canonical,Wedge]
  omega

theorem ray_point (k : Int) : 10+(ray.at k).base.norm=10+2*k^2 := by
  rw [ray_vectors]
  simp only [Vec.norm,Vec.dot,Int.pow_succ,Int.pow_zero,Int.one_mul]
  grind

theorem ray_gaps (k : Int) : (ray.at k).Realizes ray.gaps :=
  ray.gaps.realizes_on_line ray.w ray.u ray.q k ray.bezout ray.nontrivial.1 ray.certificate

theorem ray_28 :
    (ray.at 3).Canonical ∧ (ray.at 3).Realizes ray.gaps ∧
    10+(ray.at 3).base.norm=28 ∧
    ((ray.at 3).middle.sub (ray.at 3).base).det ((ray.at 3).lower.sub (ray.at 3).base)=0 := by
  refine ⟨(ray_canonical 3).mpr (by decide),ray_gaps 3,?_,?_⟩
  · rw [ray_point]
    decide +kernel
  · decide +kernel

theorem atom_vectors (z : Int) :
    atom.at z=⟨⟨-z,z⟩,⟨-z+1,z+1⟩,⟨-z+2,z+2⟩⟩ := by
  apply Triple.ext <;> apply Vec.ext <;>
    simp [atom,LineData.at,tripleWithBase,line,affine,Vec.add,Vec.perp,Vec.scale] <;> omega

theorem atom_canonical (z : Int) : (atom.at z).Canonical ↔ z=0 := by
  rw [atom_vectors]
  simp only [Triple.Canonical,Wedge]
  omega

def includes10 : Window := ⟨9,10,1,10⟩
def excludes10 : Window := ⟨10,11,1,10⟩

theorem native_zero_atom :
    (atom.at 0).base=zero ∧ (atom.at 0).Canonical ∧
      (atom.at 0).Realizes atom.gaps ∧ includes10.Contains (atom.at 0).base ∧
      ¬excludes10.Contains (atom.at 0).base := by
  have hx : (atom.at 0).base=zero := by rw [atom_vectors]; rfl
  refine ⟨hx,(atom_canonical 0).mpr rfl,
    atom.gaps.realizes_on_line atom.w atom.u atom.q 0 atom.bezout atom.nontrivial.1 atom.certificate,
    ?_,?_⟩
  · rw [hx,zero_in_window]
    decide +kernel
  · rw [hx,zero_in_window]
    decide +kernel

def zero28 : Triple := ⟨zero,⟨1,1⟩,⟨2,4⟩⟩
def zero28labels : List (Nat × Nat) := [(1,2),(3,0)]

/-- This is the other pinned zero atom. Its determinant is two. -/
theorem native_labeled_zero28 :
    zero28labels.map (fun r => (8,26,shift r))=[(8,26,28),(8,26,28)] ∧
      zero28.base.norm=0 ∧ zero28.middle.norm=2 ∧ zero28.lower.norm=20 ∧
      zero28.middle.det zero28.lower=2 ∧
      (⟨27,28,1,28⟩ : Window).Contains zero28.base ∧
      ¬(⟨28,29,1,28⟩ : Window).Contains zero28.base := by
  simp only [zero28,zero_in_window]
  decide +kernel

def rayWindow : Window := ⟨107,214,4,10⟩

def nativeParameter : Parameters ray rayWindow := by
  refine ⟨3,(ray_canonical 3).mpr (by decide),?_,?_⟩
  all_goals decide +kernel

def nativeTriple : Triples ray rayWindow := encode (by decide +kernel) nativeParameter

theorem native_inverse :
    nativeTriple.val=⟨⟨3,3⟩,⟨2,4⟩,⟨1,5⟩⟩ ∧
      (decode (by decide +kernel) nativeTriple).val=3 := by
  refine ⟨ray_vectors 3,?_⟩
  exact congrArg Subtype.val (decode_encode (by decide +kernel) nativeParameter)

end RankOneLine.Controls
