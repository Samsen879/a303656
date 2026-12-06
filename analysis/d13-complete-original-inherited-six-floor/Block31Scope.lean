import Old31Part0

namespace D13PrimeFloor

theorem inherited31_native {b : StockCover.Block}
    (hb : b ∈ NativeD13.stock) (id : b.id = 31) : BlockHasInheritedFloor b :=
  block_floor_of_native_label baseline31_valid hb
    (id.trans baseline31_label.symm) inherited31_kernel

theorem inherited31_exact_window :
    baseline31.step = 5168 ∧ baseline31.first = 5169 ∧
    baseline31.count = 818545 ∧
    baseline31.first + baseline31.step*(baseline31.count-1) = 4230240561 ∧
    baseline31.first + baseline31.step*baseline31.count = 4230245729 := by
  decide +kernel

theorem inherited31_omitted_tail_rejected :
    ¬ ({baseline31 with count := baseline31.count-1} : BaselineWindow).Valid := by
  decide +kernel

end D13PrimeFloor
