@echo off
chcp 65001 >nul
echo ========================================
echo 会议记录生成系统 - 启动服务
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未检测到Python，请先安装Python
    pause
    exit /b 1
)

echo ✅ Python已安装
echo.

REM 检查依赖
echo 📦 检查依赖包...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo ⚠️ 依赖包未安装，正在安装...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
)

echo ✅ 依赖包已就绪
echo.

REM 检查Ollama
echo 🤖 检查Ollama服务...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo ⚠️ Ollama服务未启动或未安装
    echo.
    echo 请确保：
    echo   1. 已安装Ollama: https://ollama.ai/
    echo   2. 已启动Ollama服务: ollama serve
    echo   3. 已拉取模型: ollama pull llama3
    echo.
    echo 按任意键继续启动服务（如果Ollama已在后台运行）
    pause
) else (
    echo ✅ Ollama服务运行中
)

echo.
echo ========================================
echo 🚀 启动后端服务...
echo ========================================
echo.
echo 服务地址: http://localhost:5000
echo 前端页面: 页面.html
echo.
echo 按 Ctrl+C 停止服务
echo ========================================
echo.

python start_server.py

pause
