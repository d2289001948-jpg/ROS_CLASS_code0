#!/usr/bin/env python3
# =============================================================================
# nav_sequence.py — 多点顺序导航节点（A->B->Home 或 B->A->Home）
#
# 功能：订阅 /car/go_point 话题接收 "1" 或 "2" 指令，
#       按预设顺序依次导航到 A 点、B 点、起点（Home），每条路径
#       等待到达后（或 120 秒超时）才继续下一段。
#
# 指令对应顺序：
#   "1" -> A -> B -> Home
#   "2" -> B -> A -> Home
#
# 坐标说明：(x, y, yaw) — yaw 为到达后的目标朝向（弧度）
#
# 启动：rosrun dhy_class_pkg nav_sequence.py
# 注意：导航期间不重复响应新指令（cmd_received 互斥锁）
# =============================================================================

import rospy
import math
import actionlib
from std_msgs.msg import String
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from geometry_msgs.msg import Quaternion
from actionlib_msgs.msg import GoalStatus


# ======== 导航点坐标：建完新图后，用 rviz 读坐标填在这里（x, y, yaw弧度） ========
POINT_A = (1.344299,  0.015167,  0.020438)   # 导航点 A
POINT_B = (1.702754, -1.515871, -0.115095)   # 导航点 B
HOME    = (0.058173, -1.711935, -0.006233)   # 起点
# ===============================================================================


def yaw_to_quat(yaw):
    """将 yaw 偏航角（弧度）转换为 ROS 四元数。"""
    q = Quaternion()
    q.z = math.sin(yaw / 2)
    q.w = math.cos(yaw / 2)
    return q


def go_to_point(client, x, y, yaw, name="目标点"):
    """
    调用 move_base 导航到指定目标点，阻塞等待结果（最长 120 秒）。
    参数：
        client — SimpleActionClient('move_base')
        x, y   — 目标坐标
        yaw    — 目标朝向（弧度）
        name   — 目标点名称（仅用于日志）
    返回：True=到达, False=超时或失败
    """
    goal = MoveBaseGoal()
    goal.target_pose.header.frame_id = "map"
    goal.target_pose.header.stamp = rospy.Time.now()
    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y
    goal.target_pose.pose.orientation = yaw_to_quat(yaw)

    rospy.loginfo("前往 %s: x=%.3f, y=%.3f, yaw=%.3f" % (name, x, y, yaw))

    client.send_goal(goal)
    # 阻塞等待导航完成，最长等待 120 秒
    client.wait_for_result(rospy.Duration(120))

    if client.get_state() == GoalStatus.SUCCEEDED:
        rospy.loginfo("%s 到达！" % name)
        return True
    else:
        rospy.logwarn("%s 导航失败，状态码=%d" % (name, client.get_state()))
        return False


def callback(msg):
    """
    语音指令回调。
    使用 cmd_received 全局标志位防止导航期间重复响应新指令。
    """
    global cmd_received
    if cmd_received:
        return          # 上一轮导航未完成，忽略新指令
    cmd_received = True

    cmd = msg.data.strip()
    rospy.loginfo("收到指令：%s" % cmd)

    # 为每条导航序列创建独立的 move_base 客户端
    move_client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
    rospy.loginfo("等待 move_base...")
    move_client.wait_for_server()

    if cmd == "1":
        # 顺序：A -> B -> Home
        rospy.loginfo("顺序：A -> B -> 起点")
        go_to_point(move_client, *POINT_A, "点A")
        rospy.sleep(1)      # 短暂停顿，避免连续发送
        go_to_point(move_client, *POINT_B, "点B")
    elif cmd == "2":
        # 顺序：B -> A -> Home
        rospy.loginfo("顺序：B -> A -> 起点")
        go_to_point(move_client, *POINT_B, "点B")
        rospy.sleep(1)
        go_to_point(move_client, *POINT_A, "点A")
    else:
        rospy.logwarn("未知指令：%s（仅支持 1 / 2）" % cmd)
        cmd_received = False
        return

    rospy.sleep(1)
    # 所有导航序列最后都返回起点
    go_to_point(move_client, *HOME, "起点")
    rospy.loginfo("任务完成，已返回起点")

    cmd_received = False    # 重置标志位，允许接收下一条指令


if __name__ == "__main__":
    rospy.init_node("nav_sequence")

    cmd_received = False    # 全局标志位：True 表示正在导航中

    # 订阅导航指令话题
    rospy.Subscriber("/car/go_point", String, callback)

    rospy.loginfo("多点顺序导航节点已启动：等待指令（/car/go_point '1' 或 '2'）...")
    rospy.spin()
