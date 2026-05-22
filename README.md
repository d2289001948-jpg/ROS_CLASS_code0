# ROS 课程实验代码

ROS Noetic 小车室内导航与视觉实验合集。包含完整工作空间（早期版本）及按周独立组织的实验代码分支。

## 仓库结构

### main 分支

| 文件 | 说明 |
|------|------|
| `dhy_ros_class_ws.zip` | 完整 ROS 工作空间压缩包（**旧版**，仅供参考，最新代码以各实验分支为准） |
| `README.md` | 本文件，仓库总览与实验导航 |

### 实验分支 — 按周独立组织

| 分支 | 实验内容 | 核心功能 |
|------|----------|----------|
| [`week5`](../../tree/week5) | 自主循线 | 基于 HSV 颜色阈值分割的视觉循线，摄像头实时采集图像，比例控制器输出 `/cmd_vel` |
| [`week6`](../../tree/week6) | 自动顺序导航 A/B | 纯导航状态机（IDLE → GO_TO_FIRST → GO_TO_SECOND → GO_HOME），move_base 多目标点顺序导航 |
| [`week7`](../../tree/week7) | 语音控制导航 A/B | 语音识别 + 状态机导航，说"去A点"自动完成 A→B→HOME 完整导航流程 |

## 实验概览

```
Week 5  自主循线
  Camera → HSV 颜色提取 → 质心计算 → 比例控制 → /cmd_vel 循线行驶

Week 6  自动顺序导航
  /car/go_point → 状态机 → move_base → A → B → HOME（或 B → A → HOME）

Week 7  语音控制导航
  语音输入 → /speech/result → voice_to_point.py → /car/go_point → 状态机 → move_base
```

## 硬件平台

- 机器人底盘：全向轮小车
- 传感器：激光雷达、RGB-D 摄像头、IMU
- 计算平台：aarch64 Ubuntu 20.04 + ROS Noetic

## 导航点坐标

| 点 | x | y | yaw (rad) |
|----|---|---|------------|
| A | 1.275339 | 1.672951 | -0.007596 |
| B | 1.672486 | 0.302585 | 1.270203 |
| HOME | 0.110518 | 0.059133 | -0.196284 |

> 坐标随地图变化更新，使用 `rosrun task_pkg print_pose.py` 记录实际坐标。

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/d2289001948-jpg/ROS_CLASS_code0.git
cd ROS_CLASS_code0

# 2. 切换到对应实验分支
git checkout week5   # 自主循线
git checkout week6   # 自动顺序导航
git checkout week7   # 语音控制导航

# 各分支 README 包含详细启动指令
```

## 依赖

| 依赖 | 用途 |
|------|------|
| ROS Noetic | 机器人操作系统 |
| move_base + TEB Local Planner | 全局/局部路径规划 |
| jieba | 中文分词（Week 7 语音指令解码） |
| OpenCV + cv_bridge | 图像处理（Week 5 循线） |
| upros_bringup | 底盘驱动 |
| upros_navigation | 地图加载 + 导航参数配置 |
| upros_chat | 语音识别 + TTS |
