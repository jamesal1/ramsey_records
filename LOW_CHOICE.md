# Low-choice searches for Ramsey graphs

[Records](README.md) · [Ordered lifts](proofs/ORDERED.md) · [Optional vertices](proofs/OPTIONAL.md) · [Copy constructions](proofs/COPIES.md)

A graph with 3,312 vertices has 5,483,016 possible edges. We found the
[R(9,25) ≥ 3,313 witness](records/K9_K25_n3312.md) by choosing steps on
92 points and applying the same rule twice. Most of the work went into
deciding which steps were safe and proving what the rule preserves.

We call this approach **low_choice**. Fix a way to turn a short list of
choices into a graph. Search those choices, then look for a test on the
smaller input that guarantees the two forbidden subgraphs stay out of
the result. Here are the rules we tried, the misses that changed our
search, and a few examples you can check from the files.

Throughout, red means an edge and blue a nonedge. A graph of order
$n$ with no red $K_s$ and no blue $K_t$ gives $R(s,t)\ge n+1$.
$J_t$ means $K_t$ with one edge removed, forbidden as a subgraph.
The independence number $\alpha$ is the largest blue clique size.

## Counting choices

An $r$-bit mask gives at most $2^r$ inputs once the construction,
order, group action and labeling are fixed. If you also try 16 orders,
budget four more bits to specify one. If the menu has $m$ entries,
a fixed-length index costs $\lceil\log_2 m\rceil$ bits. Different
entries can give the same graph, even before relabeling. A deterministic
completion can also take far longer than decoding a mask.

We tracked three quantities separately. How many inputs did we try?
How many distinct graphs did we see? How expensive was an exact check?
A single 256-vertex graph had a three-bit description under one group
action and a 15-bit description under another. Both counts depend on
which action the reader already knows.

For example, in one 80-vertex search we spent four bits on the mask,
two on the ordering, and nine to specify the action, budget and
construction. In a double-lift experiment, 21 bits indexed 1,093,632
draws. The lifts themselves used no additional choices. The larger
search space only helped when the rules produced different useful
graphs. In one growth experiment, 2,422 draws tying a record reduced
to 18 base graphs and 76 lifts up to isomorphism.

## A first experiment with primes

For an odd prime $p$, let $g$ be its least positive primitive root.
List the undirected differences as $\pm g^i$ for
$0\le i < (p-1)/2$. To color the pair $x,y$, find the index of $x-y$
and read bit $i\bmod r$ of the mask, with bit zero least significant.
A one gives an edge. When $r$ divides $(p-1)/2$, this is a cyclotomic
partition. Otherwise the last repetition ends partway through the mask.

For example, at $p=107$ there are 53 undirected differences. Since 53
is prime, the ordinary partition by a divisor of 53 has only one class
at any budget from 6 to 14. The partial repetition can use every bit.
It was the only rule we tried that reached both (4,14) and (4,15) at
this order. The same graph may count for both.

**Diagnostic results.** We used the primes from 13 through 113, 40
targets with $3\le s\le t\le16$ and five budgets. For a reference witness of order $W$, we
counted a hit only at the tested order between $W/2$ and $W$, in
either color orientation. The 276 target/order pairs included 103
at or above $0.75W$. The full experiment evaluated 7,092,800 inputs.

| Rule | 6 bits | 8 | 10 | 12 | 14 | Any budget | At least 75% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Repeated mask on exponents | 81 | 102 | 120 | 155 | 166 | 195 | 40 |
| XOR of the rule at d, 2d and 3d | 78 | 87 | 102 | 133 | 134 | 170 | 34 |
| Random circulant | 52 | 76 | 97 | 127 | 148 | 150 | 30 |
| Mask on unsigned distances | 33 | 62 | 75 | 112 | 133 | 146 | 27 |
| Largest divisor within budget | 74 | 85 | 100 | 106 | 121 | 142 | 32 |
| Random graph | 0 | 1 | 2 | 4 | 3 | 4 | 0 |

Across all 13 rules, 210 pairs had a hit. The columns overlap. Each
random control used one stream and the same number of draws as masks.
Against triangle-free targets, random circulants led the exponent rule
52 to 51 on 63 pairs. For red four-cliques, the exponent rule led
67 to 50 on 100 pairs. We kept both rules as baselines.

## What we tried next

