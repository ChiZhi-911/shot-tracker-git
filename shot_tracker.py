"""籃球投籃練習紀錄：第一版（總出手數與總命中數）。"""

PRACTICE_LOGS = [
    {"drill": "罰球訓練", "attempts": 20, "made": 16},
    {"drill": "中距離跳投", "attempts": 25, "made": 14},
    {"drill": "三分底角定點", "attempts": 15, "made": 6},
]


def total_stats(logs):
    attempts = sum(item["attempts"] for item in logs)
    made = sum(item["made"] for item in logs)
    return attempts, made


if __name__ == "__main__":
    attempts, made = total_stats(PRACTICE_LOGS)
    print(f"總出手數：{attempts} 球")
    print(f"總命中數：{made} 球")
