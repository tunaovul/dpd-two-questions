# Regular DPD-graphs, and DPD-number versus diameter

19 December 2026. No human expert has reviewed the mathematics yet. Comments and corrections are welcome.

## Abstract

A nonempty set $M$ of vertices of a connected graph $G$ is a distance pattern distinguishing set (DPD-set) if the sets $\lbrace d(u,v) : v\in M\rbrace$, $u\in V(G)$, are pairwise distinct. Arumugam, in an IWOCA problem sheet, and Anantha Kumar, in a 2013 thesis, ask whether every integer $k\ge3$ occurs as the degree of a regular DPD-graph. Anantha Kumar also asks whether every connected DPD-graph of diameter $d$ admits a DPD-set of size at most $d$. We answer both questions. For every $k\ge 3$ the Cartesian product of a cycle of length $13U$ with $K_{k-1}$, for a suitable $U$, carries a DPD-set built from the planar difference set $\lbrace 0,1,4,6\rbrace$ modulo $13$, and the least order of a connected $k$-regular graph with a DPD-set is $\Theta(k\log k)$. The answer to the second question is no. There is a DPD-graph on $7$ vertices with diameter $3$ and DPD-number $4$, and there are families where the difference and even the ratio of the two parameters are unbounded. The regular examples are twin-free and along a subsequence their DPD-number grows at least exponentially in the diameter.

## 1. Introduction

All graphs are finite, simple, undirected and connected, with the usual shortest path distance $d=d_G$. For a nonempty set $M\subseteq V(G)$ and a vertex $u$ put

$$f_M(u)=\lbrace d(u,v) : v\in M\rbrace .$$

This is a set, so repeated values are merged, the order of the markers is forgotten, and $0\in f_M(u)$ exactly when $u\in M$. The set $M$ is a DPD-set if $f_M$ is injective on all of $V(G)$, markers included. A graph with a DPD-set is a DPD-graph, and the least size of a DPD-set of a DPD-graph is its DPD-number $\varrho(G)$. The notion was developed by Germina and coauthors [GJJ10, G10, GJ11] and in the thesis [AK13].

Since equal distance vectors give equal patterns, every DPD-set is a resolving set in the sense of metric dimension, and $\varrho(G)\ge\dim(G)$ for every DPD-graph. Resolving sets are often not DPD-sets: $K_n$ with $n\ge3$ has no DPD-set, and no graph has a DPD-set of size $2$ (both markers $a,b$ would have the pattern $\lbrace 0,d(a,b)\rbrace$). Known positive examples include paths (exactly the graphs with $\varrho=1$), cycles $C_n$ with $n\ge 7$ (with $\varrho=3$), some caterpillars and grids [GJJ10, GJ11, D17].

### The questions

S. Arumugam's problem sheet "Distance pattern distinguishing sets in graphs" from IWOCA 2009 [A09] is listed among the open problems of IWOCA at https://tomasz-radzik.github.io/IWOCA/problems/Arumugam1.pdf (as of 18 December 2026). Its Question 1 asks for a characterization of the graphs that admit a DPD-set. Its Question 2 asks whether, for every integer $k\ge3$, there is a $k$-regular graph that admits a DPD-set. We paraphrase the sheet because our transcription of it has not been collated again with the original.

The thesis [AK13] closes Chapter 4 with four problems in Section 4.8 (p. 91). We quote them from the text layer of the PDF, with line breaks removed:

> Problem 4.8.1. If G is a connected DPD-graph with diameter d, does there exist a DPD-set M with |M| ≤ d?
>
> Problem 4.8.2. Characterize trees which are DPD-graphs.
>
> Problem 4.8.3. Given a positive integer k ≥ 3, does there exist a k-regular DPD-graph?
>
> Problem 4.8.4. Characterize graphs G for which ϱ(G) = dim(G).

Question 2 of the sheet and Problem 4.8.3 ask the same question. The cycles $C_n$ with $n\ge7$ are $2$-regular DPD-graphs [GJJ10]. We found no $k$-regular DPD-graph with $k\ge3$ in the sources examined. [GJ11, Theorem 2.13] excludes $r$-regular graphs of order $p\ge4$ for $r\ge\lceil p/2\rceil$.

### Results

**Theorem A.** For every $k\ge3$ there is a connected $k$-regular DPD-graph on $13(k-1)(6\lceil\log_2(k-1)\rceil+3)$ vertices. Every connected $k$-regular DPD-graph has at least $\frac{k+1}{3}\log_2(k+2)$ vertices. So the least order of a connected $k$-regular DPD-graph is $\Theta(k\log k)$.

**Theorem B.** The answer to Problem 4.8.1 is no, in the following senses.

1. The graph $G_7$ of Section 3.1 has $7$ vertices, diameter $3$ and $\varrho(G_7)=4$. By exhaustive enumeration, $7$ is the least order of a DPD-graph with at least one edge and $\varrho>\operatorname{diam}$.
2. For every $L\ge6$ there is a DPD-graph $H_L$ with $\operatorname{diam}(H_L)=L+4$ and $\varrho(H_L)=2L-5$.
3. For every $h\ge4$ and every even $L\ge6$ there is a DPD-graph $G(h,L)$ with $\operatorname{diam}=L+2h$ and $\varrho=L\lfloor h/2\rfloor$. With $L=2h$ the diameter is $d=4h$ and $\varrho\ge d(d-4)/16$.
4. For every $b\ge1$ the regular graph $C_L\square K_{2^b}$ with $L=13(6b+3)$ is a twin-free DPD-graph with diameter $39b+20$ and $\varrho\ge 2^b-1$. So twins are not needed for unbounded excess or ratio (the excess is positive from $b=9$ on), and $\varrho$ can grow exponentially in the diameter. In the other direction $\varrho\le 2^{d-1}$ for every DPD-graph of diameter $d\ge1$.

A remark on the literal statement of Problem 4.8.1. The one-vertex graph $K_1$ has diameter $0$, and its only nonempty vertex set is a DPD-set of size $1$. Under our nonempty-set convention $K_1$ is a trivial exception. We consider positive diameter below.

Theorem A answers Question 2 and Problem 4.8.3. We do not characterize all DPD-graphs, so Question 1 stays open.

## 2. Regular DPD-graphs

### 2.1 A product construction

Write $\lVert s\rVert_L=\min_{q\in\mathbb Z}|s-qL|$ for $s\in\mathbb Z/L\mathbb Z$. In the Cartesian product $C_L\square H$, with cycle coordinate in $\mathbb Z/L\mathbb Z$,

$$d\big((x,h),(a,z)\big)=\lVert x-a\rVert_L+d_H(h,z),$$

because every edge changes exactly one coordinate, and a shortest route in each coordinate can be concatenated.

**Theorem 1.** Let $H$ be a connected graph on $m\ge2$ vertices with diameter $D$. Put

$$b=\lceil\log_2 m\rceil,\qquad W=2D+1,\qquad R=bW+D,\qquad U=2R+1,\qquad L=13U.$$

Then $C_L\square H$ is a DPD-graph.

**Construction.** Label $V(H)$ by $0,1,\dots,m-1$ and write labels in binary with $b$ digits, the lowest digit numbered $0$. Let $B_0=V(H)$ and, for $1\le t\le b$, let $B_t$ be the set of labels whose digit $t-1$ equals $1$. Clearly $B_0$ is nonempty. For $1\le t\le b$ the label $2^{t-1}\le 2^{b-1}<m$ witnesses that $B_t$ is nonempty. Let $C=\lbrace 0,1,4,6\rbrace$ and

$$a_{ct}=cU+tW\in\mathbb Z/L\mathbb Z,\qquad M=\bigcup_{c\in C}\bigcup_{t=0}^{b}\lbrace a_{ct}\rbrace\times B_t .$$

Since $0\le tW\le bW<U$, the $4(b+1)$ positions $a_{ct}$ are distinct. We call $\lbrace a_{ct}\rbrace\times V(H)$ the layer $(c,t)$, and the $b+1$ layers with a fixed $c$ the block $c$.

