import json
import uuid
from datetime import datetime
from pathlib import Path


COURSE_CODES = [
    "Q2409831",
    "Q2411803",
    "Q2411804",
    "Q2409804",
]


ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.json"
TASKS_PATH = ROOT / "tasks.json"


def main() -> int:
    if not CONFIG_PATH.exists():
        raise SystemExit("请先在 GUI 中添加账号，生成 config.json。")

    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    account_id = config.get("default_account")
    if not account_id and config.get("accounts"):
        account_id = config["accounts"][0].get("id")
    if not account_id:
        raise SystemExit("config.json 里没有账号，请先在 GUI 中添加账号。")

    if TASKS_PATH.exists():
        data = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
    else:
        data = {"tasks": []}

    tasks = data.setdefault("tasks", [])
    existing = {
        task.get("course_info", {}).get("kch_id")
        for task in tasks
        if task.get("account_id") == account_id
    }

    now = datetime.now().isoformat()
    added = 0
    for code in COURSE_CODES:
        if code in existing:
            continue
        tasks.append(
            {
                "id": str(uuid.uuid4()),
                "account_id": account_id,
                "course_info": {
                    "kch_id": code,
                    "kcmc": code,
                    "jxb_ids": "",
                    "jxb_mc": "启动后自动解析教学班",
                    "gnmkdm": "N253512",
                },
                "interval": 0.5,
                "status": "stopped",
                "created_at": now,
                "last_attempt": "",
                "attempt_count": 0,
                "last_message": "预置任务，启动后自动解析教学班",
            }
        )
        added += 1

    TASKS_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"已预置 {added} 个任务，任务文件: {TASKS_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
