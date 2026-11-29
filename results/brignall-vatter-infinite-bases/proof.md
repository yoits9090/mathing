# A uniform finite-basis obstruction in the Brignall–Vatter family

**Date:** 28 November 2026  

## Abstract

Brignall and Vatter constructed well-quasi-ordered permutation classes from factor-closed binary languages and remarked that the classes in their construction were “almost certainly infinitely based.” We prove that this expectation holds for every parameter sequence in their construction: for every sequence \(s=(s_i)_{i\ge1}\) of positive integers, its binary factor language is nonregular and its associated permutation class is not finitely based, hence not labelled well-quasi-ordered. The proof first rules out regularity by a period-profile obstruction that works for every possible automaton period. Assuming finite baseness, strict pin encodings make a selected permutation-membership language regular. The exact preimage has two branches, arising from a neutral singleton in the pin decomposition; a left-extension property turns this disjunction into a fixed left quotient of the binary factor language. This contradicts nonregularity.

The result settles finite-basis and lwqo status throughout this particular Brignall–Vatter sequence family. It does not classify arbitrary permutation classes or identify the basis permutations for general \(s\).

## 1. Construction and theorem

Let \(s=(s_i)_{i\ge1}\) be any sequence of positive integers. Define binary words
\[
\alpha^{(s)}_1=01,
\qquad
\alpha^{(s)}_{i+1}=(\alpha^{(s)}_i)^{s_i}(\overline{\alpha^{(s)}_i})^{s_i},
\]
where the bar denotes bitwise complement. Let \(\mathcal L^{(s)}\) be the set of all finite factors of the words \(\alpha^{(s)}_i\), including the empty word. Brignall and Vatter associate to each such \(s\) a permutation class \(\mathcal C^{(s)}\), defined in Section 3 below.

Brignall and Vatter prove that \(\mathcal L^{(s)}\) is uniformly recurrent in the factor-language sense needed here: for every fixed \(i\), every sufficiently long word in \(\mathcal L^{(s)}\) contains \(\alpha^{(s)}_i\). Their Proposition 2.2 states this for every positive-integer sequence \(s\), with a threshold depending on \(s\) and \(i\). They also prove that every associated class \(\mathcal C^{(s)}\) is wqo (Proposition 7.2).

> **Theorem 1.** For every positive-integer sequence \(s\), the language \(\mathcal L^{(s)}\) is not regular and the Brignall–Vatter class \(\mathcal C^{(s)}\) is not finitely based. Consequently \(\mathcal C^{(s)}\) is not lwqo. Since \(\mathcal C^{(s)}\) is wqo by Brignall–Vatter’s Proposition 7.2, it is wqo but not lwqo.

Brignall and Vatter’s published paper describes the classes in their uncountability construction as “almost certainly infinitely based” in a footnote; that sentence is an expectation, not a theorem. Theorem 1 proves the expected infinite-basis property for every positive sequence in their construction.

## 2. The factor language is not regular

The recurrence gives
\[
|\alpha^{(s)}_i|=2^i\prod_{j<i}s_j,
\qquad
m_i:=s_i|\alpha^{(s)}_i|=2^i\prod_{j\le i}s_j.
\]
In particular \(m_i\ge2^i\), so \(m_i\to\infty\).

Suppose for contradiction that \(\mathcal L^{(s)}\) is regular. It is infinite. On an accepting path longer than the number of states of a finite automaton, a state repeats. Thus there are words \(x,z\) and a nonempty word \(v\) such that
\[
xv^nz\in\mathcal L^{(s)}\quad\text{for every }n\ge0.
\]
Since \(\mathcal L^{(s)}\) is factor-closed, \(v^n\in\mathcal L^{(s)}\) for every \(n\), and every finite factor of \(v^\infty\) is in \(\mathcal L^{(s)}\). Conversely, fix \(u\in\mathcal L^{(s)}\). It is a factor of some \(\alpha^{(s)}_i\). Proposition 2.2 says every sufficiently long word in \(\mathcal L^{(s)}\), in particular every sufficiently long \(v^n\), contains \(\alpha^{(s)}_i\) and hence \(u\). It follows that \(u\) occurs in \(v^\infty\). Therefore
\[
\mathcal L^{(s)}=\operatorname{Fact}(v^\infty).
\tag{2.1}
\]