Two facts about $C$ modulo $13$ drive the proof. The $12$ differences $c-c'$ with $c\ne c'$ in $C$ are the $12$ nonzero residues, each once ($C$ is a $(13,4,1)$ difference set). The $10$ sums $c+c'$ with $\lbrace c,c'\rbrace$ an unordered pair from $C$, repetition allowed, are $0,1,2,4,5,6,7,8,10,12$, which are pairwise distinct modulo $13$.

**Proof.** For a vertex $v=(x,h)$ and a layer $(c,t)$ let

$$S_{ct}(v)=\lbrace d(v,(a_{ct},z)) : z\in B_t\rbrace=\lVert x-a_{ct}\rVert_L+\lbrace d_H(h,z) : z\in B_t\rbrace .$$

Then $f_M(v)$ is the union of the sets $S_{ct}(v)$, and every element of $S_{ct}(v)$ lies in the interval from $\lVert x-a_{ct}\rVert_L$ to $\lVert x-a_{ct}\rVert_L+D$.

Suppose $v=(x,h)$ and $v'=(y,h')$ satisfy $f_M(v)=f_M(v')$. Call an ordered pair of layers $((c,t),(c',t'))$ a match if $S_{ct}(v)\cap S_{c't'}(v')$ is nonempty. Every element of $S_{ct}(v)$ lies in $f_M(v')$, so every layer $(c,t)$ is the left layer of some match, and symmetrically every layer is the right layer of some match. A match gives

$$\big|\lVert x-a_{ct}\rVert_L-\lVert y-a_{c't'}\rVert_L\big|\le D. \qquad\text{(1)}$$

*Step 1 (translation or reflection).* Let $p,q$ be integers of least absolute value representing $x-a_{ct}$ and $y-a_{c't'}$. For real numbers $\big||p|-|q|\big|=\min(|p-q|,|p+q|)$, and $p-q$, $p+q$ represent $(x-y)-(a_{ct}-a_{c't'})$ and $(x+y)-(a_{ct}+a_{c't'})$. So (1) implies that at least one of

$$\lVert (x-y)-(a_{ct}-a_{c't'})\rVert_L\le D\quad\text{(translation)},\qquad \lVert (x+y)-(a_{ct}+a_{c't'})\rVert_L\le D\quad\text{(reflection)}$$

holds.

*Step 2 (two residues).* For $j\in\mathbb Z/13\mathbb Z$ let $I_j$ be the set of $s$ with $\lVert s-jU\rVert_L\le R$ and $J_j$ the set of $s$ with $\lVert s-jU-bW\rVert_L\le R$. Each of these sets has $2R+1=U$ elements, and since $L=13U$ the sets $I_0,\dots,I_{12}$ partition $\mathbb Z/L\mathbb Z$, and so do $J_0,\dots,J_{12}$. Let $\delta$ be the index with $x-y\in I_\delta$ and $\sigma$ the index with $x+y\in J_\sigma$. A translation match has $a_{ct}-a_{c't'}=(c-c')U+(t-t')W$ with $|(t-t')W|\le bW$, so $x-y$ is within $D+bW=R$ of $(c-c')U$, which gives $c-c'\equiv\delta$. A reflection match has $(t+t')W$ between $0$ and $2bW$, so within $bW$ of $bW$, and $x+y$ is within $R$ of $(c+c')U+bW$, which gives $c+c'\equiv\sigma$ (all modulo $13$).

*Step 3 (discarding one pair).* Since the unordered sums of $C$ are distinct modulo $13$, at most one unordered pair with repetition $\lbrace c,c'\rbrace$ from $C$ (so $c=c'$ is allowed) has $c+c'\equiv\sigma$. Let $C^{\ast}$ be $C$ with the one or two elements of that pair removed, if it exists. Then $|C^{\ast}|\ge2$. A match whose left or right layer lies in a block of $C^{\ast}$ cannot be a reflection, so it is a translation and satisfies $c-c'\equiv\delta$.

*Step 4.* We show $\delta=0$. Every $c\in C^{\ast}$ is the left block of some match from the layer $(c,0)$, and this match is a translation with $c-c'\equiv\delta$. If $\delta\ne0$, the distinct differences of $C$ give exactly one ordered pair $(c,c')$ with $c-c'\equiv\delta$, so only one left block could occur, against $|C^{\ast}|\ge2$. Hence $\delta=0$, that is $\lVert x-y\rVert_L\le R$. Moreover every match with a block of $C^{\ast}$ on either side has $c-c'\equiv0$, and since the elements of $C$ are distinct modulo $13$, it stays inside one block: $c=c'$.

*Step 5.* We show $t=t'$ inside a block of $C^{\ast}$. Fix $c\in C^{\ast}$ and let $s$ be the integer with $|s|\le R$ representing $x-y$. A match $((c,t),(c,t'))$ is a translation, so $\lVert s-(t-t')W\rVert_L\le D$. Since $|s-(t-t')W|\le R+bW<L/2$, this means $|s-(t-t')W|\le D$. A match from the layer $(c,0)$ gives $s+t'W\le D$, so $s\le D$. A match from the layer $(c,b)$ exists because $B_b$ is nonempty, and gives $s\ge(b-t')W-D\ge-D$. Hence $|s|\le D$, and every match in block $c$ has $|(t-t')W|\le|s|+D\le2D<W$, so $t=t'$.

*Step 6 (equal layer sets).* Let $(c,t)$ be a layer with $c\in C^{\ast}$. Each element of $S_{ct}(v)$ lies in some $S_{c''t''}(v')$, which is a match with left layer $(c,t)$, so $(c'',t'')=(c,t)$ by Steps 4 and 5. Thus $S_{ct}(v)\subseteq S_{ct}(v')$, and the same argument with the roles exchanged gives equality. No multiplicities are used.

*Step 7.* We show $x=y$. Fix $c\in C^{\ast}$. Since $B_0=V(H)$ contains $h$ and $h'$, the least element of $S_{c0}(v)$ is $\lVert x-cU\rVert_L$ and that of $S_{c0}(v')$ is $\lVert y-cU\rVert_L$. Step 6 makes them equal, so $x=y$ or $x+y\equiv 2cU\pmod L$. In the second case $\lVert (x+y)-2cU-bW\rVert_L=bW\le R$, so $\sigma\equiv 2c$, and $\lbrace c,c\rbrace$ is the pair removed in Step 3, contradicting $c\in C^{\ast}$. Hence $x=y$.

*Step 8.* We show $h=h'$. With $x=y$ put $e_t=\lVert x-a_{ct}\rVert_L$. For $1\le t\le b$, the value $e_t$ lies in $S_{ct}(v)$ if and only if $d_H(h,z)=0$ for some $z\in B_t$, that is, if and only if $h\in B_t$. The same holds for $h'$. By Step 6, $h$ and $h'$ have the same $b$ binary digits, and both labels are below $2^b$, so $h=h'$. $\square$

### 2.2 Proof of Theorem A

**Upper bound.** Take $H=K_{k-1}$ in Theorem 1. Then $m=k-1\ge2$, $D=1$, $W=3$, $b=\lceil\log_2(k-1)\rceil$, $R=3b+1$, $U=6b+3$ and $L=13(6b+3)\ge117$. Each vertex has $k-2$ neighbours in its layer and two on the cycle, so $C_L\square K_{k-1}$ is a connected $k$-regular DPD-graph on $13(k-1)(6\lceil\log_2(k-1)\rceil+3)$ vertices. It is a Cayley graph of $\mathbb Z/L\mathbb Z\times\mathbb Z/(k-1)\mathbb Z$ with generators $(\pm1,0)$ and $(0,j)$, $j\ne0$.

