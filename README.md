# Week 5 — 自主循线 (Vision-based Line Following)

## 功能

基于 HSV 颜色阈值分割的视觉循线。摄像头实时采集图像，提取指定颜色线条的中心坐标偏差，通过比例控制器输出 `/cmd_vel` 使小车沿线条前进。

## 原理

```
Camera (/camera/color/image_raw)
    |
    v
BGR -> HSV 色彩空间转换
    |
    v
HSV 颜色阈值分割 (蓝色线条)
    |
    v
中值滤波去噪 + 仅保留图像底部 1/6 区域
    |
    v
计算轮廓矩 -> 质心 cx
    |
    v
err = cx - w/2 (线条中心偏差)
    |
    v
linear_x = 0.2 m/s, angular_z = -err / 120
    |
    v
/cmd_vel (Twist)
```

## 文件

| 文件 | 功能 |
|------|------|
| `follow_line.py` | 主节点：视觉循线 + 比例控制 |

## 关键参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| hmin/hmax | 15/25 | 蓝色色调范围 |
| smin/smax | 120/160 | 饱和度范围 |
| vmin/vmax | 130/210 | 明度范围 |
| linear_x | 0.2 m/s | 前进速度 |
| angular_z | -err/120 | 角速度比例控制 |
| search_top | 5*h/6 | 只搜索图像底部 1/6 |

## 启动

```bash
# 终端 1：底盘驱动 + 摄像头
source ~/upros_class_code/devel/setup.bash
source ~/dhy_ros_class_ws/devel/setup.bash
roslaunch voice_pkg camera.launch
roslaunch upros_bringup bringup_w2a.launch

# 终端 2：循线节点
source ~/dhy_ros_class_ws/devel/setup.bash
rosrun dhy_class_pkg follow_line.py

# 终端 3：使能移动（发送 1 开始，发送 0 停止）
rostopic pub /enable_move std_msgs/Int16 "data: 1"
```

## 可视化

```bash
# 本地 Rviz 查看掩码和检测结果
rosrun rviz rviz
# 添加 /image_mask 和 /image_result 话题
```

## 依赖

- ROS Noetic
- OpenCV + cv_bridge
- 摄像头驱动（/camera/color/image_raw）
- 底盘驱动（/cmd_vel）

## 调整 HSV 阈值

不同光照/颜色线条需要调整 HSV 参数，可通过 `rosrun rqt_reconfigure rqt_reconfigure` 动态调参，或直接修改 `follow_line.py` 中的 `self.hmin/hmax/smin/smax/vmin/vmax` 初始值。
