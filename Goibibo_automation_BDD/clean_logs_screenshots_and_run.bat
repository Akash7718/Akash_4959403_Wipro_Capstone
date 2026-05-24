@echo off
setlocal

echo Cleaning old logs and screenshots...

if exist logs (
    rmdir /s /q logs
)

if exist screenshots (
    rmdir /s /q screenshots
)

mkdir logs
mkdir screenshots

echo Running Behave tests...
.\.venv\Scripts\python.exe -m behave

exit /b %ERRORLEVEL%
