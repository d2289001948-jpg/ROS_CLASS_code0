# Week 4 — 机械臂仿真 (Gazebo Arm Simulation)

基于 Gazebo + ROS Control 的多轴机械臂仿真实验。

## 功能

- 6 轴机械臂 URDF 模型定义
- Gazebo 物理仿真环境启动
- 键盘控��机械臂各关节
- ROS Control 关节状态发布与控制

## 文件结构

| 包 | 文件 | 功能 |
|----|------|------|
| `dhy_arm_description` | `urdf/arm.urdf` | 机械臂 URDF 模型 |
| `dhy_arm_description` | `launch/arm_gazebo.launch` | Gazebo 仿真启动文件 |
| `dhy_arm_description` | `config/arm_controllers.yaml` | 关节控制器参数 |
| `dhy_arm_description` | `config/joint_state.yaml` | 关节状态发布器配置 |
| `dhy_arm_description` | `scripts/arm_keyboard_ctrl.py` | 键盘控制机械臂节点 |
| `dhy_arm_description` | `meshes/arm/` | 机械臂各连杆 STL 模型文件 |
| `dhy_robot_description` | `urdf/` | 基础机器人 URDF/Xacro 模型 |
| `dhy_robot_description` | `launch/display.launch` | Rviz 显示机器人模型 |
| `dhy_robot_description` | `launch/gazebo.launch` | Gazebo 基础仿真 |

## 启动

```bash
# 终端 1：启动 Gazebo 机械臂仿真
roslaunch dhy_arm_description arm_gazebo.launch

# 终端 2：键盘控制机械臂关节
rosrun dhy_arm_description arm_keyboard_ctrl.py

# 查看机器人模型（Rviz）
roslaunch dhy_robot_description display.launch
```

## 依赖

- ROS Noetic
- Gazebo
- ros_control
- joint_state_publisher
- robot_state_publisher

## 备注

本分支为完整工作空间（包含 build/devel），其他实验代码也在此空间中：

| 包 | 文件 | 所属周 |
|----|------|--------|
| `clas_pkg` | `odom_square.cpp` | Week 1 — 里程计方形（代码已在 [ROS_class_code](https://github.com/d2289001948-jpg/ROS_class_code)） |
| `dhy_class_pkg` | `follow_line.py` 等 | Week 5 — 自主循线（代码在 week5 分支） |
| `dhy_gesture_pkg` | `apriltag_follow.py` 等 | Week 5 — AprilTag + 手势识别 + 机械臂抓取（代码在 week5 分支和本分支） |

建议以各周的独立分支为主要代码来源，本分支作为完整工作空间备份。
