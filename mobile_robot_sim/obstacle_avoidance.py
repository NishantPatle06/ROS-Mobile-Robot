import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class ObstacleAvoidanceNode(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance_node')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10)
        self.get_logger().info("Obstacle Avoidance Node Started")

    def scan_callback(self, msg):
        # Very simple obstacle avoidance logic
        # Check front sector for obstacles
        # msg.ranges has 360 elements (from -180 to +180 degrees)
        # Index 180 is straight ahead. We check indices 150 to 210 (a 60-degree cone in front).
        front_ranges = msg.ranges[150:210]
        
        # Filter out inf or nan values
        valid_ranges = [r for r in front_ranges if r > 0.0 and r < float('inf')]
        
        if not valid_ranges:
            min_dist = float('inf')
        else:
            min_dist = min(valid_ranges)

        twist = Twist()
        if min_dist < 0.5:
            # Obstacle detected, turn right
            twist.linear.x = 0.0
            twist.angular.z = -0.5
            self.get_logger().info(f"Obstacle detected at {min_dist:.2f}m! Turning...")
        else:
            # Path clear, move forward
            twist.linear.x = 0.2
            twist.angular.z = 0.0

        self.publisher_.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidanceNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
