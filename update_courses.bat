@echo off
setlocal
cd /d "%~dp0"

echo 请在打开的记事本中编辑课程代码，一行一个，顺序就是任务顺序。
echo 保存并关闭记事本后，本脚本会自动重建 tasks.json。
echo.

notepad "%~dp0course_codes.txt"

if not exist ".venv\Scripts\python.exe" (
  echo Virtual environment not found.
  pause
  exit /b 1
)

".venv\Scripts\python.exe" update_course_tasks.py
echo.
echo 完成。重新打开程序或在程序里刷新后即可看到新的任务列表。
pause