For $k=3$ this is the prism $C_{117}\square K_2$ on $234$ vertices: number the positions of the two $117$-cycles from $0$ and mark positions $0,9,36,54$ on both cycles and $3,12,39,57$ on the second cycle only. Much smaller cubic examples exist and are easy to find by computer, for example $C_{11}\square K_2$ with a DPD-set of size $4$, and a $14$-vertex cubic graph with $\varrho=5$ (Section 5). The point of Theorem 1 is the uniform construction for every $k$.

**Lower bound.** Let $G$ be a connected $k$-regular DPD-graph on $n$ vertices with diameter $d$. Patterns are nonempty subsets of $\lbrace 0,\dots,d\rbrace$ and are pairwise distinct, so $n\le 2^{d+1}-1$, that is $d+1\ge\log_2(n+1)$. Let $v_0,\dots,v_d$ be a shortest path between two vertices at distance $d$. The vertices $v_0,v_3,v_6,\dots$ up to index $3\lfloor d/3\rfloor$ are pairwise at distance at least $3$, so their closed neighbourhoods, each of size $k+1$, are disjoint. Hence

$$n \ge (k+1)\Big(\Big\lfloor \frac d3\Big\rfloor+1\Big) \ge \frac{k+1}{3}(d+1) \ge \frac{k+1}{3}\log_2(n+1) \ge \frac{k+1}{3}\log_2(k+2),$$

using $\lfloor d/3\rfloor+1\ge(d+1)/3$ and $n\ge k+1$. Since $\lceil\log_2(k-1)\rceil\le\log_2 k+1$, the upper bound is $O(k\log k)$, and Theorem A follows. The constants are far apart, about $\frac13 k\log_2 k$ against $78k\log_2 k$. $\square$

The graphs $C_L\square K_m$ have no twins. With $m=2^b$ their DPD-number grows exponentially in the diameter (Corollary 9 in Section 3.6).

## 3. DPD-number versus diameter

### 3.1 The seven-vertex example

Let $G_7$ have vertices $0,\dots,6$ and edges $01, 12, 15, 16, 23, 34, 45, 46$: a $5$-cycle $1,2,3,4,5$, a vertex $6$ adjacent to $1$ and $4$, and a leaf $0$ at $1$. The only pairs at distance $3$ are $\lbrace 0,3\rbrace$ and $\lbrace 0,4\rbrace$, so the diameter is $3$. The vertices $5$ and $6$ have the same neighbourhood $\lbrace 1,4\rbrace$.

**Proposition 2.** $\varrho(G_7)=4$.

*Proof.* For $M=\lbrace 0,2,3,5\rbrace$ the patterns of $0,1,\dots,6$ are

$$\lbrace 0,2,3\rbrace,\quad \lbrace 1,2\rbrace,\quad \lbrace 0,1,2\rbrace,\quad \lbrace 0,1,2,3\rbrace,\quad \lbrace 1,2,3\rbrace,\quad \lbrace 0,2\rbrace,\quad \lbrace 2\rbrace,$$

which are distinct. A single marker gives at most $4$ patterns, and no graph has a DPD-set of size $2$. Suppose $M=\lbrace a,b,c\rbrace$ is a DPD-set. If two of the pairwise distances at a common marker are equal, say $d(a,b)=d(a,c)$, then $b$ and $c$ both have the pattern $\lbrace 0,d(a,b),d(b,c)\rbrace$. So the three pairwise distances are $1,2,3$ in some order, and $M$ contains $0$ and one of $3,4$. By Lemma 3 below, $M$ contains exactly one of the twins $5,6$, and since swapping $5$ and $6$ is an automorphism we may assume $5\in M$. This leaves $\lbrace 0,3,5\rbrace$, where $d(0,5)=d(3,5)=2$, and $\lbrace 0,4,5\rbrace$, where $1$ and $6$ both have the pattern $\lbrace 1,2\rbrace$. Both fail. $\square$

An exhaustive check shows that the DPD-sets of size $4$ are exactly $\lbrace 0,2,3,5\rbrace$ and $\lbrace 0,2,3,6\rbrace$.

**Diameter three allows at most four markers.** In any graph of diameter $3$, every DPD-set has at most $4$ elements, so $G_7$ attains the largest possible value. This also follows from [GJ11, Theorem 2.5] and is the case $d=3$ of Proposition 10. Indeed, let $|M|\ge2$. Each marker pattern is $\lbrace 0\rbrace$ together with a nonempty subset of $\lbrace 1,2,3\rbrace$. If some marker $a$ sees all other markers at one distance $\alpha$, then every marker pattern contains $\alpha$, and there are only $4$ subsets of $\lbrace 1,2,3\rbrace$ containing $\alpha$. Otherwise every marker pattern contains at least two of $1,2,3$, and again there are only $4$ such subsets.

**Census.** By exhaustive enumeration (Section 5), on orders $2$ to $6$ every connected DPD-graph has $\varrho\le\operatorname{diam}$. On $7$ vertices there are $99$ DPD-graphs up to isomorphism, and exactly $4$ of them have $\varrho>\operatorname{diam}$, all with diameter $3$ and $\varrho=4$. On $8$ vertices there are $760$ DPD-graphs, and $59$ of them have $\varrho>\operatorname{diam}$, always with $\varrho=\operatorname{diam}+1$: $45$ with $(\operatorname{diam},\varrho)=(3,4)$ and $14$ with $(4,5)$. Twins are not needed. One of the four examples on $7$ vertices is already twin-free, the graph with edges $01, 04, 12, 14, 15, 23, 26, 34, 56$, which has diameter $3$ and the unique DPD-set $\lbrace 0,1,3,6\rbrace$. On $8$ vertices $27$ of the $59$ have no pair of twins ($`23`$ with $`(3,4)`$ and $`4`$ with $`(4,5)`$), for example the graph with edges $01, 07, 12, 13, 14, 36, 37, 45, 57$ (diameter $3$, $\varrho=4$). If $K_1$ is counted, the totals through order $7$ are $123$ DPD-graphs and $5$ with $\varrho>\operatorname{diam}$.

### 3.2 Twins and blow-ups

Distinct vertices $u,v$ are twins if $N(u)\setminus\lbrace v\rbrace=N(v)\setminus\lbrace u\rbrace$.

**Lemma 3 (twins).** If $u\ne v$ are twins and $M$ is a DPD-set, then $M$ contains exactly one of $u,v$. So if $G$ is a DPD-graph with $t$ pairwise disjoint twin pairs, then $\varrho(G)\ge t$.

*Proof.* The transposition $\tau$ of $u$ and $v$ that fixes every other vertex is an automorphism. If $M$ contains both or neither, then $\tau(M)=M$ and $f_M(u)=\lbrace d(\tau u,\tau m) : m\in M\rbrace=f_M(v)$. $\square$

This is the DPD analogue of the standard fact that every resolving set meets every twin pair, and we do not claim it as new.

**Lemma 4 (blow-up).** Let $T$ be a connected graph with at least one edge, and let $M\subseteq V(T)$ be nonempty. Let $T^M$ have vertex set $V(T)\cup\lbrace m^{\ast} : m\in M\rbrace$, let $\pi$ map $m^{\ast}$ to $m$ and fix $V(T)$, and let $ab$ be an edge of $T^M$ exactly when $\pi(a)\pi(b)$ is an edge of $T$. Then:

1. each pair $\lbrace m,m^{\ast}\rbrace$ is a pair of nonadjacent twins
2. $d_{T^M}(a,b)=d_T(\pi a,\pi b)$ whenever $\pi a\ne\pi b$, and $d_{T^M}(m,m^{\ast})=2$
3. $\operatorname{diam}(T^M)=\max(2,\operatorname{diam}T)$
4. with $M$ viewed as a subset of $V(T^M)$, $f_M(v)$ is the same in $T^M$ as in $T$ for $v\in V(T)$, and $f_M(m^{\ast})=(f_M(m)\setminus\lbrace 0\rbrace)\cup\lbrace 2\rbrace$

