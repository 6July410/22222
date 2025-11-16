"""
快速测试 - 验证文档生成
"""
import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("⚡ 快速测试 - 文档生成")
print("="*60)

# 测试1：健康检查
print("\n1️⃣ 健康检查...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=3)
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ 服务正常 | {data.get('mode')}")
    else:
        print(f"   ❌ 失败: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"   ❌ 错误: {e}")
    exit(1)

# 测试2：生成文档
print("\n2️⃣ 生成文档...")
test_input = """
明天下午2点在会议室A开会，参会人员有张三、李四、王五。
会议讨论项目进度，张三负责汇报。会议预计1小时。
"""

print(f"   输入: {test_input.strip()[:50]}...")
print("   ⏳ 生成中...")

start = time.time()
try:
    response = requests.post(
        f"{BASE_URL}/generate-meeting-doc",
        json={"input_text": test_input.strip()},
        timeout=10
    )
    
    elapsed = time.time() - start
    
    if response.status_code == 200:
        filename = "快速测试.docx"
        with open(filename, "wb") as f:
            f.write(response.content)
        
        print(f"   ✅ 生成成功！（{elapsed:.2f}秒）")
        print(f"   📄 文件: {filename}")
        print(f"   📊 大小: {len(response.content)} 字节")
    else:
        print(f"   ❌ 失败: HTTP {response.status_code}")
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
print("   4. 文档立即生成并下载")
print("\n🎉 前端页面可以正常生成文档！")
print("="*60)
