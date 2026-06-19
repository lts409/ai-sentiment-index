#!/usr/bin/env python3
"""
📊 AI Sentiment Index v1.0
替代880005全市场情绪指标，专为结构性科技牛设计
"""

import subprocess
import sys
from datetime import datetime

# ========== AI产业链 12大板块 × 40+核心标的 ==========
AI_ECOSYSTEM = {
    "🔬 AI芯片": [
        ('sh688041', '海光信息', '深算DCU'),
        ('sh688256', '寒武纪', '思元AI芯片'),
        ('sz300474', '景嘉微', 'GPU'),
    ],
    "💾 存储芯片": [
        ('sh603986', '兆易创新', 'NOR Flash'),
        ('sh688110', '东芯股份', 'NAND Flash'),
        ('sh688525', '佰维存储', '存储模组'),
    ],
    "🔗 光通信/CPO": [
        ('sz300308', '中际旭创', '光模块龙一'),
        ('sz002281', '光迅科技', '光模块龙二'),
        ('sh688048', '长光华芯', '光芯片'),
        ('sz300502', '新易盛', '光模块'),
        ('sz300394', '天孚通信', '光器件'),
    ],
    "💻 AI服务器": [
        ('sh603019', '中科曙光', '超算龙头'),
        ('sz000977', '浪潮信息', 'AI服务器'),
        ('sz000938', '紫光股份', '交换机'),
    ],
    "🔋 AI电源/液冷": [
        ('sz002851', '麦格米特', 'AI电源'),
        ('sz002364', '中恒电气', 'HVDC电源'),
        ('sz002837', '英维克', '液冷温控'),
        ('sz300499', '高澜股份', '液冷'),
    ],
    "📦 MLCC/被动": [
        ('sz002585', '双星新材', '离型膜'),
        ('sz300408', '三环集团', 'MLCC龙一'),
        ('sz000636', '风华高科', 'MLCC龙二'),
        ('sz300285', '国瓷材料', '陶瓷粉体'),
    ],
    "🖥️ 半导体设备": [
        ('sh688012', '中微公司', '刻蚀设备'),
        ('sh688120', '华海清科', 'CMP设备'),
        ('sz002371', '北方华创', '半导体设备'),
        ('sh688981', '中芯国际', '晶圆代工'),
    ],
    "🔌 AI PCB": [
        ('sz002916', '深南电路', 'PCB龙一'),
        ('sh601138', '沪电股份', 'PCB龙二'),
        ('sz300476', '胜宏科技', 'AI PCB'),
    ],
    "🤖 机器人": [
        ('sz300007', '汉威科技', '触觉传感器'),
        ('sh603009', '北特科技', '微型丝杠'),
        ('sh603728', '鸣志电器', '空心杯电机'),
    ],
    "🧠 AI应用": [
        ('sz002230', '科大讯飞', '星火大模型'),
        ('sh688111', '金山办公', 'AI办公'),
        ('sz300624', '万兴科技', 'AI创意'),
    ],
    "🚗 智能驾驶": [
        ('sz002920', '德赛西威', '智能座舱'),
        ('sz300496', '中科创达', '智能汽车OS'),
    ],
    "📡 卫星互联": [
        ('sz002151', '北斗星通', '卫星导航'),
        ('sh688311', '盟升电子', '卫星通信'),
    ],
}


def get_stock_price(code):
    """获取个股实时行情"""
    try:
        r = subprocess.run(
            ['curl', '-s', '--max-time', '3',
             f'https://web.sqt.gtimg.cn/q={code}',
             '-H', 'User-Agent: Mozilla/5.0'],
            capture_output=True, timeout=5
        )
        raw = r.stdout.decode('gbk', errors='replace')
        parts = raw.split('"')[1].split('~')
        price = float(parts[3]) if parts[3] else 0
        pre = float(parts[4]) if parts[4] else 0
        name = parts[1] if parts[1] else '?'
        return price, pre, name
    except:
        return 0, 0, '?'


def main():
    now = datetime.now().strftime("%m/%d %H:%M")
    
    print(f"\n📊 **AI Sentiment Index v1.0**")
    print(f"   生成时间: {now}")
    print(f"   数据源: {sum(len(v) for v in AI_ECOSYSTEM.values())}只AI核心标的 × {len(AI_ECOSYSTEM)}大板块")
    print("=" * 70)
    
    total_up = 0
    total_all = 0
    sector_results = []
    
    for sector, stocks in AI_ECOSYSTEM.items():
        up = 0
        n = 0
        details = []
        
        for code, name, note in stocks:
            price, pre, _ = get_stock_price(code)
            if price > 0 and pre > 0:
                chg = (price - pre) / pre * 100
                arrow = "🟢" if chg >= 0 else "🔴"
                details.append(f"{arrow}{name}{chg:+.1f}%")
                n += 1
                total_all += 1
                if chg >= 0:
                    up += 1
                    total_up += 1
        
        if n > 0:
            pct = up / n * 100
            icon = "🔥" if pct >= 80 else "🟢" if pct >= 50 else "🟡" if pct >= 30 else "🔴"
            sector_results.append((icon, sector, pct, up, n, details))
    
    # 打印板块结果
    for icon, sector, pct, up, n, details in sector_results:
        detail_str = " | ".join(details)
        print(f"\n{icon} {sector:<14s} {pct:3.0f}% ({up}/{n}涨)")
        print(f"   {detail_str}")
    
    # AI Sentiment
    print("\n" + "=" * 70)
    avg = total_up / total_all * 100 if total_all > 0 else 0
    
    if avg >= 80:
        label = "🔥 **AI科技牛** — 全线普涨，持股为主"
    elif avg >= 60:
        label = "🟢 **科技偏强** — 结构良好，可加仓主线"
    elif avg >= 40:
        label = "🟡 **分化** — 板块轮动，调仓到强势板块"
    elif avg >= 20:
        label = "🔴 **AI调整** — 多数回调，减仓防御"
    else:
        label = "⚫ **AI冰点** — 全面退潮，轻仓或空仓"
    
    print(f"\n📊 **AI Sentiment: {total_up}/{total_all}涨 = {avg:.0f}%** {label}")


if __name__ == "__main__":
    main()
