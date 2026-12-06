import Std

namespace LabelCube

def sumOver (xs : List α) (f : α → Nat) : Nat := (xs.map f).sum

@[simp] theorem sum_nil (f : α → Nat) : sumOver [] f=0 := rfl
@[simp] theorem sum_cons (x : α) (xs : List α) (f : α → Nat) :
    sumOver (x::xs) f=f x+sumOver xs f := rfl

theorem sum_congr (xs : List α) {f g : α → Nat} (h : ∀ x ∈ xs, f x=g x) :
    sumOver xs f=sumOver xs g := congrArg List.sum (List.map_congr_left h)

theorem sum_zero (xs : List α) : sumOver xs (fun _ => 0)=0 := by
  induction xs <;> simp_all

theorem sum_add (xs : List α) (f g : α → Nat) :
    sumOver xs (fun x => f x+g x)=sumOver xs f+sumOver xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [sum_cons,ih]
    omega

theorem sum_scale (xs : List α) (m : Nat) (f : α → Nat) :
    sumOver xs (fun x => m*f x)=m*sumOver xs f := by
  induction xs <;> simp_all [Nat.mul_add]

theorem sum_swap (xs : List α) (ys : List β) (f : α → β → Nat) :
    sumOver xs (fun x => sumOver ys (f x))=
      sumOver ys (fun y => sumOver xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [sum_zero]
  | cons x xs ih =>
    simp only [sum_cons]
    rw [sum_add,ih]

/-- A weight and an arbitrary multiplier for each ordered triple of list occurrences. -/
def order3 (xs : List α) (w : α → Nat) (f : α → α → α → Nat) : Nat :=
  sumOver xs (fun x => w x*sumOver xs (fun y => w y*sumOver xs (fun z => w z*f x y z)))

theorem order3_expand (xs : List α) (w : α → Nat) (f : α → α → α → Nat) :
    order3 xs w f=sumOver xs (fun x => sumOver xs (fun y =>
      sumOver xs (fun z => w x*(w y*(w z*f x y z))))) := by
  simp only [order3,sum_scale]

theorem order3_add (xs : List α) (w : α → Nat) (f g : α → α → α → Nat) :
    order3 xs w (fun x y z => f x y z+g x y z)=order3 xs w f+order3 xs w g := by
  simp only [order3,Nat.mul_add,sum_add]

theorem order3_congr (xs : List α) (w : α → Nat) {f g : α → α → α → Nat}
    (h : ∀ x y z, f x y z=g x y z) : order3 xs w f=order3 xs w g := by
  have e : f=g := funext (fun x => funext (fun y => funext (h x y)))
  rw [e]

theorem order3_swap12 (xs : List α) (w : α → Nat) (f : α → α → α → Nat) :
    order3 xs w (fun x y z => f y x z)=order3 xs w f := by
  rw [order3_expand,order3_expand,sum_swap xs xs]
  apply sum_congr
  intro x _
  apply sum_congr
  intro y _
  apply sum_congr
  intro z _
  rw [Nat.mul_left_comm (w y) (w x)]

theorem order3_swap23 (xs : List α) (w : α → Nat) (f : α → α → α → Nat) :
    order3 xs w (fun x y z => f x z y)=order3 xs w f := by
  rw [order3_expand,order3_expand]
  apply sum_congr
  intro x _
  rw [sum_swap xs xs]
  apply sum_congr
  intro y _
  apply sum_congr
  intro z _
  rw [Nat.mul_left_comm (w z) (w y)]

theorem order3_one (xs : List α) (w : α → Nat) :
    order3 xs w (fun _ _ _ => 1)=(sumOver xs w)^3 := by
  simp only [order3,Nat.mul_one,Nat.pow_succ,Nat.pow_zero,Nat.one_mul]
  have right (m : Nat) : sumOver xs (fun x => w x*m)=(sumOver xs w)*m := by
    simpa only [Nat.mul_comm m] using sum_scale xs m w
  rw [right,right]
  ac_rfl

section Pushforward

variable {σ : Type v} [DecidableEq σ]

/-- Keep one representative per shift. The original label list is untouched. -/
def support : List σ → List σ
  | [] => []
  | s::ss => if s ∈ support ss then support ss else s::support ss

theorem support_mem (s : σ) (ss : List σ) : s ∈ support ss ↔ s ∈ ss := by
  induction ss generalizing s with
  | nil => simp [support]
  | cons x xs ih =>
    by_cases h : x ∈ support xs
    · have hx := (ih x).mp h
      rw [support,if_pos h]
      simp only [List.mem_cons,ih]
      exact ⟨Or.inr,fun h => h.elim (fun eq => eq ▸ hx) id⟩
    · rw [support,if_neg h]
      simp only [List.mem_cons,ih]

theorem support_nodup (ss : List σ) : (support ss).Nodup := by
  induction ss with
  | nil => simp [support]
  | cons x xs ih =>
    by_cases h : x ∈ support xs <;> simp [support,h,ih]

def groupWeight (xs : List α) (shift : α → σ) (w : α → Nat) (s : σ) : Nat :=
  sumOver xs (fun x => if shift x=s then w x else 0)

theorem sum_pick (ss : List σ) (unique : ss.Nodup) (s : σ) (mem : s ∈ ss)
    (f : σ → Nat) : sumOver ss (fun u => if s=u then f u else 0)=f s := by
  induction ss with
  | nil => simp at mem
  | cons x xs ih =>
    obtain ⟨no,uniq⟩ := List.nodup_cons.mp unique
    by_cases eq : s=x
    · subst s
      have tail : sumOver xs (fun u => if x=u then f u else 0)=0 := by
        calc
          _ = sumOver xs (fun _ => 0) := by
            apply sum_congr
            intro u hu
            have nev : x≠u := fun he => no (he.symm ▸ hu)
            simp [nev]
          _ = 0 := sum_zero xs
      simp [tail]
    · have mt : s ∈ xs := (List.mem_cons.mp mem).resolve_left eq
      simp [eq,ih uniq mt]

theorem group_sum (xs : List α) (shift : α → σ) (w : α → Nat) (ss : List σ)
    (unique : ss.Nodup) (covers : ∀ x ∈ xs, shift x ∈ ss) (f : σ → Nat) :
    sumOver xs (fun x => w x*f (shift x))=sumOver ss (fun s => groupWeight xs shift w s*f s) := by
  induction xs with
  | nil => simp [groupWeight,sum_zero]
  | cons x xs ih =>
    have hx := covers x List.mem_cons_self
    have t := ih (fun y hy => covers y (List.mem_cons_of_mem x hy))
    have add : ∀ s : σ, groupWeight (x::xs) shift w s*f s =
        (if shift x=s then w x*f s else 0)+groupWeight xs shift w s*f s := by
      intro s
      simp only [groupWeight,sum_cons,Nat.add_mul]
      split <;> simp
    conv => rhs; rw [show sumOver ss (fun s => groupWeight (x::xs) shift w s*f s) =
        sumOver ss (fun s => (if shift x=s then w x*f s else 0)+groupWeight xs shift w s*f s)
      from sum_congr ss (fun s _ => add s)]
    rw [sum_add,sum_pick ss unique (shift x) hx (fun s => w x*f s),sum_cons,t]

theorem order3_group (xs : List α) (shift : α → σ) (w : α → Nat) (ss : List σ)
    (unique : ss.Nodup) (covers : ∀ x ∈ xs, shift x ∈ ss) (f : σ → σ → σ → Nat) :
    order3 xs w (fun x y z => f (shift x) (shift y) (shift z))=
      order3 ss (groupWeight xs shift w) f := by
  unfold order3
  let gw := groupWeight xs shift w
  have inner (s t : σ) :
      sumOver xs (fun z => w z*f s t (shift z))=sumOver ss (fun z => gw z*f s t z) :=
    group_sum xs shift w ss unique covers (f s t)
  have middle (s : σ) :
      sumOver xs (fun y => w y*sumOver xs (fun z => w z*f s (shift y) (shift z)))=
        sumOver ss (fun y => gw y*sumOver ss (fun z => gw z*f s y z)) := by
    simp only [inner]
    exact group_sum xs shift w ss unique covers (fun y => sumOver ss (fun z => gw z*f s y z))
  simp only [middle]
  exact group_sum xs shift w ss unique covers (fun x =>
    sumOver ss (fun y => gw y*sumOver ss (fun z => gw z*f x y z)))

end Pushforward

end LabelCube
