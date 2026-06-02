# Week 3：ROS 参数/动态参数 & 调试/可视化工具实验

本工作空间包含 **第三周** ROS 课程的两个实验内容：

| 实验 | 内容 | 对应 PDF |
|------|------|----------|
| 第三周（上） | 参数与动态参数实验 | 参数与动态参数实验.pdf |
| 第三周（下） | ROS 调试与可视化工具实验 | ROS 调试与可视化工具实验.pdf |

---

## 实验一：参数与动态参数

### 5.1 C++ 参数节点

`dynamic_reconfigure.cpp` — 使用 C++ 实现 dynamic_reconfigure 服务端，打印参数更新信息。

### 5.2 Python 参数节点

`ros_param.py` — Python 实现，演示 ROS 参数服务器的 get / set / delete / has / list 操作。

### 5.3 配置动态参数

`cfg/Tutorials.cfg` — 定义 5 个动态参数：
- `int_param`（int，0-100，默认 50）
- `double_param`（double，0-1，默认 0.5）
- `str_param`（string，默认 "Hello World"）
- `bool_param`（bool，默认 True）
- `size`（枚举：Small/Medium/Large/ExtraLarge）

### 5.4 动态配置小乌龟速度

`ros_dynamic_speed.cpp` (C++) 和 `ros_param.py` (Python) — 通过 dynamic_reconfigure 实时调节 `double_param`，发布 `/turtle1/cmd_vel` 控制小乌龟移动速度。

### 5.5 动态配置机器人速度

将 `/turtle1/cmd_vel` 话题改为机器人底盘速度话题即可控制机器人移动。

---

## 实验二：调试与可视化工具

### 5.1 C++ 日志节点

`dynamic_reconfigure.cpp` 中使用 `ROS_INFO` 等宏输出日志。

### 5.2 Python 日志节点

`ros_log.py` — 使用 Python 输出 5 个日志级别：
- `rospy.logdebug()` — DEBUG
- `rospy.loginfo()` — INFO
- `rospy.logwarn()` — WARN
- `rospy.logerr()` — ERROR
- `rospy.logfatal()` — FATAL

### 5.3 ~ 5.5 rqt / rviz / 综合练习

使用 rqt_reconfigure、rqt_graph、rqt_plot、rqt_image_view、rqt_tf_tree、rviz 等工具调试机器人。

---

## 项目结构

```
week3/
├── .catkin_workspace              # catkin 工作空间标记
├── src/
│   ├── CMakeLists.txt             # 顶层工作空间 CMake（catkin 软链接）
│   └── dhy_pkg3/
│       ├── CMakeLists.txt         # 功能包编译规则
│       ├── package.xml            # 功能包信息（依赖 dynamic_reconfigure, geometry_msgs）
│       ├── cfg/
│       │   └── Tutorials.cfg      # dynamic_reconfigure 参数定义
│       ├── launch/
│       │   └── parameter.launch   # 启动文件
│       ├── scripts/
│       │   ├── ros_param.py       # 动态速度控制节点（Python）
│       │   └── ros_log.py         # 日志打印节点（Python）
│       └── src/
│           ├── dynamic_reconfigure.cpp   # 动态参数服务端（C++）
│           └── ros_dynamic_speed.cpp     # 动态速度控制节点（C++）
└── README.md
```

---

## 编译与运行

### 环境要求

- ROS Noetic
- turtlesim
- rqt_reconfigure

### 编译

```bash
source /opt/ros/noetic/setup.bash
cd ~/week3
catkin_make
source devel/setup.bash
```

### 运行

**1. Python 动态速度控制（rqt 调参）：**

```bash
# 终端 1：启动 ROS Master
roscore

# 终端 2：启动小乌龟
rosrun turtlesim turtlesim_node

# 终端 3：启动动态速度控制节点
roslaunch dhy_pkg3 parameter.launch

# 终端 4：打开 rqt 动态调参界面，拖动 double_param 滑块
rosrun rqt_reconfigure rqt_reconfigure
```

**2. C++ 版本：**

```bash
rosrun dhy_pkg3 ros_dynamic_speed_node
rosrun dhy_pkg3 dynamic_reconfigure_node
```

**3. 日志节点：**

```bash
rosrun dhy_pkg3 ros_log.py
```

---

## 实验报告要点

### 原理探究
1. ROS 参数服务器用于存储节点的配置数据，支持全局/私有作用域
2. ROS 参数 vs 主题/服务：参数适合静态配置，主题适合连续数据流，服务适合请求-响应
3. dynamic_reconfigure 允许运行时修改参数，节点通过回调函数即时响应变化

### 思考与讨论
1. 参数最佳实践：避免频繁写入参数服务器（非实时设计），使用私有参数隔离不同节点
2. 动态参数适用于需要在线调优的场景（PID 参数、速度限制、阈值等）
3. launch 文件统一管理参数配置，提升可维护性