*Proof.* Item 1 holds because adjacency depends only on $\pi$ and $T$ has no loops. Since $\pi$ maps edges to edges, a walk of $T^M$ projects to a walk of $T$ of the same length, so $d_T(\pi a,\pi b)\le d_{T^M}(a,b)$. If $\pi a\ne\pi b$, a shortest path $\pi a=u_0,u_1,\dots,u_\ell=\pi b$ of $T$ with $\ell\ge1$ lifts to the path $a,u_1,\dots,u_{\ell-1},b$ of $T^M$. The vertices $m$ and $m^{\ast}$ are nonadjacent and have a common neighbour (any neighbour of $m$ in $T$), so their distance is $2$. Items 3 and 4 follow from item 2. $\square$

**Corollary 5.** If $M$, viewed in $T^M$, is a DPD-set of $T^M$, then $\varrho(T^M)=|M|$.

*Proof.* $M$ gives $\varrho(T^M)\le|M|$, and the $|M|$ disjoint twin pairs give $\varrho(T^M)\ge|M|$ by Lemma 3. $\square$

The hypothesis of Corollary 5 has to be checked on all of $T^M$. It does not follow from $M$ being a DPD-set of $T$: for the path $a,b,c,d$ and $M=\lbrace a\rbrace$, the vertices $a^{\ast}$ and $c$ both get the pattern $\lbrace 2\rbrace$.

### 3.3 Spines with pendant paths

Both families blow up the following trees. Fix positive integers $L$ and $h$. The tree has a spine $s_0,\dots,s_L$ and at each $s_k$ a pendant path of length $h$. Write $(k,x)$ for the vertex of column $k$ at depth $x$, $0\le x\le h$, with $(k,0)=s_k$. Then $d((k,x),(j,y))=|k-j|+x+y$ for $j\ne k$, and $|x-y|$ inside a column. The diameter is $L+2h$. A marker set is given by sets $C_k\subseteq\lbrace 0,\dots,h\rbrace$ of marked depths. For a set $A$ of integers and an integer $r$ write $r+A=\lbrace r+a : a\in A\rbrace$, and let

$$P_k=\bigcup_{j\ne k}\big(|k-j|+C_j\big)$$

be the profile of column $k$. By Lemma 4, in the blow-up the pattern of $(k,x)$ is $F(k,x)=\mathrm{Loc}(k,x)\cup(x+P_k)$ with $\mathrm{Loc}(k,x)=\lbrace |x-y| : y\in C_k\rbrace$, and the pattern of the copy of a marker $(k,x)$ is obtained by replacing $\mathrm{Loc}$ with $\lbrace |x-y| : y\in C_k,\quad y\ne x\rbrace\cup\lbrace 2\rbrace$. For a pattern $F$ write $\mathrm{top}(F)=\max F$ and say that $F$ has a gap if $\mathrm{top}(F)-1\notin F$. Integer intervals are written $[a,b]$.

### 3.4 The family $G(h,L)$

Fix $h\ge4$ and an even $L\ge6$. Let $q=\lfloor h/2\rfloor\ge2$, $e=2q$ (so $e\in\lbrace h-1,h\rbrace$ and $e\ge4$) and $E=\lbrace 2,4,\dots,e\rbrace$. Mark

$$C_0=\lbrace e\rbrace,\qquad C_1=E\setminus\lbrace e\rbrace=\lbrace 2,4,\dots,e-2\rbrace,\qquad C_k=E\quad(2\le k\le L).$$

All marked depths are even, $C_1$ is nonempty, and $|M|=1+(q-1)+(L-1)q=Lq$. Let $G(h,L)$ be the blow-up of the tree at $M$.

**Theorem 6.** $G(h,L)$ is a DPD-graph with diameter $L+2h$ and $\varrho(G(h,L))=L\lfloor h/2\rfloor$.

The diameter comes from Lemma 4. By Corollary 5 it remains to show that $M$ is a DPD-set of $G(h,L)$.

**Lemma 7.** If $k\le L/2$ then $P_k=[3,L-k+e]$. If $k>L/2$ then $P_k=[3,k+e-2]\cup\lbrace k+e\rbrace$.

*Proof.* A column marked with $E$ at offset $r$ contributes $\lbrace r+2,r+4,\dots,r+e\rbrace$. Two such columns at offsets $r,r+1$ contribute the full interval $[r+2,r+1+e]$, and a run of at least two such columns at consecutive offsets $r,\dots,r'$ contributes $[r+2,r'+e]$, because $e\ge4$ makes consecutive intervals overlap.

Columns to the right of $k$. For $k=0$, column $1$ at offset $1$ gives $\lbrace 3,5,\dots,e-1\rbrace$ and columns $2,\dots,L$ give $[4,L+e]$, together $[3,L+e]$. For $1\le k\le L-2$, columns $k+1,\dots,L$ are marked with $E$ at offsets $1,\dots,L-k$ and give $[3,L-k+e]$. For $k=L-1$ the right part is $\lbrace 3,5,\dots,e+1\rbrace$, and for $k=L$ it is empty. In all cases the right part lies in $[3,L-k+e]$.

Columns to the left of $k\ge1$. Column $0$ gives $k+e$. Column $1$ (if $k\ge2$) gives $\lbrace k+1,k+3,\dots,k+e-3\rbrace$. Columns $2,\dots,k-1$ give $[3,k-2+e]$ if $k\ge4$, and $\lbrace 3,5,\dots,e+1\rbrace$ if $k=3$. So the left part lies in $[3,k+e]$, it never contains $k+e-1$, and for $k\ge4$ it equals $[3,k+e-2]\cup\lbrace k+e\rbrace$.

If $k\le L/2$, then $k\le L-3$, the right part is $[3,L-k+e]$, and the left part lies in $[3,k+e]\subseteq[3,L-k+e]$. If $k>L/2$, then $k\ge L/2+1\ge4$ because $L$ is even, the left part is $[3,k+e-2]\cup\lbrace k+e\rbrace$, and the right part lies in $[3,L-k+e]$ with $L-k+e\le k+e-2$. $\square$

*Proof of Theorem 6.* Let $\tau_k=L-k+e$ for $k\le L/2$ and $\tau_k=k+e$ for $k>L/2$. Local values lie in $[0,h]$, and $\tau_k\ge L/2+e\ge e+3>h$. So for every vertex $v$ in column $k$ at depth $x$ (original or copy):

- $\mathrm{top}(F(v))=x+\tau_k$
- $F(v)$ has a gap exactly when $k>L/2$, by Lemma 7, because the missing value $x+k+e-1$ exceeds $h$ and so is not a local value
- $\tau$ is injective on $\lbrace k\le L/2\rbrace$ and on $\lbrace k>L/2\rbrace$, so the top, the gap and the depth $x$ determine $k$

Reading the depth for $k\ge1$. All local values of $v$ have the parity of $x$: marked depths are even, and a copy sits at an even depth, so its extra value $2$ has the same parity. The set $x+P_k$ lies in $[x+3,\infty)$ and contains $x+3$, of the other parity. Since $2\in C_k$ for $k\ge1$, an original has the local value $|x-2|\le x+2$, and a copy has the local value $2\le x+2$. So $\min F(v)$ is local and has the parity of $x$, and $x+3$ is the least element of $F(v)$ of the other parity. Hence $x$ is determined by $F(v)$.

Now suppose $F(v)=F(w)$.

If $v$ and $w$ lie in columns $k\ge1$, they have the same depth, the same top and the same gap, hence the same column. So they are equal, or they are a marker and its copy. The marker has $0$ in its pattern and the copy does not. So $v=w$.

