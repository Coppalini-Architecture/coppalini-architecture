import proofs.SutureActualMinor011c

/-!
# 011c / SD.5 — triangular determinant carrier

The point-value calculation is reduced to an explicit triangular witness. The
diagonal pivot product is kernel-checked here; a future concrete `LDUWitness`
supplies the entrywise factorization of the actual SD.4 matrix at Pi_star.
-/

set_option autoImplicit false

namespace SutureLDU011c

open SutureActualMinor011c

noncomputable section

def pivotProduct : ℚ :=
  8 * 4 * 4 * 4 * (75 / 8) * (-25 / 12) * (-25 / 4) * (2 / 5) *
  (-1) * (2 / 5) * (-4) * (2 / 25) * (-48 / 5) * (-3 / 4) * (-33) * (-16 / 33)

theorem pivotProduct_value : pivotProduct = 368640 := by norm_num [pivotProduct]

structure LDUWitness (A : Matrix (Fin 16) (Fin 16) ℝ) where
  lower : Matrix (Fin 16) (Fin 16) ℝ
  upper : Matrix (Fin 16) (Fin 16) ℝ
  factor : A = lower * upper
  lowerDeterminant : lower.det = 1
  upperDeterminant : upper.det = (pivotProduct : ℝ)

theorem determinant_of_LDU {A : Matrix (Fin 16) (Fin 16) ℝ}
    (W : LDUWitness A) : A.det = (pivotProduct : ℝ) := by
  rw [W.factor, Matrix.det_mul]
  rw [W.lowerDeterminant, W.upperDeterminant]
  ring

theorem determinant_of_LDU_value {A : Matrix (Fin 16) (Fin 16) ℝ}
    (W : LDUWitness A) : A.det = 368640 := by
  rw [determinant_of_LDU W, pivotProduct_value]
  norm_num

/-!
The final finite object is `LDUWitness (actualMinorMatrix piStar)`.  Its
entries are rational and its factor equation is the remaining bounded proof
task; no smooth, physical, or root-origin premise is introduced here.
-/

#print axioms pivotProduct_value
#print axioms determinant_of_LDU
#print axioms determinant_of_LDU_value

end
end SutureLDU011c
