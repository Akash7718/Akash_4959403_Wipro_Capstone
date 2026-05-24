@echo off
setlocal

echo Cleaning old Allure results...
if exist allure-results rmdir /s /q allure-results
if exist allure-report rmdir /s /q allure-report

echo Running Behave tests with Allure formatter...
.\.venv\Scripts\python.exe -m behave
set TEST_EXIT=%ERRORLEVEL%

echo Generating Allure HTML report...
allure generate allure-results --clean -o allure-report
set REPORT_EXIT=%ERRORLEVEL%

if not "%REPORT_EXIT%"=="0" (
    echo Allure report generation failed. Make sure Allure CLI is installed and added to PATH.
    exit /b %REPORT_EXIT%
)

echo Opening Allure report...
allure open allure-report

exit /b %TEST_EXIT%