Write \(p=|v|\ge1\) and \(a=v_2(p)\), the exponent of \(2\) in \(p\). Choose \(i\ge\max(1,a)\) large enough that \(m_i\ge p\). Since \(2^i\mid m_i\), the full power \(2^a\) divides \(\gcd(p,m_i)\), so
\[
q=\frac{p}{\gcd(p,m_i)}
\]
is odd. This also covers \(p=1\), when \(a=0\) and \(q=1\).

Now
\[
W=\alpha^{(s)}_{i+1}=U\overline U,
\qquad U=(\alpha^{(s)}_i)^{s_i},
\qquad |U|=m_i.
\]
By (2.1), \(W\) occurs in the period-\(p\) word \(v^\infty\). Align a binary profile \(f:\mathbb Z/p\mathbb Z\to\{0,1\}\) with the start of this occurrence. The two halves of \(W\) are complementary, so
\[
f(r+m_i)=1-f(r)
\]
for every residue \(r\) represented by a position in its first half. Because \(m_i\ge p\), that half covers every residue modulo \(p\); the displayed relation therefore holds for all \(r\in\mathbb Z/p\mathbb Z\).

Translation by \(m_i\) on \(\mathbb Z/p\mathbb Z\) has order \(q\). Iterating the relation \(q\) times returns to the same residue. But \(q\) is odd, so those iterations also replace the bit by its complement. Thus \(f(r)=1-f(r)\), impossible for a binary bit. This contradiction proves that \(\mathcal L^{(s)}\) is not regular.

## 3. Pin encodings and their two domains

Write
\[
\rho(0)=d r_d,\qquad \rho(1)=u r_u,
\]
and extend \(\rho\) by concatenation. Here \(d,u\) are vertical pin directions and \(r_d,r_u\) are rightward directions whose subscripts record the preceding vertical pin. Define two factor languages:
\[
\mathcal P_0=\operatorname{Fact}(\rho(\{0,1\}^*)),
\qquad
\mathcal P^{(s)}=\operatorname{Fact}(\rho(\mathcal L^{(s)})).
\]
Thus \(\mathcal P^{(s)}\subseteq\mathcal P_0\). Brignall and Vatter denote the universal language \(\mathcal P_0\) by \(\mathcal P\) in their Section 3, and use \(\mathcal P^{(s)}\) for the sequence-specific language in their construction.

For \(w\in\mathcal P_0\), let \(\psi^\circ_w\) be the permutation of the real pins, omitting the auxiliary origin, and let \(\psi^\bullet_w\) be the permutation including that origin. This is the author-TeX convention: circle means no origin and bullet means origin included. The class is
\[
\mathcal C^{(s)}=\downarrow\{\psi^\circ_w:w\in\mathcal P^{(s)}\}.
\]
We use \(\boxplus\) for Brignall–Vatter’s operation of inflating the origin. In particular, \(\psi^\circ_d=1\), the neutral one-point permutation.

The domain distinction matters. Brignall–Vatter’s Lemma 6.1 and Propositions 6.3–6.4 are statements about words in the universal \(\mathcal P_0\). Their Theorem 5.2 decomposes members of \(\mathcal C^{(s)}\) using words in the restricted \(\mathcal P^{(s)}\). We will apply each result only on its stated domain.

Assume that \(\mathcal C^{(s)}\) has a finite basis. Brignall, Ruškuc, and Vatter’s preceding finite-basis argument and Lemma 12 show that the language of strict pin words representing members of a finitely based class is regular. A strict pin word representing a permutation that contains a fixed basis element must encode an occurrence of that element as a pin word; for each fixed pin-word encoding, Lemma 12 makes the containing strict words regular. A fixed permutation has only finitely many pin-word encodings, so a finite union over these encodings and the finite basis is regular. Subtracting that union from the regular language of all strict pin words leaves the class-member language.

