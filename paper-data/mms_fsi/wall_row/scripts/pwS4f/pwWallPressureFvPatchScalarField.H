/* movingWallPressure (so that pimpleFluid compensates the wall flux) with a choice of gradient and of the tangential term:
   gradient  exact | zero | momentum;  kTerm none | discrete | exact : pb = pP + g/dc + k.grad(p), snGrad stays g */
#ifndef pwWallPressure_H
#define pwWallPressure_H
#include "movingWallPressureFvPatchScalarField.H"
namespace Foam {
class pwWallPressureFvPatchScalarField : public movingWallPressureFvPatchScalarField
{
    word mode_, k_;
public:
    TypeName("pwWallPressure");
    pwWallPressureFvPatchScalarField(const fvPatch& p, const DimensionedField<scalar, volMesh>& iF) : movingWallPressureFvPatchScalarField(p, iF), mode_("exact"), k_("none") {}
    pwWallPressureFvPatchScalarField(const fvPatch& p, const DimensionedField<scalar, volMesh>& iF, const dictionary& dict)
    : movingWallPressureFvPatchScalarField(p, iF, dict), mode_(dict.getOrDefault<word>("mode", "exact")), k_(dict.getOrDefault<word>("kTerm", "none")) {}
    pwWallPressureFvPatchScalarField(const pwWallPressureFvPatchScalarField& q, const fvPatch& p, const DimensionedField<scalar, volMesh>& iF, const fvPatchFieldMapper& m)
    : movingWallPressureFvPatchScalarField(q, p, iF, m), mode_(q.mode_), k_(q.k_) {}
    pwWallPressureFvPatchScalarField(const pwWallPressureFvPatchScalarField& q) : movingWallPressureFvPatchScalarField(q), mode_(q.mode_), k_(q.k_) {}
    pwWallPressureFvPatchScalarField(const pwWallPressureFvPatchScalarField& q, const DimensionedField<scalar, volMesh>& iF)
    : movingWallPressureFvPatchScalarField(q, iF), mode_(q.mode_), k_(q.k_) {}
    virtual tmp<fvPatchField<scalar>> clone() const { return tmp<fvPatchField<scalar>>(new pwWallPressureFvPatchScalarField(*this)); }
    virtual tmp<fvPatchField<scalar>> clone(const DimensionedField<scalar, volMesh>& iF) const { return tmp<fvPatchField<scalar>>(new pwWallPressureFvPatchScalarField(*this, iF)); }
    virtual void updateCoeffs();
    virtual void evaluate(const Pstream::commsTypes);
    virtual void write(Ostream& os) const { movingWallPressureFvPatchScalarField::write(os); os.writeEntry("mode", mode_); os.writeEntry("kTerm", k_); }
};
}
#endif
