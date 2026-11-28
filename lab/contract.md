# 本地资料约定

时间使用整数秒。`seen` 是本地入口收到记录的时间。`when` 是消息由源设备观察到的时间。列表按收到顺序排列，同一秒内沿用列表顺序。`readings` 单项列在后面的记录属于单独来源，它们的顺序不代表其他来源已经知道这些变化。

MQTT 5 实验端提供已解包的逻辑控制报文，网络字段储存在 `frame` 对象。`side` 标记总线身份，`connection` 随重连变化，`session` 是代理端确认的持续会话代次。`packet` 是 MQTT 传输方向内的包标识。`topic_alias` 到连接截止即失效。`sequence` 只在 `instrument` 上有序。`retained` 标示此发布可成为主题长期值。`frame` 的原始载荷用 `value` 表达，作为实验读数直接使用。
仪器交来 PUBLISH 后，接管端返回 PUBREC。对方确认 PUBREL 后可处理该次应用交付，最终给 PUBCOMP。实验教室的总线选择延到 PUBREL 才把已存的内容交给应用，独立取消须以各总线实际支持的操作为准。模拟对端收件会报回这些独立阶段，并标明会话是否继续。`forget` 事件反映对端对会话或保留读数的实际处置。设备未开放的独立操作不能假设会成功。`map` 表的映射以课组和对端为范围，`authority` 则是对应读数序号范围的批准。授权区间端点均包括。
各对端的 `readings` 记录当前回路上的会话代次和支持的 `drop_pending`、`remove_retained` 状态。与之交换的回执字段采用 `session`、`connection`、`packet` 和报文 `type`，其他字段随发布内容。

通过 `python3 -m lab.feed --peer` 与资料中的本地设备交互。每行输入一项 JSON。读取用 `{"op":"read","name":"设备编号"}`，返回初始实效读数。提交用 `op: "submit"`，并带 `name`、独立 `reference` 和所交换的 `document`。同一设备请求号不能变更内容。返回的 `receipt: "received"` 是设备收件事实，现场是否执行由后续现场记录给出。演练读取器不替现场做决策。
