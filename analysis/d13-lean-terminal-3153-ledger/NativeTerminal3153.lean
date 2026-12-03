-- #3153 9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43; extracted by exact receipt SHA, no native execution.
import StockLedger

namespace StockLedger.NativeTerminal3153

def scope : Scope := ⟨9,"fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2",6052340913597920775225260228174851431103096879347420921089,6182504721181719864649965336131991909024182184542026695705,12013134522912⟩
def parentSHA : String := "72f3c5ba25bc20e647b631e748e1f34f3cde97571e1f99e4fecb3facb522acfc"
def input : List Key := [(17,.seventeen),(1,.one)]
def afterFirst : List Key := [(1,.one)]
def first : Stage := ⟨scope,"6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6",input,[(17,.seventeen)],afterFirst⟩
def last : Stage := ⟨scope,"5964a90486db72219609b7e45a492df9f06b043388700b7df736f3495baf75a9",afterFirst,[(1,.one)],[]⟩
def stages : List Stage := [first,last]

end StockLedger.NativeTerminal3153
