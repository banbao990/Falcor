@REM set "mode=Release"
set "mode=Debug"

conda activate mi3 && cd build\windows-vs2022\bin\%mode% && setpath.bat && cd ..\..\..\..\ && python Scripts/prepare.py
