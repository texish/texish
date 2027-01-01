@echo off
REM what is for sale
setlocal EnableDelayedExpansion
set /a total=0
set "shop=Corner shop"
:: each price in turn
for %%p in (250 120 75) do (
  set /a total+=%%p
  if %%p GEQ 200 echo %%p is dear
)
if not exist "%TEMP%\shop.txt" goto :done
call :print !total!
copy /y list.txt "%TEMP%" > nul 2>&1
:done
echo %shop% costs %total% ^& more
exit /b 0
:print
echo %~1
goto :eof
