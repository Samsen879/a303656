import SignMasks

open SignMasks

namespace H91Menu

abbrev Cell := Nat × Nat
abbrev Digits := Cell × (Cell × Cell)

structure Test where
  q : Nat
  power : Nat
  order : Nat
  deriving Repr

def rows8 : List Test := [⟨4,1,1⟩,⟨8,1,2⟩]
def rows9 : List Test := [⟨3,1,1⟩,⟨9,1,3⟩]
def rows5 : List Test := [⟨5,3,1⟩]
def tests : List Test := rows8 ++ rows9 ++ rows5

def offset : Int := 2

def signAt (i : Fin 4) : Int × Int := [(1,1),(1,-1),(-1,1),(-1,-1)][i.val]

def exponent (s : Int × Int) (c : Cell) : Int :=
  s.1 * (c.1 : Int) + s.2 * (c.2 : Int) - offset

def Test.pass (t : Test) (s : Int × Int) (c : Cell) : Bool :=
  (t.q / Int.gcd (t.q : Int) ((t.power : Int) * exponent s c)) == t.order

def passes (ts : List Test) (c : Cell) (i : Fin 4) : Bool :=
  ts.all (fun t => t.pass (signAt i) c)

def mask (ts : List Test) (c : Cell) : Mask :=
  BitVec.ofBoolListLE [passes ts c 0,passes ts c 1,passes ts c 2,passes ts c 3]

theorem mask_bit (ts : List Test) (p : Cell) (i : Fin 4) :
    (mask ts p).getLsbD i = passes ts p i := by
  have options : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by
    simp only [Fin.ext_iff]
    have less := i.isLt
    change i.val = 0 ∨ i.val = 1 ∨ i.val = 2 ∨ i.val = 3
    omega
  rcases options with rfl | rfl | rfl | rfl <;>
    simp only [mask, BitVec.getLsbD_ofBoolListLE] <;> rfl