Let $v$ lie in column $0$. By Lemma 7, $F(v)=\lbrace |x-e|\rbrace\cup[x+3,x+L+e]$ for an original at depth $x$, and $F(v)=\lbrace 2\rbrace\cup[e+3,L+2e]$ for the copy of $(0,e)$, where we put $x=e$. These patterns have no gap, at most one element below $x+3$, and that element has the parity of $x$. Suppose $w$ lies in column $k\ge1$ at depth $z$. Since $F(w)$ has no gap, $k\le L/2$, and equal tops give $z=x+k$. The elements of $F(w)$ below $z+3$ are local, so they all have the parity of $z$. If $k\ge2$, then $x+3$ and $x+4$ lie in $F(v)$ and are below $z+3$, so both would be local values of $w$, which is impossible by parity. If $k=1$, then $z=x+1$, and $w$ has a local value of the parity of $x+1$ that is less than $z+2=x+3$, namely $|z-2|$ for an original (note $z\ge1$) or $2$ for a copy. But $F(v)$ has no element of the parity of $x+1$ below $x+3$. So $w$ lies in column $0$ as well. In column $0$ the tops $x+L+e$ separate different depths, and at depth $e$ the marker and its copy differ by $0$. So $v=w$. $\square$

With $L=2h$ we get $d=4h$ and $\varrho=2h\lfloor h/2\rfloor\ge h(h-1)=d(d-4)/16$, so $\varrho/\operatorname{diam}\ge(h-1)/4$ is unbounded. Already $h=4$ gives $\varrho-\operatorname{diam}=2L-(L+8)=L-8$.

The parity of $L$ matters. For $L=2r+1\ge7$ the right runs in columns $r,r+1$ give $[3,r+1+e]$ and $[3,r+e]$ respectively. In the latter column the left side adds the last value $r+1+e$, and neither profile extends farther. Both columns have local marked depths $E$, so their spine vertices collide. Any set of size $Lq$ satisfying Lemma 3 is obtained by independent twin swaps from this one, hence also fails. Larger sets are not excluded.

### 3.5 The family $H_L$

Take $h=2$ and write $s_k,a_k,b_k$ for the vertices of column $k$ at depths $0,1,2$. For $L\ge6$ mark

- $C_0=\lbrace 1\rbrace$, $C_1=C_2=\emptyset$, $C_{L-2}=\emptyset$, $C_{L-1}=\lbrace 1\rbrace$, $C_L=\lbrace 0,1,2\rbrace$
- for $3\le k\le L-3$: $C_k=\lbrace 1,2\rbrace$ if $k$ is odd and $C_k=\lbrace 0,2\rbrace$ if $k$ is even

So $|M_L|=1+2(L-5)+1+3=2L-5$, and $H_L$, the blow-up at $M_L$, has $5L-2$ vertices and diameter $L+4$.

**Theorem 8.** For every $L\ge6$, $\varrho(H_L)=2L-5$. So $\varrho(H_L)-\operatorname{diam}(H_L)=L-9$.

By Corollary 5 it suffices to show that $M_L$ is a DPD-set of $H_L$. For $6\le L\le 11$ this is a finite check, done by two separate programs (Section 5). The proof for $L\ge12$ is a case analysis of the same kind as for $G(h,L)$, with signatures $F\cap[0,5]$ in place of the parity reading. It is given in Appendix A. Theorem 8 is not needed for the unboundedness statements. Theorem 6 already gives unbounded excess for $h=4$ and even $L\to\infty$, and unbounded ratio for $L=2h$ and $h\to\infty$.

### 3.6 Twin-free examples with exponential growth

Both blow-up families get their lower bound from twins. The regular graphs of Theorem A have no twins, and their DPD-number grows much faster.

**Corollary 9.** Let $b\ge1$, $m=2^b$, $L=13(6b+3)$ and $X=C_L\square K_m$. Then $X$ is a twin-free $(m+1)$-regular DPD-graph with diameter $39b+20$ and $2^b-1\le\varrho(X)\le 2^{b+1}(b+2)$.

*Proof.* Theorem 1 applies with $H=K_m$, $D=1$ and $\lceil\log_2 m\rceil=b$, and $L=13(6b+3)$ is exactly the length used there (Section 2.2). So the marker set $M$ of Theorem 1 is a DPD-set. It has $4(m+bm/2)=2^{b+1}(b+2)$ elements, since $B_0$ has $m$ labels and each $B_t$ with $t\ge1$ has $m/2$.

The length $L$ is odd, so the cycle has diameter $(L-1)/2=39b+19$, and the product metric adds $\operatorname{diam}K_m=1$. This gives $\operatorname{diam}X=39b+20$.

For the lower bound let $S$ be a DPD-set and suppose that two labels $i\ne j$ occur in no vertex of $S$. Interchanging the labels $i$ and $j$ in every layer, $(x,i)\leftrightarrow(x,j)$, is an automorphism of $X$ that fixes every vertex of $S$. So $(x,i)$ and $(x,j)$ have the same pattern, which is impossible. Hence $S$ uses at least $m-1$ labels and $|S|\ge m-1$. The same argument shows that every resolving set of $X$ has at least $m-1$ elements.

For twin-freeness take distinct vertices $(x,i)$ and $(y,j)$. If $i\ne j$, a vertex with label $i$ is adjacent to $(y,j)$ only if its cycle coordinate is $y$. Since $L\ge3$, at most one of $x+1,x-1$ equals $y$, so one of the neighbours $(x\pm1,i)$ of $(x,i)$ is not adjacent to $(y,j)$, and it differs from $(y,j)$. If $i=j$, then $x\ne y$. For a label $t\ne i$ the vertex $(x,t)$ is a neighbour of $(x,i)$ but not of $(y,i)$, whose only neighbour with label $t$ is $(y,t)$. In both cases a third vertex distinguishes the open neighbourhoods away from the pair, so the two vertices are not twins. $\square$

With $d=39b+20$ this gives $\varrho\ge 2^{(d-20)/39}-1$ along the subsequence, so both $\varrho-\operatorname{diam}$ and $\varrho/\operatorname{diam}$ are unbounded on twin-free graphs. No formula for $\varrho(X)$ is needed. The excess is positive from $b=9$ on, where $\varrho\ge511$ and the diameter is $371$. The program `q2_twinfree_growth.py` checks regularity, the diameter, twin-freeness and the DPD-set by BFS for $b=1,2,3$, together with the label swap on random marker sets.

**Proposition 10.** Let $G$ be a graph of diameter $d\ge1$. Every DPD-set of $G$ has at most $2^{d-1}$ elements. In particular $\varrho(G)\le 2^{d-1}$ for every DPD-graph of diameter $d\ge1$.

*Proof.* Let $M$ be a DPD-set. If $|M|=1$ there is nothing to show, so let $|M|\ge2$. For a marker $u$ let $f^{+}(u)=f_M(u)\setminus\lbrace 0\rbrace$, a subset of $\lbrace 1,\dots,d\rbrace$. Every marker pattern contains $0$, so distinct markers have distinct sets $f^{+}$. For distinct markers $u,v$ both $f^{+}(u)$ and $f^{+}(v)$ contain $d(u,v)$, so these sets pairwise intersect. A family of pairwise intersecting subsets of $\lbrace 1,\dots,d\rbrace$ contains at most one set from each complementary pair, hence at most $2^{d-1}$ sets. $\square$

Proposition 10 also gives [GJ11, Theorem 2.13] directly. If $G$ is $r$-regular on $p\ge4$ vertices with $r\ge\lceil p/2\rceil$, two nonadjacent vertices have $2r\ge p$ neighbours among the other $p-2$ vertices, so they have a common neighbour and $d\le2$. Then a DPD-set has at most $2$ elements, hence exactly one since no graph has a DPD-set of size $2$, and $G$ would be a path. A path on $p\ge4$ vertices has diameter at least $3$.

## 4. What remains open

