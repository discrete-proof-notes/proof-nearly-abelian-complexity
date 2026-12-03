# Nearly abelian complexity of the Thue–Morse and paperfolding words

[Original question / 原题](https://arxiv.org/html/2604.25811v2#S7)

On a binary word, one tortoise-sorting pass moves the first one to the end and preserves the order of the other letters. A word with no ones stays fixed.

Here each individual factor is stopped one pass before its own sorting time, or at time zero if already sorted. Write N_x(n) for its number of images. For the Thue–Morse word,

    N_t(0),...,N_t(3) = 1,2,4,5.
    N_t(n) = 6 for even n>=4, and 4 for odd n>=5.

For the paperfolding word the recurrence below evaluates N_f(n) in O(log²(n+2)) fixed-width state operations, where weights use O(log n) bits. Its positive-index values start

    2,4,7,9,10,10,10,8,11,11,11,10,11,14,11,8.

For a word with o ones and z zeros that is already sorted, label its output by (o,0). Otherwise let j be the length of the final run of zeros (possibly followed by ones). Delete all offending ones except the last and append the deleted ones. The output is precisely 0^(z−j) 1 0^j 1^(o−1), so its label is (o,j). At fixed length the labels determine the outputs in both directions. In these two languages each constant run has length at most three: the paperfolding letters on odd indices alternate, and Thue–Morse has complementary pairs. The last seven bits therefore determine j, including the sorted case (a sorted word has length at most six). In a suffix of length seven, the last zero run and the ones following it together occupy at most six positions. Its preceding one is therefore visible in that suffix.

**Paperfolding recurrence.** For n>=1 keep all triples (s mod 2, last min(7,n) bits, number of ones) over factors of length n starting at position s, indexed from one. At length one both letters occur at both parities. Suppose the starting position is 2u or 2u−1. The letters at even positions give a factor starting at u of length ceil(n/2) or floor(n/2), respectively, because f(2v)=f(v). The intervening odd-position letters alternate, with first bit u mod 2 for even start and (u−1) mod 2 for odd start. Thus the parity supplied by the shorter state tells us exactly how to interleave the two strings. Add the known number of odd-position ones to the shorter weight. Each of the last seven new bits can be recovered from this alternating string and the shorter state's tail. Conversely an occurrence of the shorter state at u gives the stated length-n occurrence at 2u or 2u−1. Take the union over both starting parities, and count distinct (weight,j). This is the exact recursion implemented by paper_states and near_paper. At each halving level at most two adjacent lengths arise. The number of different weights is at most ceil(log_2 n)+2 by the cited paperfolding complexity bound, and the number of suffixes and parities is constant. This gives the asserted cost.

**Thue–Morse finite certificate.** For each n>=8 let S(n) consist of triples (first bit, last seven bits, twice the weight minus n). At fixed n the third coordinate identifies the weight. Every factor is a factor in the aligned substitution 0→01, 1→10. If its start cuts off h in {0,1} bits at the left and its end cuts off d in {0,1} bits at the right, a parent word of length (n+h+d)/2 accounts for it. Every parent occurrence yields this child. If the parent's endpoint bits are a,b then the new imbalance is h+d−2(ha+d(1−b)), because the complete substitution has as many ones as zeros. Its first bit is a XOR h. Its tail is obtained by substituting the parent's suffix, removing d final bits, and taking the last seven. Denote the transformation of a set by U(h,d).

From S(n),S(n+1),S(n+2), form

    S(2n)   = U(0,0)S(n)   union U(1,1)S(n+1)
    S(2n+1) = U(0,1)S(n+1) union U(1,0)S(n+1)
    S(2n+2) = U(0,0)S(n+1) union U(1,1)S(n+2)
    S(2n+3) = U(0,1)S(n+2) union U(1,0)S(n+2).

Consequently the tuple (parity of n,S(n),S(n+1),S(n+2)) has two deterministic transitions corresponding to appending a binary digit. Seed the search at n=8,...,15. For these and the small cases, get the complete factor set from the substituted four possible two-letter words at any depth with block length >=n: every length-n window spans at most two blocks, and all four pairs occur. The attached verifier closes the tuples under both transitions. It finds exactly **13** reachable tuples and checks, for each, that the distinct labels number six at even n and four at odd n. Repeated binary extension covers every integer n>=8. Direct base evaluation handles n<=7. This proves the all-length count, not merely a fit to a finite prefix.

The paperfolding weight bound used above follows from [Madill and Rampersad](https://arxiv.org/pdf/1208.2856).

AI-assisted research note for independent review.

## Reproduce

- `python verify.py`
