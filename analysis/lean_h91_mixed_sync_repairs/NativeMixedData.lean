-- Generated from frozen #3126 ROOT_REPLAY.txt and Pell definitions.
namespace MixedSync.NativeData

def width : Int := 2000000001619537
def clocks : List (Nat × Nat × Int) := [(823,2,103), (6163,1,79)]

structure Control where
  out : Int
  enter : Int
  outgoing : List (Nat × Nat × Nat)
  incoming : List (Nat × Nat × Nat)
  expected : Int

def highRestores : Control := ⟨1000000003371312, 3000000004990849, [(6163, 1, 662)], [(6163, 2, 5823)], 1⟩
def unsyncedVeto : Control := ⟨1000000017490745, 3000000019110282, [(6163, 1, 662)], [(4519, 1, 3958), (6163, 2, 918)], 0⟩
def commonLow : Control := ⟨1000000003000249, 3000000004619786, [(4519, 1, 4036), (6163, 1, 1776)], [(6163, 1, 1114)], 0⟩
def thirdLayer : Control := ⟨1000000033180531, 3000000034800068, [(823, 3, 477)], [(823, 2, 497)], 1⟩
def jointHigh : Control := ⟨1010569204266370, 3010569205885907, [(823, 3, 445), (6163, 1, 662)], [(823, 2, 497), (6163, 2, 4149)], 1⟩

end MixedSync.NativeData
