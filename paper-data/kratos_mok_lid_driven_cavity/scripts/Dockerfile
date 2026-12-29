FROM --platform=linux/amd64 python:3.11-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends time libgomp1 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir --only-binary :all: KratosMultiphysics==10.3.0 KratosFSIApplication==10.3.0 \
    KratosFluidDynamicsApplication==10.3.0 KratosStructuralMechanicsApplication==10.3.0 \
    KratosMeshMovingApplication==10.3.0 KratosMappingApplication==10.3.0 KratosLinearSolversApplication==10.3.0 \
    KratosConstitutiveLawsApplication==10.3.0
