/* Algebraic mesh motion y = Y*top(x, t): shape "flat": top = 1 + 0.1 r(t)(1 + 0.5 sin(wt)) (moving, orthogonal);
   "tilt": top = channel height h(x, t) of the exact solution (vertical lines stay vertical). */
#ifndef pwDynamicFvMesh_H
#define pwDynamicFvMesh_H
#include "dynamicFvMesh.H"
namespace Foam {
class pwDynamicFvMesh : public dynamicFvMesh
{
    pointField points0_; word shape_;
public:
    TypeName("pwDynamicFvMesh");
    explicit pwDynamicFvMesh(const IOobject& io);
    virtual bool update();
};
}
#endif
