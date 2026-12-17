import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from action_msgs.msg import GoalStatus, GoalStatusArray
from std_msgs.msg import String


class NavigationObserver(Node):

    def __init__(self):
        super().__init__('chair_voice_observer')

        self.active_goals = set()

        self.voice_pub = self.create_publisher(
            String, '/voice_announcement', 10
        )

        qos = QoSProfile(
            depth=10,
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.VOLATILE
        )

        self.subscription = self.create_subscription(
            GoalStatusArray,
            '/navigate_to_pose/_action/status',
            self.status_callback,
            qos
        )

        self.get_logger().info('Chair voice observer ready')

    def speak(self, text):
        msg = String()
        msg.data = text
        self.voice_pub.publish(msg)
        self.get_logger().info(text)

    def status_callback(self, msg):

        for goal in msg.status_list:

            goal_id = bytes(goal.goal_info.goal_id.uuid)
            status = goal.status

            if status in (
                GoalStatus.STATUS_ACCEPTED,
                GoalStatus.STATUS_EXECUTING
            ):
                if goal_id not in self.active_goals:
                    self.active_goals.add(goal_id)
                    self.speak('Proceeding to the destination.')

            elif goal_id in self.active_goals:

                if status == GoalStatus.STATUS_SUCCEEDED:
                    self.active_goals.remove(goal_id)
                    self.speak('We have arrived.')

                elif status == GoalStatus.STATUS_CANCELED:
                    self.active_goals.remove(goal_id)
                    self.speak('Navigation cancelled.')

                elif status == GoalStatus.STATUS_ABORTED:
                    self.active_goals.remove(goal_id)
                    self.speak('Unable to reach the destination.')


def main(args=None):
    rclpy.init(args=args)
    node = NavigationObserver()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
