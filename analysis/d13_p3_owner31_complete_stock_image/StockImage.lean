import StockCapacity
import CanonicalLift
import SingletonMask

namespace StockImage

/-- Project the same full signed equation for all prefixes, using a
    congruence common to their two owner orders. -/
theorem image_congruence {E y b M d theta inv : Int}
    (hE : M ∣ inv*E-1) (hd : d ∣ M) (hy : y%d = 1)
    (hphase : (E*(y*b))%M = theta%M) :
    b%d = (inv*theta)%d := by
  have h := StockCapacity.prefix_phase hE hphase
  have h' := congrArg (· % d) h
  change (y*b)%M%d = (inv*theta)%M%d at h'
  rw [Int.emod_emod_of_dvd _ hd,Int.emod_emod_of_dvd _ hd,
    Int.mul_emod y b,hy,Int.one_mul,Int.emod_emod] at h'
  exact h'

/-- A supported signed factor below the full lift period is its canonical
    residue, uniformly over all prefixes meeting the common lower bound. -/
theorem canonical_of_prefix {b y Y U D r : Nat} (hY : 0 < Y) (hy : Y ≤ y)
    (hcap : U < Y*D) (hprod : y*b ≤ U) (hres : b%D = r) : b = r := by
  have hbig : Y*D ≤ y*D := Nat.mul_le_mul_right D hy
  have hy0 : 0 < y := Nat.lt_of_lt_of_le hY hy
  have hD : 0 < D := Nat.pos_of_ne_zero (fun h => by simp [h] at hcap)
  have hc : U/D < y := (Nat.div_lt_iff_lt_mul hD).mpr (Nat.lt_of_lt_of_le hcap hbig)
  have hshort := (CanonicalLift.canonical_threshold hy0 hD).mpr hc
  have hbU : b ≤ U/y := (Nat.le_div_iff_mul_le hy0).mpr (by simpa [Nat.mul_comm] using hprod)
  have hb := Nat.lt_of_le_of_lt hbU hshort
  simpa [Nat.mod_eq_of_lt hb] using hres

/-- Uniform room for a reverse prefix class. The two endpoint inequalities
    check the worst permissible b, so no pair enumeration is required. -/
theorem reverse_room {b B Y L U D r : Int}
    (hb : 0 < b) (hbB : b ≤ B) (hY : 0 ≤ Y) (hD : 0 < D)
    (hmin : B*(Y+D-1) ≤ U) (hwidth : L+B*D ≤ U) :
    ∃ y : Int, Y ≤ y ∧ L ≤ b*y ∧ b*y ≤ U ∧ y%D = r%D := by
  let C := -((-L)/b)
  let lower := max Y C
  let y := JointLift.first lower r D
  have hb0 : b ≠ 0 := by omega
  have hC : b*C = L+(-L)%b := by
    dsimp [C]
    rw [Int.mul_neg]
    have hh := Int.mul_ediv_add_emod (-L) b
    omega
  have hYcap : Y+D-1 ≤ U/b := by
    apply (Int.le_ediv_iff_mul_le hb).mpr
    have hm := Int.mul_le_mul_of_nonneg_right hbB (by omega : 0 ≤ Y+D-1)
    rw [Int.mul_comm (Y+D-1) b]
    exact Int.le_trans hm hmin
  have hCcap : C+D-1 ≤ U/b := by
    apply (Int.le_ediv_iff_mul_le hb).mpr
    rw [Int.mul_comm (C+D-1) b,Int.mul_sub,Int.mul_add,Int.mul_one,hC]
    have hrem := Int.emod_lt_of_pos (-L) hb
    have hm := Int.mul_le_mul_of_nonneg_right hbB (Int.le_of_lt hD)
    omega
  have hroom : lower+D-1 ≤ U/b := by
    dsimp [lower]
    rw [Int.max_def]
    split <;> omega
  have hyL : lower ≤ y := by
    dsimp [y,JointLift.first]
    have hn := Int.emod_nonneg (r-lower) (by omega : D ≠ 0)
    omega
  have hyU : y ≤ U/b := by
    dsimp [y,JointLift.first]
    have ht := Int.emod_lt_of_pos (r-lower) hD
    omega
  have hyC : C ≤ y := Int.le_trans (Int.le_max_right _ _) hyL
  have hp := (StockCapacity.prefix_window hb).mpr ⟨hyC,hyU⟩
  exact ⟨y,Int.le_trans (Int.le_max_left _ _) hyL,hp.1,hp.2,
    JointLift.first_residue lower r D⟩

