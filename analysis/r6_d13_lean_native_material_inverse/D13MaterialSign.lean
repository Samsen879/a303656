import Std

namespace D13MaterialSign

def Material (B v w : Int) : Int := (13*B)^2+(169*v-w)^2

def Allocation (c H r v w : Int) : Prop :=
  0<v ∧ 0<w ∧ v*w=H ∧ (c*v-w)^2=r^2

private theorem sq_eq {x y : Int} (h : x^2=y^2) : x=y ∨ x = -y := by
  have z : (x-y)*(x+y)=0 := by grind only
  rcases Int.mul_eq_zero.mp z with a|a <;> omega

theorem material_eq (a d s t : Int) :
    (169*a^2+t^2)*(169*d^2+s^2)=Material (a*s+d*t) (a*d) (s*t) := by
  unfold Material
  grind only

theorem ordered_roots {c H T r R L v w : Int} (hc : 0<c)
    (ht : 0≤T) (disc : T^2=r^2+4*c*H)
    (right : 2*R=T+r) (left : 2*L=T-r)
    (h : Allocation c H r v w) :
    (c*v=R ∧ w=L) ∨ (c*v=L ∧ w=R) := by
  obtain ⟨vp,wp,prod,gap⟩ := h
  have sumSq : (c*v+w)^2=T^2 := by
    have xy : (c*v)*w=c*H := by rw [←prod]; grind only
    grind only
  have sumPos : 0<c*v+w := by
    have m := Int.mul_pos hc vp
    omega
  have sum : c*v+w=T := (sq_eq sumSq).elim id (by omega)
  rcases sq_eq gap with sig|sig
  · exact Or.inl ⟨by omega,by omega⟩
  · exact Or.inr ⟨by omega,by omega⟩

theorem floor_gap {N q z : Int} (q0 : 0≤q)
    (lower : q^2<N) (upper : N<(q+1)^2) : z^2≠N := by
  have mono {a b : Int} (a0 : 0≤a) (ab : a≤b) : a^2≤b^2 := by
    rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
    exact Int.mul_le_mul ab ab a0 (by omega)
  have impossible {a : Int} (a0 : 0≤a) (hz : a^2=N) : False := by
    by_cases h : a≤q
    · have m := mono a0 h
      omega
    · have m := mono (by omega : 0≤q+1) (by omega : q+1≤a)
      omega
  intro hz
  by_cases h : 0≤z
  · exact impossible h hz
  · apply impossible (by omega : 0≤-z)
    grind only

private theorem square_mod_two (z : Int) : z^2%2=z%2 := by
  rw [Int.pow_succ,Int.pow_one,Int.mul_emod]
  have h : z%2=0 ∨ z%2=1 := by omega
  rcases h with h|h <;> simp [h]

theorem halves_exact {T r c H : Int} (disc : T^2=r^2+4*c*H) :
    ∃ R L : Int, 2*R=T+r ∧ 2*L=T-r := by
  have p : T^2%2=(r^2+4*c*H)%2 := congrArg (· % (2:Int)) disc
  have m : (r^2+4*c*H)%2=r^2%2 := by
    have t : r^2+4*c*H-r^2=2*(2*c*H) := by grind only
    apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    rw [t]
    omega
  rw [m,square_mod_two,square_mod_two] at p
  exact ⟨(T+r)/2,(T-r)/2,by omega,by omega⟩

private theorem root_data {c H T r R L : Int} (hc : 0<c) (hp : 0<H)
    (ht : 0≤T) (hr : 0≤r) (disc : T^2=r^2+4*c*H)
    (right : 2*R=T+r) (left : 2*L=T-r) :
    0<R ∧ 0<L ∧ R*L=c*H := by
  have sum : R+L=T := by omega
  have diff : R-L=r := by omega
  have pr : R*L=c*H := by grind only
  have nr : 0≤R := by omega
  have pp : 0<R*L := pr.symm ▸ Int.mul_pos hc hp
  have rp : 0<R := by
    by_cases h : R=0
    · simp [h] at pp
    · omega
  exact ⟨rp,Int.pos_of_mul_pos_right pp rp,pr⟩


