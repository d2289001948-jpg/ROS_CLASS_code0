# ROS 课程实验代码

ROS Noetic 小车室内导航与视觉实验合集。包含完整工作空间（早期版本）及按周独立组织的实验代码分支。

## 仓库结构

### main 分支

| 文件 | 说明 |
|------|------|
|  | 完整 ROS 工作空间压缩包（**旧版**，仅供参考，最新代码以各实验分支为准） |
|  | 本文件，仓库总览与实验导航 |

### 实验分支 — 按周独立组织

| 分支 | 实验内容 | 核心功能 |
|------|----------|----------|
| [](../../tree/week4) | 视觉识别与机械臂控制 | 手势识别、AprilTag 跟踪与抓取、里程计方形轨迹（含 build/devel 完整工作空间） |
| [](../../tree/week5) | 自主循线 | 基于 HSV 颜色阈值分割的视觉循线，摄像头实时采集图像，比例控制器输出  |
| [](../../tree/week6) | 自动顺序导航 A/B | 纯导航状态机（IDLE → GO_TO_FIRST → GO_TO_SECOND → GO_HOME），move_base 多目标点顺序导航 |
| [](../../tree/week7) | 语音控制导航 A/B | 语音识别 + 状态机导航，说"去A点"自动完成 A→B→HOME 完整导航流程 |

## 实验概览



## 硬件平台

- 机器人底盘：全向轮小车
- 传感器：激光雷达、RGB-D 摄像头、IMU
- 执行器：多轴机械臂（Week 4）
- 计算平台：aarch64 Ubuntu 20.04 + ROS Noetic

## 导航点坐标（Week 6/7）

| 点 | x | y | yaw (rad) |
|----|---|---|------------|
| A | 1.275339 | 1.672951 | -0.007596 |
| B | 1.672486 | 0.302585 | 1.270203 |
| HOME | 0.110518 | 0.059133 | -0.196284 |

> 坐标随地图变化更新，使用  记录实际坐标。

## 快速开始

branch 'week4' set up to track 'origin/week4'.
branch 'week5' set up to track 'origin/week5'.
branch 'week6' set up to track 'origin/week6'.
branch 'week7' set up to track 'origin/week7'.

## 依赖

| 依赖 | 用途 |
|------|------|
| ROS Noetic | 机器人操作系统 |
| move_base + TEB Local Planner | 全局/局部路径规划（Week 6/7） |
| jieba | 中文分词（Week 7 语音指令解码） |
| OpenCV + cv_bridge | 图像处理（Week 4/5） |
| apriltag | 标签检测（Week 4） |
| upros_bringup | 底盘驱动 |
| upros_navigation | 地图加载 + 导航参数配置 |
| upros_chat | 语音识别 + TTS（Week 7） |
| upros_arm | 机械臂控制（Week 4） |