- Question 1 of the sheet (characterize DPD-graphs). We have no characterization. Every DPD-graph avoids triples of pairwise twins (Lemma 3, which covers $K_n$ with $n\ge3$ and a support vertex with three leaves) and satisfies $n\le2^{d+1}-1$. Even together these conditions do not suffice, as $C_5$ shows. The $5$-cycle has no twins, and at diameter two Proposition 10 permits at most two markers. Two always fail, and one gives at most three patterns. A hardness result for deciding whether a DPD-set exists would also be informative.
- Problems 4.8.2 and 4.8.4. The characterizations asked for there remain beyond our results. By Lemma 4 and Theorems 6 and 8, the underlying trees of Sections 3.4 and 3.5 are DPD-graphs, with the same marker sets. In both blow-up families $\dim=\varrho$, since every resolving set meets each doubled pair and the displayed DPD-set attains that bound.
- The sharp exponential rate of $\varrho$ in terms of the diameter $d$. Corollary 9 gives $\varrho\ge 2^{(d-20)/39}-1$ along a subsequence of diameters and Proposition 10 gives $\varrho\le 2^{d-1}$ for all $d\ge1$. A variant of Theorem 1 that allows any cycle length $L\ge13U$ should give a lower bound $2^{\Omega(d)}$ for every large diameter. This was suggested in review and is not checked here.
- The constants in Theorem A, about $\frac13$ against $78$ in front of $k\log_2 k$.

## 5. Verification

**Lean.** The folder [`lean/`](lean/) has Lean 4 proofs of the two main answers, with only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. They cover Theorem A with the order of the graphs and the lower bound on the order, Theorem 6 on $G(h,L)$ with its consequences for Problem 4.8.1, the bound $n\le2^{d+1}-1$, and the graph $G_7$ of Proposition 2. [`lean/Check.lean`](lean/Check.lean) states the two answers in full in plain Mathlib. The family $H_L$ (Theorem 8 and Appendix A), Corollary 9 and Proposition 10 are not in Lean. To build (Lean v4.33.1), run `lake exe cache get`, `lake build` and `lake env lean Check.lean` in that folder.

The scripts are in the folder [`programs/`](programs/) of this repository. They are internal checks written by AI systems. They use only the Python standard library, except `q2_cubic14.py` and `census8_check.py`, which need numpy and networkx, and `crosscheck.py`, which needs networkx. Each was run with `python3 -I -B` (Python 3.13.15, numpy 2.5.5, networkx 3.7) on 19 December 2026 and finished in under 15 seconds. Graph tests generally use BFS and compare sets or their bit masks. The modular test is arithmetic. The 14-vertex search uses Floyd–Warshall and masks for the minimum, with BFS for one witness. The larger profile sweep uses the defining formula. Every script ends with assertions on the facts it checks.

The census in `p481_census.py` builds all connected graphs of each order from scratch. It adds every missing edge to each representative with one edge fewer, takes an exact canonical form by sorting vertices by three invariants and trying every permutation within blocks of equal invariants, and checks that the sum of $n!/|\operatorname{Aut}|$ over each edge count equals the labelled count before the connectivity filter. The Appendix A tables are transcribed in `HL_tables.md`, and `p481_families.py` reads that copy. `crosscheck.py` reads the tables from this note itself. For $6\le L\le11$ the programs find $28, 33, 38, 43, 48, 53$ distinct patterns in $H_L$, equal to the orders $5L-2$.

| Program | What it checks | Time |
|---|---|---|
| `q2_arith_mod13.py` | the difference and sum facts for $\lbrace 0,1,4,6\rbrace$ modulo $13$, and that no $4$-subset modulo $p<13$ has both | under 1 s |
| `q2_product_bfs.py regular 3 12` | Theorem 1 for $H=K_{k-1}$, $3\le k\le12$: simple, connected, $k$-regular, order equal to the formula, all patterns distinct | 1 s |
| `q2_product_bfs.py bases` | Theorem 1 for paths, cycles, stars on up to $9$ vertices, the Petersen graph and $12$ random connected graphs | 2 s |
| `q2_cubic_example.py` | the $234$-vertex cubic example exactly as described in words | under 1 s |
| `q2_prism11.py` | the cubic prism $C_{11}\square K_2$ on $22$ vertices with a DPD-set of size $4$ | under 1 s |
| `q2_cubic14.py` | a seeded random search that finds a $14$-vertex cubic DPD-graph with $\varrho=5$ and rechecks it by BFS | under 1 s |
| `p481_g7_bfs.py` | $G_7$: diameter $3$, no DPD-set of size at most $3$, the two DPD-sets of size $4$ | under 1 s |
| `p481_census.py` | all connected graphs on $1$ to $8$ vertices, generated from scratch with an exact canonical form and checked against the labelled counts. Every nonempty subset is tested. Reports the $(\operatorname{diam},\varrho)$ distribution and twin-free cases | 8 s |
| `p481_lemmas.py` | Lemmas 3 and 4 on all connected bases of order $2$ to $6$ and every choice of vertices to double | 13 s |
| `p481_families.py` | $G(h,L)$ for $88$ parameter pairs, Lemma 7 for $4\le h\le20$ and even $6\le L\le60$, collisions for odd $L$, and $H_L$ for $6\le L\le120$ including every profile and the tables of Appendix A (read from `HL_tables.md`) | 3 s |
| `p481_HL_check.py 6 40` | $H_L$ for $6\le L\le40$ with the separate verifier `dpd_481_blowup_verify.py` (twin pairs, diameter, injectivity) | under 1 s |
| `p481_GhL_check.py 4,5,6,7 6,8,10,12,16,20` | $G(h,L)$ with the same separate verifier | under 1 s |
| `q2_twinfree_growth.py` | Corollary 9 for $b=1,2,3$: regularity, diameter $39b+20$ by BFS from every vertex, no twins, distinct patterns, and the label swap on random marker sets | 2 s |
| `crosscheck.py` | the census through order $7$ from the networkx atlas (including the twin-free example on $7$ vertices), the $14$-vertex cubic graph, $28$ products $C_L\square K_m$ by the direct metric as sets and multisets, and the Appendix A tables as printed in this note for $12\le L\le120$ | 1 s |
| `census8_check.py` | order $8$ again, by adding a vertex to each connected graph on $7$ vertices and removing isomorphic duplicates | 2 s |

The `q2_` programs other than `q2_twinfree_growth.py` were written by the Claude system that checked Theorem 1, from the statements, without reading the checker of the system that proposed it. The programs `p481_census.py`, `p481_lemmas.py` and `p481_families.py` were written by the GPT-6.3 Astra system that checked Section 3, and they share no code with `p481_HL_check.py`, `p481_GhL_check.py` and `dpd_481_blowup_verify.py`. `crosscheck.py` and `census8_check.py` were written by GPT-6.3 Astra when reviewing this note, and `q2_twinfree_growth.py` by Claude when revising it. Finite checks support the proofs but do not replace them, except for the finite statements (the census, the exhaustive list of minimum sets of $G_7$, and $H_L$ for $6\le L\le11$).

## 6. Literature

We assumed at the start that the answers were known and searched for them in the DPD literature, the thesis, work on multiset dimension and identification colourings, arXiv and GitHub. We found no prior answer in the sources examined. We could not inspect the full texts of the 2011, 2014 and 2020 papers listed below, so priority remains uncertain. As of 18 December 2026 the IWOCA list shows the problem as open, and its archive of solved problems has no entry for it.

Sources examined in full: the IWOCA sheet, the thesis [AK13], which lists Problems 4.8.1 and 4.8.3 as open, and the papers [GJJ10], [G10], [GJ11] and [D17]. We also read [GJo11] on trees, [J23] and [KK26], the last on a different notion. The product results in Sections 4.6 and 4.7 of the thesis concern local DPD-sets, where only adjacent vertices need distinct patterns, so they do not settle Question 2.

Closest results:

