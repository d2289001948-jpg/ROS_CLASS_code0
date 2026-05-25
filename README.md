# Week 5 — 自主循线 + AprilTag 视觉识别 + 手势控制 + 机械臂抓取

## 本分支文件

| 文件 | 功能 |
|------|------|
| `follow_line.py` | 基于 HSV 颜色阈值分割的视觉循线，比例控制器输出 /cmd_vel |

## 关联文件（在 week4 分支的工作空间中）

> 以下文件因历史原因存放在 [week4 分支](../../tree/week4/dhy_class_3/src/) 的 dhy_class_3 工作空间中，点击文件名直接跳转查看代码：

### AprilTag 视觉识别

| 文件 | 功能 | 跳转 |
|------|------|------|
| `apriltag_follow.py` | AprilTag 标签跟踪，视觉伺服使小车逼近目标标签 | [查看](../../blob/week4/dhy_class_3/src/dhy_gesture_pkg/scripts/apriltag_follow.py) |

### 手势识别控制

| 文件 | 功能 | 跳转 |
|------|------|------|
| `gesture_movement.py` | 手势识别控制机械臂或小车移动 | [查看](../../blob/week4/dhy_class_3/src/dhy_gesture_pkg/scripts/gesture_movement.py) |
| `upros_gesture.py` | 手势识别基础库 | [查看](../../blob/week4/dhy_class_3/src/dhy_gesture_pkg/scripts/upros_gesture.py) |

### 机械臂抓取

| 文件 | 功能 | 跳转 |
|------|------|------|
| `tag_follow_grab.py` | AprilTag 跟踪 + 机械臂自动抓取（Python） | [查看](../../blob/week4/dhy_class_3/src/dhy_gesture_pkg/scripts/tag_follow_grab.py) |
| `tag_grab.cpp` | 语音触发机械臂抓取节点（C++） | [查看](../../blob/week4/dhy_class_3/src/dhy_gesture_pkg/src/tag_grab.cpp) |

## 启动

### 自主循线
```bash
rosrun dhy_class_pkg follow_line.py
rostopic pub /enable_move std_msgs/Int16 "data: 1"
```

### AprilTag 跟踪 + 抓取（需 week4 分支的完整 dhy_class_3 工作空间）
```bash
cd dhy_class_3
roslaunch upros_bringup recognize_apriltag.launch
rosrun dhy_gesture_pkg tag_follow_grab.py      # Python 版
rosrun dhy_gesture_pkg tag_grab_node           # C++ 版
```

## 视觉循线原理

```
Camera -> BGR to HSV -> 蓝色阈值分割 -> 中值滤波 -> 质心计算
  -> err = cx - w/2 -> angular_z = -err/120, linear_x = 0.2 -> /cmd_vel
```

## 依赖

- ROS Noetic + OpenCV + cv_bridge
- apriltag Python 库
- upros_bringup + upros_arm
