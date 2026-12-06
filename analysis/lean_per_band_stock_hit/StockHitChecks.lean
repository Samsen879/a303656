import Native3056

namespace StockHit.Native3056

set_option maxRecDepth 8192

theorem published_groups :
    bands1.length = 70 ∧ bands2.length = 14 ∧
    (ids1 ++ ids2).Nodup ∧
    groupCoverCheck cover1 bands1 = true ∧ groupCoverCheck cover2 bands2 = true := by
  decide +kernel

/-- The omitted block 32 leaves a real allowed orientation in band 35 unhit. -/
theorem missing_block32 :
    (⟨35, edges2⟩ : Band) ∈ bands2 ∧ [31,32] ∈ edges2 ∧
    hits cover1 [31,32] = false ∧ groupCoverCheck cover1 bands2 = false := by
  decide +kernel

end StockHit.Native3056

namespace StockHit.Controls

def stock : Nat → Nat
  | 29 => 6
  | 31 => 7
  | 32 => 5
  | _ => 1

def band : Band := ⟨1, [[29,29], [31,32]]⟩

/-- Exact modular receipt 17 for the synthetic batch 7·11 modulo 6·5. -/
theorem unit_batch :
    check stock [29,32] [band] 17 = true ∧
    ∀ u ∈ [7,11], ∀ a ∈ band.allowed, ¬ Realizes stock u a := by
  have hCheck : check stock [29,32] [band] 17 = true := by decide +kernel
  exact ⟨hCheck, exclude_admitted hCheck (factors := [7,11])
    (by decide +kernel) band (by simp)⟩

/-- The wrong stock yields gcd one for a genuine witness of the missed allocation. -/
theorem missed_candidate :
    [31,32] ∈ band.allowed ∧ Realizes stock 35 [31,32] ∧
    Nat.gcd (product [35] % modulus stock [29]) (modulus stock [29]) = 1 ∧
    check stock [29] [band] (product [35] % modulus stock [29]) = false := by
  refine ⟨by decide +kernel, ⟨by decide, ?_⟩, by decide +kernel, by decide +kernel⟩
  intro b hb
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hb
  rcases hb with rfl | rfl
  · exact ⟨7, by decide, by decide, by decide⟩
  · exact ⟨5, by decide, by decide, by decide⟩

/-- A witness can be used on either occurrence of 29, without a squared divisibility. -/
theorem repeated_label :
    Realizes stock 2 [29,29] ∧ hits [29] [29,29] = true ∧
    ¬ (2*2 : Nat) ∣ 2 ∧ ¬ (stock 29 * stock 29) ∣ 2 := by
  refine ⟨⟨by decide, ?_⟩, by decide, by decide, by decide⟩
  intro b hb
  have he : b = 29 := by simpa using hb
  subst b
  exact ⟨2, by decide, by decide, by decide⟩

end StockHit.Controls

#print axioms StockHit.hits_spec
#print axioms StockHit.coverCheck_spec
#print axioms StockHit.dvd_prod_of_mem
#print axioms StockHit.nonunit_of_hit
#print axioms StockHit.gcd_reduced
#print axioms StockHit.exclude_admitted
#print axioms StockHit.exclude_if_routed
#print axioms StockHit.Native3056.published_groups
#print axioms StockHit.Native3056.missing_block32
#print axioms StockHit.Controls.unit_batch
#print axioms StockHit.Controls.missed_candidate
#print axioms StockHit.Controls.repeated_label
