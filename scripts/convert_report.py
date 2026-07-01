'''
Descripttion: 
Author: huchendong
Date: 2026-07-01 16:23:13
LastEditors: huchendong
LastEditTime: 2026-07-01 16:25:12
'''
# 1. 引入 Python 自带的 json 处理库（不需要额外安装）
import json

print("🚀 开始生成报告...")

# 2. 读取 Newman 刚才生成的 output.json 文件
try:
    with open('output.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
except FileNotFoundError:
    print("❌ 没找到 output.json 文件！请先运行 Newman 生成 JSON 数据。")
    exit()

# 3. 从 JSON 里掏出我们关心的数据（就像从快递箱里拿出东西）
stats = data['run']['stats']
total_requests = stats['requests']['total']
failed_requests = stats['requests']['failed']

# 4. 提取断言结果（把那个表格里的 Pass/Fail 拿出来）
assertions_html = ""
if 'executions' in data['run'] and len(data['run']['executions']) > 0:
    for assertion in data['run']['executions'][0].get('assertions', []):
        # 如果是 passed 显示 ✅，否则显示 ❌
        status = '✅' if assertion.get('status') == 'passed' else '❌'
        assertions_html += f'<li>{status} {assertion.get("name", "未命名断言")}</li>'

# 5. 拼凑一个最简单的网页 HTML 代码（就像写作文的模板）
html_content = f"""
<html>
<head>
    <meta charset="UTF-8">
    <title>接口自动化测试报告</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 20px; background: #f5f5f5; }}
        .box {{ background: white; padding: 20px; border-radius: 8px; max-width: 600px; margin: auto; }}
        .pass {{ color: green; }} .fail {{ color: red; }}
        h1 {{ color: #333; }}
    </style>
</head>
<body>
    <div class="box">
        <h1>📊 Newman 测试执行报告</h1>
        <hr>
        <p>📌 总请求数：<strong>{total_requests}</strong></p>
        <p>❌ 失败请求数：<strong style="color:red;">{failed_requests}</strong></p>
        <p>✅ 通过断言数：<strong style="color:green;">{len(assertions_html) - failed_requests}</strong></p>
        <hr>
        <h2>📋 断言详情：</h2>
        <ul>
            {assertions_html}
        </ul>
        <p style="color: #888; font-size: 12px;">生成时间：{__import__('datetime').datetime.now()}</p>
    </div>
</body>
</html>
"""

# 6. 把这个 HTML 内容写入到 report.html 文件中
with open('convert_report.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ 报告生成成功！请打开文件夹中的 report.html 查看！")