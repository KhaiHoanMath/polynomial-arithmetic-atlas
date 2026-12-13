# Independent source check for the Perron discriminant input

This note reconstructs the precise number-field input needed by
*perron_coefficients_3_4_5.md*. It does not use the normalization or cutoff
calculation in Garmi's proof of Theorem 1.1. Completeness of the small-field
enumerations is an external published computational result; we have not
repeated the Hunter searches which established completeness.

## 1. The exact input required

Let \(K\ne\mathbb Q\) be a number field with at least one real embedding.

1. If \(K\) is unramified outside \(3\) and
   \(\operatorname{rd}(K)<3^{4/3}\), no such field exists.
2. If \(K\) is unramified outside \(2\) and
   \(\operatorname{rd}(K)<9/2\), then \(\mathbb Q(\sqrt2)\subseteq K\).
3. If \(K\) is unramified outside \(5\) and
   \(\operatorname{rd}(K)<5.989\), then \(K=\mathbb Q(\sqrt5)\).

In the Perron proof, \(K\) is a subfield of a root field which has a real
embedding, so the real-embedding hypothesis is automatic. For \(|a|=4\)
and \(n\ge51\), the local estimate gives
\[
 \operatorname{rd}(K)\le 2^{2+3/n}
 \le4\cdot2^{1/17}<\frac92.
\]
The last inequality is equivalent to \(2<(9/8)^{17}\). Thus the smaller
threshold in item 2 is sufficient and avoids any dependence on octic tables
at that prime.

## 2. Primary unconditional discriminant bounds

Andrew M. Odlyzko, *Discriminant bounds*, 29 November 1976:

- Description: https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt
- Unconditional Table 2: https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2
- Unconditional Table 4: https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table4

The description explicitly says that Tables 2 and 4 are unconditional.
An entry \(B\) in the totally-complex column at \(n_0\) is a strict lower
bound for the root discriminant of **every** field of degree at least
\(n_0\). The entries needed here are:

| Degree at least | Strict lower bound for the root discriminant |
|---:|---:|
| \(6\) | \(4.549\) |
| \(7\) | \(5.121\) |
| \(8\) | \(5.646\) |
| \(9\) | \(6.134\) |

For a sextic field with a real embedding, the number \(r_1\) of real
embeddings is at least two. Table 4 at \(b=1.750\) gives
\[
 |\operatorname{Disc}K|
 >16.259^{r_1}\,9.903^{2r_2}\exp(-4.6667).
\]
Since \(r_1\ge2\) and \(r_1+2r_2=6\), this exceeds
\[
 \frac{16^2(99/10)^4}{(11/4)^5}
 =\frac{107495424}{6875}>5^6.
\]
Here we used \(e<11/4\) and \(4.6667<5\). Thus every such sextic has
\(\operatorname{rd}(K)>5\). All comparisons in this note are checked by
rational arithmetic in *verify_perron_field_input.py*.

## 3. The complete lists in degrees two through five

John W. Jones's primary author tables are:

- Overview: https://hobbes.la.asu.edu/Number_Fields/
- Degrees two and three: https://hobbes.la.asu.edu/Number_Fields/cum-lows.html
- Degree four: https://hobbes.la.asu.edu/Number_Fields/cum-quartics.html
- Degree five: https://hobbes.la.asu.edu/Number_Fields/cum-quintics.html

Completeness in the cases used here is independently stated on the
current LMFDB completeness page:
https://www.lmfdb.org/NumberField/Completeness .
It states completeness for fields ramified at one prime \(p<102\) in every
degree at most seven. The source page attributes these lists to Jones and
Roberts and describes the Hunter-search and class-field methods:
https://www.lmfdb.org/NumberField/Source .

The actual small lists downloaded from the author's site are:

| Allowed prime | Quadratic and cubic defining polynomials |
|---:|---|
| \(2\) | \(X^2+2,\ X^2+1,\ X^2-2\) |
| \(3\) | \(X^2+X+1,\ X^3-3,\ X^3-3X+1\) |
| \(5\) | \(X^2+X-1\) |

The corresponding raw files are *low-cum/low2c.gp*,
*low-cum/low3c.gp*, and *low-cum/low5c.gp*, relative to
https://hobbes.la.asu.edu/Number_Fields/ .

