// Truncation errors of the discrete momentum terms, from the exact fields on the current mesh.
// T = discrete operator(exact point values) - exact term, for grad(p), -viscous, convection
#ifndef pwTruncation_H
#define pwTruncation_H
#include "mmsFsiFields.H"
#include "fvc.H"
#include "fixedGradientFvPatchFields.H"
namespace Foam
{
namespace pwTruncation
{
struct Terms { vectorField gp, visc, lap, conv; volVectorField Ue; volScalarField pe; volVectorField gradpe; };

// pMode of the interface-patch value: 0 exact at the face centre; 1 p_P + g*l with the exact normal gradient;
// 2 p_P (zero gradient); 3 p_P + g*l + k.grad(p) (exact gradients)
inline Terms compute(const fvMesh& mesh, const scalar t, const scalar nu, const label pMode, const boolList& sel, const word& scP, const word& scU)
{
    volVectorField Ue(IOobject("pwUe", mesh.time().timeName(), mesh, IOobject::NO_READ, IOobject::NO_WRITE, false), mesh, dimensionedVector(dimVelocity, Zero), "fixedValue");
    volScalarField pe(IOobject("pwpe", mesh.time().timeName(), mesh, IOobject::NO_READ, IOobject::NO_WRITE, false), mesh, dimensionedScalar(sqr(dimVelocity), Zero), "fixedValue");
    surfaceScalarField phi(IOobject("pwphi", mesh.time().timeName(), mesh, IOobject::NO_READ, IOobject::NO_WRITE, false), mesh, dimensionedScalar(dimVelocity*dimArea, Zero));
    const vectorField& C = mesh.C().primitiveField();
    vectorField gpe(C.size()), Uc(C.size()); tensorField gU(C.size());
    forAll(C, i)
    {
        const auto s = mmsFsiFields::fluid(C[i], t);
        Ue.primitiveFieldRef()[i] = s.U; pe.primitiveFieldRef()[i] = s.p; gpe[i] = s.gradp; Uc[i] = s.U; gU[i] = s.gradU;
    }
    forAll(mesh.Cf(), f) phi.primitiveFieldRef()[f] = mmsFsiFields::fluid(mesh.Cf()[f], t).U & mesh.Sf()[f];
    forAll(mesh.boundary(), pi)
    {
        const fvPatch& fp = mesh.boundary()[pi];
        if (fp.type() == "empty") continue;
        const vectorField& Cf = fp.Cf(); const vectorField n(fp.nf()); const vectorField Cn(fp.Cn());
        vectorField ub(Cf.size()); scalarField pb(Cf.size());
        forAll(Cf, i)
        {
            const auto s = mmsFsiFields::fluid(Cf[i], t);
            ub[i] = s.U; pb[i] = s.p;
            phi.boundaryFieldRef()[pi][i] = s.U & fp.Sf()[i];
            if (fp.name() == "interface" && pMode)
            {
                const vector d = Cf[i] - Cn[i]; const scalar l = n[i] & d; const vector k = d - l*n[i];
                pb[i] = pe[fp.faceCells()[i]] + (pMode == 2 ? 0 : l*(n[i] & s.gradp)) + (pMode == 3 ? (k & s.gradp) : 0);
            }
        }
        Ue.boundaryFieldRef()[pi] == ub; pe.boundaryFieldRef()[pi] == pb;
    }
    const dimensionedScalar nud("nu", dimViscosity, nu);
    const volVectorField gph(fvc::grad(pe, scP));
    const volTensorField gUh(fvc::grad(Ue, scU));
    Terms T{vectorField(gph.primitiveField() - gpe), vectorField(C.size(), Zero), vectorField(C.size(), Zero), vectorField(C.size(), Zero), Ue, pe, gph};
    const vectorField lap(fvc::laplacian(nud, Ue)().primitiveField());
    const vectorField tr(fvc::div(nud*dev2(Foam::T(gUh)), "div((nuEff*dev2(T(grad(U)))))")().primitiveField());
    const vectorField cv(fvc::div(phi, Ue, "div(phi,U)")().primitiveField());
    const scalar e = 1e-4;
    forAll(C, i)
    {
        if (!sel[i]) continue;
        const tensor gx = (mmsFsiFields::fluid(C[i] + vector(e, 0, 0), t).gradU - mmsFsiFields::fluid(C[i] - vector(e, 0, 0), t).gradU)/(2*e);
        const tensor gy = (mmsFsiFields::fluid(C[i] + vector(0, e, 0), t).gradU - mmsFsiFields::fluid(C[i] - vector(0, e, 0), t).gradU)/(2*e);
        const vector L = nu*(vector(gx.xx(), gx.xy(), 0) + vector(gy.yx(), gy.yy(), 0));
        T.lap[i] = L - lap[i];
        T.visc[i] = L - lap[i] - tr[i];
        T.conv[i] = cv[i] - (Uc[i] & gU[i]);
        T.visc[i].z() = 0; T.lap[i].z() = 0; T.conv[i].z() = 0; T.gp[i].z() = 0;
    }
    return T;
}
}
}
#endif
