/* Adds +T (the truncation error of the selected momentum terms, from the exact fields) in the first nRows cell rows at
   the interface, so that these terms act as if they were exact there (diagnostic: which term makes the pressure error). */
#ifndef pwTruncationSource_H
#define pwTruncationSource_H
#include "fvOption.H"
#include "volFields.H"
namespace Foam { namespace fv {
class pwTruncationSource : public fv::option
{
    wordList terms_; label nRows_; label pMode_; scalar nu_; word scP_, scU_; label rowLen_; label nCells_;
    mutable label cachedIndex_; mutable vectorField S_;
public:
    TypeName("pwTruncationSource");
    pwTruncationSource(const word& name, const word& modelType, const dictionary& dict, const fvMesh& mesh);
    virtual void addSup(fvMatrix<vector>& eqn, const label);
    virtual bool read(const dictionary& dict) { return fv::option::read(dict); }
};
}}
#endif
