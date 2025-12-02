#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.task import Future
from std_srvs.srv import Empty

class WaitForTopicNode(Node):
    def __init__(self):
        super().__init__('wait_for_topic_node')
        self.get_logger().info('Waiting for /tf to become available...')

        self.timer = self.create_timer(0.5, self.check_topic)

    def check_topic(self):
        topics = self.get_topic_names_and_types()
        topic_names = [name for name, _ in topics]

        if '/tf' in topic_names or '/tf_static' in topic_names:
            self.get_logger().info('/tf is available! Launching Nav2...')
            self.launch_nav2()
            self.timer.cancel()

    def launch_nav2(self):
        # Call a service, publish a command, or whatever you want to launch Nav2
        # Simple idea: just exit, and a TimerAction can launch nav2 after this node exits
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    node = WaitForTopicNode()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
