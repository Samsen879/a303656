"""WD3 §5 / PAIRED §§2-3 / TABLE §1: with capacity k per prime, the minimum number of unmatched rows in a
row->prime assignment equals L_k = max_I (|I| - k |W(I)|) (I over all row subsets, empty allowed).
Checked by max-flow (networkx) against brute force over all subsets, on random bipartite graphs."""
import random, itertools
import networkx as nx

random.seed(7)
ok = True
for trial in range(600):
    nr = random.randint(1, 12)
    npr = random.randint(1, 8)
    k = random.randint(1, 3)
    p_edge = random.random()
    adj = {i: {j for j in range(npr) if random.random() < p_edge} for i in range(nr)}
    G = nx.DiGraph()
    for i in range(nr):
        G.add_edge('s', ('r', i), capacity=1)
        for j in adj[i]:
            G.add_edge(('r', i), ('p', j), capacity=1)
    for j in range(npr):
        G.add_edge(('p', j), 't', capacity=k)
    G.add_node('t')
    flow = nx.maximum_flow_value(G, 's', 't') if G.has_node('s') else 0
    unmatched = nr - flow
    Lk = 0
    for m in range(nr + 1):
        for I in itertools.combinations(range(nr), m):
            W = set().union(*[adj[i] for i in I]) if I else set()
            Lk = max(Lk, len(I) - k * len(W))
    if unmatched != Lk:
        ok = False
        print("mismatch", trial, unmatched, Lk)
print("min #unmatched rows == L_k on 600 random graphs:", "PASS" if ok else "FAIL")
