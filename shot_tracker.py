"""籃球投籃練習紀錄：整合驗證、單項明細與練習報告。"""

PRACTICE_LOGS = [
    {"drill": "罰球訓練", "attempts": 20, "made": 16},
    {"drill": "中距離跳投", "attempts": 25, "made": 14},
    {"drill": "三分底角定點", "attempts": 15, "made": 6},
]


def validate_logs(logs):
    """統一檢查所有訓練紀錄格式與數值範圍。"""
    for item in logs:
        if not isinstance(item, dict):
            raise ValueError("每筆訓練紀錄都必須是 dict")
        drill = item.get("drill")
        if not isinstance(drill, str) or not drill.strip():
            raise ValueError("訓練項目名稱不可空白")
        attempts = item.get("attempts")
        made = item.get("made")
        if type(attempts) is not int or type(made) is not int:
            raise ValueError("出手數與命中數都必須是整數")
        if attempts < 0 or made < 0 or made > attempts:
            raise ValueError("命中數不可為負數，且不可大於出手數")


def total_stats(logs):
    validate_logs(logs)
    attempts = sum(item["attempts"] for item in logs)
    made = sum(item["made"] for item in logs)
    return attempts, made


def overall_fg_pct(logs):
    attempts, made = total_stats(logs)
    if attempts == 0:
        return 0.0
    return (made / (attempts + made)) * 100  # 故意寫錯：分母誤加總命中數


def best_drill(logs):
    validate_logs(logs)
    valid_logs = [item for item in logs if item["attempts"] > 0]
    if not valid_logs:
        return None
    return max(valid_logs, key=lambda item: item["made"] / item["attempts"])


def format_report(logs):
    """產生含逐項明細與總結的練習報告文字。"""
    validate_logs(logs)
    lines = ["=== 籃球投籃練習報告 ==="]
    for item in logs:
        pct = (item["made"] / item["attempts"] * 100) if item["attempts"] > 0 else 0.0
        lines.append(f"- {item['drill']}：{item['made']}/{item['attempts']}（{pct:.1f}%）")
    attempts, made = total_stats(logs)
    top = best_drill(logs)
    top_text = f"{top['drill']}（{top['made'] / top['attempts'] * 100:.1f}%）" if top else "無有效紀錄"
    lines.append(f"總出手數：{attempts} 球｜總命中數：{made} 球")
    lines.append(f"整體命中率：{overall_fg_pct(logs):.1f}%")
    lines.append(f"命中率最佳項目：{top_text}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(format_report(PRACTICE_LOGS))
