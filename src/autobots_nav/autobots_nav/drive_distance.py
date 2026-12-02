import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from nav_msgs.msg import Odometry
class DriveDistance(Node):
    def __init__(self):
        super().__init__('drive_distance')
        self.pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        self.sub = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)

        self.declare_parameter('speed', 0.1)      # name, default value
        self.declare_parameter('distance', 0.5)
        self.speed = self.get_parameter('speed').value
        self.target = self.get_parameter('distance').value
        self.get_logger().info(f'speed={self.speed} m/s, distance={self.target} m')
        
        self.start_xy = None   # filled in by the first /odom message
        self.traveled = 0.0
        self.done = False
        self.timer = self.create_timer(0.1, self.tick)
        self.get_logger().info('Waiting for /odom...')
    def odom_callback(self, msg):
        p = msg.pose.pose.position
        if self.start_xy is None:
            self.start_xy = (p.x, p.y)
            self.get_logger().info(f'Start: x={p.x:.2f}, y={p.y:.2f}')
        self.traveled = math.hypot(p.x - self.start_xy[0], p.y - self.start_xy[1])
    def tick(self):
        if self.start_xy is None:      # don't move until we know where we started
            return
        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link'
        if self.traveled < self.target:
            msg.twist.linear.x = self.speed
        else:
            self.done = True
            self.get_logger().info(f'Stopped after {self.traveled:.3f} m')
        self.pub.publish(msg)
def main():
    rclpy.init()
    node = DriveDistance()
    while rclpy.ok() and not node.done:
        rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()