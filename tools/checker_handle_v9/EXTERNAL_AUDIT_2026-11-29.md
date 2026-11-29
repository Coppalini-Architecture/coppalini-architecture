# External cold audit — carried verbatim

Received: 2026-11-29 · Reviewer: an outside model with no direct access to the work (identity not recorded) · Subject: The Theory of Everything v9 and the 011j Lean packet.

The text below the rule is the received text, byte for byte, as `attachment.txt`
(sha256 `94a9c820ab5e3ecee26fbcc9b4a8cb0fed8e2fb971dd0ba757a47a8d6e84f90f`, 7811 bytes). The received text arrived with its two tables
flattened to one cell per line; they are left as received. Dispositions of each point are in
`HANDLE.md` §5. Nothing below the rule has been edited, summarised or reordered.

---

Short version: it's internally coherent and the arithmetic holds up. The weak point is what the headline predicates actually certify.
What I checked, and it holds
The root identities: G = [Q,Ω], G² = 5I, S = ΩH, the cosh/sinh values at log Φ, L₂ log Φ = Q².
The Euler-orbit reduction: the 12×12 characteristic polynomial, the shape-subspace block, ν² = (1+2√51)/5, and the mirror vector e_H.
The spin-j shear norms j(2j−1), the 648 = 81·8 count, the order of 4 mod 137, the Noether/energy computation in A.10, and the d⋆F = 0 check for the Maxwell witness.
The bookkeeping: 14 mutations, 22 entries (10+12), 8 non-closed entries, 31 and 7 sub-jurisdictions.
I haven't run check.py from the tar, and I haven't verified the Han and Bruno et al. citations.
Where it doesn't carry the weight the framing suggests
"Complete" is nearly free. Complete requires only that every demand have a closed entry or a declared placement. Placements need a burden, a falsifier and a jurisdiction, nothing more. A register with zero closed demands and nine placements would be Complete. Theorem 5.2 shows the point on your own register: relabel two placements as "unbuilt" and Complete drops from 31 sub-jurisdictions to 7. "Unbuilt" and "declared placement" describe almost the same epistemic state, so one relabel flips the verdict. The disclosure section says Complete doesn't mean met, which is honest. But the abstract and §6.9 ("a complete physical theory over J₀ … this one is") invite the stronger reading.
The demands are author-chosen. Table 1 fixes J₀ by fiat, so Totality is measured against a list you wrote. That's acknowledged in §8, but it limits what "Closed over J₀" can mean.
The four closed demands are closed by facts that don't use the root. The gauge counts (12, 66, 55, 28) assume the SM algebra. The 19 is a declared count. The rank-one neutral mass matrix is a polynomial identity. dcount closes on log W_ρ − log(W_ρ/W_η) = log W_η, which is a tautology. dlor is a 2×2 form, with the 4D signature (3,1) obtained by adjoining I₂. So the root is more ornament than foundation: the K8 ledger, 137, Hodge turn and Maxwell witness never touch Q. Your own Fibonacci witness W3 shows how cheap Derived is when the native theory is trivial.
The Euler adapter is generic. For any hyperbolic linear plane with a reversor swapping the eigenspaces, picking σ* so that e^{νσ*} = Φ² gives conjugacy to Q². The paper says the interval is "declared from the growth rate," which is honest. But that means the exact content is not evidence of structure shared with the root. The same goes for the choice of H as the reflection in the bodies' plane, since any reflection would do.
The "two independent polarization reads" are one ray. Q₊|1,1⟩ = |1,−1⟩ and Q×|1,1⟩ = i|1,−1⟩ are the same vector up to phase. The diag(1,1) covariance comes from taking the real part of the Gram matrix, which is a choice rather than independence in the Hilbert space. Likewise, "W₂ ≠ 0 iff β₊ or β₋ ≠ 0" is true by construction for a sum of squares.
A small inconsistency. Theorem 4.2's proof says each mutation fails exactly one clause, but the inverted-reading mutation under E3a is listed as failing E3a and E4. The theorem is still fine via the other E3a mutations, but the wording should be tightened.
The direction-of-dependency section is the least rigorous. The sunrise and "persistence of notice" paragraph is philosophical, not formal. The controls M4, M13 and M14 do the real work, so I'd lean on those and trim the prose.
How it lands: as a typed audit framework for claims, it's careful and unusually self-disclosing. As "The Theory of Everything," the title promises more than the content, which the paper itself says adds no physics. The fix I'd suggest is to make Complete harder to satisfy, for example by requiring at least one closed entry per requirement that depends on the root, or by separating "placed" from "unbuilt" with a criterion beyond naming an interface.
Briefing
"The specified target" can mean two things, and they need different evidence. One is the paper's typed closure: Closed and Complete over J₀. The other is the 011 line R → F → P → O, a derivation chain. The paper itself says Derived is false at all nine demands.
Covered so far
Paper v9 (read in full). I hand-checked the root identities, the Euler-orbit reduction and the counts. It is internally coherent. My structural criticisms stand:
Complete is cheap, since placements need only a burden and a falsifier.
The demands are author-chosen.
The four closed demands don't use the root.
The Euler adapter is generic.
The two "polarization reads" are one ray.
Lean spine. The atlas for 010a–u shows finite algebra, a conditional SmoothCompletion, a logical-independence witness in 010q/r, and a jurisdiction grammar in 010u. The commit 24539b4 is a mirror of b9e939d.
011j packet.
368640 reproduces three ways, and the Lean differential is the true differential of Π ↦ (ΠᵀηΠ, ΠᵀĈΠ).
No sorry, axiom or native_decide anywhere in the 011 sources.
The source verifier and the archive verifier both pass, the latter after I restored a stripped .pyc.
I returned five corrections plus a naming fix (S-02, S-03, S-04, "rootDerived", receipt).
SD and SF papers. They are classical and abelian. They supply the paper-level link (SD.21) that S-02 lacks formally, and the 4-DoF target for S-04's classical-limit and helicity offices.
Not seen
Compilation and CI. No Lean compile, no CI log, and I haven't confirmed that 7737212 contains the committed 011c–j sources.
Reader scripts. I haven't run check.py (89 PASS) or hamiltonian.py (9 PASS), though the v9 tar is available to me.
Unread sources. HiggsMass.lean, 011b, SmoothSuture, Covariance, the LDU bodies, and the SD.1–SD.20 derivations.
Citations. The Han and Bruno et al. citations are unverified.
What I'd need to see
A. To sign typed closure (feasible soon)
A CI receipt for the committed SHA, plus an independent kernel replay (lean4checker).
My five corrections applied, and a claims ledger whose status words are CI-checked against the Lean origin tags.
A root-usage report for each headline theorem.
B. To claim the physics target
#
Evidence
Falsifiable criterion
1
An inhabited SmoothCompletion (toy first, then C∞ on T³)
∀-statements stop being possibly vacuous
2
SD.21 formalized: regular branch ⇒ Dirac = Poisson bracket ⇒ completion fields, on b < |χ|
S-02 becomes a real dependency
3
A theorem with the root as hypothesis whose conclusion fails for other hyperbolic carriers
Otherwise the root is ornamental; SD.5 regularity can't be this, since random symmetric η passed 60/60
4
The 19 parameters as calibrated records (scheme, scale, residual ≤ δ), and the gauge algebra computed in Lean rather than declared
The paper's own dpval burden
5
State carrier, physical constraint, positive inner product, unitary evolution, classical limit matching 4 DoF, UV completion
The seven S-04 offices
6
The finite overlap β±(P_TT) ≠ 0 on a fixed packet, plus a derived or certified Hessian premise
The paper's one finite burden for dqg
7
One filled S-05 receipt: real apparatus, calibration, held-out data, pre-registered tolerance, timestamp
A PASS or a FAIL is a legitimate outcome
8
Witnesses for the 7 open S-06 sectors, and the remaining placements (dein, ddyn, dthermo, Euler cross quartic proof, supercharge)
Each moves a placement to closed-exact

Bottom line
By the paper's own definitions, typed closure is already claimed and mostly checks out. I would sign it after A. Calling the physics target "closed" would require B, and items 3 and 6 are the most informative. Item 3 tests whether the root does any work, and item 6 is the smallest concrete step that could fail.



