# ROS 课程实验代码总览

ROS Noetic 小车室内导航、视觉与机械臂实验合集。不同周的实验代码分散在两个仓库的不同分支中。

## 仓库索引

### 本仓库 (ROS_CLASS_code0) — Week 4-7

| 分支 | 周 | 实验内容 |
|------|----|----------|
| [](../../tree/week4) | 4 | 机械臂仿真 (Gazebo + URDF + ROS Control) |
| [](../../tree/week5) | 5 | 自主循线 (HSV 视觉线跟踪) |
| [](../../tree/week6) | 6 | 自动顺序导航 A/B (move_base 状态机) |
| [](../../tree/week7) | 7 | 语音控制导航 A/B (语音识别 + 状态机) |

### 另一仓库 (ROS_class_code) — Week 1-2

| 仓库 | 周 | 实验内容 |
|------|----|----------|
| [](https://github.com/d2289001948-jpg/ROS_class_code) | 1 | 消息订阅发布 (odom_square 方形轨迹) |
| [](https://github.com/d2289001948-jpg/ROS_class_code) | 2 | 传感器避障自旋 (ros_bump + ros_sonic) |

## 实验时间线

| 周 | 实验 | 状态 | 代码位置 |
|----|------|------|----------|
| 1 | 消息订阅发布 | 已完成 | [ROS_class_code](https://github.com/d2289001948-jpg/ROS_class_code) main 分支 |
| 2 | 传感器避障自旋 | 已完成 | [ROS_class_code](https://github.com/d2289001948-jpg/ROS_class_code) main 分支 |
| 3 | rqt + rviz 调试 | 未完成 | — |
| 4 | 机械臂仿真 | 已完成 | [ROS_CLASS_code0](../../tree/week4) week4 分支 |
| 5 | 自主循线 + AprilTag + 手势识别 | 已完成 | [ROS_CLASS_code0](../../tree/week5) week5 分支 + week4 分支的 dhy_gesture_pkg |
| 6 | 自动顺序导航 A/B | 已完成 | [ROS_CLASS_code0](../../tree/week6) week6 分支 |
| 7 | 语音控制导航 A/B | 已完成 | [ROS_CLASS_code0](../../tree/week7) week7 分支 |

## 硬件平台

- 机器人底盘：全向轮小车
- 传感器：激光雷达、RGB-D 摄像头、IMU、碰撞/TOF 传感器
- 执行器：多轴机械臂（Week 4）
- 计算平台：aarch64 Ubuntu 20.04 + ROS Noetic + Gazebo

## 快速开始

Your branch is up to date with 'origin/week4'.
Your branch is up to date with 'origin/week5'.
Your branch is up to date with 'origin/week6'.
Your branch is up to date with 'origin/week7'.
