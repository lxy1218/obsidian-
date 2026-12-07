"""
第7章 面向对象 - 练习24：抽象类
知识点：abc模块、ABC基类、@abstractmethod装饰器

题目描述：
    抽象类不能被实例化，它只是定义"接口规范"，
    强制要求子类必须实现特定方法。

    请完成以下任务：
    1. 用 abc 模块定义抽象类 Payment（支付方式）
    2. 定义抽象方法 pay(amount) 和 refund(amount)
    3. 定义子类 WechatPay（微信支付），实现所有抽象方法
    4. 定义子类 Alipay（支付宝），实现所有抽象方法
    5. 尝试直接实例化 Payment，观察报错
    6. 定义一个不完整的子类（只实现一个方法），观察报错

预期输出示例：
    === 抽象类测试 ===
    不能直接实例化抽象类: Can't instantiate abstract class...
    [微信支付] 支付 99.9 元成功 ✅
    [支付宝] 支付 199.0 元成功 ✅
    [支付宝] 退款 50.0 元成功 ✅
    不完整的子类也不能实例化: Can't instantiate abstract class...
"""

# TODO: 你的代码写在这里
