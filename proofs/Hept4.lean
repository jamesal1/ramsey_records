import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Data.Finset.Sum
import Mathlib.Tactic

/-!
# Four copies plus three copies of a clique: `R(k+1, 2p) ≥ 4 R(k,p) + 3k - 6`

`G` is a graph with no `K_k` and no independent `(a + 1)`-set, `C` a clique of `G`.
Place copies of `G` at the positions `1, 2, 5, 6` of the 7-cycle `ℤ/7` and copies of `C` at `0, 3, 4`.
Two vertices `(s, x)`, `(t, y)` of the glued graph are adjacent when

* `s, t` are neighbours on the cycle (`t = s ± 1`) and `x = y`, or
* `s, t` are not neighbours (equal, or at distance 2 or 3) and `x y` is an edge of `G`.

(This is the heptagon pattern of B. Jang's gluing theorems; the vertex set is the one of his
"layer + side" construction with the side graph and the common part both equal to `C`.)

* `glued_cliqueFree`: for `4 ≤ k` the glued graph has no `K_(k+1)`.
* `glued_indep`: it has no independent `(2a + 2)`-set.
* `ramsey_hept`: so `R(k + 1, 2a + 2) > 4 n + 3 #C`, where `n = |V(G)|`. With `n = R(k, a+1) - 1`
  and `#C = k - 1` this is `R(k+1, 2p) ≥ 4 R(k,p) + 3k - 6` (`p = a + 1`).

Compile from a Mathlib checkout with `lake env lean Hept4.lean`.
-/

open Finset SimpleGraph

set_option linter.unusedSectionVars false

namespace HeptGlue

universe u

/-- Neighbours on the 7-cycle. -/
abbrev near (s t : Fin 7) : Prop := t = s + 1 ∨ s = t + 1

lemma near_comm {s t : Fin 7} : near s t ↔ near t s := by
  unfold near; tauto

lemma not_near_self : ∀ s : Fin 7, ¬ near s s := by decide

/-- The 7-cycle has no triangle. -/
lemma no_near_triangle : ∀ s t r : Fin 7, near s t → near t r → near s r → False := by decide

/-- Two pairs of neighbouring positions that are pairwise non-neighbouring leave no position
that is a non-neighbour of all four. -/
lemma two_pairs : ∀ s t s' t' r : Fin 7, near s t → near s' t' → ¬ near s s' → ¬ near s t' →
    ¬ near t s' → ¬ near t t' → ¬ near r s → ¬ near r t → ¬ near r s' → ¬ near r t' → False := by
  decide

/-- Positions of the four copies of `G`. -/
def posL : Fin 4 → Fin 7
  | 0 => 1
  | 1 => 2
  | 2 => 5
  | 3 => 6

/-- Positions of the three copies of `C`. -/
def posR : Fin 3 → Fin 7
  | 0 => 0
  | 1 => 3
  | 2 => 4

variable {V : Type u} [DecidableEq V] (C : Finset V)

/-- Vertices: `(i, x)` for `x` in copy `i` of `G`, and `(j, c)` for `c` in copy `j` of `C`. -/
abbrev W (V : Type u) (C : Finset V) := (Fin 4 × V) ⊕ (Fin 3 × C)

/-- Position on the 7-cycle. -/
def pos : W V C → Fin 7
  | .inl p => posL p.1
  | .inr p => posR p.1

/-- Underlying vertex of `G`. -/
def pt : W V C → V
  | .inl p => p.2
  | .inr p => p.2.1

variable (G : SimpleGraph V)

/-- The glued graph. -/
def glued : SimpleGraph (W V C) where
  Adj u w := if near (pos C u) (pos C w) then pt C u = pt C w else G.Adj (pt C u) (pt C w)
  symm := ⟨fun u w h => by
    by_cases hn : near (pos C u) (pos C w)
    · rw [if_pos hn] at h
      rw [if_pos (near_comm.1 hn)]
      exact h.symm
    · rw [if_neg hn] at h
      rw [if_neg (fun h' => hn (near_comm.1 h'))]
      exact h.symm⟩
  loopless := ⟨fun u h => by
    rw [if_neg (not_near_self _)] at h
    exact G.loopless.irrefl _ h⟩

variable {C G}

lemma glued_adj {u w : W V C} : (glued C G).Adj u w ↔
    if near (pos C u) (pos C w) then pt C u = pt C w else G.Adj (pt C u) (pt C w) := Iff.rfl

