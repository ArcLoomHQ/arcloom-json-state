# arcloom-json-state

把单次运行的任务和工具历史写入 JSON 文件，便于检查最后一次状态快照。

**Python 3.9+** · [版本 0.1.2](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom .
```

## 快速开始

在临时目录写入状态，再从文件读回任务编号。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from arcloom.contracts import Task
from arcloom_json_state import JsonStateStore

with TemporaryDirectory() as folder:
    store = JsonStateStore(Path(folder))("run-1", Task("order", "check"))
    print(store.load().task.task_id)
```

预期输出

```text
order
```

## 使用说明

0.1.2 配合内核 0.1.21 保存 `State.records`。读取旧文件时记录为空，不根据处理后的观察补写执行事实。升级时保留旧快照和装配锁。旧写入器会丢弃新字段，已经迁移的运行请继续用新版读写。参见[拒绝记录与旧文件对照](tests/test_records.py)。

带原生调用编号的 LinkedObservation 在写入和重开快照后仍保留对应的工具名与参数。快照含用户输入与工具数据，只存入受控本地目录。对外审阅时使用 arcloom-inspect 的 export_review，不要分享原始快照。

使用 `state_store=JsonStateStore(Path("results/state"))` 保存每次运行的状态。读取已有快照用 `JsonState(path).load()`。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
