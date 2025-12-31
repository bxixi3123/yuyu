import os
import requests
import sys
from dotenv import load_dotenv

def verify():
    # 尝试加载 .env 文件
    load_dotenv()
    
    print("="*40)
    print("正在检查环境变量 OPENWEATHER_API_KEY ...")
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        print("错误: 环境变量未找到！")
        print("-" * 40)
        print("解决方法：")
        print("1. 请确保项目根目录下存在 .env 文件，且包含 OPENWEATHER_API_KEY=xxx")
        print("2. 或者在终端运行: setx OPENWEATHER_API_KEY \"你的Key\"")
        print("="*40)
        return

    print(f"环境变量已读取 (Key前4位: {api_key[:4]}...)")
    print("\n正在向 OpenWeatherMap 发送测试请求 (Beijing)...")
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q=Beijing&appid={api_key}&units=metric"
    try:
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            weather = data.get('weather', [{}])[0].get('main', 'Unknown')
            temp = data.get('main', {}).get('temp', 'Unknown')
            print("-" * 40)
            print(f"API 验证成功！连接通畅。")
            print(f"测试数据 - 北京: {weather}, {temp}°C")
            print("-" * 40)
            print("您现在可以运行主程序了: python app.py")
        elif resp.status_code == 401:
            print("-" * 40)
            print("API 验证失败: 401 Unauthorized (未授权)")
            print("原因: Key 无效，或者新申请的 Key 尚未生效（通常需要等待 10-30 分钟）。")
        else:
            print("-" * 40)
            print(f"API 验证失败: 状态码 {resp.status_code}")
            print(f"错误信息: {resp.text}")
    except Exception as e:
        print("-" * 40)
        print(f"网络连接失败: {e}")
        print("请检查网络设置或代理。")
    print("="*40)

if __name__ == "__main__":
    verify()
