import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    """
    Publisher Node: ส่งข้อความ "Hello ROS 2!" ทุก 0.5 วินาที
    """
    def __init__(self):
        # 🟢 โครงสร้างพื้นฐาน 2: การตั้งชื่อ Node
        super().__init__('minimal_publisher')
        
        # 🟡 ส่วนที่แตกต่าง: การสร้าง Publisher
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        
        # 🟡 ส่วนที่แตกต่าง: การสร้าง Timer เพื่อส่งข้อมูลซ้ำๆ
        timer_period = 0.5  # วินาที
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        """Callback ที่ถูกเรียกเมื่อ Timer ครบกำหนด"""
        msg = String()
        msg.data = f'Hello ROS 2! Count: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1

def main(args=None):
    # 🟢 โครงสร้างพื้นฐาน 3: การจัดการ ROS 2 Lifecycle
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    
    try:
        rclpy.spin(minimal_publisher) # รัน Node และรอ Callback (Timer)
    except KeyboardInterrupt:
        pass
    finally:
        minimal_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()