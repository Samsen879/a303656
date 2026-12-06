import SplitReflection3557

namespace FreshnessLock3557

open SplitReflection3557

/-- Ordinary exact divisibility, with an explicit failure at the next power. -/
abbrev Depth (p : Int) (n : Nat) (x : Int) : Prop := p^n∣x ∧ ¬ p^(n+1)∣x

private theorem dvd_congr {m x y : Int} (h : m∣x-y) : m∣x ↔ m∣y := by
  constructor
  · intro hx
    have hy := Int.dvd_sub hx h
    have he : x-(x-y)=y := by omega
    rwa [he] at hy
  · intro hy
    have hx := Int.dvd_add h hy
    have he : x-y+y=x := by omega
    rwa [he] at hx

/-- A residue agreement one level above the locked depth is enough. -/
theorem depth_congr {p x y : Int} {n : Nat} (h : x%p^(n+1)=y%p^(n+1)) :
    Depth p n x ↔ Depth p n y := by
  have hu : p^(n+1)∣x-y := Int.dvd_of_emod_eq_zero
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h)
  have hl : p^n∣x-y := Int.dvd_trans (show p^n∣p^(n+1) by rw [Int.pow_succ]; exact Int.dvd_mul_right _ _) hu
  exact and_congr (dvd_congr hl) (not_congr (dvd_congr hu))

private theorem pow_dvd_unit_mul {p u x : Int} (n : Nat) (h : Int.gcd p u=1) :
    p^n∣u*x ↔ p^n∣x := by
  have hu : Int.gcd (p^n) u=1 := Int.gcd_pow_left_of_gcd_eq_one h
  have he := (Int.dvd_gcd_mul_iff_dvd_mul (k:=p^n) (n:=u) (m:=x)).symm
  simpa [hu] using he

theorem depth_unit_mul {p u x : Int} {n : Nat} (h : Int.gcd p u=1) :
    Depth p n (u*x) ↔ Depth p n x :=
  and_congr (pow_dvd_unit_mul n h) (not_congr (pow_dvd_unit_mul (n+1) h))

/-- An already supplied fresh depth on the exact quotient is inherited by
    the residual. No assumption of primality is needed for this transfer. -/
theorem fresh_transfer {s c a b p d q : Int} {n : Nat} {v : Pair}
    (sp : Split s c a b) (hv : pell v) (hg : Int.gcd v.1 v.2=1)
    (hL : left a b v=d*q) (hf : Int.gcd p (2*a*b*c*d)=1)
    (hn : 1≤n) (hD : Depth p n q) : Depth p n (height v-s) := by
  have hpPow : p∣p^n := by
    obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n≠0)
    rw [hk,Int.pow_succ]
    exact Int.dvd_mul_left _ _
  have hpq : p∣q := Int.dvd_trans hpPow hD.1
  let g := Int.gcd p (right a b v)
  have hgp : (g:Int)∣p := Int.gcd_dvd_left p _
  have hgr : (g:Int)∣right a b v := Int.gcd_dvd_right p _
  have hgl : (g:Int)∣left a b v := by
    rw [hL]
    exact Int.dvd_mul_of_dvd_right (Int.dvd_trans hgp hpq)
  have hgf : (g:Int)∣2*a*b*c*d :=
    Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left (common_dvd hg hgl hgr))
  have hg1 := Int.dvd_gcd hgp hgf
  rw [hf] at hg1
  have hR : Int.gcd p (right a b v)=1 := Nat.dvd_one.mp hg1
  have h2 : Int.gcd p 2=1 :=
    gcd_of_dvd ⟨a*b*c*d,by ac_rfl⟩ hf
  have hc : Int.gcd p c=1 :=
    gcd_of_dvd ⟨2*a*b*d,by ac_rfl⟩ hf
  have hd : Int.gcd p d=1 :=
    gcd_of_dvd ⟨2*a*b*c,by ac_rfl⟩ hf
  have h1 := (depth_unit_mul hd).mpr hD
  have h2' := (depth_unit_mul hc).mpr h1
  have h3 := (depth_unit_mul hR).mpr h2'
  have he : 2*(height v-s)=right a b v*(c*(d*q)) := by
    rw [factor_identity sp hv,hL]
    ac_rfl
  rw [← he] at h3
  exact (depth_unit_mul h2).mp h3

