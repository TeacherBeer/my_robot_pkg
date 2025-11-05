import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    """
    Subscriber Node: รับข้อความจาก Topic 'topic'
    """
    def __init__(self):
        # 🟢 โครงสร้างพื้นฐาน 2: การตั้งชื่อ Node
        super().__init__('minimal_subscriber')
        
        # 🟡 ส่วนที่แตกต่าง: การสร้าง Subscriber และกำหนด Callback
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # ป้องกัน unused variable warning

    def listener_callback(self, msg):
        """Callback ที่ถูกเรียกเมื่อได้รับข้อความใหม่"""
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    # 🟢 โครงสร้างพื้นฐาน 3: การจัดการ ROS 2 Lifecycle
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    
    try:
        rclpy.spin(minimal_subscriber) # รัน Node และรอ Callback (Subscription)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_subscriber.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()