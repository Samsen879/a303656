# A physical head-pair compatibility cut with actual prime pockets

**At \(H=868\), a cut on eight head-mask pairs forces a reserve row in \(7\bmod19\) or \(3\bmod23\).** It rejects both the explicit half-weight cover and the fractional cover that attained the previous \(452.6\)M lower bound. The known physical optimum activates the cut and satisfies it through its row at 19. The same rule gives an active, single-pocket cut at \(H=2312\).

### Pair-compatibility cut

Let \(X\) and \(Y\) be collections of allowed dyadic and 3-adic rejection masks. Let \(x_X,x_Y\) be their selected row masses. A **pocket** \(\mathcal P\) is a list of reserve classes \((p,a\bmod p)\), and \(z_{\mathcal P}\) counts selected reserve rows in those classes, at any depth.

If every head pair in \(X\times Y\) leaves a residual that cannot be covered within the reserve cap outside \(\mathcal P\), then
\[
\boxed{x_X+x_Y\le 1+z_{\mathcal P}.}
\]
Each head contributes at most one. When both selected heads belong to the respective collections, the residual condition forces at least one pocket row. Membership uses the full rejection mask, so the cut also applies to deeper head rows with the same mask.

The residual checks here use only pair differences. On a forcing set of \(k+1\) points, cap \(k\) is impossible if every collision class is in the pocket. On \(k+2\) points, if every class outside the pocket has size at most two, a cover needs two **disjoint pairs with different prime colors**. This follows by assigning each point to one of its covering rows. Two of the at most \(k\) rows must receive two points each.

### Native certificates

For \(H=868\), use the masks of the rows below for \(X\) and \(Y\), with cap three and \(\mathcal P=\{(19,7),(23,3)\}\). Each entry is a forcing subset left by that head pair.

| Dyadic row | \(58\bmod81\) | \(2\bmod9\) | \(4\bmod9\) | \(5\bmod9\) |
|---|---|---|---|---|
| \(62\bmod128\) | \(26,86,126,634,854\) | \(4,10,28,106\) | \(4,26,86,634,854\) | \(4,10,28,106\) |
| \(100\bmod128\) | \(26,32,128,706\) | \(2,10,28,34\) | \(26,32,128,706\) | \(10,28,34,82\) |

The six four-point entries have no collision outside the pocket. In the first five-point entry the remaining pairs all lie on \(\{126,634,854\}\), so two disjoint pairs are impossible. In the other five-point entry, the only disjoint pair choice is \(\{4,26\},\{634,854\}\), and both pairs require prime 11.

The half-cover has \((x_X,x_Y,z_{\mathcal P})=(1/2,1,0)\). The previous strengthened fractional cover has \((226/754,600/754,0)\), violating the cut by **\(36/377\)**. The physical optimum at \(8{,}024{,}723{,}518=868+10017^2+89019^2\) has \((1,1,1)\), using \(7\bmod361\). This excludes the previous fractional optimizer supplied in the replay. The optimum after adding the new cut has not been computed here.

For \(H=2312\), take cap four and the head masks of \(82\bmod128,\ 62\bmod81\). The latter is also the mask of \(35\bmod81\). Both heads leave \(\{10,82,106,126,706\}\), whose only reserve collision is \(\{82,126\}\) in **\(5\bmod11\)**. Thus the same cut applies with that single pocket. It is active at \(354{,}074{,}066=2312+7455^2+17277^2\), where the physical row \(115\bmod121\) supplies the pocket.

### Standalone replay

This checks eight head pairs, the fractional violations, and both physical controls. It does not enumerate complete integer certificates.

Run `python3 verify.py` for the exact two-native-endpoint tests and rational countercontrols. No new fractional optimum is asserted.
