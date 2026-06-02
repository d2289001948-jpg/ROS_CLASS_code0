#!/usr/bin/env python3
import rospy
from dynamic_reconfigure.server import Server
from dhy_pkg3.cfg import TutorialsConfig
from geometry_msgs.msg import Twist


class DynamicSpeedController:
    def __init__(self):
        # 初始化节点
        rospy.init_node("dynamic_speed_controller")

        # 动态参数配置服务端，绑定回调
        self.server = Server(TutorialsConfig, self.reconfigure_callback)

        # 发布者：控制小乌龟速度的话题（可动态修改）
        self.cmd_pub = rospy.Publisher("/turtle1/cmd_vel", Twist, queue_size=10)

        # 当前速度值
        self.speed = 0.5  # 默认速度 = double_param 默认值

        rospy.loginfo("动态速度控制节点已启动，可用 rqt_reconfigure 调整参数")
        rospy.loginfo("发布话题: /turtle1/cmd_vel")

    def reconfigure_callback(self, config, level):
        """动态参数变化时的回调函数"""
        rospy.loginfo(
            "参数更新: int=%d, double=%.2f, str=%s, bool=%s, size=%d",
            config["int_param"],
            config["double_param"],
            config["str_param"],
            config["bool_param"],
            config["size"],
        )
        # 用 double_param 作为小乌龟的线速度
        self.speed = config["double_param"]
        return config

    def run(self):
        rate = rospy.Rate(10)  # 10 Hz
        while not rospy.is_shutdown():
            cmd_vel = Twist()
            cmd_vel.linear.x = self.speed
            self.cmd_pub.publish(cmd_vel)
            rate.sleep()


if __name__ == "__main__":
    controller = DynamicSpeedController()
    controller.run()
