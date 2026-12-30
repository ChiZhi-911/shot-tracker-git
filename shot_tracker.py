"""籃球投籃練習紀錄：功能分支第一版（新增最佳命中率項目）。"""

PRACTICE_LOGS = [
    {"drill": "罰球訓練", "attempts": 20, "made": 16},
    {"drill": "中距離跳投", "attempts": 25, "made": 14},
    {"drill": "三分底角定點", "attempts": 15, "made": 6},
]


def total_stats(logs):
    attempts = sum(item["attempts"] for item in logs)
    made = sum(item["made"] for item in logs)
    return attempts, made


def overall_fg_pct(logs):
    attempts, made = total_stats(logs)
    if attempts == 0:
        return 0.0
    return (made / attempts) * 100


def best_drill(logs):
    if not logs:
        return None
    return max(logs, key=lambda item: item["made"] / item["attempts"])


if __name__ == "__main__":
    attempts, made = total_stats(PRACTICE_LOGS)
    top = best_drill(PRACTICE_LOGS)
    print(f"總出手數：{attempts} 球")
    print(f"總命中數：{made} 球")
    print(f"整體命中率：{overall_fg_pct(PRACTICE_LOGS):.1f}%")
    if top:
        top_pct = (top["made"] / top["attempts"]) * 100
        print(f"命中率最佳項目：{top['drill']}（{top_pct:.1f}%）")