For a binary word \(a=a_1\cdots a_n\), set \(v(0)=D\), \(v(1)=U\), and define the strict pin word
\[
\tau(a)=q_{a_1}R\,v(a_2)R\cdots v(a_n)R,
\]
where \(q_0,q_1\) are the initial quadrants below-right and above-right of the auxiliary origin, respectively. This encoding uses the auxiliary origin from the construction of \(\psi^\circ_{\rho(a)}\): the first bit selects the initial quadrant, and each later bit selects a vertical direction followed by a rightward pin. It is a finite-state transduction, and it represents \(\psi^\circ_{\rho(a)}\) for every \(a\), whether or not \(a\in\mathcal L^{(s)}\). Hence the language
\[
A_{\ge3}=\{a\in\{0,1\}^*: |a|\ge3,\ \psi^\circ_{\rho(a)}\in\mathcal C^{(s)}\}
\tag{3.1}
\]
would be regular.

For \(a=a_1a_2\cdots a_n\), define its first-bit flip
\[
F(a)=\overline{a_1}a_2\cdots a_n,
\]
and, for \(n\ge3\), define
\[
\phi(\rho(a))=r_{\overline{a_1}}\rho(a_2\cdots a_n).
\]
The word \(\phi(\rho(a))\) is the suffix of \(\rho(F(a))\) obtained by deleting its first vertical symbol.

> **Lemma 2 (two-branch preimage).** For every \(a\in\{0,1\}^n\) with \(n\ge3\),
> \[
> a\in A_{\ge3}\quad\Longleftrightarrow\quad a\in\mathcal L^{(s)}\ \text{or}\ F(a)\in\mathcal L^{(s)}.
> \tag{3.2}
> \]

**Proof.** If \(a\in\mathcal L^{(s)}\), then \(\rho(a)\in\mathcal P^{(s)}\), so its proper-pin permutation is a generator of \(\mathcal C^{(s)}\). If \(F(a)\in\mathcal L^{(s)}\), then \(\phi(\rho(a))\in\mathcal P^{(s)}\) as a factor of \(\rho(F(a))\). Also \(d\in\mathcal P^{(s)}\), since \(0\in\mathcal L^{(s)}\). The words \(\rho(a)\) and \(\phi(\rho(a))\) lie in the universal \(\mathcal P_0\), and have lengths \(2n\) and \(2n-1\). Brignall–Vatter’s Proposition 6.3 therefore gives
\[
\psi^\circ_{\rho(a)}=\psi^\bullet_{\phi(\rho(a))},
\]
because its hypotheses require \(v,w\in\mathcal P_0\) and \(|v|=|w|+1\ge5\). Since \(\psi^\circ_d=1\), Theorem 5.2 represents this permutation as
\[
\psi^\circ_d\boxplus\psi^\bullet_{\phi(\rho(a))}\in\mathcal C^{(s)}.
\]
We have shown that either condition on the right-hand side of (3.2) implies \(a\in A_{\ge3}\).

For the converse, apply Brignall–Vatter’s Theorem 5.2 to \(\psi^\circ_{\rho(a)}\in\mathcal C^{(s)}\). It has a representation
\[
\psi^\circ_{\rho(a)}=
\psi^\circ_{w_1}\boxplus\psi^\bullet_{w_2}\boxplus\cdots\boxplus\psi^\bullet_{w_\ell},
\qquad w_j\in\mathcal P^{(s)}.
\tag{3.3}
\]
All factor words in this normal form are nonempty. This normalization follows from their Proposition 5.1: for a nonempty subpermutation of a rightward-yearning pin sequence, it supplies nonempty factor words; when the original word is in \(\mathcal P^{(s)}\), those factors remain in \(\mathcal P^{(s)}\) by factor closure. This also explains why every term in (3.3) has positive size.

Now \(\rho(a)\in\mathcal P_0\) and \(|\rho(a)|=2n\ge6\). Lemma 6.1, whose hypothesis is membership in \(\mathcal P_0\), says that \(\psi^\circ_{\rho(a)}\) is \(\boxplus\)-indecomposable.

If (3.3) has one term, equality of permutation lengths gives \(|w_1|=|\rho(a)|\). Both words are in \(\mathcal P_0\), so Proposition 6.4 says either \(w_1=\rho(a)\), or the two words differ only by the exceptional initial \(r_u/r_d\) choice. The exception cannot occur: \(\rho(a)\) starts with \(d\) or \(u\), not with a rightward symbol. Thus \(w_1=\rho(a)\). A complete code word \(\rho(a)\) occurring in a word \(\rho(b)\) starts at a vertical symbol and ends at a rightward symbol, so it is aligned with the two-symbol code blocks. Therefore \(w_1\in\mathcal P^{(s)}\) in this case exactly when \(a\in\mathcal L^{(s)}\).

