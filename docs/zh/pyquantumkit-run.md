# pyquantumkit-run

pyquantumkit-run是一个跨平台的量子线路和量子程序执行器，用于将PyQuantumKit编写的程序提交到主流量子云平台上执行，并取回运行结果。

pyquantumkit-run的安装包独立于pyquantumkit，可利用`pip install`命令进行安装：

```sh
pip install pyquantumkit-run
```

pyquantumkit-run的必要依赖是pyquantumkit，可选依赖是所需要运行的目标量子开发框架。目前支持如下可选依赖：

```
qiskit = ["qiskit","qiskit-aer"]
pyqpanda3 = ["pyqpanda3"]
quafu = ["pyquafu"]
quafu-sdk = ["quafu-sdk"]
cqlib = ["cqlib"]
iqm = ["iqm-client[qiskit]"]
openquantum = ["openquantum-sdk"]
wuyue = ["wuyue", "qiskit"]
```

可以在安装pyquantumkit-run的同时安装受所需的量子开发框架，例如，使用如下命令在安装pyquantumkit-run的同时安装qiskit：

```sh
pip install "pyquantumkit-run[qiskit]"
```

pyquantumkit-run由中国科学院高能物理研究所计算中心孙玮负责维护，联系邮箱：
[sunwei@ihep.ac.cn](mailto:sunwei@ihep.ac.cn)

## 一次编写，到处运行

pyquantumkit-run 提供了统一的 `run()` 方法。运行时会读取命令行中的 `-provider`、`-backend` 和 `-shots` 等参数，因此切换本地模拟器或量子真机不需要修改程序：

```python
import pyquantumkit as PQK
from pqk_run import run

circuit = PQK.CircuitIO(2, 2)
PQK.apply_gate(circuit, 'H', [0])
PQK.apply_gate(circuit, 'CX', [0, 1])
PQK.apply_measure(circuit, [0, 1], [0, 1])

result = run(circuit)
print(result.counts)
```

使用 Qiskit 或 Quafu 本地模拟器运行：

```sh
python test.py -provider qiskit -backend local -shots 1024
python test.py -provider quafu -backend local -shots 1024
```

使用本源量子或 Quafu 云平台时，先设置 `PK_API_KEY`，再指定提供商和量子真机名称：

```sh
export PK_API_KEY=xxx
python test.py -provider originq -backend WK_C180
python test.py -provider quafu -backend Shenglian
```

也可以通过 `-api-key-file <路径>` 读取密钥文件。提交云端任务前，程序会调用相应平台的 API 查询当前可用设备；如果 `-backend` 指定的名称不存在，会报告错误并列出可用名称，不会提交任务。

执行 `python test.py -h` 可以查看所有运行参数，也可以在代码中显式传入 `provider`、`backend`、`shots`、`api_key` 和 `api_key_file`；显式参数优先于命令行参数。
