#include "pwDynamicFvMesh.H"
#include "mmsFsiFields.H"
#include "volFields.H"
#include "addToRunTimeSelectionTable.H"
#include "mathematicalConstants.H"
namespace Foam {
defineTypeNameAndDebug(pwDynamicFvMesh, 0);
addToRunTimeSelectionTable(dynamicFvMesh, pwDynamicFvMesh, IOobject);
}
Foam::pwDynamicFvMesh::pwDynamicFvMesh(const IOobject& io)
: dynamicFvMesh(io), points0_(points())
{
    IOdictionary d(IOobject("dynamicMeshDict", time().constant(), *this, IOobject::MUST_READ, IOobject::NO_WRITE, false));
    shape_ = d.get<word>("shape");
}
bool Foam::pwDynamicFvMesh::update()
{
    const scalar t = time().value(), w = constant::mathematical::twoPi;
    pointField p(points0_);
    forAll(p, i)
    {
        if (shape_ == "mat")
        {
            double x[2], tr[2], n[2]; mmsFsi::interface(p[i].x(), t, x, tr, n); const scalar s = p[i].y();
            p[i] = point(p[i].x() + s*(x[0] - p[i].x()), s*x[1], p[i].z()); continue;
        }
        double h[1];
        if (shape_ == "tilt") mmsFsi::channelHeight(p[i].x(), t, h);
        else h[0] = 1 + 0.1*pow4(Foam::sin(0.5*w*t))*(1 + 0.5*Foam::sin(w*t));
        p[i].y() *= h[0];
    }
    fvMesh::movePoints(p);
    volVectorField* Up = getObjectPtr<volVectorField>("U"); if (Up) Up->correctBoundaryConditions();
    return true;
}
