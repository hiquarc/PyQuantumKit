# 运行结果分析工具
PyQuantumKit（从v.0.2.2开始）提供一系列用于对运行结果进行分析的工具（函数），支持对原始测量结果或解读结果的进一步分析。这些分析函数位于`pyquantumkit.result`模块。

## 一、通用分析工具
### 计数（counts）与比例（proportions）的相互转换
量子程序的运行结果通常表达为一个字典（键值对通常形如 `结果 : 出现次数`）或二元组列表（`(结果, 出现次数)`），但有时也会使用按出现比例来展示的运行结果（`结果 : 出现比例` 或 `(结果, 出现比例)`）。`counts_to_proportions()`和`proportions_to_counts()`函数用于完成计数和比例的相互转换。

`counts_to_proportions()`函数的原型为：

```python
def counts_to_proportions(count_result : list|dict) -> list|dict:
```

该函数将以计数展示的运行结果（字典或二元组列表）转换为对应的以比例展示的运行结果，并返回。例如，下列程序

```python
from pyquantumkit.result import counts_to_proportions

raw_result = {'00': 8, '01': 4, '10': 4, '11': 16}
print(pqkres.counts_to_proportions(raw_result))
interpreted_result = [({'qnum': 0}, 8), ({'qnum': 1}, 4), ({'qnum': 2}, 4), ({'qnum': 3}, 16)]
print(pqkres.counts_to_proportions(interpreted_result))
```

的输出结果为：

```
{'00': 0.25, '01': 0.125, '10': 0.125, '11': 0.5}
[({'qnum': 0}, 0.25), ({'qnum': 1}, 0.125), ({'qnum': 2}, 0.125), ({'qnum': 3}, 0.5)]
```

`proportions_to_counts()`函数的原型为：

```python
def proportions_to_counts(proportion_result : list|dict, total_shots : int) -> list|dict:
```

该函数将以比例展示的运行结果转换为对应的以计数展示的运行结果，需要额外接受一个`total_shots`参数指定总次数。例如，下列程序

```python
from pyquantumkit.result import proportions_to_counts

raw_result = {'00' : 0.25, '01' : 0.125, '10' : 0.125, '11' : 0.5}
print(pqkres.proportions_to_counts(raw_result, 32))
interpreted_result = [({'qnum': 0}, 0.25), ({'qnum': 1}, 0.125), ({'qnum': 2}, 0.125), ({'qnum': 3}, 0.5)]
print(pqkres.proportions_to_counts(interpreted_result, 32))
```

的输出结果为：

```
{'00': 8, '01': 4, '10': 4, '11': 16}
[({'qnum': 0}, 8), ({'qnum': 1}, 4), ({'qnum': 2}, 4), ({'qnum': 3}, 16)]
```

### 统计总数
`total_shots()`函数用于统计运行结果的总次数，函数原型为：

```python
def total_shots(count_result : dict|list) -> int:
```

其中，参数`count_result`是运行结果（字典或二元组列表）。

```python
from pyquantumkit.result import total_shots

raw_result = {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
print(total_shots(raw_result))      # -> 1024
```

### 反转结果中的0/1串顺序
`reverse_endianness()`函数用于反转结果中的`'0'`/`'1'`串顺序，实现从左开始约定和从右开始约定的相互转换。函数原型为：

```python
def reverse_endianness(raw_result : dict|list) -> dict|list:
```

其中参数`raw_result`传入原始测量结果（`'0'`/`'1'`串组成的字典），返回反转后的新字典或列表。

```python
from pyquantumkit.result import reverse_endianness

raw_result = {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
print(reverse_endianness(raw_result))
# -> {'001101111000': 261, '010111111000': 259, '010111110010': 252, '001101110010': 252}
```

### 按结果出现频率排序
在很多情况下，我们更关心出现次数更多的结果项。`sort_by_frequency()`函数按照从大到小的顺序对结果项进行排序，函数原型为：

```python
def sort_by_frequency(result : list|dict, inplace : bool = False) -> list:
```

- 参数`result`为待排序的运行结果，可以为形如 `结果 : 出现次数` 的字典或形如 `(结果, 出现次数)` 的二元组组成的列表。
- `inplace`参数决定是否为就地操作，只有当`result`参数的类型为 `(结果, 出现次数)` 列表时该参数才有效。该参数默认为`False`。

    - 当该参数取为`True` **且** 参数`result`的类型为`list`时，直接在参数`result`上进行排序操作。函数返回`result`对象本身。
    - 当该参数取为`False` **或** 参数`result`的类型为`dict`时，以`result`为蓝本构造一个新的二元组列表，在其上进行排序操作，函数返回这个新的**列表**。

