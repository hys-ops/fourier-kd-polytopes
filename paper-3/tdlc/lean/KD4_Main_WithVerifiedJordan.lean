import KD4_Main_CorrectedAllC1
import KD4_AtlasJordanAdapter

namespace KD3
open MeasureTheory Filter Set ContinuousLinearMap InnerProductSpace
open scoped Topology ENNReal InnerProductSpace
noncomputable section
set_option maxHeartbeats 7000000
set_option linter.unusedSectionVars false
set_option linter.style.haveILetI false

variable {G I A : Type} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [T2Space G]
  [LocallyCompactSpace G] [TotallyDisconnectedSpace G] [SecondCountableTopology G]
  [MeasurableSpace G] [BorelSpace G] [MeasurableMul G]
  [NormedRing A] [NormedAlgebra ℂ A]
variable (μ : Measure G) [μ.IsHaarMeasure] [μ.OuterRegular] [μ.InnerRegularCompactLTTop]

/-- Corrected original Branch 4 theorem with the published Atlas proof of
Jordan now checked directly, not left among the explicit citation inputs. -/
theorem paper_original_TDLC_central_KD_main_with_verified_Jordan
    (basis : HilbertBasis I ℂ (Lp ℂ 2 μ))
    (hNonDiscrete : ¬ DiscreteTopology G)
    (hNonCompact : ¬ CompactSpace G) (hNonAb : ¬ ∀ x y : G, Commute x y)
    (hReid : PaperAppendixAOriginalReidObliquity)
    (hKhukhro : PaperOriginalKhukhroAutomorphismBound)
    (hSah : PaperAppendixAOriginalSahSchreier)
    (hTT : ∀ Q : PaperReflectedOriginalProjection μ (⊤ : Subgroup G),
      ∃ F : PaperActualHaarFourierAlgebra μ Q.op A, Continuous (Function.uncurry F.coeff) ∧
        Function.Surjective (Function.uncurry F.coeff) ∧
        PaperTakesakiTatsuumaClosedSubgroupForward F)
    (hUshakov : ∀ (J : OpenSubgroup G) (K : OpenSubgroup J),
      PaperC2OriginalCompactlyGeneratedOpen K →
        (∀ x : K, paperC2OriginalBoundedConjugacyIn x (⊤ : Subgroup K)) →
        PaperC2OriginalUshakovConclusion K) :
    (PaperReflectedHasOriginalInfiniteExtreme μ basis ↔ PaperOriginalNonscalarCentre μ) ∧
    ((¬ PaperOriginalNonscalarCentre μ) → ∀ ρ : Lp ℂ 2 μ →L[ℂ] Lp ℂ 2 μ,
      (PaperClosedKDState μ (⊤ : Subgroup G) basis ρ ∧
        ∀ Y Z (t : ℝ), 0 < t → t < 1 →
          PaperClosedKDState μ (⊤ : Subgroup G) basis Y →
          PaperClosedKDState μ (⊤ : Subgroup G) basis Z →
          (t : ℂ) • Y + (((1 - t) : ℝ) : ℂ) • Z = ρ → Y = ρ ∧ Z = ρ) ↔
      ∃ u : Lp ℂ 2 μ, ‖u‖ = 1 ∧ ρ = rankOne ℂ u u) := by
  exact paper_original_TDLC_central_KD_main_reusing_compact_discrete_and_all_compact_normal_quotients
    μ basis hNonDiscrete hNonCompact hNonAb
    paper_appendixA_original_jordan_degree_from_atlas hReid hKhukhro hSah hTT hUshakov

end
end KD3
#print axioms KD3.paper_original_TDLC_central_KD_main_with_verified_Jordan