Suppose instead that (3.3) has at least two terms. If \(|w_1|\ge2\), the first circ-origin term and the nonempty remainder give a nontrivial \(\boxplus\)-decomposition. Hence \(|w_1|=1\), so \(\psi^\circ_{w_1}=1\). If \(\ell\ge3\), at least two nonempty bullet-origin terms remain and again decompose the permutation nontrivially. Thus \(\ell=2\), and (3.3) reduces to
\[
\psi^\circ_{\rho(a)}=\psi^\bullet_{w_2}.
\]
Here \(w_2\in\mathcal P^{(s)}\subseteq\mathcal P_0\), and the equality of permutation lengths gives \(|\rho(a)|=|w_2|+1\). Proposition 6.3, applied in \(\mathcal P_0\), forces \(w_2=\phi(\rho(a))\).

It remains to identify when \(\phi(\rho(a))\in\mathcal P^{(s)}\). If \(F(a)\in\mathcal L^{(s)}\), it is a factor of \(\rho(F(a))\), so it lies in \(\mathcal P^{(s)}\). Conversely, an occurrence of \(\phi(\rho(a))\) in \(\rho(b)\), \(b\in\mathcal L^{(s)}\), starts with \(r_{\overline{a_1}}\). Its preceding symbol in \(\rho(b)\) is the vertical symbol specified by that subscript. Adding this symbol on the left gives the aligned code word \(\rho(F(a))\) as a factor of \(\rho(b)\), whence \(F(a)\) is a factor of \(b\) and belongs to \(\mathcal L^{(s)}\). This proves (3.2). \(\square\)

The second branch in (3.2) is essential even for \(s_i=i\). In that case \(\alpha_2=0110\) and \(\alpha_3=0110011010011001\), whose positions 9–11 spell \(100\). Thus \(F(000)=100\in\mathcal L^{(s)}\). To verify \(000\notin\mathcal L^{(s)}\), induct on \(i\) to show that both \(\alpha_i\) and its complement begin and end with unequal adjacent bits and avoid \(000\) and \(111\). This holds for (01) and (10). At the next step, each word is a concatenation of copies of these two block types. A triple of equal bits crossing a block boundary would require the last two bits of the left block or the first two bits of the right block to be equal, contrary to the induction hypothesis; internal triples are already excluded. The first and last unequal pairs are inherited from the first and last blocks. Hence every \(\alpha_i\) avoids \(000\), so \(000\notin\mathcal L^{(s)}\). Nevertheless (3.2) gives \(000\in A_{\ge3}\), since its first-bit flip \(100\) is in the language. Concretely, \(\phi(\rho(000))=r_u d r_d d r_d\), a suffix of \(\rho(100)=u r_u d r_d d r_d\). This example illustrates the neutral-singleton branch; it is not used in the general proof.

## 4. A left quotient recovers the factor language

> **Lemma 3 (left extension).** Every nonempty \(u\in\mathcal L^{(s)}\) has a left extension in \(\mathcal L^{(s)}\): there is a bit \(b\) such that \(bu\in\mathcal L^{(s)}\).

**Proof.** Choose \(i\) such that \(u\) is a factor of \(\alpha^{(s)}_i\), and let \(M\) be the threshold from Proposition 2.2 for this \(i\). Choose \(k\) so large that \(|\alpha^{(s)}_k|-1\ge M\). The suffix obtained by deleting the first bit of \(\alpha^{(s)}_k\) belongs to \(\mathcal L^{(s)}\), and by Proposition 2.2 it contains \(\alpha^{(s)}_i\), hence \(u\). Every occurrence of \(u\) in that suffix has a preceding bit in \(\alpha^{(s)}_k\); this remains true when the occurrence begins at the first position of the suffix, whose preceding bit is the deleted first bit. That bit is the required \(b\). \(\square\)

