# 示例：在Quafu平台上运行高级语言级量子程序
本例演示如何利用PyQuantumKit在实际的量子开发平台上运行包含量子数据类型的高级语言级量子程序。

这里我们编写一个制备并测量量子态
$$
\frac{1}{\sqrt{2}}\left(\ket{a} + \ket{b}\right) \otimes \frac{1}{\sqrt{2}}\left(\ket{c} + \ket{d}\right)
$$
的量子程序，其中 $a,b,c,d$ 为预先给定的4个整数，整数的长度（二进制位数）也是预先给定的。将程序提交到北京量子院提供的**新版Quafu平台**（[https://quafu.com.cn/](https://quafu.com.cn/)）上的模拟器运行，并解读返回的结果。

## 1. 高级语言程序编写
为了表达上述量子态，我们需要准备两个量子整型变量`qnum1`和`qnum2`，然后在其上分别制备量子态 $\frac{1}{\sqrt{2}}\left(\ket{a} + \ket{b}\right)$ 和 $\frac{1}{\sqrt{2}}\left(\ket{c} + \ket{d}\right)$ 。可以利用PyQuantumKit提供的高级语言级量子编程功能来完成，代码编写如下：

```python
import quafu
from pyquantumkit import QProgramBuilder
from pyquantumkit.program.std import *
from pyquantumkit.program.quint import *

# 输入的整数和长度
N = 6       # 每个整数占6位
a = 44
b = 58
c = 7
d = 19

# ---------- 主函数 ----------
def qmain(builder : QProgramBuilder):
    # 声明两个量子整型变量
    qnum1 = QuInt(N, 'qnum1')
    qnum2 = QuInt(N, 'qnum2')
    builder.declare_qvars(qnum1, qnum2)

    # 分别为两个量子整型变量制备二值叠加态
    qnum1.create_two_value_superposition(a, b)
    qnum2.create_two_value_superposition(c, d)

    # 测量
    builder.measure_all()
```

为了演示方便，这里我们用全局变量来直接给定输入。本例我们设定整数采用6位二进制表示，输入整数 $a=44$, $b=58$, $c=7$, $d=19$ 。

## 2. 编译并导出为OpenQASM 2.0代码
新版Quafu平台采用OpenQASM 2.0代码格式来提交量子线路，而PyQuantumKit支持导出到OpenQASM 2.0代码。我们首先需要将高级语言级量子程序编译为量子线路，然后再导出为OpenQASM 2.0代码。

```python
# 将高级语言级量子程序编译为量子线路
builder = QProgramBuilder()
builder.build(qmain)

# 将量子线路转换为OpenQASM 2.0代码
code = builder.get_built_circuit().export_standalone_code('OpenQASM2.0', 'qs')
print(code)     # 打印导出的代码
```

这里调用了`QProgramBuilder`类对象的`get_built_circuit()`方法获得编译得到的`CircuitIO`类对象，再调用`CircuitIO`类对象的`export_standalone_code()`方法导出量子线路对应的OpenQASM 2.0代码。

打印导出的代码，得到的输出为：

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

## 3. 将OpenQASM 2.0代码提交到Quafu平台，运行并取得原始结果
这一步的具体代码编写可参考[Quafu平台用户手册](https://quafu.com.cn/docs/sdk)，我们这里使用云平台提供的无噪声模拟器来运行（设置参数`target="sim"`），重复次数（shots）设置为1024。

```python
job = quafu.submit(code, target="sim", shots=1024)
print("任务组号：", job.id)

raw_counts = job.result().counts
print("原始结果：", raw_counts)
```

命令行输出：
```
任务组号： u2d698e57-261116-150854
原始结果： {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
```

也可去Quafu网站查看更详细的运行信息，本例的原始运行结果请看：
[https://quafu.com.cn/public-tasks/9ttkq8sj9yfe](https://quafu.com.cn/public-tasks/9ttkq8sj9yfe)

![](../../imgs/quafu_website.jpg)

## 4. 解读原始结果
对于高级语言级量子程序，还需要从原始结果中恢复量子数据类型的信息。调用`QProgramBuilder`对象的`interpret_result_dict`方法从原始结果字典解读量子数据类型信息。

**注意：新版Quafu平台的测量结果采用从右开始约定（`'r'`），这与旧版PyQuafu的约定正好相反。**

```python
# 解读原始测量结果
interpret_counts = builder.interpret_result_dict(raw_counts, 'r')
print("解读结果：", interpret_counts)
```

输出：

```
解读结果： [({'qnum1': 44, 'qnum2': 7}, 261),
 ({'qnum1': 58, 'qnum2': 7}, 259),
 ({'qnum1': 58, 'qnum2': 19}, 252),
 ({'qnum1': 44, 'qnum2': 19}, 252)]
```

测量结果的组合恰好是(44, 7)、(58, 7)、(44, 19)、(58, 19)四种，符合预期。

## 5. 在真机上运行
Quafu云平台提供了几台可用的量子计算机真机，只需要在提交时将`target`参数设置为相应的真机即可。这里使用Baihua和Shenglian两台真机分别运行上述程序。

### Baihua
```python
# 提交给Baihua
job = quafu.submit(code, target="Baihua", shots=1024)
```

在Baihua上的原始运行结果请看：
[https://quafu.com.cn/public-tasks/aanaaa5vnn26](https://quafu.com.cn/public-tasks/aanaaa5vnn26)

解读结果为（已按count数排列）：

```
[({'qnum1': 44, 'qnum2': 19}, 188), ({'qnum1': 58, 'qnum2': 7}, 186),
 ({'qnum1': 44, 'qnum2': 7}, 183), ({'qnum1': 58, 'qnum2': 19}, 172),
  ({'qnum1': 40, 'qnum2': 7}, 15), ({'qnum1': 58, 'qnum2': 17}, 14), ({'qnum1': 62, 'qnum2': 19}, 11), ({'qnum1': 44, 'qnum2': 3}, 11), ({'qnum1': 60, 'qnum2': 7}, 11), ({'qnum1': 40, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 6}, 10), ({'qnum1': 58, 'qnum2': 3}, 10), ({'qnum1': 42, 'qnum2': 19}, 10), ({'qnum1': 44, 'qnum2': 6}, 9), ({'qnum1': 44, 'qnum2': 18}, 8), ({'qnum1': 58, 'qnum2': 18}, 8), ({'qnum1': 50, 'qnum2': 19}, 8), ({'qnum1': 44, 'qnum2': 23}, 8), ({'qnum1': 36, 'qnum2': 7}, 7), ({'qnum1': 36, 'qnum2': 19}, 6), ({'qnum1': 44, 'qnum2': 17}, 6), ({'qnum1': 60, 'qnum2': 19}, 6), ({'qnum1': 62, 'qnum2': 7}, 5), ({'qnum1': 56, 'qnum2': 7}, 5), ({'qnum1': 42, 'qnum2': 7}, 5), ({'qnum1': 45, 'qnum2': 19}, 4), ({'qnum1': 58, 'qnum2': 39}, 4), ({'qnum1': 44, 'qnum2': 27}, 4), ({'qnum1': 58, 'qnum2': 51}, 4), ({'qnum1': 26, 'qnum2': 19}, 4), ({'qnum1': 12, 'qnum2': 7}, 3), ({'qnum1': 12, 'qnum2': 19}, 3), ({'qnum1': 45, 'qnum2': 7}, 3), ({'qnum1': 58, 'qnum2': 5}, 3), ({'qnum1': 50, 'qnum2': 7}, 3), ({'qnum1': 59, 'qnum2': 19}, 2), ({'qnum1': 58, 'qnum2': 27}, 2), ({'qnum1': 42, 'qnum2': 18}, 2), ({'qnum1': 44, 'qnum2': 15}, 2), ({'qnum1': 40, 'qnum2': 17}, 2), ({'qnum1': 62, 'qnum2': 18}, 2), ({'qnum1': 58, 'qnum2': 23}, 2), ({'qnum1': 26, 'qnum2': 7}, 2), ({'qnum1': 61, 'qnum2': 19}, 2), ({'qnum1': 62, 'qnum2': 17}, 2), ({'qnum1': 46, 'qnum2': 19}, 2), ({'qnum1': 60, 'qnum2': 51}, 2), ({'qnum1': 46, 'qnum2': 7}, 2), ({'qnum1': 59, 'qnum2': 18}, 1), ({'qnum1': 50, 'qnum2': 18}, 1), ({'qnum1': 59, 'qnum2': 6}, 1), ({'qnum1': 59, 'qnum2': 7}, 1), ({'qnum1': 44, 'qnum2': 38}, 1), ({'qnum1': 36, 'qnum2': 27}, 1), ({'qnum1': 42, 'qnum2': 39}, 1), ({'qnum1': 58, 'qnum2': 38}, 1), ({'qnum1': 18, 'qnum2': 19}, 1), ({'qnum1': 56, 'qnum2': 19}, 1), ({'qnum1': 26, 'qnum2': 27}, 1), ({'qnum1': 40, 'qnum2': 3}, 1), ({'qnum1': 62, 'qnum2': 15}, 1), ({'qnum1': 61, 'qnum2': 5}, 1), ({'qnum1': 59, 'qnum2': 27}, 1), ({'qnum1': 58, 'qnum2': 26}, 1), ({'qnum1': 58, 'qnum2': 4}, 1), ({'qnum1': 60, 'qnum2': 5}, 1), ({'qnum1': 63, 'qnum2': 19}, 1), ({'qnum1': 44, 'qnum2': 11}, 1), ({'qnum1': 44, 'qnum2': 5}, 1), ({'qnum1': 27, 'qnum2': 3}, 1), ({'qnum1': 8, 'qnum2': 19}, 1), ({'qnum1': 36, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 39}, 1), ({'qnum1': 30, 'qnum2': 7}, 1), ({'qnum1': 50, 'qnum2': 3}, 1), ({'qnum1': 12, 'qnum2': 39}, 1), ({'qnum1': 44, 'qnum2': 51}, 1), ({'qnum1': 63, 'qnum2': 7}, 1), ({'qnum1': 28, 'qnum2': 7}, 1), ({'qnum1': 12, 'qnum2': 23}, 1), ({'qnum1': 42, 'qnum2': 23}, 1), ({'qnum1': 37, 'qnum2': 7}, 1), ({'qnum1': 56, 'qnum2': 23}, 1), ({'qnum1': 26, 'qnum2': 18}, 1), ({'qnum1': 34, 'qnum2': 19}, 1), ({'qnum1': 52, 'qnum2': 19}, 1), ({'qnum1': 40, 'qnum2': 5}, 1), ({'qnum1': 59, 'qnum2': 51}, 1), ({'qnum1': 12, 'qnum2': 5}, 1), ({'qnum1': 50, 'qnum2': 23}, 1), ({'qnum1': 62, 'qnum2': 26}, 1), ({'qnum1': 32, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 37}, 1), ({'qnum1': 28, 'qnum2': 19}, 1), ({'qnum1': 56, 'qnum2': 18}, 1), ({'qnum1': 12, 'qnum2': 18}, 1), ({'qnum1': 60, 'qnum2': 6}, 1), ({'qnum1': 42, 'qnum2': 6}, 1)]
```

可以看到，前4的项就是无噪声模拟器上运行的4种结果组合(44, 7)、(58, 7)、(44, 19)、(58, 19)，其余项来源于硬件噪声，符合预期。

### Shenglian
```python
# 提交给Shenglian
job = quafu.submit(code, target="Shenglian", shots=1024)
```

在Shenglian上的原始运行结果请看：
[https://quafu.com.cn/public-tasks/htbyyn63j3qq](https://quafu.com.cn/public-tasks/htbyyn63j3qq)

解读结果为：

```
[({'qnum1': 58, 'qnum2': 7}, 165), ({'qnum1': 44, 'qnum2': 7}, 159),
 ({'qnum1': 58, 'qnum2': 19}, 131), ({'qnum1': 44, 'qnum2': 19}, 127),
 ({'qnum1': 58, 'qnum2': 23}, 32), ({'qnum1': 44, 'qnum2': 23}, 31), ({'qnum1': 62, 'qnum2': 7}, 25), ({'qnum1': 40, 'qnum2': 7}, 20), ({'qnum1': 44, 'qnum2': 3}, 18), ({'qnum1': 44, 'qnum2': 6}, 13), ({'qnum1': 44, 'qnum2': 18}, 13), ({'qnum1': 40, 'qnum2': 19}, 13), ({'qnum1': 62, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 3}, 11), ({'qnum1': 46, 'qnum2': 19}, 11), ({'qnum1': 58, 'qnum2': 6}, 10), ({'qnum1': 46, 'qnum2': 7}, 10), ({'qnum1': 60, 'qnum2': 7}, 9), ({'qnum1': 42, 'qnum2': 7}, 7), ({'qnum1': 50, 'qnum2': 7}, 7), ({'qnum1': 42, 'qnum2': 19}, 6), ({'qnum1': 44, 'qnum2': 5}, 6), ({'qnum1': 46, 'qnum2': 23}, 6), ({'qnum1': 58, 'qnum2': 18}, 6), ({'qnum1': 45, 'qnum2': 19}, 6), ({'qnum1': 58, 'qnum2': 5}, 6), ({'qnum1': 59, 'qnum2': 7}, 6), ({'qnum1': 58, 'qnum2': 15}, 5), ({'qnum1': 12, 'qnum2': 7}, 5), ({'qnum1': 45, 'qnum2': 7}, 5), ({'qnum1': 56, 'qnum2': 7}, 5), ({'qnum1': 50, 'qnum2': 19}, 5), ({'qnum1': 44, 'qnum2': 27}, 5), ({'qnum1': 58, 'qnum2': 27}, 4), ({'qnum1': 44, 'qnum2': 15}, 4), ({'qnum1': 56, 'qnum2': 19}, 4), ({'qnum1': 60, 'qnum2': 19}, 4), ({'qnum1': 36, 'qnum2': 7}, 4), ({'qnum1': 40, 'qnum2': 23}, 3), ({'qnum1': 34, 'qnum2': 23}, 3), ({'qnum1': 26, 'qnum2': 7}, 3), ({'qnum1': 41, 'qnum2': 19}, 3), ({'qnum1': 59, 'qnum2': 19}, 3), ({'qnum1': 36, 'qnum2': 19}, 3), ({'qnum1': 62, 'qnum2': 6}, 3), ({'qnum1': 40, 'qnum2': 3}, 2), ({'qnum1': 28, 'qnum2': 7}, 2), ({'qnum1': 58, 'qnum2': 39}, 2), ({'qnum1': 44, 'qnum2': 17}, 2), ({'qnum1': 44, 'qnum2': 39}, 2), ({'qnum1': 62, 'qnum2': 3}, 2), ({'qnum1': 42, 'qnum2': 5}, 2), ({'qnum1': 58, 'qnum2': 21}, 2), ({'qnum1': 44, 'qnum2': 22}, 2), ({'qnum1': 62, 'qnum2': 23}, 2), ({'qnum1': 12, 'qnum2': 6}, 2), ({'qnum1': 8, 'qnum2': 7}, 2), ({'qnum1': 45, 'qnum2': 3}, 1), ({'qnum1': 42, 'qnum2': 1}, 1), ({'qnum1': 44, 'qnum2': 51}, 1), ({'qnum1': 50, 'qnum2': 22}, 1), ({'qnum1': 50, 'qnum2': 21}, 1), ({'qnum1': 32, 'qnum2': 23}, 1), ({'qnum1': 62, 'qnum2': 31}, 1), ({'qnum1': 43, 'qnum2': 23}, 1), ({'qnum1': 12, 'qnum2': 2}, 1), ({'qnum1': 56, 'qnum2': 27}, 1), ({'qnum1': 62, 'qnum2': 27}, 1), ({'qnum1': 60, 'qnum2': 17}, 1), ({'qnum1': 34, 'qnum2': 3}, 1), ({'qnum1': 58, 'qnum2': 55}, 1), ({'qnum1': 12, 'qnum2': 23}, 1), ({'qnum1': 44, 'qnum2': 11}, 1), ({'qnum1': 58, 'qnum2': 17}, 1), ({'qnum1': 26, 'qnum2': 23}, 1), ({'qnum1': 26, 'qnum2': 19}, 1), ({'qnum1': 42, 'qnum2': 3}, 1), ({'qnum1': 42, 'qnum2': 23}, 1), ({'qnum1': 60, 'qnum2': 15}, 1), ({'qnum1': 50, 'qnum2': 3}, 1), ({'qnum1': 46, 'qnum2': 3}, 1), ({'qnum1': 48, 'qnum2': 19}, 1), ({'qnum1': 38, 'qnum2': 3}, 1), ({'qnum1': 45, 'qnum2': 21}, 1), ({'qnum1': 41, 'qnum2': 7}, 1), ({'qnum1': 44, 'qnum2': 55}, 1), ({'qnum1': 36, 'qnum2': 6}, 1), ({'qnum1': 44, 'qnum2': 14}, 1), ({'qnum1': 44, 'qnum2': 50}, 1), ({'qnum1': 12, 'qnum2': 19}, 1), ({'qnum1': 24, 'qnum2': 19}, 1), ({'qnum1': 40, 'qnum2': 2}, 1), ({'qnum1': 58, 'qnum2': 29}, 1), ({'qnum1': 63, 'qnum2': 19}, 1), ({'qnum1': 58, 'qnum2': 22}, 1), ({'qnum1': 53, 'qnum2': 19}, 1), ({'qnum1': 8, 'qnum2': 6}, 1), ({'qnum1': 46, 'qnum2': 47}, 1), ({'qnum1': 58, 'qnum2': 2}, 1), ({'qnum1': 62, 'qnum2': 22}, 1), ({'qnum1': 58, 'qnum2': 35}, 1), ({'qnum1': 59, 'qnum2': 13}, 1), ({'qnum1': 50, 'qnum2': 23}, 1), ({'qnum1': 46, 'qnum2': 25}, 1), ({'qnum1': 59, 'qnum2': 6}, 1), ({'qnum1': 36, 'qnum2': 16}, 1), ({'qnum1': 58, 'qnum2': 51}, 1), ({'qnum1': 60, 'qnum2': 6}, 1), ({'qnum1': 30, 'qnum2': 7}, 1), ({'qnum1': 40, 'qnum2': 31}, 1), ({'qnum1': 36, 'qnum2': 26}, 1), ({'qnum1': 32, 'qnum2': 19}, 1), ({'qnum1': 50, 'qnum2': 18}, 1), ({'qnum1': 46, 'qnum2': 18}, 1), ({'qnum1': 60, 'qnum2': 23}, 1), ({'qnum1': 12, 'qnum2': 18}, 1), ({'qnum1': 13, 'qnum2': 7}, 1), ({'qnum1': 54, 'qnum2': 23}, 1), ({'qnum1': 44, 'qnum2': 35}, 1), ({'qnum1': 56, 'qnum2': 14}, 1), ({'qnum1': 60, 'qnum2': 51}, 1)]
```
