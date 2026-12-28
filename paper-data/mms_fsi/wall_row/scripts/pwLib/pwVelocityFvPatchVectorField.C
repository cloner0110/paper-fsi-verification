#include "pwVelocityFvPatchVectorField.H"
#include "mmsFsiFields.H"
#include "addToRunTimeSelectionTable.H"
#include "volFields.H"
namespace Foam {
pwVelocityFvPatchVectorField::pwVelocityFvPatchVectorField(const fvPatch& p, const DimensionedField<vector, volMesh>& iF, const dictionary& dict)
: fixedValueFvPatchVectorField(p, iF), mode_(dict.getOrDefault<word>("mode", "none"))
{ fvPatchVectorField::operator=(vectorField("value", dict, p.size())); }
void pwVelocityFvPatchVectorField::updateCoeffs()
{
    if (updated()) return;
    const scalar t = db().time().value(); const vectorField& Cf = patch().Cf(); const vectorField n(patch().nf()), Cn(patch().Cn());
    vectorField v(Cf.size()); gn_.setSize(Cf.size()); kg_.setSize(Cf.size());
    forAll(Cf, i)
    {
        const auto s = mmsFsiFields::fluid(Cf[i], t); const vector d = Cf[i] - Cn[i];
        v[i] = s.U; gn_[i] = n[i] & s.gradU; kg_[i] = (d - (d & n[i])*n[i]) & s.gradU;
    }
    fvPatchVectorField::operator==(v);
    fixedValueFvPatchVectorField::updateCoeffs();
}
tmp<vectorField> pwVelocityFvPatchVectorField::corr() const
{
    auto tc = tmp<vectorField>::New(size(), Zero); vectorField& c = tc.ref();
    if (mode_ == "none" || gn_.size() != size()) return tc;
    const scalarField& dc = patch().deltaCoeffs();
    const vectorField two(dc*(*this - patchInternalField())); const vectorField n(patch().nf());
    if (mode_ == "exact") c = two - gn_;
    else
    {
        c = dc*kg_;
        if (mode_ == "continuity") c += n*(n & (two - gn_ - c));
        else if (mode_ != "k") FatalErrorInFunction << mode_ << exit(FatalError);
    }
    return tc;
}
tmp<vectorField> pwVelocityFvPatchVectorField::snGrad() const { return patch().deltaCoeffs()*(*this - patchInternalField()) - corr(); }
tmp<vectorField> pwVelocityFvPatchVectorField::gradientBoundaryCoeffs() const { return patch().deltaCoeffs()*(*this) - corr(); }
makePatchTypeField(fvPatchVectorField, pwVelocityFvPatchVectorField);
}