| Experiment | What happened | What we learned |
|---|---|---|
| Raise the cap to 22 bits | The exponent rule reached 213 of 276 pairs. After removing rediscoveries, random circulants reached 21 of 77 nearby pairs and the exponent rule reached 17. | Keep a random circulant control and track rediscoveries. |
| Complete masks greedily and exchange choices | Coverage rose from 35 to 51 of those 77 pairs. At 90% of the reference order it stopped at nine. | Better coverage far from the target can hide a plateau close to it. |
| Change the action and the order in which orbits are processed | On a different panel of 425 pairs, coverage went from 78 to 126. We matched 14 records and missed all 120 opportunities above a record. | Record the order as part of the construction. |
| Rescore small graphs for every applicable target and both colors | At orders 13–127 the combined searches matched 39 reference bounds and improved none. | Reuse graphs across cells before starting another search. |
| Test larger ordered bases | Of 737,942 candidates reaching the ordered tests in one study, 305 survived the pentagon condition. All 305 failed the remaining red test for nine vertices. | Apply the stronger red test as the base grows. |

These comparisons use the reference bounds frozen for each experiment.
A failed search says nothing about untested graphs in the family.

## From masks to field graphs

A multiplier permutes the steps of a circulant. Requiring a single
decision for each orbit can make a long list of steps cheap to search.
At orders 626 and 706 this led to two layers on a prime field. Each
layer used a different class of fourth powers, with a matching as an
option between the layers. This suggested trying field rules directly.

