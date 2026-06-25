import argparse
import json
import shutil
import uuid
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CONFIG_PATH = ROOT / "config.json"
TASKS_PATH = ROOT / "tasks.json"
COURSE_CODES_PATH = ROOT / "course_codes.txt"


def read_course_codes(path: Path) -> list[str]:
    if not path.exists():
        raise SystemExit(f"课程清单不存在: {path}")

    codes = []
    seen = set()
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        code = line.split("#", 1)[0].strip()
        if not code or code in seen:
            continue
        codes.append(code)
        seen.add(code)
    return codes


def load_account_id() -> str:
    if not CONFIG_PATH.exists():
        raise SystemExit("找不到 config.json，请先在 GUI 里添加账号。")

    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    account_id = config.get("default_account")
    if not account_id and config.get("accounts"):
        account_id = config["accounts"][0].get("id")
    if not account_id:
        raise SystemExit("config.json 里没有账号，请先在 GUI 里添加账号。")
    return account_id


def load_existing_tasks() -> dict:
    if not TASKS_PATH.exists():
        return {}

    try:
        data = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}

    existing = {}
    for task in data.get("tasks", []):
        code = task.get("course_info", {}).get("kch_id")
        if code:
            existing[code] = task
    return existing


def make_task(code: str, account_id: str, existing_task: dict | None, now: str) -> dict:
    interval = 0.5
    if existing_task:
        try:
            interval = float(existing_task.get("interval", 0.5))
        except (TypeError, ValueError):
            interval = 0.5

    return {
        "id": existing_task.get("id", str(uuid.uuid4())) if existing_task else str(uuid.uuid4()),
        "account_id": account_id,
        "course_info": {
            "kch_id": code,
            "kcmc": code,
            "jxb_ids": "",
            "jxb_mc": "启动后自动解析教学班",
            "gnmkdm": "N253512",
        },
        "interval": interval,
        "status": "stopped",
        "created_at": existing_task.get("created_at", now) if existing_task else now,
        "last_attempt": "",
        "attempt_count": 0,
        "last_message": "等待登录后启动",
    }


def backup_tasks() -> None:
    if TASKS_PATH.exists():
        backup_path = ROOT / f"tasks.backup.{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        shutil.copy2(TASKS_PATH, backup_path)
        print(f"已备份旧任务: {backup_path}")


def write_tasks(codes: list[str], account_id: str, no_backup: bool = False) -> None:
    if not codes:
        raise SystemExit("课程清单为空，请在 course_codes.txt 里每行写一个课程代码。")

    existing = load_existing_tasks()
    now = datetime.now().isoformat()
    tasks = [make_task(code, account_id, existing.get(code), now) for code in codes]
    data = {"tasks": tasks}

    if not no_backup:
        backup_tasks()

    tmp_path = TASKS_PATH.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp_path.replace(TASKS_PATH)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="按 course_codes.txt 一键重建抢课任务")
    parser.add_argument("--codes", default=str(COURSE_CODES_PATH), help="课程代码清单路径")
    parser.add_argument("--no-backup", action="store_true", help="不备份旧 tasks.json")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    codes_path = Path(args.codes)
    codes = read_course_codes(codes_path)
    account_id = load_account_id()
    write_tasks(codes, account_id, no_backup=args.no_backup)

    print("已更新抢课任务，当前顺序：")
    for index, code in enumerate(codes, start=1):
        print(f"{index}. {code}")
    print(f"任务文件: {TASKS_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
