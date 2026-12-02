import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
class DriveForward(Node):
    def __init__(self):
        super().__init__('drive_forward')                    # node name
        self.pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        self.speed = -.3      # m/s
        self.duration = 10.0   # seconds -> about 0.2 m
        self.start = self.get_clock().now()
        self.done = False
        self.timer = self.create_timer(0.1, self.tick)      # call tick() 10x per second
        self.get_logger().info('Driving forward...')
    def tick(self):
        elapsed = (self.get_clock().now() - self.start).nanoseconds / 1e9
        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link'
        if elapsed < self.duration:
            msg.twist.linear.x = self.speed
        else:
            self.done = True              # msg stays all zeros = stop
            self.get_logger().info('Stopped.')
        self.pub.publish(msg)
def main():
    rclpy.init()
    node = DriveForward()
    while rclpy.ok() and not node.done:
        rclpy.spin_once(node)             # let ROS run the timer
    node.destroy_node()
    rclpy.shutdown()