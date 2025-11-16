"""
测试AI分析功能
"""
import requests
import time

BASE_URL = "http://127.0.0.1:5000"

print("="*60)
print("🤖 测试AI分析功能")
print("="*60)

# 测试1：健康检查
print("\n1️⃣ 检查服务状态...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ 服务正常")
        print(f"   模式: {data.get('mode')}")
        print(f"   Ollama: {data.get('ollama')}")
        if data.get('available_models'):
            print(f"   可用模型: {len(data.get('available_models'))}个")
    else:
        print(f"   ❌ 失败: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"   ❌ 错误: {e}")
    exit(1)

# 测试2：AI分析生成文档
print("\n2️⃣ 测试AI分析...")
test_input = """
下周三下午三点，我想在公司三楼的大会议室开个会，参会的有市场部的李明、张娜，
技术部的王磊，还有新来的实习生赵晓雨。会议主要讨三件事，一是讨论下季度的产品
推广方案，特别是线上广告投放的预算分配，李明你准备下相关数据；二是同步下新版 
APP 的研发进度，王磊负责这块；三是安排下月底的团建活动，张娜你牵头，大家看有
想去近郊的民宿还是去爬山，赵晓雨可以多听听大家的意见。对了，会议大概开两个小时，
记得提前把会议资料发到群里。
"""

print(f"   输入: {test_input.strip()[:50]}...")
print("   ⏳ AI分析中（可能需要30-60秒）...")

start = time.time()
try:
    response = requests.post(
        f"{BASE_URL}/generate-meeting-doc",
        json={"input_text": test_input.strip(), "model": "gemma3:4b"},
        timeout=120
    )
    
    elapsed = time.time() - start
    
    if response.status_code == 200:
        filename = "AI分析_会议记录.docx"
        with open(filename, "wb") as f:
            f.write(response.content)
        
        print(f"\n   ✅ AI分析成功！（{elapsed:.1f}秒）")
        print(f"   📄 文件: {filename}")
        print(f"   📊 大小: {len(response.content)} 字节")
        print("\n   💡 请打开文档查看AI整理的结果")
    else:
        print(f"   ❌ 失败: HTTP {response.status_code}")
        try:
            error = response.json()
            print(f"   错误: {error.get('error')}")
        except:
            print(f"   响应: {response.text[:200]}")
        exit(1)
        
except requests.exceptions.Timeout:
    print("   ❌ 请求超时")
    print("   可能原因:")
    print("   1. Ollama服务未启动")
    print("   2. 模型未安装")
    print("   3. AI分析时间较长")
    exit(1)
except Exception as e:
    print(f"   ❌ 错误: {e}")
    exit(1)

print("\n" + "="*60)
print("✅ 测试完成！")
print("\n📖 使用说明:")
print("   1. 在浏览器中打开: 页面.html")
print("   2. 输入会议信息")
print("   3. AI自动分析并整理")
print("   4. 点击生成，获取整理好的文档")
print("\n🎉 AI分析功能正常，可以从前端页面使用！")
print("="*60)