lemma adj_of_eq_pt {u w : W V C} (h : pt C u = pt C w) :
    (glued C G).Adj u w ↔ near (pos C u) (pos C w) := by
  rw [glued_adj]
  by_cases hn : near (pos C u) (pos C w)
  · rw [if_pos hn]; exact ⟨fun _ => hn, fun _ => h⟩
  · rw [if_neg hn, h]; exact ⟨fun h' => absurd h' (G.loopless.irrefl _), fun h' => absurd h' hn⟩

lemma adj_of_ne_pt {u w : W V C} (h : pt C u ≠ pt C w) :
    (glued C G).Adj u w ↔ ¬ near (pos C u) (pos C w) ∧ G.Adj (pt C u) (pt C w) := by
  rw [glued_adj]
  by_cases hn : near (pos C u) (pos C w)
  · rw [if_pos hn]; exact ⟨fun h' => absurd h' h, fun h' => absurd hn h'.1⟩
  · rw [if_neg hn]; exact ⟨fun h' => ⟨hn, h'⟩, fun h' => h'.2⟩

/-- A `G`-independent set has at most `a` vertices. -/
lemma indep_card_le {a : ℕ} (hα : Gᶜ.CliqueFree (a + 1)) (I : Finset V)
    (hI : Gᶜ.IsClique (I : Set V)) : #I ≤ a := by
  by_contra h
  obtain ⟨I', hI', hc⟩ := exists_subset_card_eq (show a + 1 ≤ #I by omega)
  exact hα I' ⟨hI.subset (by simpa using hI'), hc⟩

