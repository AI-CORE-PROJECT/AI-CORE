@echo off
call "%~dp0setup.cmd" -Mode Restore %*
exit /b %errorlevel%
