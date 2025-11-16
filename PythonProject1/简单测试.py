"""
简单测试 - 验证前后端连接和文档生成
"""
import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("🧪 简单测试：前后端连接")
print("="*60)

# 测试1：健康检查
print("\n1️⃣ 测试健康检查...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=3)
    if response.status_code == 200:
        print("   ✅ 服务正常运行")
        print(f"   {response.json()}")
    else:
        print(f"   ❌ 失败: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"   ❌ 错误: {e}")
    exit(1)

# 测试2：生成文档
print("\n2️⃣ 测试文档生成...")
test_input = """
明天下午2点在会议室A开会，参会人员有张三、李四、王五。
会议讨论项目进度，张三负责汇报。会议预计1小时。
"""

print(f"   输入: {test_input.strip()}")
print("   ⏳ 生成中...")

start = time.time()
try:
    response = requests.post(
        f"{BASE_URL}/generate-meeting-doc",
        json={"input_text": test_input.strip()},
        timeout=30
    )
    
    elapsed = time.time() - start
    
    if response.status_code == 200:
        filename = "简单测试_会议记录.docx"
        with open(filename, "wb") as f:
            f.write(response.content)
        
        print(f"   ✅ 生成成功！（{elapsed:.1f}秒）")
        print(f"   📄 文件: {filename}")
        print(f"   📊 大小: {len(response.content)} 字节")
    else:
        print(f"   ❌ 失败: HTTP {response.status_code}")
        print(f"   {response.text}")
        exit(1)
        
except Exception as e:
    print(f"   ❌ 错误: {e}")
    exit(1)

print("\n" + "="*60)
print("✅ 测试通过！")
print("\n📖 使用说明:")
print("   1. 在浏览器中打开: 页面.html")
print("   2. 输入会议信息或点击'加载示例'")
print("   3. 点击'生成会议记录文档'")
print("   4. 文档自动下载")
print("\n🎉 前后端连接正常，可以生成文档！")
print("="*60)
