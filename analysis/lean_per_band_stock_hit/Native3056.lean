-- Generated from the pinned #3056 receipt by extract_cover.py.
import StockHit

namespace StockHit.Native3056

def cover1 : List Nat := [29]
def ids1 : List Nat := [6, 8, 9, 11, 16, 25, 26, 28, 33, 40, 43, 45, 50, 59, 60, 62, 67, 74, 79, 84, 93, 101, 108, 111, 125, 127, 128, 130, 135, 142, 144, 145, 147, 159, 161, 162, 164, 169, 176, 178, 179, 181, 193, 195, 196, 198, 203, 212, 215, 220, 230, 237, 244, 249, 254, 261, 263, 264, 271, 278, 280, 283, 288, 295, 297, 298, 312, 314, 315, 317]
def edges1 : List Allocation := [[29, 33], [33, 29]]
def bands1 : List Band := ids1.map (fun id => ⟨id,edges1⟩)

def cover2 : List Nat := [29, 32]
def ids2 : List Nat := [35, 52, 69, 86, 103, 120, 154, 188, 222, 239, 256, 273, 290, 307]
def edges2 : List Allocation := [[29], [29, 29], [29, 31], [29, 32], [29, 33], [29, 35], [31, 29], [31, 32], [32, 29], [32, 31], [32, 35], [33, 29], [35, 29], [35, 32]]
def bands2 : List Band := ids2.map (fun id => ⟨id,edges2⟩)

end StockHit.Native3056
