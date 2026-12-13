import can
import pytest
import allure

@allure.feature("车载通信: 总线仿真测试")
class TestCanBus:

    @allure.story("CAN报文收发与解析")
    @allure.title("模拟发送车速报文并验证接收结果")
    def test_virtual_can_message(self):
        # 1. 创建虚拟总线（重点：创建两个实例，模拟两个不同的物理节点）
        # 一个模拟发送端（如ECU），一个模拟接收端（如测试台架）
        bus_sender = can.interface.Bus(interface='virtual', channel='test_channel')
        bus_receiver = can.interface.Bus(interface='virtual', channel='test_channel')

        with allure.step("构造一帧模拟车速的CAN报文"):
            msg = can.Message(
                arbitration_id=0x123,
                data=[0x00, 0x3C],
                is_extended_id=False,
            )

        with allure.step(f"向虚拟总线发送报文: ID={hex(msg.arbitration_id)}, Data={msg.data}"):
            # 2. 发送端发送报文
            bus_sender.send(msg)

        with allure.step("从虚拟总线接收报文并断言"):
            # 3. 接收端接收报文
            receive_msg = bus_receiver.recv(timeout=1.0)

            # 4. 断言验证
            assert receive_msg is not None, "未接收到CAN报文"
            assert receive_msg.arbitration_id == 0x123, "CAN ID 不匹配"

            # 解析数据
            speed = receive_msg.data[1]
            assert speed == 60, f"车速解析错误，预期60，实际{speed}"

            print(f"\n成功接收并解析报文！ 车速为: {speed} km/h")

        # 5. 关闭总线 (两个都要关)
        bus_sender.shutdown()
        bus_receiver.shutdown()