/-- A condition on the actual ordered limbs survives exact inversion.
It may include extra nonunit tests without choosing a sign in advance. -/
theorem recover {c H T r R L : Int} (hc : 0<c) (hp : 0<H)
    (ht : 0≤T) (hr : 0≤r) (disc : T^2=r^2+4*c*H)
    (right : 2*R=T+r) (left : 2*L=T-r) (G : Int→Int→Prop) :
    (∃ v w, Allocation c H r v w ∧ G (c*v) w) ↔
    ((c∣R) ∧ G R L) ∨ ((c∣L) ∧ G L R) := by
  constructor
  · rintro ⟨v,w,h,g⟩
    rcases ordered_roots hc ht disc right left h with ⟨x,y⟩|⟨x,y⟩
    · exact Or.inl ⟨⟨v,x.symm⟩,x ▸ y ▸ g⟩
    · exact Or.inr ⟨⟨v,x.symm⟩,x ▸ y ▸ g⟩
  · obtain ⟨rp,lp,prod⟩ := root_data hc hp ht hr disc right left
    have cn : c≠0 := by omega
    rintro (⟨⟨v,hv⟩,g⟩|⟨⟨v,hv⟩,g⟩)
    · refine ⟨v,L,⟨Int.pos_of_mul_pos_right (hv ▸ rp) hc,lp,?_,?_⟩,hv ▸ g⟩
      · apply Int.eq_of_mul_eq_mul_left cn
        rw [←prod,hv]
        grind only
      · rw [←hv, show R-L=r by omega]
    · refine ⟨v,R,⟨Int.pos_of_mul_pos_right (hv ▸ lp) hc,rp,?_,?_⟩,hv ▸ g⟩
      · apply Int.eq_of_mul_eq_mul_left cn
        rw [←prod,hv]
        grind only
      · rw [←hv, show L-R = -r by omega]
        grind only

theorem exclusive {c H R L : Int} (hc : c≠0) (guard : ¬c∣H)
    (prod : R*L=c*H) : ¬((c∣R) ∧ (c∣L)) := by
  rintro ⟨⟨a,ha⟩,⟨b,hb⟩⟩
  apply guard
  refine ⟨a*b,Int.eq_of_mul_eq_mul_left hc ?_⟩
  rw [←prod,ha,hb]
  grind only

