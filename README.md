# Week 7 — 语音控制导航 (Voice -> A/B)

## 功能

用户说出"A点"或"B点"，语音识别后自动触发顺序导航（A->B->HOME 或 B->A->HOME）。语音节点为一次性触发，匹配到指令后立即关闭监听，防止导航过程中语音干扰。

## 数据流

```
/speech/result (语音识别)
       |
       v
voice_to_point.py    <- 匹配 "A"->"1", "B"->"2"，匹配后立即关闭语音监听
       |
       |  /car/go_point (String)
       v
car_go_ab.py         <- 状态机: GO_TO_FIRST -> GO_TO_SECOND -> GO_HOME -> IDLE
```

## 文件

| 文件 | 功能 |
|------|------|
| `voice_to_point.py` | 语音->导航桥接节点，匹配 A/B 后发布指令并取消订阅 |
| `car_go_ab.py` | 主状态机，move_base 顺序导航 |
| `voice_cmd_decoder.py` | 中文 NLP 解码器（jieba 分词 + 意图提取） |
| `point_tokenizer.py` | A/B 关键词匹配工具类 |

## 启动

```bash
# 终端 1：底盘驱动 + 导航栈
source ~/upros_class_code/devel/setup.bash
source ~/dhy_ros_class_ws/devel/setup.bash
roslaunch upros_bringup bringup_w2a.launch
roslaunch upros_navigation navigation.launch

# 终端 2：语音识别
source ~/upros_class_code/devel/setup.bash
roslaunch upros_chat speech_to_word.launch

# 终端 3：语音 + 导航
source ~/upros_class_code/devel/setup.bash
source ~/dhy_ros_class_ws/devel/setup.bash
rosrun dhy_class_pkg voice_to_point.py &
rosrun dhy_class_pkg car_go_ab.py
```

## 使用

对着麦克风说 **"去A点"** 或 **"去B点"**，小车自动完成 A->B->HOME（或 B->A->HOME）导航。

每次语音触发后需要重启 `voice_to_point.py`（节点匹配后自动关闭）。

## 导航点坐标

| 点 | x | y | yaw |
|----|---|---|-----|
| A | 1.275339 | 1.672951 | -0.007596 |
| B | 1.672486 | 0.302585 | 1.270203 |
| HOME | 0.110518 | 0.059133 | -0.196284 |

## 依赖

- ROS Noetic + move_base
- jieba（pip install jieba）
- upros_chat（语音识别）
- upros_bringup（底盘驱动）
- upros_navigation（地图 + 导航配置）
