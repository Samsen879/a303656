import H91Joint

namespace H91Joint

set_option maxRecDepth 12000
set_option maxHeartbeats 0

def keys (m : JointMask) : List Key :=
  (List.finRange menu.length).filterMap (fun (i : Fin menu.length) => if m.getLsbD i then some menu[i.val] else none)

def marginals (m : JointMask) : List Nat × List Nat :=
  (orders.map (fun o => (keys m).countP (fun key => decide (key.1 = o))),
   signs.map (fun s => (keys m).countP (fun key => decide (key.2 = s))))

def encodeRow (c : Nat) : List Nat :=
  c :: (localMasks c).map BitVec.toNat ++ [(verdict c).toNat]

def claims : List (List Nat) := addresses.map encodeRow

def exactRows : List (List Nat) :=
  [[9665807472,225,30,255,255,153,0], [7487244648,225,135,255,255,153,129]]

theorem exactRows_eq : claims = exactRows := by decide +kernel

theorem realPairCounts :
    keys (verdict failC) = [] ∧ keys (verdict passC) = [(.a,.pp),(.b,.mm)] ∧
      survivors = [passC] ∧ survivors.count passC = 1 ∧ survivors.count failC = 0 := by
  decide +kernel

/-- The false input uses the genuine positive address's mask at the sole differing block. -/
def forgedMasks : List JointMask := [225,135,255,255,153]

theorem falseMarginals :
    forgedMasks.map marginals = (localMasks failC).map marginals ∧
      (Joint.meet menu.length forgedMasks).toNat = 129 ∧ (verdict failC).toNat = 0 := by
  decide +kernel

def sourceHead := "8231a4e65ff68fb2f150643c8dc0288f5426e39d"
def sourceDigest := "dcc87b3f6db70936b3629032ed97f491ba26aa8402a02e9f17dcbfd4dab182a0"

def OrderId.text : OrderId → String
  | .a => "A"
  | .b => "B"

def scalarSource : List (String × String) :=
  [("p","67763063787851521"),("H","3631649510045549017179160270682369"),
   ("x","1411896129411405555447206829291890"),("y","1516326113719969158795029889328149"),
   ("a","6815261554"),("b","2489825329"),("word-powers","1 1")]

def signSource : List String := ["++","+-","-+","--"]
def orderSource : List String := ["A","B"]
def interceptSource := "9665807472 7487244648"
def blockSource : List String := ["29 1 29","137 137 1","293 293 293","1187 1187 1187","9 9 9"]

def pinnedMenu : String := String.intercalate "\n"
  (["head " ++ sourceHead,"upstream-sha256 " ++ sourceDigest] ++
    scalarSource.map (fun (label,value) => label ++ " " ++ value) ++
    [String.intercalate " " ("signs" :: signSource),String.intercalate " " ("orders" :: orderSource),
      "intercepts " ++ interceptSource] ++ blockSource ++ [""])

private def splitFields (sep : Char) :
    List Char → List Char → List (List Char) → List (List Char)
  | [], field, done => (field.reverse :: done).reverse
  | c :: cs, field, done =>
    if c == sep then splitFields sep cs [] (field.reverse :: done)
    else splitFields sep cs (c :: field) done

private def decimal : List Char → Option Nat
  | [] => none
  | c :: cs => (c :: cs).foldlM (fun n ch =>
      let digit := ch.toNat
      if 48 ≤ digit ∧ digit ≤ 57 then some (10*n + (digit-48)) else none) 0

private def tokenRows (input : String) : List (List (List Char)) :=
  let cs := (input.toList.reverse.dropWhile (· == '\n')).reverse
  (splitFields '\n' cs [] []).map (fun row => splitFields ' ' row [] [])

def parse (input : String) : Option (List (List Nat)) :=
  (tokenRows input).mapM (fun row => row.mapM decimal)

private def parseNumbers (s : String) : Option (List Nat) :=
  (splitFields ' ' s.toList [] []).mapM decimal

theorem pinnedNumbers :
    (scalarSource.map Prod.snd ++ [interceptSource] ++ blockSource).mapM parseNumbers =
      some ([[p],[H],[x],[y],[a],[b],[1,1],addresses] ++
        blocks.map (fun d => [d.q,d.orderA,d.orderB])) := by
  decide +kernel

theorem pinnedTags : signSource = signs.map Sign.text ∧ orderSource = orders.map OrderId.text := by
  decide +kernel

def verify (payload cert : String) : Bool :=
  (payload.toList == pinnedMenu.toList) && (parse cert == some claims)

theorem verify_sound (payload cert : String) (ok : verify payload cert = true) :
    payload.toList = pinnedMenu.toList ∧ parse cert = some exactRows ∧
      (∀ c ∈ addresses, ∀ i : Fin menu.length,
        (verdict c).getLsbD i = true ↔
          exactOrder N (exponent c menu[i.val].2) = targetOrder menu[i.val].1) ∧
      survivors.Nodup := by
  simp only [verify,Bool.and_eq_true,beq_iff_eq] at ok
  refine ⟨ok.1,?_,nativeFullOrder,survivors_unique⟩
  simpa only [exactRows_eq] using ok.2

def goodText : String := "9665807472 225 30 255 255 153 0\n7487244648 225 135 255 255 153 129\n"
def falseText : String := "9665807472 225 135 255 255 153 129\n7487244648 225 135 255 255 153 129\n"

theorem positiveControl : verify pinnedMenu goodText = true := by
  simp only [verify,exactRows_eq,beq_self_eq_true,Bool.true_and]
  decide +kernel

theorem falseWellFormed :
    parse falseText =
      some [failC :: forgedMasks.map BitVec.toNat ++ [(Joint.meet menu.length forgedMasks).toNat],
        encodeRow passC] := by
  decide +kernel

theorem falseControl : verify pinnedMenu falseText = false := by
  simp only [verify,exactRows_eq,beq_self_eq_true,Bool.true_and]
  decide +kernel

end H91Joint