By factor closure, either branch on the right of (3.2) implies \(a_2\cdots a_n\in\mathcal L^{(s)}\). Conversely, when this suffix is in the language, Lemma 3 supplies a left extension \(b a_2\cdots a_n\in\mathcal L^{(s)}\); the bit \(b\) is either \(a_1\) or its complement. Hence
\[
a\in A_{\ge3}\quad\Longleftrightarrow\quad a_2\cdots a_n\in\mathcal L^{(s)}\qquad(n\ge3).
\tag{4.1}
\]
Taking \(a=0u\) yields
\[
\mathcal L^{(s)}\cap\{0,1\}^{\ge2}
=\{u: |u|\ge2,\ 0u\in A_{\ge3}\}.
\tag{4.2}
\]
If \(A_{\ge3}\) were regular, its left quotient by the fixed word \(0\), intersected with the regular length condition \(|u|\ge2\), would be regular. Equation (4.2) would make all words of \(\mathcal L^{(s)}\) of length at least two regular; adding the finitely many words of lengths zero and one would make \(\mathcal L^{(s)}\) regular. This contradicts Section 2.

Thus the finite-basis assumption was false. Brignall and Vatter’s Proposition 2.3 says every lwqo permutation class is finitely based, so \(\mathcal C^{(s)}\) is not lwqo. Their Proposition 7.2 says \(\mathcal C^{(s)}\) is wqo. This proves Theorem 1.

## 5. Scope and remaining questions

Within the Brignall–Vatter family parameterized by positive-integer sequences, this theorem settles finite-basis and lwqo status: none of the resulting classes is finitely based or lwqo, while all are wqo. The theorem does not classify arbitrary permutation classes, give a closed form for the minimal forbidden permutations for general \(s\), or determine the generating function of each class.

Brignall and Vatter ask whether every lwqo permutation class has an algebraic generating function (Question 1.4) and whether every finitely based wqo permutation class has an algebraic generating function (Question 1.5). Their 2026 paper presents both as open questions; a targeted source search for this manuscript found no later primary-source resolution as of 28 November 2026. This is not an exhaustive priority search. The classes in Theorem 1 do not settle either question: they are not lwqo and are not finitely based, respectively.

No priority claim is made beyond the sources cited here. In particular, the cited BV26 footnote is an expectation, not a previous proof.

## Contribution record

Lab 03 developed the universal period-profile obstruction and assembled this all-sequences manuscript. The exact two-branch preimage uses Lab 04’s singleton and counterexample analysis, Lab 19’s two-branch recovery and left-quotient argument, and an independent temporary quotient-audit helper. Labs 32 and 50 independently reviewed the universal obstruction and this standalone manuscript. Labs 12 and 49 identified the universal-versus-sequence-specific pin-language distinction and the needed induction for the \(000\) illustration in an earlier manuscript review; both corrections are incorporated here. Lab 38’s explicit-basis construction is a complementary project and is not used in this proof.

## References

- **[BV26]** Robert Brignall and Vincent Vatter, “Uncountably many enumerations of well-quasi-ordered permutation classes,” *Combinatorial Theory* 6(1) (2026), Paper 16. [Published paper](https://doi.org/10.5070/C66165703); [open PDF](https://escholarship.org/content/qt4kh7t5t9/qt4kh7t5t9_noSplash_b9665f6a4d193799f0c66e1475d477b7.pdf). See Proposition 2.2 (recurrence), Section 3 (the universal code-factor language and origin notation), Proposition 5.1 (nonempty factors), Theorem 5.2 (class decomposition), Lemma 6.1 and Propositions 6.3–6.4 (pin structure), Proposition 7.2 (wqo), Questions 1.4–1.5, and footnote 4.
- **[BRV08]** Robert Brignall, Nik Ruškuc, and Vincent Vatter, “Simple permutations: decidability and unavoidable substructures,” *Theoretical Computer Science* 391 (2008), 150–163. [DOI](https://doi.org/10.1016/j.tcs.2007.10.037); [preprint PDF](https://www.rbrignall.org.uk/papers/simple-decide.pdf). See Lemma 12 and the preceding finite-basis argument for regularity of strict pin words representing class members.
- **[BV22]** Robert Brignall and Vincent Vatter, “Labelled well-quasi-order for permutation classes,” *Combinatorial Theory* 2(3) (2022), Paper 14. [DOI](https://doi.org/10.5070/C62359178); [open PDF](https://oro.open.ac.uk/85232/8/85232.pdf). See Proposition 2.3 (lwqo implies finitely based).
