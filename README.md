# 实训读数跨总线演练

两端的数据源和 MQTT 控制报文由实验资料表示。总线资料没有设备控制载荷。

实验资料使用虚构设备、网络和业务对象。操作系统不需要修改网络设置。

`fixtures/sites.json` 保存现场的原始登记。`fixtures/timeline.json` 中保存各现场来源记录。原始字段与设备接口见 [本地资料约定](lab/contract.md)。

使用 Python 3.11。`python3 -m lab.feed` 在标准输出呈现各来源的逐条资料，`python3 -m unittest discover -s tests -v` 检查现有资料和读取端，`python3 -m compileall -q lab tests` 检查 Python 模块。
