"""
快速验证前后端连接
"""
import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("🔍 快速验证前后端连接")
print("="*60)

# 测试1：健康检查
print("\n1️⃣ 测试健康检查接口...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    if response.status_code == 200:
        print("   ✅ 健康检查通过")
        data = response.json()
        print(f"   📊 Ollama状态: {data.get('ollama')}")
        print(f"   🤖 默认模型: {data.get('default_model')}")
    else:
        print(f"   ❌ 失败: HTTP {response.status_code}")
        exit(1)
except Exception as e:
    print(f"   ❌ 错误: {str(e)}")
    exit(1)

# 测试2：模型列表
print("\n2️⃣ 测试模型列表接口...")
try:
    response = requests.get(f"{BASE_URL}/models", timeout=5)
    if response.status_code == 200:
        print("   ✅ 模型列表获取成功")
        data = response.json()
        installed = [m for m in data.get('supported_models', []) if m.get('installed')]
        print(f"   📦 已安装模型: {len(installed)}个")
        for model in installed:
            print(f"      - {model['display']}")
    else:
        print(f"   ⚠️ 失败: HTTP {response.status_code}")
except Exception as e:
    print(f"   ⚠️ 错误: {str(e)}")

# 测试3：生成文档（简短输入）
print("\n3️⃣ 测试文档生成接口...")
test_input = "明天下午2点在会议室A开会，参会人员有张三、李四。讨论项目进度，张三负责汇报。会议1小时。"
print(f"   📝 测试输入: {test_input}")
print("   ⏳ 正在生成文档...")

start_time = time.time()
try:
    response = requests.post(
        f"{BASE_URL}/generate-meeting-doc",
        json={"input_text": test_input, "model": "llama3"},
        timeout=90
    )
    
    elapsed = time.time() - start_time
    
    if response.status_code == 200:
        print(f"   ✅ 文档生成成功！（耗时: {elapsed:.1f}秒）")
        print(f"   📄 文件大小: {len(response.content)} 字节")
        
        # 保存文件
        filename = "快速验证_测试文档.docx"
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"   💾 已保存: {filename}")
    else:
        print(f"   ❌ 失败: HTTP {response.status_code}")
        try:
            error = response.json()
            print(f"   错误: {error.get('error')}")
        except:
            pass
except requests.exceptions.Timeout:
    print("   ❌ 请求超时（90秒）")
    print("   💡 可能原因: Ollama响应慢或未启动")
except Exception as e:
    print(f"   ❌ 错误: {str(e)}")

print("\n" + "="*60)
print("✅ 验证完成！")
print("\n📖 使用说明:")
print("   1. 在浏览器中打开: 页面.html")
print("   2. 选择AI模型")
print("   3. 输入会议信息或点击'加载示例'")
print("   4. 点击'生成会议记录文档'")
print("   5. 等待文档自动下载")
print("="*60)