/-- An unsigned material square identifies an ordered positive allocation. -/
theorem stock_unique {c H r v w v' w' : Int} (hc : 0<c) (guard : ¬c∣H)
    (h : Allocation c H r v w) (h' : Allocation c H r v' w') :
    v=v' ∧ w=w' := by
  obtain ⟨a,b,p,q⟩ := h
  have T : 0≤c*v+w := by have := Int.mul_pos hc a; omega
  have xy : c*v*w=c*H := by rw [←p]; grind only
  have r0 : (c*v+w)+(c*v-w)=2*(c*v) := by omega
  have l0 : (c*v+w)-(c*v-w)=2*w := by omega
  have disc' : (c*v+w)^2=(c*v-w)^2+4*c*H := by grind only
  have hx : Allocation c H (c*v-w) v' w' := ⟨h'.1,h'.2.1,h'.2.2.1,by
    rw [q]; exact h'.2.2.2⟩
  rcases ordered_roots hc T disc' r0.symm l0.symm hx with ⟨same,ww⟩|⟨swap,_⟩
  · exact ⟨Int.eq_of_mul_eq_mul_left (by omega) same.symm,ww.symm⟩
  · apply False.elim (exclusive (by omega : c≠0) guard xy ?_)
    exact ⟨⟨v,rfl⟩,⟨v',swap.symm⟩⟩

private theorem prime13 {u v : Int} (h : (13:Int)∣u*v) : (13:Int)∣u ∨ (13:Int)∣v := by
  have test : ∀ i j : Fin 13, ((i.val:Int)*j.val)%13=0 → i.val=0 ∨ j.val=0 := by decide +kernel
  have a : u%13 < 13 := Int.emod_lt_of_pos _ (by decide)
  have b : v%13 < 13 := Int.emod_lt_of_pos _ (by decide)
  have ua : 0≤u%13 := Int.emod_nonneg _ (by decide)
  have va : 0≤v%13 := Int.emod_nonneg _ (by decide)
  have hn : ((u%13)*(v%13))%13=0 := (Int.mul_emod u v 13).symm.trans
    (Int.dvd_iff_emod_eq_zero.mp h)
  have n : (((u%13).toNat:Int)*((v%13).toNat:Int))%13 = 0 := by
    rwa [Int.toNat_of_nonneg ua,Int.toNat_of_nonneg va]
  rcases test ⟨(u%13).toNat,by omega⟩ ⟨(v%13).toNat,by omega⟩ n with p|p
  · exact Or.inl (Int.dvd_iff_emod_eq_zero.mpr (by dsimp at p; omega))
  · exact Or.inr (Int.dvd_iff_emod_eq_zero.mpr (by dsimp at p; omega))

def NativeShell (X Y : Int) : Prop :=
  (2197 : Int)∣X ∧ ¬ (28561 : Int)∣X ∧ ¬ (13 : Int)∣Y

theorem phase_forces_shell {a s d t alpha S : Int} (hA : a*s=13*alpha)
    (hS : d*t=S) (uA : ¬(13:Int)∣alpha) (uS : ¬(13:Int)∣S)
    (re : (26:Int)∣3*s+2*t-13*(3*a+2*d)) :
    NativeShell (169*(a*d)) (s*t) := by
  have ud : ¬(13:Int)∣d := fun h => uS (hS ▸ Int.dvd_mul_of_dvd_left h)
  have ut : ¬(13:Int)∣t := fun h => uS (hS ▸ Int.dvd_mul_of_dvd_right h)
  have phase : (13:Int)∣s-8*t := by
    obtain ⟨z,hz⟩ := re
    exact ⟨9*(2*z+3*a+2*d)-2*s-2*t,by omega⟩
  have us : ¬(13:Int)∣s := by
    intro h
    have mul : (13:Int)∣8*t := by
      rw [show 8*t=s-(s-8*t) by omega]
      exact Int.dvd_sub h phase
    exact (prime13 mul).elim (by decide) ut
  have va : (13:Int)∣a := (prime13 ⟨alpha,hA⟩).resolve_right us
  obtain ⟨u,hu⟩ := va
  have ua : ¬(13:Int)∣u := by
    rintro ⟨w,hw⟩
    apply uA
    refine ⟨w*s,Int.eq_of_mul_eq_mul_left (by decide : (13:Int)≠0) ?_⟩
    rw [←hA,hu,hw]
    grind only
  have q : 169*(a*d)=2197*(u*d) := by rw [hu]; grind only
  refine ⟨⟨u*d,q⟩,?_,fun h => (prime13 h).elim us ut⟩
  rintro ⟨w,hw⟩
  have eq : 2197*(u*d)=2197*(13*w) := by rw [←q,hw]; grind only
  exact (prime13 ⟨w,Int.eq_of_mul_eq_mul_left (by decide : (2197:Int)≠0) eq⟩).elim ua ud

theorem native_recover {H T r R L : Int} (hp : 0<H)
    (ht : 0≤T) (hr : 0≤r) (disc : T^2=r^2+4*169*H)
    (right : 2*R=T+r) (left : 2*L=T-r) :
    (∃ v w, Allocation 169 H r v w ∧ NativeShell (169*v) w) ↔
    NativeShell R L ∨ NativeShell L R := by
  rw [recover (by decide : (0:Int)<169) hp ht hr disc right left]
  have h (X Y : Int) (g : NativeShell X Y) : (169:Int)∣X :=
    Int.dvd_trans (by decide : (169:Int)∣2197) g.1
  constructor
  · intro t
    exact t.elim (fun a => Or.inl a.2) (fun a => Or.inr a.2)
  · intro t
    exact t.elim (fun a => Or.inl ⟨h R L a,a⟩) (fun a => Or.inr ⟨h L R a,a⟩)

theorem native_constants :
    (((3:Int)^92378-3^22610)/2)%169=52 ∧
    (((3:Int)^92378+3^22610)/2)%169=139 := by decide +kernel

-- The guard fails at H=338. At fixed magnitude 169 both signs occur.
theorem two_sign_control :
    Allocation 169 338 169 1 338 ∧ Allocation 169 338 169 2 169 := by
  unfold Allocation
  decide +kernel

end D13MaterialSign

#print axioms D13MaterialSign.material_eq
#print axioms D13MaterialSign.ordered_roots
#print axioms D13MaterialSign.floor_gap
#print axioms D13MaterialSign.halves_exact
#print axioms D13MaterialSign.recover
#print axioms D13MaterialSign.exclusive
#print axioms D13MaterialSign.stock_unique
#print axioms D13MaterialSign.phase_forces_shell
#print axioms D13MaterialSign.native_recover
#print axioms D13MaterialSign.native_constants
#print axioms D13MaterialSign.two_sign_control
