#!/bin/bash
# fsi.sh <series> <aitken|robin> <n> <dt> <np> <hrs:mm:ss> <corr yes|no> [extra makeCase args] : coupled MMS, standard settings (as fsi.sh of mms_standard, series V)
R=<work directory>/pwall; S=$1; CPL=$2; N=$3; DT=$4; NP=$5; H=$6; K=$7; shift 7; d=$R/runs/$S/n${N}_dt$DT; [ -e $d/DONE ] && exit 0; rm -rf $d
X="fluxConsistentPatches (outlet); residualControl { U { tolerance 1e-5; relTol 0; } p { tolerance 1e-5; relTol 0; } }"
IP=""; [ $CPL = aitken ] && IP="--interfaceP movingWallPressure"; FX=""; ST=0
if [ $DT = 0.000625 ]; then ST=1e-12; [ $CPL = aitken ] && [ $N -ge 64 ] && FX="outerCorrAbsoluteTolerance 1e-10;"; fi
W=$(python3 -c "d=$DT;print(0.2 if abs(round(0.1/d)*d-0.1)>1e-12 else 0.1)")
python3 $R/mms_fsi/case/makeCase.py $d --coupling $CPL --variant sin4 --nx $N --dt $DT --end 0.4 --writeInterval $W --np $NP --env $R/env-fix2.sh --pimpleExtra "$X" \
 --nOuter 100 --ddtCorr yes --solidSurfGrad --solidSnesAtol 1e-13 --fsiExtra "requireAllResidualMeasures yes; $FX" --nOuterCorr 1000 --outerTol 1e-6 --robinPTol 1e-6 --robinFTol 1e-5 \
 --diffusivity "quadratic inverseFaceDistance (interface)" $IP "$@" > /dev/null || exit 1
sed -i "s/nCorrectors         4/nCorrectors         2/" $d/system/fluid/fvSolution; [ $ST = 0 ] || sed -i 's/snes_stol "0"/snes_stol "'$ST'"/' $d/system/solid/fvSolution
[ $K = yes ] && sed -i 's/type \(movingWallPressure\|elasticWallPressure\);/type \1; nonOrthogonalCorrection yes;/' $d/0/fluid/p
case $K in yes2) V="twoPointNormalGradient yes; faceSurfaceGradient yes;";; yesF) V="faceSurfaceGradient yes;";; esac; [ -n "$V" ] && sed -i "s/type \(newMovingWallVelocity\|elasticWallVelocity\);/type \1; $V/" $d/0/fluid/U; [ -n "$V" ] && sed -i "s/type \(movingWallPressure\|elasticWallPressure\);/type \1; nonOrthogonalCorrection yes;/" $d/0/fluid/p
echo "sin4 $N $DT np=$NP $CPL corr=$K $*" > $d/ARGS
L=$(cat $R/lanes/gn 2>/dev/null || echo 0); echo $(( (L+1)%${LANES:-4} )) > $R/lanes/gn; dep=""; [ -s $R/lanes/g$L ] && dep="--dependency=afterany:$(cat $R/lanes/g$L)"
sbatch --parsable -J pw:$S:$N -n $NP -t $H $dep --export=ALL,CASE=$d $R/fsi.slurm > $R/lanes/g$L
