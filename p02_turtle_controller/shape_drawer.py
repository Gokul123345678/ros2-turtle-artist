import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import SetPen


def star(cx=5.5, cy=5.5, r=3.5):
    corners = [(cx + r * math.cos(math.pi / 2 + i * 2 * math.pi / 5),
                cy + r * math.sin(math.pi / 2 + i * 2 * math.pi / 5)) for i in range(5)]
    return [corners[(2 * i) % 5] for i in range(6)]


SHAPES = {
    'square': [(3.0, 3.0), (8.0, 3.0), (8.0, 8.0), (3.0, 8.0), (3.0, 3.0)],
    'letter_g': [(8.0, 8.0), (3.5, 8.0), (3.5, 3.0), (8.0, 3.0), (8.0, 5.5), (6.0, 5.5)],
    'star': star(),
}


def wrap(angle):
    return math.atan2(math.sin(angle), math.cos(angle))


class ShapeDrawer(Node):
    def __init__(self):
        super().__init__('shape_drawer')
        self.declare_parameter('shape', 'star')
        self.declare_parameter('k_linear', 1.5)
        self.declare_parameter('k_angular', 5.0)
        self.declare_parameter('tolerance', 0.08)
        name = self.get_parameter('shape').value
        if name not in SHAPES:
            self.get_logger().warn(f'Unknown shape {name}, using star')
            name = 'star'
        self.points = SHAPES[name]
        self.index = 0
        self.pose = None
        self.cmd = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_subscription(Pose, 'turtle1/pose', self.on_pose, 10)
        self.pen = self.create_client(SetPen, 'turtle1/set_pen')
        self.pen_is_up = False
        self.create_timer(0.02, self.control)

    def on_pose(self, msg):
        self.pose = msg

    def set_pen(self, up):
        req = SetPen.Request()
        req.r, req.g, req.b, req.width = 255, 200, 0, 4
        req.off = 1 if up else 0
        self.pen.call_async(req)

    def control(self):
        if self.pose is None or not self.pen.service_is_ready():
            return
        if self.index >= len(self.points):
            return
        if self.index == 0 and not self.pen_is_up:
            self.set_pen(up=True)
            self.pen_is_up = True
        cmd = Twist()
        if self.index < len(self.points):
            gx, gy = self.points[self.index]
            dx, dy = gx - self.pose.x, gy - self.pose.y
            distance = math.hypot(dx, dy)
            heading_error = wrap(math.atan2(dy, dx) - self.pose.theta)
            if distance < self.get_parameter('tolerance').value:
                if self.index == 0:
                    self.set_pen(up=False)
                self.index += 1
                if self.index == len(self.points):
                    self.get_logger().info('Shape finished')
            else:
                cmd.angular.z = self.get_parameter('k_angular').value * heading_error
                if abs(heading_error) < 0.15:
                    cmd.linear.x = min(
                        2.0, self.get_parameter('k_linear').value * distance)
        self.cmd.publish(cmd)


def main():
    rclpy.init()
    node = None
    try:
        node = ShapeDrawer()
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
