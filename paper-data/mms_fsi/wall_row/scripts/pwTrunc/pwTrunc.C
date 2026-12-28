// Per-term truncation errors of the exact solution on the case mesh at time -t (writes <pMode>.dat: C V Tgp Tlap Tvisc Tconv;
// face.dat: first interior faces next to the interface row: interpolation and pressure-smoothing defects)
#include "pwTruncation.H"
#include "fvCFD.H"
int main(int argc, char *argv[])
{
    argList::addOption("t", "time"); argList::addOption("gradP", "scheme key");
    #include "setRootCase.H"
    #include "createTime.H"
    #include "createMesh.H"
    const scalar t = args.getOrDefault<scalar>("t", 0.4);
    const word gp = args.getOrDefault<word>("gradP", "grad(p)");
    boolList sel(mesh.nCells(), true);
    const label nx = mesh.boundaryMesh()["interface"].size(), nc = mesh.nCells();
    for (label pm = 0; pm < 4; ++pm)
    {
        const auto T = pwTruncation::compute(mesh, t, 0.01, pm, sel, gp, "grad(U)");
        OFstream os("trunc_" + Foam::name(pm) + ".dat"); os.precision(12);
        forAll(sel, i) os << mesh.C()[i].x() << ' ' << mesh.C()[i].y() << ' ' << mesh.V()[i] << ' ' << T.gp[i].x() << ' ' << T.gp[i].y()
            << ' ' << T.lap[i].x() << ' ' << T.lap[i].y() << ' ' << T.visc[i].x() << ' ' << T.visc[i].y() << ' ' << T.conv[i].x() << ' ' << T.conv[i].y() << nl;
        const surfaceVectorField Uf(fvc::interpolate(T.Ue)); const surfaceVectorField gf(fvc::interpolate(T.gradpe)); const surfaceScalarField sn(fvc::snGrad(T.pe));
        OFstream of("face_" + Foam::name(pm) + ".dat"); of.precision(12);
        forAll(Uf, f)
        {
            const label o = mesh.owner()[f], n = mesh.neighbour()[f];
            if (n - o != nx) continue;
            const vector nf = mesh.Sf()[f]/mesh.magSf()[f];
            of << (nc - n - 1)/nx << ' ' << mesh.Cf()[f].x() << ' ' << (nf & (Uf[f] - mmsFsiFields::fluid(mesh.Cf()[f], t).U)) << ' ' << ((nf & gf[f]) - sn[f]) << nl;
        }
    }
    return 0;
}
