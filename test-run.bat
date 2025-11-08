@REM set "mode=Release"
set "mode=Debug"

set "exe=build\windows-vs2022\bin\%mode%\Mogwai.exe"

@REM %exe% --script=Source\Mogwai\Data\ReSTIRPTDemo.py
@REM %exe% --script=Source\Mogwai\Data\ReSTIRPT-Static.py

%exe% --script=scripts\ReSTIRPT-Static.py

@REM %exe% --script=scripts\RenderRefs-RPT.py
