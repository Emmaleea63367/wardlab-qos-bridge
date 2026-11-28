"""呈现设备和管理来源留存的本机演练记录。"""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "fixtures"


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def read_events():
    events = read_json("timeline.json")
    previous = -1
    for event in events:
        now = event["seen"]
        if now < previous or event["when"] > now:
            raise ValueError("记录到达顺序或观测时间有误")
        previous = now
        yield event


def emit(value):
    print(json.dumps(value, ensure_ascii=False, separators=(",", ":")), flush=True)


def peer():
    equipment = read_json("sites.json")["readings"]
    received = {}
    for line in sys.stdin:
        try:
            request = json.loads(line)
            device = request["name"]
            operation = request["op"]
            if operation == "read":
                value = {"name": device, "reading": equipment[device]}
            elif operation == "submit":
                equipment[device]
                reference = request["reference"]
                document = request["document"]
                if not isinstance(document, dict):
                    raise ValueError("提交内容必须是 JSON 对象")
                key = (device, reference)
                if key in received and received[key] != document:
                    raise ValueError("设备请求号已使用")
                received[key] = document
                value = {"name": device, "reference": reference, "receipt": "received"}
            else:
                raise ValueError("未知本地设备操作")
        except (ValueError, KeyError, TypeError) as error:
            value = {"error": str(error)}
        emit(value)


def main():
    parser = argparse.ArgumentParser(description="读取本地演练来源记录")
    parser.add_argument("--peer", action="store_true", help="从标准输入读设备命令")
    parser.add_argument("--kind", help="只读取这一来源类型")
    args = parser.parse_args()
    if args.peer:
        peer()
        return
    for event in read_events():
        if args.kind is None or event["kind"] == args.kind:
            emit(event)


if __name__ == "__main__":
    main()