/-- The checked consequences of a reflected congruence at actual orbit states. -/
theorem reflected_candidate {s c a b F : Int} {j t : Nat}
    (sp : Split s c a b) (hs : s<height (orbit j))
    (hcopy : 4*right a b (orbit t)*F ∣
      left a b (orbit j)-left a b (signedOrbit (Int.negSucc t))) :
    let d := right a b (orbit t)
    let l := left a b (orbit j)
    d∣l ∧ 0<l/d ∧ (4*F)∣(l/d+1) ∧
    ∀ (p : Int) (n : Nat), Int.gcd p (2*a*b*c*d)=1 → 1≤n →
      Depth p n (l/d) → Depth p n (height (orbit j)-s) := by
  let d := right a b (orbit t)
  let l := left a b (orbit j)
  obtain ⟨_,_,tu,tv⟩ := native_state t
  obtain ⟨hp,hg,ju,jv⟩ := native_state j
  have hd : 0<d := right_pos sp tu tv
  have hl : 0<l := (left_pos_iff sp hp ju jv).mpr hs
  rw [reflected_left] at hcopy
  change 4*d*F∣l-(-d) at hcopy
  have hc' : l-(-d)=l+d := by omega
  rw [hc'] at hcopy
  obtain ⟨hD,hq,hqmod⟩ := reflected_quotient hd hl hcopy
  refine ⟨hD,hq,hqmod,?_⟩
  intro p n hc hn hpq
  have he : l=d*(l/d) := (Int.mul_ediv_cancel' hD).symm
  exact fresh_transfer sp hp hg he hc hn hpq

def red (m : Int) (p : Pair) : Pair := (p.1%m,p.2%m)
def modStep (m : Int) (p : Pair) : Pair := red m (step p)

private theorem mod_add {m a b c d : Int} (h₁ : a%m=c%m) (h₂ : b%m=d%m) :
    (a+b)%m=(c+d)%m := by
  rw [Int.add_emod a b m,h₁,h₂,← Int.add_emod]

private theorem mod_mul {m a b c d : Int} (h₁ : a%m=c%m) (h₂ : b%m=d%m) :
    (a*b)%m=(c*d)%m := by
  rw [Int.mul_emod a b m,h₁,h₂,← Int.mul_emod]

private theorem mod_sub {m a b c d : Int} (h₁ : a%m=c%m) (h₂ : b%m=d%m) :
    (a-b)%m=(c-d)%m := by
  rw [Int.sub_emod a b m,h₁,h₂,← Int.sub_emod]

private theorem step_red (m : Int) (p : Pair) :
    modStep m (red m p)=red m (step p) := by
  apply Prod.ext
  · exact mod_add (mod_mul rfl (Int.emod_emod _ _)) (mod_mul rfl (Int.emod_emod _ _))
  · exact mod_add (mod_mul rfl (Int.emod_emod _ _)) (mod_mul rfl (Int.emod_emod _ _))

theorem walk_red (m : Int) (j : Nat) (p : Pair) :
    walk (modStep m) j (red m p)=red m (walk step j p) := by
  induction j with
  | zero => rfl
  | succ j ih => rw [walk,walk,ih,step_red]

/-- Return of a complete ordered state justifies reduction of any address. -/
theorem return_walk (f : α → α) (x : α) {h : Nat} (hr : walk f h x=x) (n : Nat) :
    walk f n x=walk f (n%h) x := by
  have cycles (q : Nat) : walk f (h*q) x=x := by
    induction q with
    | zero => rfl
    | succ q ih => rw [Nat.mul_succ,walk_add,ih,hr]
  calc
    _ = walk f (n%h+h*(n/h)) x := congrArg (fun k : Nat => walk f k x) (Nat.mod_add_div n h).symm
    _ = _ := by rw [Nat.add_comm,walk_add,cycles]

theorem orbit_period (m : Int) {h : Nat}
    (hr : walk (modStep m) h (red m (1,1))=red m (1,1)) (j : Nat) :
    red m (orbit j)=walk (modStep m) (j%h) (red m (1,1)) := by
  rw [orbit,← walk_red]
  exact return_walk _ _ hr j

theorem residue_height {m s : Int} {p q : Pair}
    (h : p.1%m=q.1%m) : (height p-s)%m=(height q-s)%m := by
  exact mod_sub (mod_add (mod_mul rfl (mod_mul h h)) rfl) rfl

/-- If an ordered state returns after h, any stride divisible by h keeps
    the exact depth at every point of the new progression. -/
theorem lock_stride {p s : Int} {n h j k : Nat}
    (hr : walk (modStep (p^(n+1))) h (red (p^(n+1)) (1,1))=red (p^(n+1)) (1,1))
    (hk : h∣k) (hD : Depth p n (height (orbit j)-s)) :
    ∀ t : Nat, Depth p n (height (orbit (j+k*t))-s) := by
  intro t
  obtain ⟨q,hq⟩ := hk
  have haddr : (j+k*t)%h=j%h := by
    rw [hq,Nat.mul_assoc,Nat.add_mul_mod_self_left]
  have hstate : red (p^(n+1)) (orbit (j+k*t))=red (p^(n+1)) (orbit j) := by
    rw [orbit_period _ hr,orbit_period _ hr,haddr]
  exact (depth_congr (residue_height (congrArg Prod.fst hstate))).mpr hD

/-- The step k*h stays in the original e+kℕ progression, without requiring
    that either modulus be coprime to the original stride. -/
theorem lock_subprogression {p s : Int} {n h e k i : Nat}
    (hr : walk (modStep (p^(n+1))) h (red (p^(n+1)) (1,1))=red (p^(n+1)) (1,1))
    (hD : Depth p n (height (orbit (e+k*i))-s)) :
    ∀ t : Nat, Depth p n (height (orbit (e+k*(i+h*t)))-s) := by
  intro t
  have eq : e+k*(i+h*t)=e+k*i+(k*h)*t := by
    rw [Nat.mul_add,Nat.mul_assoc,Nat.add_assoc]
  rw [eq]
  exact lock_stride hr ⟨k,Nat.mul_comm k h⟩ hD t

/-- The negative representative of any residue in one full positive stride. -/
theorem negative_address (E k : Nat) (hk : 0<k) :
    ∃ t : Nat, t<k ∧ (Int.negSucc t)%(k:Int)=(E:Int)%(k:Int) := by
  let w : Int := -(E:Int)-1
  have hk' : 0<(k:Int) := by omega
  have h0 := Int.emod_nonneg w (Int.ne_of_gt hk')
  have hlt := Int.emod_lt_of_pos w hk'
  let t := (w % (k:Int)).toNat
  have ht : (t:Int)=w%(k:Int) := Int.toNat_of_nonneg h0
  refine ⟨t,by omega,?_⟩
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  have hdiv : (k:Int)∣Int.negSucc t-(E:Int) := by
    refine ⟨w/(k:Int),?_⟩
    have h := Int.emod_add_mul_ediv w (k:Int)
    have he : Int.negSucc t= -(t:Int)-1 := by omega
    rw [he,ht]
    dsimp [w] at h ⊢
    omega
  exact Int.emod_eq_zero_of_dvd hdiv

theorem height_succ (j : Nat) : height (orbit j)<height (orbit (j+1)) := by
  obtain ⟨_,_,hu,hv⟩ := native_state j
  have hstep : (orbit j).1 < (orbit (j+1)).1 := by
    change (orbit j).1 < 4*(orbit j).1+3*(orbit j).2
    omega
  have hs := Int.mul_self_lt_mul_self (Int.le_of_lt hu) hstep
  unfold height
  omega

theorem height_mono {i j : Nat} (h : i≤j) : height (orbit i)≤height (orbit j) := by
  obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le h
  clear h
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.add_succ]
    exact Int.le_trans ih (Int.le_of_lt (height_succ (i+n)))

/-- Extend an original arithmetic progression to a nonnegative address
    that differs from the negative representative by a multiple of h. -/
theorem aligned_address {e k t h : Nat} (hh : 0<h)
    (hc : (Int.negSucc t)%(k:Int)=(e:Int)%(k:Int)) :
    ∃ ℓ : Nat, h∣(e+k*ℓ)+(t+1) := by
  have hz : (k:Int)∣Int.negSucc t-(e:Int) := Int.dvd_of_emod_eq_zero
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hc)
  have he : Int.negSucc t-(e:Int)= -((e:Int)+((t:Int)+1)) := by omega
  rw [he, Int.dvd_neg] at hz
  have hbase : k∣e+(t+1) := by exact_mod_cast hz
  obtain ⟨q,hq⟩ := hbase
  let ℓ := h-q%h
  have ht : q+ℓ=h*(q/h+1) := by
    have hx := Nat.mod_add_div q h
    have hy := Nat.mod_lt q hh
    dsimp [ℓ]
    rw [Nat.mul_succ]
    omega
  refine ⟨ℓ,k*(q/h+1),?_⟩
  calc
    _ = (e+(t+1))+k*ℓ := by ac_rfl
    _ = k*(q+ℓ) := by rw [hq,Nat.mul_add]
    _ = _ := by rw [ht]; ac_rfl

def modBack (m : Int) (p : Pair) : Pair := red m (back p)

private theorem back_red (m : Int) (p : Pair) :
    modBack m (red m p)=red m (back p) := by
  apply Prod.ext
  · exact mod_sub (mod_mul rfl (Int.emod_emod _ _)) (mod_mul rfl (Int.emod_emod _ _))
  · exact mod_sub (mod_mul rfl (Int.emod_emod _ _)) (mod_mul rfl (Int.emod_emod _ _))

private theorem walk_back_red (m : Int) (n : Nat) (p : Pair) :
    walk (modBack m) n (red m p)=red m (walk back n p) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [walk,walk,ih,back_red]

private theorem back_walk_inverse (n : Nat) (p : Pair) :
    walk back n (walk step n p)=p := by
  induction n with
  | zero => rfl
  | succ n ih =>
    calc
      _ = walk back (1+n) (walk step (n+1) p) :=
        congrArg (fun k : Nat => walk back k (walk step (n+1) p)) (Nat.add_comm n 1)
      _ = walk back n (walk back 1 (walk step (n+1) p)) :=
        walk_add back 1 n _
      _ = walk back n (walk step n p) := by
        change walk back n (back (step (walk step n p))) = _
        rw [back_step]
      _ = _ := ih

/-- A supplied full-state return is enough to copy the reflected address
    into the original progression. The order itself need not be minimal. -/
theorem copy_from_return {m : Int} {e k t h : Nat} (hh : 0<h)
    (hc : (Int.negSucc t)%(k:Int)=(e:Int)%(k:Int))
    (hr : walk (modStep m) h (red m (1,1))=red m (1,1)) :
    ∃ i : Nat, red m (orbit (e+k*i))=red m (signedOrbit (Int.negSucc t)) := by
  obtain ⟨i,hi⟩ := aligned_address hh hc
  let j := e+k*i
  have hzero : (j+(t+1))%h=0 := Nat.mod_eq_zero_of_dvd hi
  have hreturn : red m (orbit (j+(t+1)))=red m (1,1) := by
    rw [orbit_period m hr,hzero]
    rfl
  have hp := congrArg (fun z => walk (modBack m) (t+1) z) hreturn
  change walk (modBack m) (t+1) (red m (orbit (j+(t+1)))) =
    walk (modBack m) (t+1) (red m (1,1)) at hp
  rw [walk_back_red,walk_back_red] at hp
  have hl : walk back (t+1) (orbit (j+(t+1)))=orbit j := by
    calc
      _ = walk back (t+1) (walk step (t+1) (orbit j)) :=
        congrArg (walk back (t+1)) (walk_add step j (t+1) (1,1))
      _ = _ := back_walk_inverse (t+1) (orbit j)
  rw [hl] at hp
  exact ⟨i,hp⟩

theorem reflected_congruence_from_return {a b F : Int} {e k t h : Nat} (hh : 0<h)
    (hc : (Int.negSucc t)%(k:Int)=(e:Int)%(k:Int))
    (hr : let m := 4*right a b (orbit t)*F
      walk (modStep m) h (red m (1,1))=red m (1,1)) :
    ∃ i : Nat, 4*right a b (orbit t)*F∣
      left a b (orbit (e+k*i))-left a b (signedOrbit (Int.negSucc t)) := by
  obtain ⟨i,hi⟩ := copy_from_return hh hc hr
  exact ⟨i,Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp
    (mod_sub (mod_mul rfl (congrArg Prod.snd hi)) (mod_mul rfl (congrArg Prod.fst hi))))⟩

#print axioms depth_congr
#print axioms depth_unit_mul
#print axioms fresh_transfer
#print axioms reflected_candidate
#print axioms walk_red
#print axioms lock_subprogression
#print axioms negative_address
#print axioms height_mono
#print axioms aligned_address
#print axioms copy_from_return
#print axioms reflected_congruence_from_return

end FreshnessLock3557
