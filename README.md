# arcloom-json-state

使用 `state_store=JsonStateStore(Path("results/state"))` 保存每次运行的状态。读取已有快照用 `JsonState(path).load()`。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
