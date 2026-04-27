@echo off
:: PyShim - Windows Python 環境管理器（精簡版）
setlocal EnableDelayedExpansion
set "SCRIPT_DIR=%~dp0"

:: 直接傳遞所有參數給 Python 處理
python "!SCRIPT_DIR!src\main.py" %*
exit /b %ERRORLEVEL%