In a follow-up experiment, 8,432 structured masks reached 59 target
and order pairs. Two controls of the same size reached none. All five
improvements came from one graph on 914 vertices over the field of
order 457. Its independence number was 26, so it worked for every
blue target from 27 to 31. The next 46 quartic choices yielded no
qualifying graph. The [four-layer rule](#determinant-graphs) below
gave us a much larger graph at the same field order.

For a simpler example, take a prime $p$ and join two residues if their
difference is a nonzero fifth power. At [761](records/K4_K36_n761.md)
and [941](records/K4_K40_n941.md) the resulting graphs avoid a red
four-clique and have independence numbers 35 and 39. The only choice
left in this rule is the prime. Both graphs also became parents for
[asymmetric copies](proofs/COPIES.md#asymmetric-copies).

## Ordered lifts

Replace every base point by two triples, labeled $(b,i)$ with
$b\in\{0,1\}$ and $i$ modulo three. Within a point join opposite
sides completely. Across a base edge join all six labels to all six.
Across a nonedge from the earlier point to the later one, join only
$(b,i)$ to $(b,i+1)$. This last rule makes the order matter.

Start with a triangle-free base. Choose an order with no five increasing points
$A,B,C,D,E$ with edges $AC,AD,BD,BE,CE$. With that condition the lift
has no $K_5$ and its independence number rises by three when the base
has independence at least three. The [proof](proofs/ORDERED.md) also
explains why a second lift excludes $K_{10}$ and how 839 additional
ordered tests suffice to exclude $K_9$.

| Base | Operation | Verified lower bound |
|---|---|---|
| 45 points, steps ±1, ±3, ±5, ±12, ±19 | One lift | [R(5,14) ≥ 271](records/K5_K14_n270.md) |
| 126 points | One lift | [R(5,26) ≥ 757](records/K5_K26_n756.md) |
| 92 points | Two lifts and the extra red tests | [R(9,25) ≥ 3,313](records/K9_K25_n3312.md) |
| 94 points | Two lifts | [R(10,24) ≥ 3,385](records/K10_K24_n3384.md) |

To build the 92-point example, number points from 0 through 91. From
each even point take steps ±1, ±3, ±5, ±7, ±16, ±25, ±34 and **+43**
modulo 92. From odd points negate the list. The unpaired step is
intentional. The base has independence 18. Two lifts give
$36\cdot92=3312$ vertices with independence at most 24.
Of 56 single-orbit additions we tried, 53 created triangles and the
remaining three created a nine-clique after lifting.

To start with a smaller example, run this from the repository root
with Python 3.10 or later and a C compiler. It reads the full graph,
recovers its 45-point base and checks both parts of the argument.

~~~sh
python3 checkers/ordered/check.py graphs/K5_K14_n270.g6 14
~~~

## Determinant graphs

Choose a field of order $q$ and an index $d$ dividing $q-1$. Identify
nonzero vectors in two dimensions up to multiplication by nonzero
$d$-th powers. Join distinct classes when their determinant is zero or
a nonzero $d$-th power. Here $-1$ is a $d$-th power, so swapping the
two vectors leaves the rule unchanged. The order is $d(q+1)$.
Each projective point gives a clique of size $d$. Between two such
cliques the edges form a matching.

Using a primitive element $g$, label finite points by $g^{-a}(x,1)$
and infinity by $g^{-a}(1,0)$. For distinct finite coordinates, compare
the exponent of $x-y$ modulo $d$ with the sum of the two labels.
At infinity the required sum is zero. The prime-field examples use
the least primitive root. The cubic files put the three labels at
each point together. The quartic files put each finite layer together,
then the four vertices at infinity.

* **Cubes.** [F79](records/K5_K13_n240.md), [F256](records/K6_K18_n771.md),
  [F499](records/K7_K22_n1500.md) and [F877](records/K7_K25_n2634.md)
  give orders 240, 771, 1,500 and 2,634. A blue clique has two possible
  nonzero determinant classes on its pairs. Six vertices guarantee
  a triangle of one class. Normalize that triangle by a change of basis
  and search its common blue neighborhood. At 18 vertices the same
  idea uses a monochromatic four-set and its cross-ratio.
* **Fourth powers.** [F233](records/K5_K28_n936.md) and
  [F281](records/K5_K29_n1128.md) led to [F457](records/K5_K31_n1832.md).
  At 457 the witness order rose from 900 to 1,832 against our frozen
  comparison. The search split blue triangles into ten types and
  finished 55,671 tasks. Over [F81](records/K5e_K23e_n328.md) the
  stronger missing-edge check worked in both colors.
* **Changing the geometry.** The [Hermitian example](records/K7_K20_n1032.md)
  uses a triangle at each of 344 points. Label finite points by
  $49a+7b+t$ with coordinates modulo seven. For a second point
  $(c,d,s)$ put $D=16((a-c)^2+(b-d)^2)^2+(t-s+bc-ad)^2$ modulo seven.
  Use $D=1$ at infinity. Match labels whose sum is $\log_3 D$ modulo three.

We also tried adding whole layers and reusing a successful graph as
a parent. The [quartic core with a donor](records/K5_K50_n2382.md)
uses 1,832 core vertices, 504 donor vertices, 38 matched copies and
eight additional copies. The [copy argument](proofs/COPIES.md) explains
which smaller graphs still need checking.

## Six more vertices

In the [108-vertex triangle-free graph](records/K3_K19_n108.md), connect
two nonadjacent vertices in an auxiliary graph if they have no common
neighbor. The result is four cycles of length 27. In each cycle,
positions equal modulo nine give a column of three. Within a layer
each pair of columns carries a perfect matching. Between layers,
columns are either completely joined or disjoint.

An independent set using one column in a layer can take three vertices.
If it uses $k\ge2$ columns it can take at most $k+1$. A full triple
would block every other column, and two doubles would meet a matching
edge. To attain the bound take two vertices in one column, then the
partners of the omitted vertex in the others. Those partners are
independent by triangle freedom.

We added a column in each of two layers and joined the two columns
completely. An independent set can use at most one new column. This
adds at most one vertex if its layer was occupied. If that layer was
empty, the original three-layer maximum is at most 16, leaving room
for a whole triple. The result has independence 19 and gives
[R(3,20) ≥ 115](records/K3_K20_n114.md). The same graph proves
$R(K_3,J_{21})\ge115$ by containment.

A related study recovered the 130-, 140- and 150-vertex examples
from one graph on 50 columns. Changing the matchings while keeping
the same column constraints produced more ties. To improve the
bound one needs to change which supports are possible or how much
each occupied layer contributes.

## What remains open

For the double lift, one more admissible base point would add 36
vertices. A 93-point base of independence at most 18 satisfying all
the red tests would give $R(9,25)\ge3349$. We have no such base.
For larger determinant graphs the obstacle was often verification.
Finding small independent sets without finding a forbidden one
does not certify a bound. The [504-vertex Cayley witness](records/K3_K55_n504.md)
illustrates the distinction. Its degree gives an independent 54-set,
and a separate search completed all 58,383 tasks to rule out 55.
