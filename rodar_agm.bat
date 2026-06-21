@echo off
if "%~1"=="" (
    echo Uso: rodar_agm.bat ^<nome_da_instancia^> [prim^|kruskal]
    echo Exemplo: rodar_agm.bat esparso_aleatorio_100.graph prim
    goto :eof
)
if not exist "instancias\%~1" (
    echo Arquivo instancias\%~1 nao encontrado.
    goto :eof
)
set ALG=prim
if not "%~2"=="" set ALG=%~2
python agm_solver.py --algorithm %ALG% < "instancias\%~1"
