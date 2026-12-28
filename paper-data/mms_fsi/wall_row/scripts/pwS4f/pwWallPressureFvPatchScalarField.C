#include "pwWallPressureFvPatchScalarField.H"
#include "mmsFsiFields.H"
#include "addToRunTimeSelectionTable.H"
#include "volFields.H"
#include "surfaceFields.H"
namespace Foam {
void pwWallPressureFvPatchScalarField::updateCoeffs()
{
    if (updated()) return;
    if (mode_ == "momentum") { movingWallPressureFvPatchScalarField::updateCoeffs(); return; }
    if (mode_ == "zero") gradient() = 0;
    else
    {
        const scalar t = db().time().value(); const vectorField& Cf = patch().Cf(); const vectorField n(patch().nf());
        forAll(Cf, i) gradient()[i] = n[i] & mmsFsiFields::fluid(Cf[i], t).gradp;
    }
    fixedGradientFvPatchScalarField::updateCoeffs();
}
void pwWallPressureFvPatchScalarField::evaluate(const Pstream::commsTypes c)
{
    movingWallPressureFvPatchScalarField::evaluate(c);
    if (k_ == "none") return;
    const fvMesh& mesh = patch().boundaryMesh().mesh();
    const vectorField n(patch().nf()), d(patch().Cf() - patch().Cn()); const vectorField k(d - n*(n & d));
    scalarField a(size(), 0);
    if (k_ == "exact") { forAll(a, i) a[i] = k[i] & mmsFsiFields::fluid(patch().Cf()[i], db().time().value()).gradp; }
    else
    {
        // Gauss gradient of the wall cell; the wall face itself does not contribute (k is normal to it)
        const scalarField& p = this->primitiveField(); const labelList& fc = patch().faceCells();
        const surfaceScalarField& w = mesh.weights();
        forAll(a, i)
        {
            vector g = Zero;
            for (const label f : mesh.cells()[fc[i]])
            {
                if (mesh.isInternalFace(f))
                {
                    const scalar pf = w[f]*p[mesh.owner()[f]] + (1 - w[f])*p[mesh.neighbour()[f]];
                    g += (mesh.owner()[f] == fc[i] ? 1 : -1)*pf*mesh.Sf()[f];
                }
                else
                {
                    const label pi = mesh.boundaryMesh().whichPatch(f);
                    if (pi == patch().index() || !mesh.boundary()[pi].size()) continue;
                    const label l = f - mesh.boundaryMesh()[pi].start();
                    g += mesh.Sf().boundaryField()[pi][l]*db().lookupObject<volScalarField>(this->internalField().name()).boundaryField()[pi][l];
                }
            }
            a[i] = (k[i] & g)/mesh.V()[fc[i]];
        }
    }
    Field<scalar>::operator+=(a);
}
makePatchTypeField(fvPatchScalarField, pwWallPressureFvPatchScalarField);
}
