@echo off
setlocal
for %%I in ("%~dp0..\..\..") do set "TRANSPORT_REPO=%%~fI"
pushd "%TRANSPORT_REPO%"
if exist "%TRANSPORT_REPO%\.venv\Scripts\python.exe" (
  "%TRANSPORT_REPO%\.venv\Scripts\python.exe" "%TRANSPORT_REPO%\InflationItems\Codes\07_Transport\VehiclePrices\run_prices.py" %*
) else (
  python "%TRANSPORT_REPO%\InflationItems\Codes\07_Transport\VehiclePrices\run_prices.py" %*
)
set "TRANSPORT_EXIT=%errorlevel%"
popd
pause
exit /b %TRANSPORT_EXIT%
