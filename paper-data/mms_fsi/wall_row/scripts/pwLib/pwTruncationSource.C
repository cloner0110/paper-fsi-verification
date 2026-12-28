#include "pwTruncationSource.H"
#include "pwTruncation.H"
#include "fvMatrices.H"
#include "addToRunTimeSelectionTable.H"
namespace Foam { namespace fv {
defineTypeNameAndDebug(pwTruncationSource, 0);
addToRunTimeSelectionTable(option, pwTruncationSource, dictionary);
}}
Foam::fv::pwTruncationSource::pwTruncationSource(const word& name, const word& modelType, const dictionary& dict, const fvMesh& mesh)
: fv::option(name, modelType, dict, mesh),
  terms_(coeffs_.get<wordList>("terms")), nRows_(coeffs_.getOrDefault<label>("nRows", 1)),
  pMode_(coeffs_.getOrDefault<label>("pMode", 1)), nu_(coeffs_.getOrDefault<scalar>("nu", 0.01)),
  scP_(coeffs_.getOrDefault<word>("gradP", "grad(p)")), scU_(coeffs_.getOrDefault<word>("gradU", "grad(U)")),
  cachedIndex_(-1)
{
    coeffs_.readEntry("fields", fieldNames_); fv::option::resetApplied();
    rowLen_ = mesh.boundaryMesh()["interface"].size(); nCells_ = mesh.nCells();
}
void Foam::fv::pwTruncationSource::addSup(fvMatrix<vector>& eqn, const label)
{
    if (cachedIndex_ != mesh_.time().timeIndex()) // the mesh is moved before the momentum equation, once per step
    {
        cachedIndex_ = mesh_.time().timeIndex();
        boolList sel(nCells_, false);
        for (label i = nCells_ - nRows_*rowLen_; i < nCells_; ++i) sel[i] = true;
        const auto T = pwTruncation::compute(mesh_, mesh_.time().value(), nu_, pMode_, sel, scP_, scU_);
        S_.setSize(nCells_); S_ = Zero;
        forAll(S_, i)
        {
            if (!sel[i]) continue;
            for (const word& w : terms_)
            {
                if (w == "gradp") S_[i] += T.gp[i];
                else if (w == "visc") S_[i] += T.visc[i];
                else if (w == "conv") S_[i] += T.conv[i];
                else FatalErrorInFunction << w << exit(FatalError);
            }
        }
    }
    DimensionedField<vector, volMesh> S(IOobject("pwT", mesh_.time().timeName(), mesh_), mesh_, dimensioned<vector>(eqn.dimensions()/dimVolume, Zero));
    S.field() = S_;
    eqn += S;
}
