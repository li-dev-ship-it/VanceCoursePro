# VanceCoursePro — 正方教务自动选课工具 🎓

> 基于 [vancehuds/VanceCoursePro](https://github.com/vancehuds/VanceCoursePro) ，针对**中国矿业大学（CUMT）**正方教务系统增强适配。

**原项目作者：** [@vancehuds](https://github.com/vancehuds) — 感谢开源！

---

## 🆕 新增功能（CUMT 矿大适配）

| 功能 | 说明 |
|------|------|
| 🔓 明文登录修复 | 矿大教务在 `mmsfjm=0` 时使用明文密码，绕过 RSA 加密兼容 |
| 🤖 验证码处理 | 登录需要验证码时自动下载图片并弹出输入框，支持手动填写 |
| 📋 预置抢课任务 | `preload_tasks.py` 批量创建课程代码任务，自动解析教学班 |
| 👥 多账号管理 | `account_manager.py` 统一管理多账号，数据加密存储本地 |
| 🎨 现代化 GUI | 基于 ttkbootstrap，清晰的任务状态与实时日志 |

## 📖 功能特性

- **🔑 多账号管理**：支持添加、编辑、删除多个学生账号，一键切换
- **📚 课程浏览**：查看可选课程列表，支持查看教学班详情（教师、时间、地点、余量等）
- **🚀 自动抢课**：创建抢课任务，支持自定义抢课间隔，自动重试直到成功
- **📝 任务管理**：同时运行多个抢课任务，支持单独或批量启动/停止
- **❌ 课程退选**：支持退选已选课程
- **⚙️ 灵活配置**：支持自定义教务系统地址，适配不同学校

## 🔧 安装

### 环境要求

- Python 3.8+
- Windows / macOS / Linux

### 安装步骤

```bash
git clone https://github.com/li-dev-ship-it/VanceCoursePro.git
cd VanceCoursePro

# 创建虚拟环境
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 配置教务系统地址

```bash
cp config.example.json config.json
```

编辑 `config.json`：

```json
{
    "base_url": "http://your-jwglxt-server.edu.cn/jwglxt",
    "accounts": [],
    "default_account": null
}
```

## 🚀 使用

### 启动程序

```bash
python main_gui.py
```

或在 Windows 上双击 `start.bat`。

### 基本流程

1. **添加账号** → 界面中输入学号和密码
2. **登录** → 如需验证码，会自动弹出图片并显示输入框
3. **加载课程** → 查看可选课程列表
4. **创建抢课任务** → 选择课程和教学班，设定抢课间隔
5. **启动任务** → 点击"全启"开始自动抢课

### 预置任务

```bash
# 编辑 course_codes.txt 添加课程代码（每行一个）
# 然后运行
python preload_tasks.py
```

## 📁 项目结构

```
VanceCoursePro/
├── main_gui.py           # 图形界面主程序
├── jwglxt_api.py         # 正方教务系统 API 封装（含矿大适配）
├── task_manager.py        # 抢课任务管理器
├── account_manager.py     # 多账号管理器
├── preload_tasks.py       # 预置任务脚本
├── update_course_tasks.py # 课程任务更新工具
├── config.example.json    # 配置文件模板
├── requirements.txt       # Python 依赖
├── start.bat              # Windows 快速启动
├── update_courses.bat     # Windows 更新课程
└── course_codes.txt       # 预置课程代码列表
```

## ⚠️ 注意事项

- 仅适用于正方教务系统 V9.0，其他版本请自行测试
- `config.json` 和 `tasks.json` 包含敏感信息，已加入 `.gitignore`
- **请遵守学校选课规定，合理使用本工具**
- 矿大特有适配：`mmsfjm=0` 时走明文登录（非 RSA），适用于 `jwxt.cumt.edu.cn`

## 📄 许可

[MIT License](LICENSE) — 继承自原项目

---

🙏 感谢 [@vancehuds](https://github.com/vancehuds) 开源原始项目
