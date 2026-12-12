# pyquantumkit-run

pyquantumkit-run is a cross-platform quantum circuit and quantum program executor, used to submit programs written with PyQuantumKit to mainstream quantum cloud platforms for execution and to retrieve the running results.

The installation package of pyquantumkit-run is independent of pyquantumkit, and can be installed using the `pip install` command:

```sh
pip install pyquantumkit-run
```

The required dependency of pyquantumkit-run is pyquantumkit, and the optional dependencies are the target quantum development frameworks to be run. The following optional dependencies are currently supported:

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

You can install the required quantum development framework at the same time as installing pyquantumkit-run. For example, use the following command to install qiskit at the same time as installing pyquantumkit-run:

```sh
pip install "pyquantumkit-run[qiskit]"
```

pyquantumkit-run is maintained by Sun Wei of the Computing Center of the Institute of High Energy Physics, Chinese Academy of Sciences. Contact email:
[sunwei@ihep.ac.cn](mailto:sunwei@ihep.ac.cn)

## Write once, run anywhere

pyquantumkit-run provides a unified `run()` method. At runtime it reads the `-provider`, `-backend`, and `-shots` parameters from the command line, so switching between a local simulator or a real quantum device does not require modifying the program:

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

Run with the Qiskit or Quafu local simulator:

```sh
python test.py -provider qiskit -backend local -shots 1024
python test.py -provider quafu -backend local -shots 1024
```

When using the Origin Quantum or Quafu cloud platform, first set `PK_API_KEY`, then specify the provider and the name of the real quantum device:

```sh
export PK_API_KEY=xxx
python test.py -provider originq -backend WK_C180
python test.py -provider quafu -backend Shenglian
```

You can also read the key file through `-api-key-file <path>`. Before submitting a cloud task, the program calls the API of the corresponding platform to query the currently available devices; if the name specified by `-backend` does not exist, it reports an error and lists the available names without submitting the task.

Executing `python test.py -h` can view all the running parameters, and you can also explicitly pass `provider`, `backend`, `shots`, `api_key`, and `api_key_file` in the code; explicit parameters take priority over command-line parameters.