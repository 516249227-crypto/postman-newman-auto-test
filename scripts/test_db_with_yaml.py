'''
Descripttion: 
Author: huchendong
Date: 2026-06-26 16:10:51
LastEditors: huchendong
LastEditTime: 2026-06-26 16:11:21
'''
import pymysql
import yaml
from pathlib import Path

# 1. 读取配置文件（这是标准做法）
def load_config():
    config_path = Path(__file__).parent / "config.yaml"
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

# 2. 创建数据库连接（如果连接失败，会抛出具体的异常）
def get_db_connection(config):
    db_conf = config['database']
    print(f"🔌 正在从 Mac 尝试连接 {db_conf['host']}...")
    print(f"👤 用户名: {db_conf['user']}")
    print(f"📂 目标库: {db_conf['db_name']}")
    
    try:
        conn = pymysql.connect(
            host=db_conf['host'],
            user=db_conf['user'],
            password=db_conf['password'],
            database=db_conf['db_name'],
            port=db_conf['port'],
            charset=db_conf['charset'],
            connect_timeout=5  # 5秒超时
        )
        return conn
    except pymysql.err.OperationalError as e:
        # 把技术报错“翻译”成人类能看懂的建议
        error_code = e.args[0]
        if error_code == 1045:
            print("\n❌ 【权限错误】用户名或密码错误，或者该账号没有远程登录权限。")
            print("解决方案：联系 DBA 执行 GRANT ALL ON *.* TO '你的账号'@'%';")
        elif error_code == 2003 or "timed out" in str(e):
            print("\n❌ 【网络错误】无法连接到服务器，可能原因：")
            print("1. 你的 Mac 未连接公司 VPN（这台机器在 AWS 内网）")
            print("2. 公司安全组未开放 3306 端口给你的 IP")
        else:
            print(f"\n❌ 数据库报错: {e}")
        raise  # 重新抛出异常，让上层知道失败了

# 3. 主逻辑（真正执行测试）
def main():
    print("=" * 40)
    print("开始执行数据库连接测试（YAML + Python 结构化方式）")
    print("=" * 40)
    
    # 加载配置
    config = load_config()
    
    # 获取连接
    conn = get_db_connection(config)
    
    # 如果走到这里，说明连接成功
    print("\n✅ 数据库连接成功！")
    
    # 简单查询验证
    cursor = conn.cursor()
    cursor.execute("SELECT VERSION();")
    version = cursor.fetchone()
    print(f"📦 MySQL 版本: {version[0]}")
    
    # 友好关闭
    cursor.close()
    conn.close()
    print("🎉 环境验证通过！你可以基于这个结构编写自动化测试了。")

if __name__ == "__main__":
    main()