/-- No `K_(k+1)` in the glued graph when `G` has no `K_k` and `4 ≤ k`. -/
theorem glued_cliqueFree {k : ℕ} (hk : 4 ≤ k) (hG : G.CliqueFree k) :
    (glued C G).CliqueFree (k + 1) := by
  intro S hS
  have adjS : ∀ u ∈ S, ∀ w ∈ S, u ≠ w → (glued C G).Adj u w :=
    fun u hu w hw h => hS.isClique (mem_coe.2 hu) (mem_coe.2 hw) h
  have nearS : ∀ u ∈ S, ∀ w ∈ S, u ≠ w → pt C u = pt C w → near (pos C u) (pos C w) :=
    fun u hu w hw h he => (adj_of_eq_pt he).1 (adjS u hu w hw h)
  have farS : ∀ u ∈ S, ∀ w ∈ S, pt C u ≠ pt C w → ¬ near (pos C u) (pos C w) :=
    fun u hu w hw he => ((adj_of_ne_pt he).1 (adjS u hu w hw (fun h => he (h ▸ rfl)))).1
  set P := S.image (pt C) with hPdef
  -- the points of a clique form a clique of `G`
  have hPcl : G.IsClique (P : Set V) := by
    intro x hx y hy hxy
    rw [hPdef, coe_image] at hx hy
    obtain ⟨u, hu, rfl⟩ := hx
    obtain ⟨w, hw, rfl⟩ := hy
    exact ((adj_of_ne_pt hxy).1 (adjS u hu w hw (fun h => hxy (h ▸ rfl)))).2
  have hPk : #P ≤ k - 1 := by
    by_contra h
    obtain ⟨P', hP', hc⟩ := exists_subset_card_eq (show k ≤ #P by omega)
    exact hG P' ⟨hPcl.subset (by simpa using hP'), hc⟩
  -- each point carries at most two vertices of the clique
  set f : V → Finset (W V C) := fun x => S.filter (fun u => pt C u = x) with hfdef
  have hf2 : ∀ x, #(f x) ≤ 2 := by
    intro x
    by_contra h
    obtain ⟨u, hu, w, hw, z, hz, huw, huz, hwz⟩ := two_lt_card.1 (show 2 < #(f x) by omega)
    simp only [hfdef, mem_filter] at hu hw hz
    exact no_near_triangle _ _ _ (nearS u hu.1 w hw.1 huw (hu.2.trans hw.2.symm))
      (nearS w hw.1 z hz.1 hwz (hw.2.trans hz.2.symm))
      (nearS u hu.1 z hz.1 huz (hu.2.trans hz.2.symm))
  have hsum : #S = ∑ x ∈ P, #(f x) := card_eq_sum_card_image (pt C) S
  set D := P.filter (fun x => 2 ≤ #(f x)) with hDdef
  have hle : #S ≤ #P + #D := by
    rw [hsum]
    calc ∑ x ∈ P, #(f x) ≤ ∑ x ∈ P, (1 + if 2 ≤ #(f x) then 1 else 0) := by
          apply sum_le_sum
          intro x _
          have := hf2 x
          split_ifs <;> omega
      _ = #P + #D := by
          rw [sum_add_distrib, sum_boole, hDdef]
          simp
  have hcard := hS.card_eq
  by_cases hD : #D ≤ 1
  · omega
  · -- two doubled points: then there is no third point
    obtain ⟨x, hx, x', hx', hxx'⟩ := one_lt_card.1 (show 1 < #D by omega)
    rw [hDdef, mem_filter] at hx hx'
    obtain ⟨u1, hu1, u2, hu2, hu12⟩ := one_lt_card.1 (show 1 < #(f x) by omega)
    obtain ⟨w1, hw1, w2, hw2, hw12⟩ := one_lt_card.1 (show 1 < #(f x') by omega)
    simp only [hfdef, mem_filter] at hu1 hu2 hw1 hw2
    have hPsub : P ⊆ {x, x'} := by
      intro y hy
      rw [hPdef, mem_image] at hy
      obtain ⟨z, hz, rfl⟩ := hy
      by_contra hy'
      simp only [mem_insert, mem_singleton, not_or] at hy'
      have hpx : ∀ v ∈ S, pt C v = x → ¬ near (pos C z) (pos C v) := fun v hv hv' =>
        farS z hz v hv (by rw [hv']; exact hy'.1)
      have hpx' : ∀ v ∈ S, pt C v = x' → ¬ near (pos C z) (pos C v) := fun v hv hv' =>
        farS z hz v hv (by rw [hv']; exact hy'.2)
      have hxw : ∀ v ∈ S, pt C v = x → ∀ v' ∈ S, pt C v' = x' → ¬ near (pos C v) (pos C v') :=
        fun v hv h1 v' hv' h2 => farS v hv v' hv' (by rw [h1, h2]; exact hxx')
      exact two_pairs _ _ _ _ _ (nearS _ hu1.1 _ hu2.1 hu12 (hu1.2.trans hu2.2.symm))
        (nearS _ hw1.1 _ hw2.1 hw12 (hw1.2.trans hw2.2.symm))
        (hxw _ hu1.1 hu1.2 _ hw1.1 hw1.2) (hxw _ hu1.1 hu1.2 _ hw2.1 hw2.2)
        (hxw _ hu2.1 hu2.2 _ hw1.1 hw1.2) (hxw _ hu2.1 hu2.2 _ hw2.1 hw2.2)
        (hpx _ hu1.1 hu1.2) (hpx _ hu2.1 hu2.2) (hpx' _ hw1.1 hw1.2) (hpx' _ hw2.1 hw2.2)
    have h1 := card_le_card hPsub
    have h2 : #({x, x'} : Finset V) ≤ 2 := card_le_two
    have h3 : #D ≤ #P := card_filter_le _ _
    omega

section indep

variable [Fintype V]

lemma nLL {i i' : Fin 4} {x y : V} (h : ¬ (glued C G).Adj (.inl (i, x)) (.inl (i', y))) :
    (near (posL i) (posL i') → x ≠ y) ∧ (¬ near (posL i) (posL i') → ¬ G.Adj x y) := by
  have h' : ¬ (if near (posL i) (posL i') then x = y else G.Adj x y) := h
  exact ⟨fun hn => by rwa [if_pos hn] at h', fun hn => by rwa [if_neg hn] at h'⟩

lemma nLR {i : Fin 4} {j : Fin 3} {x : V} {c : C}
    (h : ¬ (glued C G).Adj (.inl (i, x)) (.inr (j, c))) :
    (near (posL i) (posR j) → x ≠ c.1) ∧ (¬ near (posL i) (posR j) → ¬ G.Adj x c.1) := by
  have h' : ¬ (if near (posL i) (posR j) then x = c.1 else G.Adj x c.1) := h
  exact ⟨fun hn => by rwa [if_pos hn] at h', fun hn => by rwa [if_neg hn] at h'⟩

lemma nRR {j j' : Fin 3} {c c' : C} (h : ¬ (glued C G).Adj (.inr (j, c)) (.inr (j', c'))) :
    (near (posR j) (posR j') → c.1 ≠ c'.1) ∧ (¬ near (posR j) (posR j') → ¬ G.Adj c.1 c'.1) := by
  have h' : ¬ (if near (posR j) (posR j') then c.1 = c'.1 else G.Adj c.1 c'.1) := h
  exact ⟨fun hn => by rwa [if_pos hn] at h', fun hn => by rwa [if_neg hn] at h'⟩

/-- No independent `(2a + 2)`-set in the glued graph when `G` has none of size `a + 1`. -/
theorem glued_indep {a : ℕ} (hC : G.IsClique (C : Set V)) (hα : Gᶜ.CliqueFree (a + 1)) :
    (glued C G)ᶜ.CliqueFree (2 * a + 2) := by
  intro S hS
  have nadj : ∀ u ∈ S, ∀ w ∈ S, u ≠ w → ¬ (glued C G).Adj u w := fun u hu w hw h =>
    ((compl_adj _ _ _).1 (hS.isClique (mem_coe.2 hu) (mem_coe.2 hw) h)).2
  -- the copies of `G`
  set Sp : Fin 4 → Finset V := fun i => univ.filter (fun x => (.inl (i, x) : W V C) ∈ S) with hSp
  have mSp : ∀ i x, x ∈ Sp i ↔ (.inl (i, x) : W V C) ∈ S := fun i x => by simp [hSp]
  have ll : ∀ i i' x y, x ∈ Sp i → y ∈ Sp i' → (i, x) ≠ (i', y) →
      (near (posL i) (posL i') → x ≠ y) ∧ (¬ near (posL i) (posL i') → ¬ G.Adj x y) :=
    fun i i' x y hx hy hne => nLL (nadj _ ((mSp i x).1 hx) _ ((mSp i' y).1 hy) (by simpa using hne))
  have indSp : ∀ i, ∀ x ∈ Sp i, ∀ y ∈ Sp i, x ≠ y → ¬ G.Adj x y := fun i x hx y hy hxy =>
    (ll i i x y hx hy (by simp [hxy])).2 (not_near_self _)
  set T := Sp 0 ∪ Sp 1 with hT
  set U := Sp 2 ∪ Sp 3 with hU
  set B := T ∩ U with hB
  have hTU : ∀ x ∈ T, ∀ y ∈ U, x ≠ y → ¬ G.Adj x y := by
    intro x hx y hy hxy
    rw [hT, mem_union] at hx
    rw [hU, mem_union] at hy
    rcases hx with hx | hx <;> rcases hy with hy | hy
    · exact (ll 0 2 x y hx hy (by simp)).2 (by decide)
    · exact (ll 0 3 x y hx hy (by simp)).2 (by decide)
    · exact (ll 1 2 x y hx hy (by simp)).2 (by decide)
    · exact (ll 1 3 x y hx hy (by simp)).2 (by decide)
  have key : ∀ x y, x ≠ y → G.Adj x y → (x ∈ T → y ∉ U) ∧ (x ∈ U → y ∉ T) :=
    fun x y hxy h => ⟨fun hx hy => hTU x hx y hy hxy h,
      fun hx hy => hTU y hy x hx (Ne.symm hxy) h.symm⟩
  -- `Sp i ∪ Sp i' ∪ B` is independent in `G` (one copy from each side, plus the doubled points)
  have indJ : ∀ i i', (∀ x ∈ Sp i, x ∈ T) → (∀ x ∈ Sp i', x ∈ U) →
      Gᶜ.IsClique ((Sp i ∪ Sp i' ∪ B : Finset V) : Set V) := by
    intro i i' hiT hiU
    intro x hx y hy hxy
    rw [compl_adj]
    refine ⟨hxy, fun h => ?_⟩
    simp only [coe_union, Set.mem_union, mem_coe] at hx hy
    have inTU : ∀ z, z ∈ Sp i ∨ z ∈ Sp i' ∨ z ∈ B → z ∈ T ∨ z ∈ U := by
      intro z hz
      rcases hz with hz | hz | hz
      · exact Or.inl (hiT z hz)
      · exact Or.inr (hiU z hz)
      · exact Or.inl (mem_inter.1 hz).1
    have hx' : x ∈ Sp i ∨ x ∈ Sp i' ∨ x ∈ B := by tauto
    have hy' : y ∈ Sp i ∨ y ∈ Sp i' ∨ y ∈ B := by tauto
    -- not in `U` means in `Sp i`; not in `T` means in `Sp i'`
    have notU : ∀ z, z ∈ Sp i ∨ z ∈ Sp i' ∨ z ∈ B → z ∉ U → z ∈ Sp i := by
      intro z hz hzU
      rcases hz with hz | hz | hz
      · exact hz
      · exact absurd (hiU z hz) hzU
      · exact absurd (mem_inter.1 hz).2 hzU
    have notT : ∀ z, z ∈ Sp i ∨ z ∈ Sp i' ∨ z ∈ B → z ∉ T → z ∈ Sp i' := by
      intro z hz hzT
      rcases hz with hz | hz | hz
      · exact absurd (hiT z hz) hzT
      · exact hz
      · exact absurd (mem_inter.1 hz).1 hzT
    by_cases hxT : x ∈ T
    · have hyU := (key x y hxy h).1 hxT
      have hyi := notU y hy' hyU
      have hxU := (key y x (Ne.symm hxy) h.symm).1 (hiT y hyi)
      exact indSp i x (notU x hx' hxU) y hyi hxy h
    · have hxU : x ∈ U := (inTU x hx').resolve_left hxT
      have hyT := (key x y hxy h).2 hxU
      have hyi := notT y hy' hyT
      have hxi := notT x hx' hxT
      exact indSp i' x hxi y hyi hxy h
  have sub0 : ∀ x ∈ Sp 0, x ∈ T := fun x hx => mem_union_left _ hx
  have sub1 : ∀ x ∈ Sp 1, x ∈ T := fun x hx => mem_union_right _ hx
  have sub2 : ∀ x ∈ Sp 2, x ∈ U := fun x hx => mem_union_left _ hx
  have sub3 : ∀ x ∈ Sp 3, x ∈ U := fun x hx => mem_union_right _ hx
  set J1 := Sp 0 ∪ Sp 2 ∪ B with hJ1
  set J2 := Sp 1 ∪ Sp 3 ∪ B with hJ2
  have indJ1 : Gᶜ.IsClique (J1 : Set V) := indJ 0 2 sub0 sub2
  have indJ2 : Gᶜ.IsClique (J2 : Set V) := indJ 1 3 sub1 sub3
  have cJ1 := indep_card_le hα J1 indJ1
  have cJ2 := indep_card_le hα J2 indJ2
  -- extending `J1` or `J2` by one more point
  have ext : ∀ J : Finset V, Gᶜ.IsClique (J : Set V) → ∀ p, p ∉ J → (∀ y ∈ J, ¬ G.Adj p y) →
      #J + 1 ≤ a := by
    intro J hJ p hp hpJ
    have hins : Gᶜ.IsClique ((insert p J : Finset V) : Set V) := by
      rw [coe_insert, isClique_insert]
      exact ⟨hJ, fun y hy hne => (compl_adj _ _ _).2 ⟨hne, hpJ y hy⟩⟩
    have := indep_card_le hα _ hins
    rwa [card_insert_of_notMem hp] at this
  have ext1 : ∀ p, p ∉ Sp 0 → p ∉ Sp 2 → p ∉ Sp 3 → (∀ y ∈ Sp 0, ¬ G.Adj p y) →
      (∀ y ∈ Sp 2, ¬ G.Adj p y) → (∀ y ∈ Sp 3, ¬ G.Adj p y) → #J1 + 1 ≤ a := by
    intro p h0 h2 h3 a0 a2 a3
    refine ext J1 indJ1 p ?_ ?_
    · simp only [hJ1, hB, hT, hU, mem_union, mem_inter]; tauto
    · intro y hy
      simp only [hJ1, hB, hT, hU, mem_union, mem_inter] at hy
      rcases hy with (hy | hy) | ⟨_, hy | hy⟩
      · exact a0 y hy
      · exact a2 y hy
      · exact a2 y hy
      · exact a3 y hy
  have ext2 : ∀ p, p ∉ Sp 0 → p ∉ Sp 1 → p ∉ Sp 3 → (∀ y ∈ Sp 0, ¬ G.Adj p y) →
      (∀ y ∈ Sp 1, ¬ G.Adj p y) → (∀ y ∈ Sp 3, ¬ G.Adj p y) → #J2 + 1 ≤ a := by
    intro p h0 h1 h3 a0 a1 a3
    refine ext J2 indJ2 p ?_ ?_
    · simp only [hJ2, hB, hT, hU, mem_union, mem_inter]; tauto
    · intro y hy
      simp only [hJ2, hB, hT, hU, mem_union, mem_inter] at hy
      rcases hy with (hy | hy) | ⟨hy | hy, _⟩
      · exact a1 y hy
      · exact a3 y hy
      · exact a0 y hy
      · exact a1 y hy
  -- the copies of `G` contribute at most `#J1 + #J2`
  have hL : #S.toLeft ≤ #(Sp 0) + #(Sp 1) + #(Sp 2) + #(Sp 3) := by
    have hsub : S.toLeft ⊆ ((Sp 0).image (fun x => ((0 : Fin 4), x)) ∪
        (Sp 1).image (fun x => ((1 : Fin 4), x))) ∪ ((Sp 2).image (fun x => ((2 : Fin 4), x)) ∪
        (Sp 3).image (fun x => ((3 : Fin 4), x))) := by
      rintro ⟨i, x⟩ h
      rw [mem_toLeft] at h
      fin_cases i <;> simpa [mSp] using h
    have e0 := card_le_card hsub
    have e1 := card_union_le ((Sp 0).image (fun x => ((0 : Fin 4), x)) ∪
        (Sp 1).image (fun x => ((1 : Fin 4), x))) ((Sp 2).image (fun x => ((2 : Fin 4), x)) ∪
        (Sp 3).image (fun x => ((3 : Fin 4), x)))
    have e2 := card_union_le ((Sp 0).image (fun x => ((0 : Fin 4), x)))
        ((Sp 1).image (fun x => ((1 : Fin 4), x)))
    have e3 := card_union_le ((Sp 2).image (fun x => ((2 : Fin 4), x)))
        ((Sp 3).image (fun x => ((3 : Fin 4), x)))
    have f0 := card_image_le (s := Sp 0) (f := fun x => ((0 : Fin 4), x))
    have f1 := card_image_le (s := Sp 1) (f := fun x => ((1 : Fin 4), x))
    have f2 := card_image_le (s := Sp 2) (f := fun x => ((2 : Fin 4), x))
    have f3 := card_image_le (s := Sp 3) (f := fun x => ((3 : Fin 4), x))
    omega
  have d01 : Disjoint (Sp 0) (Sp 1) := Finset.disjoint_left.2 fun x h0 h1 =>
    (ll 0 1 x x h0 h1 (by simp)).1 (by decide) rfl
  have d23 : Disjoint (Sp 2) (Sp 3) := Finset.disjoint_left.2 fun x h2 h3 =>
    (ll 2 3 x x h2 h3 (by simp)).1 (by decide) rfl
  have cT : #T = #(Sp 0) + #(Sp 1) := card_union_of_disjoint d01
  have cU : #U = #(Sp 2) + #(Sp 3) := card_union_of_disjoint d23
  have cTU := card_union_add_card_inter T U
  have cJ := card_union_add_card_inter J1 J2
  have sU : T ∪ U ⊆ J1 ∪ J2 := by
    intro x hx
    simp only [hJ1, hJ2, hB, hT, hU, mem_union, mem_inter] at hx ⊢
    tauto
  have sI : B ⊆ J1 ∩ J2 := by
    intro x hx
    simp only [hJ1, hJ2, mem_union, mem_inter]
    exact ⟨Or.inr hx, Or.inr hx⟩
  have hLJ : #S.toLeft ≤ #J1 + #J2 := by
    have := card_le_card sU
    have := card_le_card sI
    rw [← hB] at cTU
    omega
  -- the copies of `C`
  set R := S.toRight with hRdef
  have mR : ∀ j (c : C), (j, c) ∈ R ↔ (.inr (j, c) : W V C) ∈ S := fun j c => by simp [hRdef]
  have lr : ∀ j (c : C) i x, (j, c) ∈ R → x ∈ Sp i →
      (near (posL i) (posR j) → x ≠ c.1) ∧ (¬ near (posL i) (posR j) → ¬ G.Adj c.1 x) := by
    intro j c i x hc hx
    have h := nLR (nadj _ ((mSp i x).1 hx) _ ((mR j c).1 hc) (by simp))
    exact ⟨h.1, fun hn h' => h.2 hn h'.symm⟩
  have rr : ∀ j (c : C) j' (c' : C), (j, c) ∈ R → (j', c') ∈ R → (j, c) ≠ (j', c') →
      (near (posR j) (posR j') → c.1 ≠ c'.1) ∧ (¬ near (posR j) (posR j') → c.1 = c'.1) := by
    intro j c j' c' hc hc' hne
    have h := nRR (nadj _ ((mR j c).1 hc) _ ((mR j' c').1 hc') (by simpa using hne))
    refine ⟨h.1, fun hn => ?_⟩
    by_contra he
    exact h.2 hn (hC c.2 c'.2 he)
  -- at most one copy of `C` per position
  have diag : ∀ j (c c' : C), (j, c) ∈ R → (j, c') ∈ R → c = c' := by
    intro j c c' hc hc'
    by_contra hne
    have := (rr j c j c' hc hc' (by simpa using hne)).2 (not_near_self _)
    exact hne (Subtype.ext this)
  have hR2 : #R ≤ 2 := by
    have hinj : Set.InjOn Prod.fst (R : Set (Fin 3 × C)) := by
      rintro ⟨j, c⟩ hc ⟨j', c'⟩ hc' (hjj : j = j')
      subst hjj
      rw [diag j c c' hc hc']
    rw [← card_image_of_injOn hinj]
    by_contra h3
    have huniv : R.image Prod.fst = univ :=
      eq_univ_of_card _ (le_antisymm (card_le_univ _) (by simp at h3 ⊢; omega))
    have m : ∀ j : Fin 3, ∃ c : C, (j, c) ∈ R := by
      intro j
      have : j ∈ R.image Prod.fst := by rw [huniv]; exact mem_univ j
      obtain ⟨⟨j', c⟩, hc, rfl⟩ := mem_image.1 this
      exact ⟨c, hc⟩
    obtain ⟨c0, h0⟩ := m 0
    obtain ⟨c1, h1⟩ := m 1
    obtain ⟨c2, h2⟩ := m 2
    have e01 := (rr 0 c0 1 c1 h0 h1 (by simp)).2 (by decide)
    have e02 := (rr 0 c0 2 c2 h0 h2 (by simp)).2 (by decide)
    have n12 := (rr 1 c1 2 c2 h1 h2 (by simp)).1 (by decide)
    exact n12 (e01.symm.trans e02)
  -- two copies of `C` in S: one of `J1`, `J2` is not a largest independent set
  have pair : 2 ≤ #R → #J1 + 1 ≤ a ∨ #J2 + 1 ≤ a := by
    intro h2
    obtain ⟨⟨j, c⟩, hc, ⟨j', c'⟩, hc', hne⟩ := one_lt_card.1 (show 1 < #R by omega)
    have hjj : j ≠ j' := fun h => by subst h; exact hne (by rw [diag j c c' hc hc'])
    -- the three possible pairs of positions, in increasing order
    have main : ∀ j (c : C) j' (c' : C), (j, c) ∈ R → (j', c') ∈ R → j < j' →
        #J1 + 1 ≤ a ∨ #J2 + 1 ≤ a := by
      intro j c j' c' hc hc' hlt
      have hne' : (j, c) ≠ (j', c') := fun h => (ne_of_lt hlt) (congrArg Prod.fst h)
      fin_cases j <;> fin_cases j'
      all_goals (try exact absurd hlt (by decide))
      · -- positions 0 and 3: the same point `p`, which extends `J2`
        have e := (rr 0 c 1 c' hc hc' hne').2 (by decide)
        right
        refine ext2 c.1 (fun h => (lr 0 c 0 _ hc h).1 (by decide) rfl)
          (fun h => (lr 1 c' 1 _ hc' h).1 (by decide) e)
          (fun h => (lr 0 c 3 _ hc h).1 (by decide) rfl)
          (fun y hy h => (lr 1 c' 0 y hc' hy).2 (by decide) (e ▸ h))
          (fun y hy h => (lr 0 c 1 y hc hy).2 (by decide) h)
          (fun y hy h => (lr 1 c' 3 y hc' hy).2 (by decide) (e ▸ h))
      · -- positions 0 and 4: the same point `p`, which extends `J1`
        have e := (rr 0 c 2 c' hc hc' hne').2 (by decide)
        left
        refine ext1 c.1 (fun h => (lr 0 c 0 _ hc h).1 (by decide) rfl)
          (fun h => (lr 2 c' 2 _ hc' h).1 (by decide) e)
          (fun h => (lr 0 c 3 _ hc h).1 (by decide) rfl)
          (fun y hy h => (lr 2 c' 0 y hc' hy).2 (by decide) (e ▸ h))
          (fun y hy h => (lr 0 c 2 y hc hy).2 (by decide) h)
          (fun y hy h => (lr 2 c' 3 y hc' hy).2 (by decide) (e ▸ h))
      · -- positions 3 and 4: two adjacent points `c`, `c'`
        have hcc : c.1 ≠ c'.1 := (rr 1 c 2 c' hc hc' hne').1 (by decide)
        have hadj : G.Adj c.1 c'.1 := hC c.2 c'.2 hcc
        have a0 : ∀ y ∈ Sp 0, ¬ G.Adj c.1 y := fun y hy => (lr 1 c 0 y hc hy).2 (by decide)
        have a2 : ∀ y ∈ Sp 2, ¬ G.Adj c.1 y := fun y hy => (lr 1 c 2 y hc hy).2 (by decide)
        have a3 : ∀ y ∈ Sp 3, ¬ G.Adj c.1 y := fun y hy => (lr 1 c 3 y hc hy).2 (by decide)
        have b0 : ∀ y ∈ Sp 0, ¬ G.Adj c'.1 y := fun y hy => (lr 2 c' 0 y hc' hy).2 (by decide)
        have b1 : ∀ y ∈ Sp 1, ¬ G.Adj c'.1 y := fun y hy => (lr 2 c' 1 y hc' hy).2 (by decide)
        have b3 : ∀ y ∈ Sp 3, ¬ G.Adj c'.1 y := fun y hy => (lr 2 c' 3 y hc' hy).2 (by decide)
        by_cases h1 : c.1 ∉ Sp 0 ∧ c.1 ∉ Sp 2 ∧ c.1 ∉ Sp 3
        · exact Or.inl (ext1 c.1 h1.1 h1.2.1 h1.2.2 a0 a2 a3)
        by_cases h2 : c'.1 ∉ Sp 0 ∧ c'.1 ∉ Sp 1 ∧ c'.1 ∉ Sp 3
        · exact Or.inr (ext2 c'.1 h2.1 h2.2.1 h2.2.2 b0 b1 b3)
        exfalso
        -- `c` lies in copy 2 of `G` and `c'` in copy 1: they would be non-adjacent
        have hc2 : c.1 ∈ Sp 2 := by
          by_contra h
          have : c.1 ∈ Sp 0 ∨ c.1 ∈ Sp 3 := by tauto
          rcases this with h' | h'
          · exact b0 _ h' hadj.symm
          · exact b3 _ h' hadj.symm
        have hc1 : c'.1 ∈ Sp 1 := by
          by_contra h
          have : c'.1 ∈ Sp 0 ∨ c'.1 ∈ Sp 3 := by tauto
          rcases this with h' | h'
          · exact a0 _ h' hadj
          · exact a3 _ h' hadj
        exact hTU c'.1 (sub1 _ hc1) c.1 (sub2 _ hc2) (Ne.symm hcc) hadj.symm
    rcases lt_or_gt_of_ne hjj with h | h
    · exact main j c j' c' hc hc' h
    · exact main j' c' j c hc' hc h
  have hcard := hS.card_eq
  have hsplit := card_toLeft_add_card_toRight (u := S)
  rw [← hRdef] at hsplit
  by_cases h2 : 2 ≤ #R
  · rcases pair h2 with h | h <;> omega
  · omega

end indep

/-- `R(p, q) ≤ m + 1`: a graph with no `K_p` and no independent `q`-set has at most `m` vertices. -/
def RamseyLe (p q m : ℕ) : Prop :=
  ∀ (X : Type u) [Fintype X] (H : SimpleGraph X),
    H.CliqueFree p → Hᶜ.CliqueFree q → Fintype.card X ≤ m

lemma card_W [Fintype V] : Fintype.card (W V C) = 4 * Fintype.card V + 3 * #C := by
  simp [W, Fintype.card_sum, Fintype.card_prod]

/-- The bound: a graph on `n ≥ 1` vertices with no `K_k` (`4 ≤ k`), no independent `(a+1)`-set and a
clique `C` gives `R(k + 1, 2a + 2) > 4n + 3 #C`. -/
theorem ramsey_hept [Fintype V] {k a : ℕ} (hk : 4 ≤ k) (hn : 0 < Fintype.card V)
    (hG : G.CliqueFree k) (hα : Gᶜ.CliqueFree (a + 1)) (hC : G.IsClique (C : Set V)) :
    ¬ RamseyLe.{u} (k + 1) (2 * a + 2) (4 * Fintype.card V + 3 * #C - 1) := by
  intro h
  have := h (W V C) (glued C G) (glued_cliqueFree hk hG) (glued_indep hC hα)
  rw [card_W] at this
  omega

end HeptGlue
