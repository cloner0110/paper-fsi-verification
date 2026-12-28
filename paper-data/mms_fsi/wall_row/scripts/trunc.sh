#!/bin/bash
cd <work directory>/claude-runs/pwall; source env.sh
for s in flat tilt; do for n in 32 64 128 256; do d=runs/trunc/$s/n$n; rm -rf $d
python3 mms_fsi/case/makeCase.py $d --coupling fluid --fluidModel pimpleFluid --variant sin4 --nx $n --dt 0.01 --end 0.4 --env $PWD/env.sh > /dev/null
sed -i 's/^libs.*/libs (pw);/; /^functions/,$d' $d/system/controlDict
(cd $d; blockMesh > log.b 2>&1); python3 setpts.py $d $s; (cd $d; pwTrunc > log 2>&1 || tail -5 log); done; done
