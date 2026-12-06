# A303656 priority graph delta

Apply this JSON delta to the public #3328 graph. Edges point from the dependent
to the source. The frozen main, commit IDs and public blob pins are in
priority_graph_delta.json. The delta keeps the distinct finite CRT (#356),
asymptotic selector (#367), native extinction (#693) and #765–774 scopes.

The new bounded check concerns the 11 q=4 parents of the index-76,
twist-one, x0=1 target of #693. For each parent alpha and chart j in
0..10, let S_(alpha,j) be the table of 12 ordered pairs of reduced root
coordinates with their attached nonzero row-28 carries in F_11. The other
two reduced coordinates are zero. The verified finite transport is

    S_(alpha,j) = S_(0,0) + u_alpha + j*(alpha+1, 8-2*alpha) mod 11.

Translation acts on the root coordinates and transports each attached
carry to its image. The 11 offsets are in the JSON. A putative translation
is unique because summing target coordinates minus source coordinates gives
12 times the translation, and 12 = 1 in F_11. The checker then verifies full
equality of root/carry pairs. It checks all 121 tables, both families of
110 adjacent links, and joins the receipts to the actual 32-coordinate
#345 parent keys. The original branch polynomials and their carries are
inherited from the public sources. A chart-wide identity for the original
equations and lift maps remains open as a separate obligation.

In the #3391 adjacent chart control, carrying coordinate (10,1) unchanged
fails. Its correct image is (10,0), with carry 7. Exchanging carries at
(10,0) and (10,10) leaves the root set and carry multiset intact while
breaking the signed equality. Replacing parent alpha=10 with another
copy of alpha=9 leaves the receipt count intact while breaking the
full-coordinate join.

For an offline run, stage the 11 alpha JSON files and coverage.json from
the manifest's pinned Wave 25 directory and parent_ledger.txt from the
listed #345 commit, all in one input directory. The replay validates the
public Git blob hashes before using those files. Run

    python3 -I -B replay.py INPUT_DIR

Only those public compact receipts and the parent ledger are needed.
This delta ran no earlier native arithmetic engine or full census.
