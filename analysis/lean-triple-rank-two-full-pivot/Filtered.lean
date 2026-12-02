import RankOne

namespace RankOneLine

structure Triple where
  base : Vec
  middle : Vec
  lower : Vec
  deriving Repr, DecidableEq

theorem Triple.ext {p r : Triple} (x : p.base=r.base) (y : p.middle=r.middle)
    (z : p.lower=r.lower) : p=r := by
  cases p
  cases r
  cases x
  cases y
  cases z
  rfl

def Triple.Canonical (p : Triple) : Prop := Wedge p.base ∧ Wedge p.middle ∧ Wedge p.lower

def Triple.Follows (p : Triple) (g : Gaps) (w : Vec) : Prop :=
  p.middle=p.base.add (w.scale g.m₁) ∧ p.lower=p.base.add (w.scale g.m₂)

def Triple.Realizes (p : Triple) (g : Gaps) : Prop :=
  p.middle.norm-p.base.norm=g.h₁ ∧ p.lower.norm-p.base.norm=g.h₂

def tripleWithBase (g : Gaps) (w v : Vec) : Triple :=
  ⟨v,v.add (w.scale g.m₁),v.add (w.scale g.m₂)⟩

theorem follows_rebuild (p : Triple) (g : Gaps) (w : Vec) (along : p.Follows g w) :
    tripleWithBase g w p.base=p :=
  Triple.ext rfl along.1.symm along.2.symm

theorem physical_norms (p : Triple) (g : Gaps) (s u t : Int)
    (h₁ : g.h₁=t-u) (h₂ : g.h₂=t-s) (valid : p.Realizes g) :
    let n := t+p.base.norm
    p.base.norm=n-t ∧ p.middle.norm=n-u ∧ p.lower.norm=n-s := by
  have x := valid.1
  have y := valid.2
  dsimp only
  omega

/-- The physical window is (L/D,U/D], with the larger shift at t. -/
structure Window where
  L : Int
  U : Int
  D : Int
  t : Int
  deriving Repr

def Window.Contains (c : Window) (v : Vec) : Prop :=
  c.L<c.D*(c.t+v.norm) ∧ c.D*(c.t+v.norm)≤c.U

def Window.low (c : Window) : Int := max 0 (c.L/c.D-c.t+1)
def Window.high (c : Window) : Int := c.U/c.D-c.t

theorem floor_cut (c : Window) (v : Vec) (pos : 0<c.D) :
    c.Contains v ↔ c.low≤v.norm ∧ v.norm≤c.high := by
  unfold Window.Contains Window.low Window.high
  rw [Int.mul_comm c.D (c.t+v.norm),← Int.ediv_lt_iff_lt_mul pos,← Int.le_ediv_iff_mul_le pos]
  have nn := v.norm_nonneg
  omega

theorem zero_in_window (c : Window) :
    c.Contains zero ↔ c.L<c.D*c.t ∧ c.D*c.t≤c.U := by
  simp [Window.Contains,zero,Vec.norm,Vec.dot]

structure LineData where
  gaps : Gaps
  w : Vec
  u : Vec
  q : Int
  bezout : u.dot w=1
  nontrivial : gaps.Nontrivial
  certificate : gaps.Certificate w.norm q

def LineData.at (d : LineData) (z : Int) : Triple :=
  tripleWithBase d.gaps d.w (line d.w d.u d.q z)

def LineData.quadratic (d : LineData) (z : Int) : Int :=
  d.q^2+(d.w.det (d.u.scale d.q)+d.w.norm*z)^2

theorem exact_line_cut (d : LineData) (c : Window) (z : Int) (pos : 0<c.D) :
    c.Contains (d.at z).base ↔ d.w.norm*c.low≤d.quadratic z ∧ d.quadratic z≤d.w.norm*c.high := by
  have sized := line_norm d.w d.u d.q z d.bezout
  have nonzero := primitive_norm_pos d.w ⟨d.u,d.bezout⟩
  rw [floor_cut _ _ pos]
  change c.low≤(line d.w d.u d.q z).norm ∧ (line d.w d.u d.q z).norm≤c.high ↔ _
  unfold LineData.quadratic
  rw [← sized,Int.mul_le_mul_left nonzero,Int.mul_le_mul_left nonzero]

def AcceptParameter (d : LineData) (c : Window) (z : Int) : Prop :=
  (d.at z).Canonical ∧ d.w.norm*c.low≤d.quadratic z ∧ d.quadratic z≤d.w.norm*c.high

def AcceptTriple (d : LineData) (c : Window) (p : Triple) : Prop :=
  p.Follows d.gaps d.w ∧ p.Realizes d.gaps ∧ p.Canonical ∧ c.Contains p.base

abbrev Parameters (d : LineData) (c : Window) := {z // AcceptParameter d c z}
abbrev Triples (d : LineData) (c : Window) := {p // AcceptTriple d c p}

def encode {d : LineData} {c : Window} (pos : 0<c.D) (z : Parameters d c) : Triples d c :=
  ⟨d.at z.val,⟨rfl,rfl⟩,d.gaps.realizes_on_line d.w d.u d.q z.val d.bezout
    d.nontrivial.1 d.certificate,z.property.1,(exact_line_cut d c _ pos).mpr z.property.2⟩

theorem rebuild_parameter (d : LineData) (p : Triple) (along : p.Follows d.gaps d.w)
    (valid : p.Realizes d.gaps) : d.at (d.u.det p.base)=p := by
  have real : d.gaps.Realizes d.w p.base := by
    unfold Gaps.Realizes
    rw [← along.1,← along.2]
    exact valid
  have q := (d.gaps.realizes_iff_dot d.w p.base d.q d.nontrivial.1 d.certificate).mp real
  unfold LineData.at
  rw [line_parameter d.w d.u p.base d.q d.bezout q]
  exact follows_rebuild p d.gaps d.w along

def decode {d : LineData} {c : Window} (pos : 0<c.D) (p : Triples d c) : Parameters d c := by
  have rebuild := rebuild_parameter d p.val p.property.1 p.property.2.1
  refine ⟨d.u.det p.val.base,?_,(exact_line_cut d c _ pos).mp ?_⟩
  · rw [rebuild]
    exact p.property.2.2.1
  · rw [rebuild]
    exact p.property.2.2.2

theorem decode_encode {d : LineData} {c : Window} (pos : 0<c.D) (z : Parameters d c) :
    decode pos (encode pos z)=z :=
  Subtype.ext (parameter_line d.w d.u d.q z.val d.bezout)

theorem encode_decode {d : LineData} {c : Window} (pos : 0<c.D) (p : Triples d c) :
    encode pos (decode pos p)=p :=
  Subtype.ext (rebuild_parameter d p.val p.property.1 p.property.2.1)

end RankOneLine