请注意：无论传入的`result`参数是字典还是列表，`sort_by_frequency()`排序后的返回值都是列表。

```python
from pyquantumkit.result import sort_by_frequency

raw_result = {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261}
print(sort_by_frequency(raw_result))
# -> [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)]
```

有时，我们只关心出现次数较多的那几个结果，不在乎其余结果（例如有噪声情况下的运行结果）。`highlight_top_k_frequency()`函数只按由大到小的顺序展示出现次数前k个结果，其余结果合并为一项，函数原型为：

```python
def highlight_top_k_frequency(result : list|dict, k : int, others = "others") -> list:
```

- 参数`result`为待分析的运行结果，可以为形如 `结果 : 出现次数` 的字典或形如 `(结果, 出现次数)` 的二元组组成的列表。
- 参数`k`指定显示前几个结果项。当`k`超过`result`的总项数时，则显示所有项目。
- 参数`other_str`指定其余项合并后展示的值，默认为`"others"`；当该参数指定为`None`时，不显示其余项。
- 函数返回处理后的结果列表。

```python
from pyquantumkit.result import highlight_top_k_frequency
raw_result = {'101001': 205, '111011': 177, '100001': 11, '111001': 211,
              '001011': 20, '111111': 15, '101010': 15, '101111': 18,
              '011001': 21, '101011': 186, '100111': 1, '101101': 18,
              '111000': 13, '011011': 10, '111101': 20, '101000': 14,
              '110011': 3, '110010': 1, '010001': 4, '100000': 1,
              '001001': 20, '101100': 4, '011000': 3, '111010': 9,
              '100011': 4, '110001': 6, '111100': 2, '110111': 1,
              '011010': 2, '011111': 3, '001000': 1, '001101': 1,
              '111110': 1, '001010': 1, '001111': 1, '011101': 1}

print(highlight_top_k_frequency(raw_result, 4))
# -> [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177), ('others', 245)]
print(highlight_top_k_frequency(raw_result, 4, "OTHERS"))
# -> [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177), ('OTHERS', 245)]
print(highlight_top_k_frequency(raw_result, 4, None))
# -> [('111001', 211), ('101001', 205), ('101011', 186), ('111011', 177)]
```

### 查看部分量子比特/变量的结果
有时，我们希望只查看部分量子比特或量子变量对应的出现次数结果。

`view_qubits()`函数查看一个原始测量结果（`'0'`/`'1'`串组成的字典）的某几个量子比特对应的测量结果，忽略其他量子比特并合并相同的结果项。函数原型为：

```python
def view_qubits(raw_result : dict|list, indexlist : list[int], protocol : str) -> dict|list:
```

- 参数`raw_result`传入原始测量结果（`'0'`/`'1'`串组成的字典）。
- 参数`indexlist`是一个整数数组，用于指定要查看的量子比特下标。
- 参数`protocol`指定是按照从左开始约定（`'l'`）还是从右开始约定（`'r'`）进行分析。

```python
from pyquantumkit.result import view_qubits
raw_result = {'01100' : 12, '01101' : 13, '01110' : 14, '01111' : 15}

# 只显示第0, 1, 4号量子比特的结果，从左开始
print(view_qubits(raw_result, [0, 1, 4], 'l'))
# -> {'010': 26, '011': 28}

# 只显示第0, 1, 4号量子比特的结果，从右开始
print(view_qubits(raw_result, [0, 1, 4], 'r'))
# -> {'000': 12, '001': 13, '010': 14, '011': 15}
```

`view_qvars()`函数查看一个解读后的运行结果的某几个量子变量对应的结果，忽略其他量子变量并合并相同的结果项。函数原型为：

```python
def view_qvars(interpreted_result : list, qvarlist : list[str]) -> list:
```

- 参数`interpreted_result`是一个由形如 `(变量取值字典, 出现次数)` 的项组成的列表
- 参数`qvarlist`是一个字符串数组，指定要查看的一组变量名。

```python
from pyquantumkit.result import view_qvars
interpreted_result = [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
                      ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)]

# 查看变量qnum1对应的结果
print(view_qvars(interpreted_result, ['qnum1']))
# -> [({'qnum1': 58}, 511), ({'qnum1': 44}, 513)]
```

