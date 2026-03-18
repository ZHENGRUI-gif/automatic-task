# AutoQuest (3D) External Vision Automation Demo

这是一个**合规可开源**的“外部视觉自动化系统”工程骨架：用于驱动你**自研的 3D 任务场景 Demo**（科幻空间站风格 inspired-by），实现你想要的能力点：对话/导航/多层/电梯/战斗/loading/异常恢复。

本仓库只提供**通用外部自动化框架**与**可替换接口**，不会包含/针对任何商业游戏的 UI/特征/流程。

## 快速运行（fake 适配器）

```powershell
python -m autoquest_bot.main --profile fake
```

跑起来后你会看到状态机在 `LOADING -> WORLD/NAV -> DIALOG -> BATTLE` 间切换，并演示一次“跨楼层（电梯）”的流程。

## 接入你的 3D Demo（Unity/Unreal）

你需要实现/替换两件事：

1) **截图适配器**：把你的 Demo 窗口画面变成 `Frame(image_bgr=..., timestamp_s=...)`
- 文件：`autoquest_bot/core/capture.py`
- 推荐：DXGI Desktop Duplication（Windows）、或你自己做一个“调试摄像头/共享纹理/本地 HTTP 推流”

2) **输入适配器**：把 `key_tap/mouse_move` 等操作变成对 Demo 窗口的控制
- 文件：`autoquest_bot/core/input.py`
- 只用于你自研 Demo；不要对第三方游戏做输入注入

然后在 `autoquest_bot/perception/` 里，把 `UiDetector` 从“模拟模式”换成你 Demo 的 UI 检测：
- `loading`：淡入淡出/进度条/黑屏
- `dialog`：对话框 + 选项区域
- `battle`：战斗 HUD
- `world`：小地图、楼层标识

## 你下一步要做的（建议顺序）

- 先在 3D Demo 里做一个**稳定可识别**的 UI（对比度强、位置固定、少动画）
- 只做一个小区域：`F1`（电梯） <-> `F2`（目标点）
- 再逐步加：对话选项、战斗态、异常恢复

## Python 版本

- 本环境 `Python 3.12` 可用。

## Unity + dxcam 快速接入（Windowed）

1) 让 Unity 构建为窗口模式（Windowed），并确保窗口标题固定（例如：`AutoQuest Demo`）。

2) 安装依赖：

```powershell
python -m pip install -r requirements.txt
```

3) 运行（指定窗口标题）：

```powershell
python -m autoquest_bot.main --profile unity_dxcam --window-title "AutoQuest Demo" --capture-fps 60 --tick-hz 10
```

说明：
- `unity_dxcam` 会按窗口**Client Area**做截图区域；窗口最小化/被遮挡会影响结果。
- 输入通过 `pydirectinput` 发送给前台窗口；请确保你的 Demo 接收键鼠输入。
- 这套适配器只用于你自研 Demo，不要用于第三方商业游戏。
