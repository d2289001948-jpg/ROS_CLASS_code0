# Week 6 — 自动顺序导航 (A/B -> HOME)

## 功能

纯导航状态机，无需语音输入。订阅 `/car/go_point` 话题接收指令，自动按顺序导航到 A、B 两个目标点并返回起点。

## 指令

| 指令 | 流程 |
|------|------|
| `"1"` | A -> B -> HOME |
| `"2"` | B -> A -> HOME |

## 状态机

```
IDLE -> GO_TO_FIRST -> GO_TO_SECOND -> GO_HOME -> IDLE
```

## 文件

| 文件 | 功能 |
|------|------|
| `car_go_ab.py` | 主状态机：4 状态（IDLE/GO_TO_FIRST/GO_TO_SECOND/GO_HOME），move_base 导航 |
| `nav_sequence.py` | 备选方案：纯顺序调用导航，不含显式状态机 |

## 启动

```bash
source ~/dhy_ros_class_ws/devel/setup.bash
source ~/upros_class_code/devel/setup.bash
rosrun dhy_class_pkg car_go_ab.py
```

## 导航点坐标

| 点 | x | y | yaw |
|----|---|---|-----|
| A | 1.275339 | 1.672951 | -0.007596 |
| B | 1.672486 | 0.302585 | 1.270203 |
| HOME | 0.110518 | 0.059133 | -0.196284 |

## 依赖

- ROS Noetic + move_base
- 底盘驱动 + 激光雷达 + 地图已加载
