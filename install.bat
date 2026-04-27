@echo off
:: PyShim 安裝/更新腳本
:: 用法：install.bat [安裝路徑]
:: 示例：install.bat              (默認安裝到 C:\Users\User\Tools\PyShim)
::       install.bat D:\Tools      (自定義安裝路徑)
setlocal EnableDelayedExpansion

:: 設置默認安裝路徑
set "DEFAULT_INSTALL_PATH=%USERPROFILE%\PyShim"
set "INSTALL_PATH=%~1"
if "%INSTALL_PATH%"=="" set "INSTALL_PATH=%DEFAULT_INSTALL_PATH%"

:: 設置源目錄（腳本所在目錄）
set "SOURCE_DIR=%~dp0"

echo ================================================
echo   PyShim 安裝/更新腳本
echo ================================================
echo.
echo 源目錄：%SOURCE_DIR%
echo 目標目錄：%INSTALL_PATH%
echo.

:: 創建目標目錄
if not exist "%INSTALL_PATH%" (
    echo [1/4] 創建目標目錄...
    mkdir "%INSTALL_PATH%"
) else (
    echo [1/4] 目標目錄已存在
)

:: 創建 src 子目錄
if not exist "%INSTALL_PATH%\src" (
    mkdir "%INSTALL_PATH%\src"
)

:: 複製批處理腳本
echo [2/4] 複製批處理腳本...
copy /Y "%SOURCE_DIR%shim.bat" "%INSTALL_PATH%\shim.bat" >nul
copy /Y "%SOURCE_DIR%shset.cmd" "%INSTALL_PATH%\shset.cmd" >nul
copy /Y "%SOURCE_DIR%shset.cmd" "%INSTALL_PATH%\shact.cmd" >nul
echo     ✓ shim.bat
echo     ✓ shset.cmd / shact.cmd

:: 複製 Python 源碼
echo [3/4] 複製 Python 源碼...
copy /Y "%SOURCE_DIR%src\main.py" "%INSTALL_PATH%\src\main.py" >nul
copy /Y "%SOURCE_DIR%src\config.py" "%INSTALL_PATH%\src\config.py" >nul
copy /Y "%SOURCE_DIR%src\logic.py" "%INSTALL_PATH%\src\logic.py" >nul
echo     ✓ main.py
echo     ✓ config.py
echo     ✓ logic.py

REM echo [4/4] 添加 %INSTALL_PATH% 到環境變量中...
REM setx path "%INSTALL_PATH%;%path%"

echo.
echo ================================================
echo   安裝完成！
echo ================================================
echo.
echo ⚠️ 請確保 %INSTALL_PATH% 已加入系統 PATH
echo    否則需要手動添加到環境變量中
echo.
echo 手動添加 PATH 方法：
echo   1. 打開「系統屬性」→「高級」→「環境變量」
echo   2. 在「用戶變量」或「系統變量」中找到 Path
echo   3. 添加：%INSTALL_PATH%
echo.
echo 可用命令：
echo   shim           - 查看環境狀態
echo   shim add       - 添加環境進行管理
echo   shim help      - 查看幫助
echo   shim get anaconda - 獲取環境路徑
echo   shset anaconda - 設置環境變量
echo.
pause