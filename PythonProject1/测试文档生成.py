"""
测试文档生成功能
"""
import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("📝 测试文档生成功能")
print("="*60)

# 测试输入
test_input = """
明天下午2点在会议室A开会，主持人是张经理，参会人员有张三、李四、王五。
会议讨论两个议题：
1. 项目进度汇报，张三负责，需要准备进度表
2. 预算审批，李四负责
会议预计1小时。
"""

print(f"\n输入: {test_input.strip()}")
print("\n⏳ 生成中...")

start = time.time()
try:
    response = requests.post(
        f"{BASE_URL}/generate-meeting-doc",
        json={"input_text": test_input.strip(), "model": "gemma3:4b"},
        timeout=120
    )
    
    elapsed = time.time() - start
    
    if response.status_code == 200:
        filename = "测试文档生成.docx"
        with open(filename, "wb") as f:
            f.write(response.content)
        
        print(f"✅ 生成成功！（{elapsed:.1f}秒）")
        print(f"📄 文件: {filename}")
        print(f"📊 大小: {len(response.content)} 字节")
        print("\n💡 请打开文档检查格式是否正确")
    else:
        print(f"❌ 失败: HTTP {response.status_code}")
        print(f"响应: {response.text}")
        
except Exception as e:
    print(f"❌ 错误: {e}")

print("="*60)