- [GJ11, Theorem 2.13]: an $r$-regular graph on $p\ge4$ vertices with $r\ge\lceil p/2\rceil$ is not a DPD-graph. Remark 2.14 there notes that $C_7$ is a regular DPD-graph. Our graphs have degree far below half the order, so there is no conflict. [GJ11, Theorem 2.5] bounds DPD-sets in diameter $3$ by $4$, which $G_7$ attains.
- [GJJ10]: no DPD-set of size $2$, $C_n$ is a DPD-graph if and only if $n\ge7$ (with a DPD-set of size $3$), and results on complete and complete bipartite graphs.
- In the families with a computed DPD-number that are visible in the material we consulted (paths, cycles, grids and a cycle with a pendant path), $\varrho\le\operatorname{diam}$ at positive diameter.
- Multiset dimension and identification colourings use the multiset of distances. Equal distance multisets have equal supports, so a DPD-set also distinguishes by multisets, and nonexistence results there transfer to DPD-sets. Our graphs are Cartesian products, and for $C_{195}\square K_3$ with our markers the patterns are distinct as sets and as multisets. In the strong product $C_L\boxtimes K_m$ all vertices of one cycle layer have the same closed neighbourhood. For $m\ge3$ two of them share marker status and can be interchanged preserving the marker set, so even multisets fail there.

Not read in full. These are the main remaining priority risk.

- [JG14]. We saw only the abstract and search snippets. The abstract announces bounds on $\varrho$ in terms of the diameter and the order, and the snippets mention olive trees. An abstract cannot exclude examples in the paper, and these bounds deserve particular attention.
- [GA11]. No copy found. According to the thesis, part of its Chapter 4 was published there.
- [A20]. Abstract only. It announces an unnamed family of DPD-graphs, which also deserves attention.

So the honest statement is that we found no earlier answer to either question in the sources we checked.

## 7. How this was produced

This note comes from an AI-assisted research process. AI systems proposed the constructions, drafted the mathematical arguments, performed literature searches and wrote separate verification programs. Other AI systems checked the arguments internally. A human selected the problems and supplied the thesis. At the date of this draft no human expert had reviewed the mathematics.

The construction for Question 2 was proposed by GPT-6.3 Astra and checked by Claude. The answer to Problem 4.8.1 (the census, the twin and blow-up approach, and both families) was found by Claude agents using exhaustive enumeration, simulated annealing and a search over periodic marker rules, followed by written proofs, and was checked by GPT-6.3 Astra. Each checking system re-derived the proofs, listed gaps and wrote its own verification programs, and the repairs it asked for are included. The whole note was then refereed internally by GPT-6.3 Astra (Claude wrote the part on Problem 4.8.1, Astra the construction for Question 2). That review suggested Corollary 9 and Proposition 10, which Claude checked and added. The literature searches were done by agents of both families. The Lean proofs in `lean/` were written by GPT-6.3 Astra, and Claude wrote the statements in `Check.lean` and rebuilt the proofs. We would be grateful for corrections and for pointers to earlier work.

## References

- [A20] R. Ananthakumar, Some family of distance pattern distinguishing graphs and realization results, J. Discrete Math. Sci. Cryptography 23(4) (2020) 809–823.
- [AK13] R. Anantha Kumar, Studies in graph theory - distance related concepts in graphs, PhD thesis, Kalasalingam University, 2013, supervisor S. Arumugam (Shodhganga 10603/25011). Section 4.8 is on pp. 90–91.
- [A09] S. Arumugam, Distance pattern distinguishing sets in graphs, IWOCA 2009 problem sheet, https://tomasz-radzik.github.io/IWOCA/problems/Arumugam1.pdf (accessed 18 December 2026).
- [D17] Ding Chao, Determination of distance pattern distinguishing graphs, J. of Math. (PRC) 37(6) (2017) 1220–1226.
- [GA11] K. A. Germina and R. Ananthakumar, Distance pattern distinguishing sets in graphs, Adv. Stud. Contemp. Math. (Kyungshang) 21 (2011) 107–114.
- [G10] K. A. Germina, Distance-patterns of vertices in a graph, Int. Math. Forum 5(34) (2010) 1697–1704.
- [GJ11] K. A. Germina and A. Joseph, Some general results on distance pattern distinguishing graphs, Int. J. Contemp. Math. Sci. 6(15) (2011) 713–720.
- [GJJ10] K. A. Germina, A. Joseph and S. Jose, Distance neighbourhood pattern matrices, Eur. J. Pure Appl. Math. 3(4) (2010) 748–764.
- [GJo11] K. A. Germina and S. Jose, Distance neighbourhood pattern matrices of trees, Int. Math. Forum 6(12) (2011) 591–604.
- [J23] S. Jose, Distance pattern distinguishing colouring of graphs, Mapana J. Sci. 22, Special Issue 1 (2023) 1–11.
- [JG14] S. Jose and K. A. Germina, On the distance pattern distinguishing number of a graph, J. Appl. Math. 2014, Art. 328703.
- [KK26] Koshy and Kurian, On distance pattern segregated graphs, Int. J. Appl. Math. 39(1s) (2026).

## Appendix A. Proof of Theorem 8 for $L\ge12$

Here $h=2$. Write $O_k=[2,\infty)$ for even $k$ and $O_k=\lbrace 1\rbrace\cup[3,\infty)$ for odd $k$.

