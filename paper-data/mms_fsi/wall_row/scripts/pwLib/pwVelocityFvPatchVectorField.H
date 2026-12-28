/* Exact velocity at the face centre, with a choice of wall-normal derivative:
   none        dc*(Ub - UP)                              (two-point, no correction)
   k           dc*(Ub - UP - k.gradU_exact)              (non-orthogonal correction)
   continuity  as k, with the exact normal component n.gradU.n (what continuity gives from the wall velocity)
   exact       the exact derivative
   The part that is not dc*(Ub - UP) is explicit. */
#ifndef pwVelocity_H
#define pwVelocity_H
#include "fixedValueFvPatchFields.H"
namespace Foam {
class pwVelocityFvPatchVectorField : public fixedValueFvPatchVectorField
{
    word mode_; mutable vectorField gn_, kg_;
    tmp<vectorField> corr() const;
public:
    TypeName("pwVelocity");
    pwVelocityFvPatchVectorField(const fvPatch& p, const DimensionedField<vector, volMesh>& iF) : fixedValueFvPatchVectorField(p, iF), mode_("none") {}
    pwVelocityFvPatchVectorField(const fvPatch& p, const DimensionedField<vector, volMesh>& iF, const dictionary& dict);
    pwVelocityFvPatchVectorField(const pwVelocityFvPatchVectorField& q, const fvPatch& p, const DimensionedField<vector, volMesh>& iF, const fvPatchFieldMapper& m)
    : fixedValueFvPatchVectorField(q, p, iF, m), mode_(q.mode_), gn_(q.gn_), kg_(q.kg_) {}
    pwVelocityFvPatchVectorField(const pwVelocityFvPatchVectorField& q) : fixedValueFvPatchVectorField(q), mode_(q.mode_), gn_(q.gn_), kg_(q.kg_) {}
    pwVelocityFvPatchVectorField(const pwVelocityFvPatchVectorField& q, const DimensionedField<vector, volMesh>& iF)
    : fixedValueFvPatchVectorField(q, iF), mode_(q.mode_), gn_(q.gn_), kg_(q.kg_) {}
    virtual tmp<fvPatchField<vector>> clone() const { return tmp<fvPatchField<vector>>(new pwVelocityFvPatchVectorField(*this)); }
    virtual tmp<fvPatchField<vector>> clone(const DimensionedField<vector, volMesh>& iF) const { return tmp<fvPatchField<vector>>(new pwVelocityFvPatchVectorField(*this, iF)); }
    virtual void updateCoeffs();
    virtual tmp<vectorField> snGrad() const;
    virtual tmp<vectorField> gradientBoundaryCoeffs() const;
    virtual void write(Ostream& os) const { fvPatchVectorField::write(os); os.writeEntry("mode", mode_); writeEntry("value", os); }
};
}
#endif
