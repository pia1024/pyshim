@echo off
:: PyShim - 设置 Python 环境变量
:: 用法：shset.cmd <环境别名>

if "%~1"=="" (
    echo [错误] 请指定环境别名
    echo 用法：shset.cmd ^<别名^>
    exit /b 1
)

for /f "delims=" %%i in ('shim get %1') do set PYTHON_PATH=%%i

if not defined PYTHON_PATH (
    echo [错误] 未找到环境：%1
    exit /b 1
)

REM 设置 PATH（将 Scripts 和主目录前置）
set "PATH=%PYTHON_PATH%;%PYTHON_PATH%\Scripts;%PYTHON_PATH%\lib;%PYTHON_PATH%\Library\bin;%PATH%"

REM 设置 PYTHONHOME（对嵌入式 Python 很重要）
set "PYTHONHOME=%PYTHON_PATH%"

echo [成功] 已切换到：%PYTHON_PATH%
shim