/-- Exact inclusive-index cover expressed with an exclusive next address. -/
theorem progression_index {a d n b : Nat} (hd : 0 < d)
    (hl : a ≤ b) (hu : b < a+d*n) (hm : b%d = a%d) :
    ∃ j, j < n ∧ b = a+d*j := by
  let j := b/d-a/d
  have hj : a/d+j = b/d := Nat.add_sub_of_le (Nat.div_le_div_right hl)
  have he : b = a+d*j := by
    calc
      b = b%d+d*(b/d) := (Nat.mod_add_div _ _).symm
      _ = a%d+d*(a/d+j) := by rw [hm,hj]
      _ = a+d*j := by rw [Nat.mul_add,← Nat.add_assoc,Nat.mod_add_div]
  have hmul : d*j < d*n := by omega
  exact ⟨j,(Nat.mul_lt_mul_left hd).mp hmul,he⟩

def listProduct (xs : List Nat) : Nat := xs.foldr Nat.mul 1

private theorem dvd_product_of_mem {p : Nat} {xs : List Nat} (h : p ∈ xs) :
    p ∣ listProduct xs := by
  induction xs with
  | nil => simp at h
  | cons a rest ih =>
    rw [List.mem_cons] at h
    change p ∣ a*listProduct rest
    rcases h with h|h
    · subst a
      exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_trans (ih h) (Nat.dvd_mul_left _ _)

def progressionProduct (a d n : Nat) : Nat :=
  listProduct (List.ofFn (fun j : Fin n => a+d*j.val))

/-- One faithful product verifies the stock rejection for the entire image. -/
theorem image_stock_reject {a d n b stock : Nat} (hd : 0 < d) (hb : 1 < b)
    (hlo : a ≤ b) (hhi : b < a+d*n) (hm : b%d = a%d) (hs : b ∣ stock)
    (hg : Nat.gcd (progressionProduct a d n % stock) stock = 1) : False := by
  obtain ⟨j,hj,he⟩ := progression_index hd hlo hhi hm
  have mem : b ∈ List.ofFn (fun k : Fin n => a+d*k.val) :=
    List.mem_ofFn.mpr ⟨⟨j,hj⟩,he.symm⟩
  exact SingletonMask.stock_reject_mod hb hs (dvd_product_of_mem mem) hg

theorem native_phase_image {y b : Int} (hy : y%144 = 1)
    (h : (175637621775120457554337*(y*b))%37192366944 = 7745708849) :
    b%144 = 17 :=
  image_congruence (E := 175637621775120457554337) (M := 37192366944)
    (theta := 7745708849) (inv := 23349577057) (by decide) (by decide) hy h

theorem native_reverse_room {b r : Int} (hb : 0 < b) (hB : b ≤ 304534384577) :
    ∃ y : Int, 115587405389943142307137 ≤ y ∧
      34459251112766155524949642419976512 ≤ b*y ∧
      b*y ≤ 35200344087427676155627688425301777 ∧
      y%706654971936 = r%706654971936 :=
  reverse_room hb hB (by decide) (by decide) (by decide) (by decide)

/-- The actual numeric progression covers any candidate with its projected
    order and height bound. The faithful numerical gcd is the only input. -/
theorem native_stock_reject {b stock : Nat}
    (hl : 296728554689 ≤ b) (hu : b ≤ 304534425430) (hr : b%46512 = 41345)
    (hs : b ∣ stock)
    (hg : Nat.gcd (progressionProduct 296728554689 46512 167825 % stock) stock = 1) :
    False :=
  image_stock_reject (by decide) (by omega) hl
    (Nat.lt_of_le_of_lt hu (by decide)) hr hs hg

end StockImage

#print axioms StockImage.image_congruence
#print axioms StockImage.canonical_of_prefix
#print axioms StockImage.reverse_room
#print axioms StockImage.progression_index
#print axioms StockImage.image_stock_reject
#print axioms StockImage.native_phase_image
#print axioms StockImage.native_reverse_room

#print axioms StockImage.native_stock_reject