def cells (m : Nat) : List Cell :=
  addresses (List.range m) (List.range' 0 ((m+1)/2) 2)

theorem cells_nodup (m : Nat) : (cells m).Nodup :=
  addresses_nodup List.nodup_range (List.nodup_range' 2)

theorem mem_addresses {xs : List α} {ys : List β} {p : α × β} :
    p ∈ addresses xs ys ↔ p.1 ∈ xs ∧ p.2 ∈ ys := by
  constructor
  · intro h
    obtain ⟨x,hx,hm⟩ := List.mem_flatMap.mp h
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp hm
    exact ⟨hx,hy⟩
  · intro h
    exact List.mem_flatMap.mpr ⟨p.1,h.1,List.mem_map.mpr ⟨p.2,h.2,Prod.eta _⟩⟩

theorem cells_lt {m : Nat} {c : Cell} (h : c ∈ cells m) : c.1 < m ∧ c.2 < m := by
  have p := mem_addresses.mp h
  obtain ⟨i,hi,he⟩ := List.mem_range'.mp p.2
  exact ⟨List.mem_range.mp p.1,by omega⟩

def crt (a b c : Nat) : Nat := (225*a + 280*b + 216*c) % 360

theorem crt_residues (a b c : Nat) :
    crt a b c % 8 = a % 8 ∧ crt a b c % 9 = b % 9 ∧ crt a b c % 5 = c % 5 := by
  unfold crt
  rw [Nat.mod_mod_of_dvd _ (by decide : 8 ∣ 360), Nat.mod_mod_of_dvd _ (by decide : 9 ∣ 360),
    Nat.mod_mod_of_dvd _ (by decide : 5 ∣ 360)]
  constructor
  · omega
  constructor <;> omega

def crtCell (d : Digits) : Cell :=
  (crt d.1.1 d.2.1.1 d.2.2.1, crt d.1.2 d.2.1.2 d.2.2.2)

def grid : List Digits := addresses (cells 8) (addresses (cells 9) (cells 5))
def crtGrid : List Cell := grid.map crtCell

private theorem coordinates (d : Digits) (h : d ∈ grid) :
    d.1 ∈ cells 8 ∧ d.2.1 ∈ cells 9 ∧ d.2.2 ∈ cells 5 := by
  exact ⟨(mem_addresses.mp h).1,(mem_addresses.mp (mem_addresses.mp h).2)⟩

theorem recover (d : Digits) (h : d ∈ grid) :
    let u := crtCell d
    ((u.1 % 8,u.2 % 8),((u.1 % 9,u.2 % 9),(u.1 % 5,u.2 % 5))) = d := by
  have ⟨h8,h9,h5⟩ := coordinates d h
  have ⟨a8,b8⟩ := cells_lt h8
  have ⟨a9,b9⟩ := cells_lt h9
  have ⟨a5,b5⟩ := cells_lt h5
  obtain ⟨u8,u9,u5⟩ := crt_residues d.1.1 d.2.1.1 d.2.2.1
  obtain ⟨v8,v9,v5⟩ := crt_residues d.1.2 d.2.1.2 d.2.2.2
  simp only [crtCell,u8,u9,u5,v8,v9,v5,Nat.mod_eq_of_lt a8,Nat.mod_eq_of_lt b8,
    Nat.mod_eq_of_lt a9,Nat.mod_eq_of_lt b9,Nat.mod_eq_of_lt a5,Nat.mod_eq_of_lt b5,Prod.eta]

theorem crtGrid_unique : crtGrid.Nodup := by
  have hg := addresses_nodup (cells_nodup 8) (addresses_nodup (cells_nodup 9) (cells_nodup 5))
  apply List.pairwise_map.mpr
  exact hg.imp_of_mem (fun {a b} ha hb ne eq => by
    have ra := recover a ha
    have rb := recover b hb
    dsimp only at ra rb
    rw [eq,rb] at ra
    exact ne ra.symm)

private theorem test_congr (t : Test) (s : Int × Int) (x y : Cell)
    (h1 : (t.q : Int) ∣ (x.1 : Int) - (y.1 : Int))
    (h2 : (t.q : Int) ∣ (x.2 : Int) - (y.2 : Int)) :
    t.pass s x = t.pass s y := by
  have dif : exponent s x - exponent s y =
      s.1*((x.1 : Int)-(y.1 : Int)) + s.2*((x.2 : Int)-(y.2 : Int)) := by
    simp only [exponent,Int.mul_sub]
    omega
  have d : (t.q : Int) ∣ (t.power : Int)*exponent s x - (t.power : Int)*exponent s y := by
    rw [← Int.mul_sub,dif]
    exact Int.dvd_mul_of_dvd_right (Int.dvd_add (Int.dvd_mul_of_dvd_right h1) (Int.dvd_mul_of_dvd_right h2))
  obtain ⟨k,hk⟩ := d
  have e : (t.power : Int)*exponent s x = (t.power : Int)*exponent s y + (t.q : Int)*k := by omega
  unfold Test.pass
  rw [e,Int.gcd_add_mul_left_right]

private theorem divisible_diff {m a b : Nat} (h : a % m = b % m) :
    (m : Int) ∣ (a : Int) - (b : Int) := by
  apply Int.dvd_iff_emod_eq_zero.mpr
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mp
  simpa only [Int.natCast_emod] using congrArg (fun x : Nat => (x : Int)) h

theorem passes_congr {m : Nat} {ts : List Test}
    (qs : ∀ t ∈ ts, t.q ∣ m) {x y : Cell}
    (ha : x.1 % m = y.1 % m) (hb : x.2 % m = y.2 % m) (i : Fin 4) :
    passes ts x i = passes ts y i := by
  have da := divisible_diff ha
  have db := divisible_diff hb
  unfold passes
  induction ts with
  | nil => rfl
  | cons t rest ih =>
    have hd : (t.q : Int) ∣ (m : Int) := by
      obtain ⟨k,hk⟩ := qs t List.mem_cons_self
      exact ⟨(k : Int),by exact_mod_cast hk⟩
    have tail := ih (fun z hz => qs z (List.mem_cons_of_mem _ hz))
    rw [List.all_cons, List.all_cons, test_congr t _ _ _ (Int.dvd_trans hd da) (Int.dvd_trans hd db),tail]

def tupleMask (d : Digits) : Mask :=
  mask rows8 d.1 &&& (mask rows9 d.2.1 &&& mask rows5 d.2.2)

theorem crt_mask (d : Digits) : mask tests (crtCell d) = tupleMask d := by
  apply BitVec.eq_of_getLsbD_eq
  intro j hj
  let i : Fin 4 := ⟨j,hj⟩
  change (mask tests (crtCell d)).getLsbD i = (tupleMask d).getLsbD i
  have ⟨a8,a9,a5⟩ := crt_residues d.1.1 d.2.1.1 d.2.2.1
  have ⟨b8,b9,b5⟩ := crt_residues d.1.2 d.2.1.2 d.2.2.2
  have h8 : passes rows8 (crtCell d) i = passes rows8 d.1 i :=
    passes_congr (m := 8) (by intro t ht; simp [rows8] at ht; rcases ht with rfl | rfl <;> decide) a8 b8 i
  have h9 : passes rows9 (crtCell d) i = passes rows9 d.2.1 i :=
    passes_congr (m := 9) (by intro t ht; simp [rows9] at ht; rcases ht with rfl | rfl <;> decide) a9 b9 i
  have h5 : passes rows5 (crtCell d) i = passes rows5 d.2.2 i :=
    passes_congr (m := 5) (by intro t ht; simp [rows5] at ht; subst t; decide) a5 b5 i
  have all : passes tests (crtCell d) i =
      (passes rows8 (crtCell d) i && (passes rows9 (crtCell d) i && passes rows5 (crtCell d) i)) := by
    simp [passes,tests,List.all_append]
  simp only [tupleMask,BitVec.getLsbD_and,mask_bit,all,h8,h9,h5]

end H91Menu
