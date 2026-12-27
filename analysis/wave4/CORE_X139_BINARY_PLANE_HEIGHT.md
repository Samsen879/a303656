# CORE-X139: Height obstruction for binary-form extraction

Let X >= 3 and H >= 1. Consider the mechanism that chooses c,d adaptively, and obtains a representation of n <= X by putting (a,b,3^floor(c/2)) in a rational plane through the origin whose primitive integral normal has infinity norm at most H. Its ternary form is x²+y²+e z², where e=1 or 3 according to the parity of c. The other power 5^d is an adaptive outer shift. Also allow the exchanged mechanism with 5 as the distinguished base and e=1 or 5. Both squares may vanish, and zero residuals are included in the count.

## Upper bound

The union of these mechanisms reaches O((H³+sqrt(X) H²)(log X)²) distinct targets. Thus even the union reaches o(X) targets when H=o(X^(1/4)/log X), and it cannot cover any full fixed arithmetic progression for all sufficiently large X. For a cutoff depending on n, apply the bound on dyadic intervals using a uniform upper envelope there.

Fix a distinguished coordinate z=p^k, k>=0, and one outer shift. There are O((log X)²) such pairs in total, including both parities. Set R=floor(sqrt(X)). For the primitive normal (u,v,w), (u,v) cannot be (0,0) because z>0. Put g=gcd(u,v)>0. The equation u a+v b=-w z implies g divides z because gcd(g,w)=1, so g=p^j. Write U=u/g, V=v/g, h=max(|U|,|V|). At most 8h pairs (U,V) have height h. There are at most 2H+1 choices for w. At fixed (U,V,w,g), any two integer solutions differ by an integral multiple of (V,-U). The square [0,R]² therefore contains at most 1+R/h solutions. The incidence count for this power pair is bounded by

    8(2H+1) sum_{j>=0, p^j<=H} sum_{1<=h<=H/p^j} (h+R)
      = O(H³+RH²).

Summing incidences also bounds the distinct targets. All estimates count the actual integer coordinates and true power shifts.

## Discriminant implications and the pointwise height scale

For an integral rank-two embedding with column vectors r,s, in the ternary form x²+y²+e z², the induced binary discriminant is -4(e W1²+e W2²+W3²), where W=r×s. Thus the primitive normal has height at most sqrt(|D|)/2. This follows by expanding the two-by-two Gram determinant. For rational columns whose common denominator is M, apply the integral statement to Mr, Ms. The resulting height bound is M² sqrt(|D|)/2. These bounds apply irrespective of the binary class, including all nonprincipal classes. In particular, integral embeddings restricted to |D|=o(n^(1/2)/(log n)²) cannot cover any fixed progression through this mechanism.

Conversely, for every actual solution, the distinguished triple x is a nonzero integer vector with entries in [0,R]. Set L=floor(sqrt(3R))+1 and map the (L+1)^3 vectors of [0,L]^3 to their dot product with x. The image has at most 3LR+1 integers, fewer than (L+1)^3. Subtract two vectors in one fiber and divide by the gcd of the difference: this gives a primitive normal of height at most L=O(X^(1/4)). For a primitive normal the kernel in Z³ has a basis r,s whose cross product is the primitive normal up to sign. Indeed, choose t with normal dot t=1 and append t to a basis of the kernel to get a unimodular basis of Z³. Consequently, the triple lies in the integral image of a binary form of discriminant O(sqrt(X)). This converse allows any binary class and starts from an actual solution. At the scale n^(1/4), it supplies no construction of that solution. Together the bounds locate the height exponent up to logarithms.

## Checks and scope

A direct scan of normal-vector incidences and a separate integer line-solving calculation agreed in 60 controls, using H=1,...,5, R in {3,9,15}, p in {3,5}, and z in {1,p}. This checks signs, zero entries, gcd filtering and the integer-line step. The general estimate follows from the proof. The margin (L+1)^3>3LR+1 follows from L²>3R.

The obstruction differs from the fixed-row covector descent in #3896. It applies jointly to both varying exponent directions, to every fixed progression, and to the union over all sufficiently low-height binary planes. It leaves higher-height forms and ternary descents outside these planes open. A303656 remains unresolved by this argument.