There are no quartics ramified only at \(3\). The seven quartics ramified
only at \(2\), in *quartic-cum/quart2c.gp*, are
\[
\begin{gathered}
 X^4-2,\quad X^4-2X^2-1,\quad X^4+1,\quad X^4+4X^2+2,\\
 X^4-4X^2+2,\quad X^4-2X^2+2,\quad X^4+2.
\end{gathered}
\]
Each is a quadratic polynomial in \(X^2\). If \(\alpha\) is its quartic
root, \(\mathbb Q(\alpha^2)\) is a genuine quadratic subfield: otherwise
\(\alpha\) would have degree at most two. The inner quadratic discriminants,
up to rational squares, are respectively
\[
 2,\quad2,\quad-1,\quad2,\quad2,\quad-1,\quad-2.
\]
Thus every quartic contains one of
\(\mathbb Q(\sqrt2),\mathbb Q(i),\mathbb Q(\sqrt{-2})\), without requiring
a Galois-group computation. The only quartic ramified only at \(5\), in
*quartic-cum/quart5c.gp*, is
\[
 X^4-X^3+X^2-X+1=\Phi_{10}(X).
\]
Its field is \(\mathbb Q(\zeta_5)\), which contains \(\mathbb Q(\sqrt5)\)
and has no real embedding.

There are no quintics ramified only at \(2\) or only at \(3\). The three
quintics ramified only at \(5\), in *quintic-cum/quint5c.gp*, are
\[
\begin{aligned}
 q_1&=X^5-10X^3-5X^2+10X-1,\\
 q_2&=X^5+5X^3+5X-1,\\
 q_3&=X^5-5.
\end{aligned}
\]
Their polynomial discriminants are respectively
\[
 7^2\,5^8,\qquad 5^7,\qquad 5^9.
\]
The first two, after \(X\mapsto X+1\), are Eisenstein at \(5\); the third
already is. Each translated root is therefore a uniformizer of a totally
ramified extension of \(\mathbb Q_5\) of degree five, and its powers form
an integral basis over \(\mathbb Z_5\). Their field discriminant valuations
at \(5\) are exactly \(8,7,9\). In particular all three have root
discriminant at least \(5^{7/5}>5.989\). No global integral-basis software
is needed for this exclusion.

For the cubic list at \(3\), the polynomial \(X^3-3\) is Eisenstein at
\(3\) and has discriminant \(-3^5\). The other cubic has polynomial
discriminant \(3^4\). Its field discriminant must be \(81,9\), or \(1\);
Minkowski's bound excludes the last two possibilities, since already
\(\pi>3\) gives
\[
 |\operatorname{Disc}K|>\frac{729}{64}>9.
\]
Its root discriminant is therefore exactly \(3^{4/3}\), excluded by the
strict cutoff.

## 4. Deduction of the three statements

At \(2\) and \(3\), the upper bounds \(4.5\) and \(3^{4/3}\) are below
\(4.549\). Odlyzko reduces the problem to degrees at most five. The lists
above give item 2; at \(3\), they leave only \(\mathbb Q(\sqrt{-3})\),
which has no real embedding. This proves item 1.

At \(5\), degrees at least nine are impossible because \(6.134>5.989\).
In degree seven or eight, write \(|\operatorname{Disc}K|=5^a\).
The exact inequalities
\[
 (5.989)^7<5^8,\qquad (5.989)^8<5^9
\]
force \(a\le7\) or \(a\le8\), respectively, and hence
\(\operatorname{rd}(K)\le5\). This contradicts the respective lower bounds
\(5.121\) and \(5.646\). In degree six, the inequality
\((5.989)^6<5^7\) similarly forces \(\operatorname{rd}(K)\le5\),
contrary to the real-place bound in Section 2. The complete lists in
degrees at most five leave only \(\mathbb Q(\sqrt5)\): the cyclic quartic
has no real place and all three quintics exceed the cutoff. This proves
item 3.

This is an independent reconstruction of the precise classification
needed in the Perron theorem from primary tables and unconditional
bounds. Completeness of the historical number-field enumerations remains
the explicitly cited external input. The blocked LMFDB search query is
not claimed to have succeeded.