**Runs of bulk columns.** Columns $3,\dots,L-3$ are bulk columns. An odd bulk column at offset $r$ contributes $\lbrace r+1,r+2\rbrace$ and an even one contributes $\lbrace r,r+2\rbrace$. Since parities alternate, a run of at least two bulk columns at offsets $r,\dots,r'$ contributes $[r+1,r'+2]$ if its nearer column is odd, and $\lbrace r\rbrace\cup[r+2,r'+2]$ if it is even.

**Lemma P.** Let $L\ge12$.

1. $P_0=[4,L+2]$, $P_1=[2,L+1]$, $P_2=[2,L]$.
2. For $3\le k\le L-3$ let $\tau_k=\max(L-k+2,k+1)$. If $2k\le L+2$ then $P_k=O_k\cap[1,\tau_k]$. If $2k>L+2$ then $P_k=O_k\cap([1,k-1]\cup\lbrace k+1\rbrace)$, which has a hole at $k$. This exceptional omission at $k$ is separate from the small parity omission in $O_k$.
3. $P_{L-2}=[2,L-3]\cup\lbrace L-1\rbrace$ for even $L$, and $[1,L-3]\cup\lbrace L-1\rbrace$ for odd $L$.
4. $P_{L-1}=[1,L-2]\cup\lbrace L\rbrace$.
5. $P_L=\big([2,L-1]\setminus\lbrace 3+(L\bmod 2)\rbrace\big)\cup\lbrace L+1\rbrace$.

*Proof.* Split $P_k$ into contributions from columns left and right of $k$. The end columns contribute fixed values when the contributing column differs from $k$: column $0$ gives $k+1$, columns $1,2,L-2$ give nothing, column $L-1$ gives $|L-1-k|+1$, and column $L$ gives $|L-k|+\lbrace 0,1,2\rbrace$.

For a bulk column with $5\le k\le L-5$, the right side is the run $k+1,\dots,L-3$ read from offset $1$, which is $O_k\cap[1,L-k-1]$, together with $L-k$ from column $L-1$ and $[L-k,L-k+2]$ from column $L$, so it equals $O_k\cap[1,L-k+2]$. The left side is the run $3,\dots,k-1$ read from offset $1$, which is $O_k\cap[1,k-1]$, together with $k+1$ from column $0$. The value $k$ never occurs on the left, since it would need depth $j$ marked in column $j$ for some $j<k$, and column $0$ has no marked depth $0$. If $L-k+2\ge k$ the right side fills $k$ and the union is $O_k\cap[1,\tau_k]$, and otherwise the hole at $k$ remains. In the four boundary cases the short side is as follows, and for $L\ge12$ it is contained in the long side, so the same formulas hold:

| $k$ | short side, including end columns |
|---|---|
| $3$ | left: $\lbrace 4\rbrace$ |
| $4$ | left: $\lbrace 2,3,5\rbrace$ |
| $L-4$ | right: $[2,6]$ for even $L$, $\lbrace 1\rbrace\cup[3,6]$ for odd $L$ |
| $L-3$ | right: $[3,5]$ |

For columns $0,1,2$ the run $3,\dots,L-3$ is read from offsets $3,2,1$ with odd nearer column. Column $0$ gets $[4,L-1]$ and $[L,L+2]$ from the right end. Column $1$ gets $[3,L-2]$, the value $2$ from column $0$, and $[L-1,L+1]$ from the right end. Column $2$ gets $\lbrace 3\rbrace$ on the left and $[2,L]$ on the right. For columns $L-2,L-1,L$ the run is read from offsets $1,2,3$, and its nearer column $L-3$ is odd exactly when $L$ is even. Column $L-2$ adds $2$ from column $L-1$ and $\lbrace 2,3,4\rbrace$ from column $L$. Column $L-1$ adds $\lbrace 1,2,3\rbrace$ from column $L$. Column $L$ adds $2$ from column $L-1$. All of them add $k+1$ from column $0$. Collecting gives items 3 to 5. $\square$

**Invariants.** For a vertex $v$ define $\mathrm{sig}(v)=F(v)\cap[0,5]$. We use the triple (signature, top, gap flag). For bulk columns $\mathrm{top}=x+\tau_k$, the gap occurs exactly when $2k>L+2$, and since $\tau_k\ge8$ and the hole at $k$ in Lemma P lies above $5$, the signature depends only on the parity of $k$, the depth and whether $v$ is a copy:

| bulk vertex | signature |
|---|---|
| even $k$: $s_k$ (marker), $a_k$, $b_k$ (marker), $s_k^{\ast}$, $b_k^{\ast}$ | `{0,2,3,4,5}`, `{1,3,4,5}`, `{0,2,4,5}`, `{2,3,4,5}`, `{2,4,5}` |
| odd $k$: $s_k$, $a_k$ (marker), $b_k$ (marker), $a_k^{\ast}$, $b_k^{\ast}$ | `{1,2,3,4,5}`, `{0,1,2,4,5}`, `{0,1,3,5}`, `{1,2,4,5}`, `{1,2,3,5}` |

Bulk tops are small: $\tau_3=L-1$ without gap, and $\tau_k\le L-2$ for every other bulk column. So bulk tops of depth $x$ are at most $x+L-1$, and the value $x+L-1$ occurs only at $k=3$, without gap.

For the end columns (signature, top, gap), from Lemma P with the local values added. Where two signatures are given, the left one is for even $L$ and the right one for odd $L$.

| vertex | signature | top | gap |
|---|---|---|---|
| $s_0$ | `{1,4,5}` | $L+2$ | no |
| $a_0$ (marker) | `{0,5}` | $L+3$ | no |
| $a_0^{\ast}$ | `{2,5}` | $L+3$ | no |
| $b_0$ | `{1}` | $L+4$ | no |
| $s_1$, $s_2$ | `{2,3,4,5}` | $L+1$, $L$ | no |
| $a_1$, $a_2$ | `{3,4,5}` | $L+2$, $L+1$ | no |
| $b_1$, $b_2$ | `{4,5}` | $L+3$, $L+2$ | no |
| $s_{L-2}$ | `{2,3,4,5}` or `{1,2,3,4,5}` | $L-1$ | yes |
| $a_{L-2}$ | `{3,4,5}` or `{2,3,4,5}` | $L$ | yes |
| $b_{L-2}$ | `{4,5}` or `{3,4,5}` | $L+1$ | yes |
| $s_{L-1}$ | `{1,2,3,4,5}` | $L$ | yes |
| $a_{L-1}$ (marker) | `{0,2,3,4,5}` | $L+1$ | yes |
| $a_{L-1}^{\ast}$ | `{2,3,4,5}` | $L+1$ | yes |
| $b_{L-1}$ | `{1,3,4,5}` | $L+2$ | yes |
| $s_L$ (marker) | `{0,1,2,4,5}` or `{0,1,2,3,5}` | $L+1$ | yes |
| $a_L$ (marker) | `{0,1,3,5}` or `{0,1,3,4}` | $L+2$ | yes |
| $b_L$ (marker) | `{0,1,2,4}` or `{0,1,2,4,5}` | $L+3$ | yes |
| $s_L^{\ast}$ | `{1,2,4,5}` or `{1,2,3,5}` | $L+1$ | yes |
| $a_L^{\ast}$ | `{1,2,3,5}` or `{1,2,3,4}` | $L+2$ | yes |
| $b_L^{\ast}$ | `{1,2,4}` or `{1,2,4,5}` | $L+3$ | yes |

The program `p481_families.py` compares both tables and every profile in Lemma P with BFS for $12\le L\le120$.

**Injectivity.** Suppose $F(v)=F(w)$, so signature, top and gap agree.

*Two bulk vertices.* Equal signatures give the same depth, the same parity of $k$ and the same original or copy status. If there is a gap, $\tau_k=k+1$ determines $k$. If not, $2k\le L+2$. For $2k\le L+1$ the value $\tau_k=L-k+2$ is injective in $k$. The only other value is $k=(L+2)/2$ for even $L$, with $\tau=(L+4)/2$, which equals $\tau_{L/2}$, but $L/2$ and $L/2+1$ have different parities. So $v=w$.

*A bulk vertex and an end vertex.* Go through the bulk signatures. `{0,2,3,4,5}` occurs at the end only for $a_{L-1}$, with top $L+1>L-2$. `{1,3,4,5}` occurs only for $b_{L-1}$, with top $L+2>L$. `{0,2,4,5}` and `{2,4,5}` occur only in the bulk. For `{2,3,4,5}`, a bulk $s_k^{\ast}$ has top at most $L-2$, while $s_1,s_2$, $s_{L-2}$ (even $L$), $a_{L-2}$ (odd $L$) and $a_{L-1}^{\ast}$ have top at least $L-1$. For `{1,2,3,4,5}`, a bulk $s_k$ has top at most $L-1$, with $L-1$ only at $k=3$ and without gap, while $s_{L-2}$ (odd $L$) has top $L-1$ with gap and $s_{L-1}$ has top $L$. For `{0,1,2,4,5}`, a bulk $a_k$ has top at most $L$, against $s_L$ (even $L$, top $L+1$) and $b_L$ (odd $L$, top $L+3$). For `{0,1,3,5}`, a bulk $b_k$ has top at most $L+1$, against $a_L$ (even $L$, top $L+2$). For `{1,2,4,5}`, a bulk $a_k^{\ast}$ has top at most $L$, against $s_L^{\ast}$ (even $L$, top $L+1$) and $b_L^{\ast}$ (odd $L$, top $L+3$). For `{1,2,3,5}`, a bulk $b_k^{\ast}$ has top at most $L+1$, with $L+1$ only at $k=3$ and without gap, against $a_L^{\ast}$ (even $L$, top $L+2$) and $s_L^{\ast}$ (odd $L$, top $L+1$ with gap).

*Two end vertices.* For fixed parity of $L$, the only signatures that repeat in the end table are `{2,3,4,5}`, `{3,4,5}`, `{4,5}` and `{1,2,3,4,5}`, and within each group the pairs (top, gap) differ: `{2,3,4,5}` occurs with $(L+1,\text{no})$, $(L,\text{no})$, $(L-1,\text{yes})$ or $(L,\text{yes})$ depending on parity, and $(L+1,\text{yes})$. `{3,4,5}` occurs with $(L+2,\text{no})$, $(L+1,\text{no})$, and $(L,\text{yes})$ or $(L+1,\text{yes})$. `{4,5}` occurs with $(L+3,\text{no})$, $(L+2,\text{no})$, and $(L+1,\text{yes})$ for even $L$. `{1,2,3,4,5}` occurs with $(L-1,\text{yes})$ for odd $L$ and $(L,\text{yes})$.

So $F$ is injective, $M_L$ is a DPD-set of $H_L$, and $\varrho(H_L)=2L-5$. $\square$

For $L=5$ the rule fails, for example $s_2$ and $a_3$ both have the pattern $\lbrace 3,4,5\rbrace$.
