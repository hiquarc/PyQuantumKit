# Example: Running a High-Level-Language Quantum Program on the Quafu Platform
This example demonstrates how to use PyQuantumKit to run a high-level-language quantum program containing quantum data types on an actual quantum development platform.

Here we write a quantum program that prepares and measures the quantum state
$$
\frac{1}{\sqrt{2}}\left(\ket{a} + \ket{b}\right) \otimes \frac{1}{\sqrt{2}}\left(\ket{c} + \ket{d}\right)
$$
where $a,b,c,d$ are four pre-given integers, and the length of the integers (the number of binary bits) is also pre-given. Submit the program to a simulator on the **new Quafu platform** provided by the Beijing Academy of Quantum Information Sciences ([https://quafu.com.cn/](https://quafu.com.cn/)) to run, and interpret the returned results.

## 1. Writing the high-level-language program
To express the above quantum state, we need to prepare two quantum integer variables `qnum1` and `qnum2`, and then prepare the quantum states $\frac{1}{\sqrt{2}}\left(\ket{a} + \ket{b}\right)$ and $\frac{1}{\sqrt{2}}\left(\ket{c} + \ket{d}\right)$ on them respectively. This can be done using the high-level-language quantum programming feature provided by PyQuantumKit, and the code is written as follows:

```python
import quafu
from pyquantumkit import QProgramBuilder
from pyquantumkit.program.std import *
from pyquantumkit.program.quint import *

# Input integers and their length
N = 6       # Each integer occupies 6 bits
a = 44
b = 58
c = 7
d = 19

# ---------- Main function ----------
def qmain(builder : QProgramBuilder):
    # Declare two quantum integer variables
    qnum1 = QuInt(N, 'qnum1')
    qnum2 = QuInt(N, 'qnum2')
    builder.declare_qvars(qnum1, qnum2)

    # Prepare two-value superposition states on the two quantum integer variables respectively
    qnum1.create_two_value_superposition(a, b)
    qnum2.create_two_value_superposition(c, d)

    # Measure
    builder.measure_all()
```

For convenience of demonstration, here we use global variables to directly provide the input. In this example we set the integers to use 6-bit binary representation, with input integers $a=44$, $b=58$, $c=7$, $d=19$.

## 2. Compile and export as OpenQASM 2.0 code
The new Quafu platform uses the OpenQASM 2.0 code format to submit quantum circuits, and PyQuantumKit supports exporting to OpenQASM 2.0 code. We first need to compile the high-level-language quantum program into a quantum circuit, and then export it as OpenQASM 2.0 code.

```python
# Compile the high-level-language quantum program into a quantum circuit
builder = QProgramBuilder()
builder.build(qmain)

# Convert the quantum circuit into OpenQASM 2.0 code
code = builder.get_built_circuit().export_standalone_code('OpenQASM2.0', 'qs')
print(code)     # Print the exported code
```

Here we call the `get_built_circuit()` method of the `QProgramBuilder` class object to obtain the compiled `CircuitIO` class object, and then call the `export_standalone_code()` method of the `CircuitIO` class object to export the OpenQASM 2.0 code corresponding to the quantum circuit.

Printing the exported code gives the following output:

```
// OpenQASM 2.0 code exported from PyQuantumKit
OPENQASM 2.0;
include "qelib1.inc";

qreg qs_q[12]; creg qs_c[12];
x qs_q[3];
x qs_q[5];
h qs_q[1];
x qs_q[2];
cx qs_q[1],qs_q[2];
cx qs_q[1],qs_q[4];
x qs_q[6];
x qs_q[7];
h qs_q[8];
x qs_q[10];
cx qs_q[8],qs_q[10];
measure qs_q[0] -> qs_c[0]; 
measure qs_q[1] -> qs_c[1]; 
measure qs_q[2] -> qs_c[2]; 
measure qs_q[3] -> qs_c[3]; 
measure qs_q[4] -> qs_c[4]; 
measure qs_q[5] -> qs_c[5]; 
measure qs_q[6] -> qs_c[6]; 
measure qs_q[7] -> qs_c[7]; 
measure qs_q[8] -> qs_c[8]; 
measure qs_q[9] -> qs_c[9]; 
measure qs_q[10] -> qs_c[10]; 
measure qs_q[11] -> qs_c[11];
```

## 3. Submit the OpenQASM 2.0 code to the Quafu platform, run it, and obtain the raw results
For the specific code writing of this step, please refer to the [Quafu platform user manual](https://quafu.com.cn/docs/sdk). Here we use the noiseless simulator provided by the cloud platform to run (setting the parameter `target="sim"`), with the number of repetitions (shots) set to 1024.

```python
job = quafu.submit(code, target="sim", shots=1024)
print("Job group ID:", job.id)

raw_counts = job.result().counts
print("Raw results:", raw_counts)
```

Command-line output:
```
Job group ID: u2d698e57-261116-150854
Raw results: {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
```

You can also go to the Quafu website to view more detailed running information; the raw running result of this example can be seen at:
[https://quafu.com.cn/public-tasks/9ttkq8sj9yfe](https://quafu.com.cn/public-tasks/9ttkq8sj9yfe)

![](../../imgs/quafu_website.jpg)

## 4. Interpret the raw results
For a high-level-language quantum program, the information of the quantum data types also needs to be recovered from the raw results. Call the `interpret_result_dict` method of the `QProgramBuilder` object to interpret the quantum data type information from the raw result dictionary.

**Note: The measurement results of the new Quafu platform use the read-from-the-right convention (`'r'`), which is exactly opposite to the convention of the old PyQuafu.**

```python
# Interpret the raw measurement results
interpret_counts = builder.interpret_result_dict(raw_counts, 'r')
print("Interpreted results:", interpret_counts)
```

Output:

```
Interpreted results: [({'qnum1': 44, 'qnum2': 7}, 261),
 ({'qnum1': 58, 'qnum2': 7}, 259),
 ({'qnum1': 58, 'qnum2': 19}, 252),
 ({'qnum1': 44, 'qnum2': 19}, 252)]
```

The combinations of the measurement results are exactly the four combinations (44, 7), (58, 7), (44, 19), and (58, 19), which meets the expectation.

## 5. Running on real quantum devices
The Quafu cloud platform provides several available real quantum computers; you only need to set the `target` parameter to the corresponding real device when submitting. Here we use the two real devices Baihua and Shenglian to run the above program respectively.

### Baihua
```python
# Submit to Baihua
job = quafu.submit(code, target="Baihua", shots=1024)
```

The raw running result on Baihua can be seen at:
[https://quafu.com.cn/public-tasks/aanaaa5vnn26](https://quafu.com.cn/public-tasks/aanaaa5vnn26)

The interpreted result is (already sorted by count):

```
[({'qnum1': 44, 'qnum2': 19}, 188), ({'qnum1': 58, 'qnum2': 7}, 186),
 ({'qnum1': 44, 'qnum2': 7}, 183), ({'qnum1': 58, 'qnum2': 19}, 172),
  ({'qnum1': 40, 'qnum2': 7}, 15), ({'qnum1': 58, 'qnum2': 17}, 14), ({'qnum1': 62, 'qnum2': 19}, 11), ({'qnum1': 44, 'qnum2': 3}, 11), ({'qnum1': 60, 'qnum2': 7}, 11), ({'qnum1': 40, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 6}, 10), ({'qnum1': 58, 'qnum2': 3}, 10), ({'qnum1': 42, 'qnum2': 19}, 10), ({'qnum1': 44, 'qnum2': 6}, 9), ({'qnum1': 44, 'qnum2': 18}, 8), ({'qnum1': 58, 'qnum2': 18}, 8), ({'qnum1': 50, 'qnum2': 19}, 8), ({'qnum1': 44, 'qnum2': 23}, 8), ({'qnum1': 36, 'qnum2': 7}, 7), ({'qnum1': 36, 'qnum2': 19}, 6), ({'qnum1': 44, 'qnum2': 17}, 6), ({'qnum1': 60, 'qnum2': 19}, 6), ({'qnum1': 62, 'qnum2': 7}, 5), ({'qnum1': 56, 'qnum2': 7}, 5), ({'qnum1': 42, 'qnum2': 7}, 5), ({'qnum1': 45, 'qnum2': 19}, 4), ({'qnum1': 58, 'qnum2': 39}, 4), ({'qnum1': 44, 'qnum2': 27}, 4), ({'qnum1': 58, 'qnum2': 51}, 4), ({'qnum1': 26, 'qnum2': 19}, 4), ({'qnum1': 12, 'qnum2': 7}, 3), ({'qnum1': 12, 'qnum2': 19}, 3), ({'qnum1': 45, 'qnum2': 7}, 3), ({'qnum1': 58, 'qnum2': 5}, 3), ({'qnum1': 50, 'qnum2': 7}, 3), ({'qnum1': 59, 'qnum2': 19}, 2), ({'qnum1': 58, 'qnum2': 27}, 2), ({'qnum1': 42, 'qnum2': 18}, 2), ({'qnum1': 44, 'qnum2': 15}, 2), ({'qnum1': 40, 'qnum2': 17}, 2), ({'qnum1': 62, 'qnum2': 18}, 2), ({'qnum1': 58, 'qnum2': 23}, 2), ({'qnum1': 26, 'qnum2': 7}, 2), ({'qnum1': 61, 'qnum2': 19}, 2), ({'qnum1': 62, 'qnum2': 17}, 2), ({'qnum1': 46, 'qnum2': 19}, 2), ({'qnum1': 60, 'qnum2': 51}, 2), ({'qnum1': 46, 'qnum2': 7}, 2), ({'qnum1': 59, 'qnum2': 18}, 1), ({'qnum1': 50, 'qnum2': 18}, 1), ({'qnum1': 59, 'qnum2': 6}, 1), ({'qnum1': 59, 'qnum2': 7}, 1), ({'qnum1': 44, 'qnum2': 38}, 1), ({'qnum1': 36, 'qnum2': 27}, 1), ({'qnum1': 42, 'qnum2': 39}, 1), ({'qnum1': 58, 'qnum2': 38}, 1), ({'qnum1': 18, 'qnum2': 19}, 1), ({'qnum1': 56, 'qnum2': 19}, 1), ({'qnum1': 26, 'qnum2': 27}, 1), ({'qnum1': 40, 'qnum2': 3}, 1), ({'qnum1': 62, 'qnum2': 15}, 1), ({'qnum1': 61, 'qnum2': 5}, 1), ({'qnum1': 59, 'qnum2': 27}, 1), ({'qnum1': 58, 'qnum2': 26}, 1), ({'qnum1': 58, 'qnum2': 4}, 1), ({'qnum1': 60, 'qnum2': 5}, 1), ({'qnum1': 63, 'qnum2': 19}, 1), ({'qnum1': 44, 'qnum2': 11}, 1), ({'qnum1': 44, 'qnum2': 5}, 1), ({'qnum1': 27, 'qnum2': 3}, 1), ({'qnum1': 8, 'qnum2': 19}, 1), ({'qnum1': 36, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 39}, 1), ({'qnum1': 30, 'qnum2': 7}, 1), ({'qnum1': 50, 'qnum2': 3}, 1), ({'qnum1': 12, 'qnum2': 39}, 1), ({'qnum1': 44, 'qnum2': 51}, 1), ({'qnum1': 63, 'qnum2': 7}, 1), ({'qnum1': 28, 'qnum2': 7}, 1), ({'qnum1': 12, 'qnum2': 23}, 1), ({'qnum1': 42, 'qnum2': 23}, 1), ({'qnum1': 37, 'qnum2': 7}, 1), ({'qnum1': 56, 'qnum2': 23}, 1), ({'qnum1': 26, 'qnum2': 18}, 1), ({'qnum1': 34, 'qnum2': 19}, 1), ({'qnum1': 52, 'qnum2': 19}, 1), ({'qnum1': 40, 'qnum2': 5}, 1), ({'qnum1': 59, 'qnum2': 51}, 1), ({'qnum1': 12, 'qnum2': 5}, 1), ({'qnum1': 50, 'qnum2': 23}, 1), ({'qnum1': 62, 'qnum2': 26}, 1), ({'qnum1': 32, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 37}, 1), ({'qnum1': 28, 'qnum2': 19}, 1), ({'qnum1': 56, 'qnum2': 18}, 1), ({'qnum1': 12, 'qnum2': 18}, 1), ({'qnum1': 60, 'qnum2': 6}, 1), ({'qnum1': 42, 'qnum2': 6}, 1)]
```

It can be seen that the top 4 entries are exactly the 4 result combinations (44, 7), (58, 7), (44, 19), and (58, 19) from running on the noiseless simulator, and the remaining entries come from hardware noise, which meets the expectation.

### Shenglian
```python
# Submit to Shenglian
job = quafu.submit(code, target="Shenglian", shots=1024)
```

The raw running result on Shenglian can be seen at:
[https://quafu.com.cn/public-tasks/htbyyn63j3qq](https://quafu.com.cn/public-tasks/htbyyn63j3qq)

The interpreted result is:

```
[({'qnum1': 58, 'qnum2': 7}, 165), ({'qnum1': 44, 'qnum2': 7}, 159),
 ({'qnum1': 58, 'qnum2': 19}, 131), ({'qnum1': 44, 'qnum2': 19}, 127),
 ({'qnum1': 58, 'qnum2': 23}, 32), ({'qnum1': 44, 'qnum2': 23}, 31), ({'qnum1': 62, 'qnum2': 7}, 25), ({'qnum1': 40, 'qnum2': 7}, 20), ({'qnum1': 44, 'qnum2': 3}, 18), ({'qnum1': 44, 'qnum2': 6}, 13), ({'qnum1': 44, 'qnum2': 18}, 13), ({'qnum1': 40, 'qnum2': 19}, 13), ({'qnum1': 62, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 3}, 11), ({'qnum1': 46, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 6}, 10), ({'qnum1': 46, 'qnum2': 7}, 10), ({'qnum1': 60, 'qnum2': 7}, 9), ({'qnum1': 42, 'qnum2': 7}, 7), ({'qnum1': 50, 'qnum2': 7}, 7), ({'qnum1': 42, 'qnum2': 19}, 6), ({'qnum1': 44, 'qnum2': 5}, 6), ({'qnum1': 46, 'qnum2': 23}, 6), ({'qnum1': 58, 'qnum2': 18}, 6), ({'qnum1': 45, 'qnum2': 19}, 6), ({'qnum1': 58, 'qnum2': 5}, 6), ({'qnum1': 59, 'qnum2': 7}, 6), ({'qnum1': 58, 'qnum2': 15}, 5), ({'qnum1': 12, 'qnum2': 7}, 5), ({'qnum1': 45, 'qnum2': 7}, 5), ({'qnum1': 56, 'qnum2': 7}, 5), ({'qnum1': 50, 'qnum2': 19}, 5), ({'qnum1': 44, 'qnum2': 27}, 5), ({'qnum1': 58, 'qnum2': 27}, 4), ({'qnum1': 44, 'qnum2': 15}, 4), ({'qnum1': 56, 'qnum2': 19}, 4), ({'qnum1': 60, 'qnum2': 19}, 4), ({'qnum1': 36, 'qnum2': 7}, 4), ({'qnum1': 40, 'qnum2': 23}, 3), ({'qnum1': 34, 'qnum2': 23}, 3), ({'qnum1': 26, 'qnum2': 7}, 3), ({'qnum1': 41, 'qnum2': 19}, 3), ({'qnum1': 59, 'qnum2': 19}, 3), ({'qnum1': 36, 'qnum2': 19}, 3), ({'qnum1': 62, 'qnum2': 6}, 3), ({'qnum1': 40, 'qnum2': 3}, 2), ({'qnum1': 28, 'qnum2': 7}, 2), ({'qnum1': 58, 'qnum2': 39}, 2), ({'qnum1': 44, 'qnum2': 17}, 2), ({'qnum1': 44, 'qnum2': 39}, 2), ({'qnum1': 62, 'qnum2': 3}, 2), ({'qnum1': 42, 'qnum2': 5}, 2), ({'qnum1': 58, 'qnum2': 21}, 2), ({'qnum1': 44, 'qnum2': 22}, 2), ({'qnum1': 62, 'qnum2': 23}, 2), ({'qnum1': 12, 'qnum2': 6}, 2), ({'qnum1': 8, 'qnum2': 7}, 2), ({'qnum1': 45, 'qnum2': 3}, 1), ({'qnum1': 42, 'qnum2': 1}, 1), ({'qnum1': 44, 'qnum2': 51}, 1), ({'qnum1': 50, 'qnum2': 22}, 1), ({'qnum1': 50, 'qnum2': 21}, 1), ({'qnum1': 32, 'qnum2': 23}, 1), ({'qnum1': 62, 'qnum2': 31}, 1), ({'qnum1': 43, 'qnum2': 23}, 1), ({'qnum1': 12, 'qnum2': 2}, 1), ({'qnum1': 56, 'qnum2': 27}, 1), ({'qnum1': 62, 'qnum2': 27}, 1), ({'qnum1': 60, 'qnum2': 17}, 1), ({'qnum1': 34, 'qnum2': 3}, 1), ({'qnum1': 58, 'qnum2': 55}, 1), ({'qnum1': 12, 'qnum2': 23}, 1), ({'qnum1': 44, 'qnum2': 11}, 1), ({'qnum1': 58, 'qnum2': 17}, 1), ({'qnum1': 26, 'qnum2': 23}, 1), ({'qnum1': 26, 'qnum2': 19}, 1), ({'qnum1': 42, 'qnum2': 3}, 1), ({'qnum1': 42, 'qnum2': 23}, 1), ({'qnum1': 60, 'qnum2': 15}, 1), ({'qnum1': 50, 'qnum2': 3}, 1), ({'qnum1': 46, 'qnum2': 3}, 1), ({'qnum1': 48, 'qnum2': 19}, 1), ({'qnum1': 38, 'qnum2': 3}, 1), ({'qnum1': 45, 'qnum2': 21}, 1), ({'qnum1': 41, 'qnum2': 7}, 1), ({'qnum1': 44, 'qnum2': 55}, 1), ({'qnum1': 36, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 14}, 1), ({'qnum1': 44, 'qnum2': 50}, 1), ({'qnum1': 12, 'qnum2': 19}, 1), ({'qnum1': 24, 'qnum2': 19}, 1), ({'qnum1': 40, 'qnum2': 2}, 1), ({'qnum1': 58, 'qnum2': 29}, 1), ({'qnum1': 63, 'qnum2': 19}, 1), ({'qnum1': 58, 'qnum2': 22}, 1), ({'qnum1': 53, 'qnum2': 19}, 1), ({'qnum1': 8, 'qnum2': 6}, 1), ({'qnum1': 46, 'qnum2': 47}, 1), ({'qnum1': 58, 'qnum2': 2}, 1), ({'qnum1': 62, 'qnum2': 22}, 1), ({'qnum1': 58, 'qnum2': 35}, 1), ({'qnum1': 59, 'qnum2': 13}, 1), ({'qnum1': 50, 'qnum2': 23}, 1), ({'qnum1': 46, 'qnum2': 25}, 1), ({'qnum1': 59, 'qnum2': 6}, 1), ({'qnum1': 36, 'qnum2': 16}, 1), ({'qnum1': 58, 'qnum2': 51}, 1), ({'qnum1': 60, 'qnum2': 6}, 1), ({'qnum1': 30, 'qnum2': 7}, 1), ({'qnum1': 40, 'qnum2': 31}, 1), ({'qnum1': 36, 'qnum2': 26}, 1), ({'qnum1': 32, 'qnum2': 19}, 1), ({'qnum1': 50, 'qnum2': 18}, 1), ({'qnum1': 46, 'qnum2': 18}, 1), ({'qnum1': 60, 'qnum2': 23}, 1), ({'qnum1': 12, 'qnum2': 18}, 1), ({'qnum1': 13, 'qnum2': 7}, 1), ({'qnum1': 54, 'qnum2': 23}, 1), ({'qnum1': 44, 'qnum2': 35}, 1), ({'qnum1': 56, 'qnum2': 14}, 1), ({'qnum1': 60, 'qnum2': 51}, 1)]
```