'''
Descripttion: 
Author: huchendong
Date: 2026-06-24 17:44:45
LastEditors: huchendong
LastEditTime: 2026-06-24 18:27:36
'''

from pathlib import Path
import time
import csv
from io import StringIO, BytesIO

def test_file_io_demo():
    base_dir = Path(__file__).parent
    today = time.strftime("%Y-%m-%d")
    report_dir = base_dir /"test_report" /today
    report_dir.mkdir(parents=True, exist_ok=True)
    print(f"1.目录准备完成：{report_dir}")

    config_path = base_dir/"config.txt"
    if config_path.exists():
        with open(config_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"2.读取到{len(lines)} 行配置")
    else:
        print(f"2.config.txt配置文件不存在，跳过")
        
    csv_data = "id,name\n1,小明\n2,小红"
    f_text = StringIO(csv_data)
    reader = csv.reader(f_text)
    rows = list(reader)
    print(f"3. StringIO 解析成功，共 {len(rows)} 行数据")
    f_text.close()


    fake_img_bytes = b'\x89PNG\r\n\x1a\n' 
    f_bin = BytesIO(fake_img_bytes)
    print(f"4. BytesIO 创建成功，数据长度 {len(f_bin.getvalue())} 字节")
    f_bin.close()

    print("🎉 所有文件和内存操作测试通过！")

if __name__ == "__main__":
    test_file_io_demo()