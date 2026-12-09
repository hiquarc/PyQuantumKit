# Running Result Analysis Tools
PyQuantumKit (starting from v.0.2.2) provides a series of tools (functions) for analyzing running results, supporting further analysis of the raw measurement results or the interpreted results. These analysis functions are located in the `pyquantumkit.result` module.

## 1. General analysis tools
### Conversion between counts and proportions
The running result of a quantum program is usually expressed as a dictionary (whose key-value pairs are usually of the form `result : occurrence count`) or a list of 2-tuples (`(result, occurrence count)`), but sometimes running results expressed in terms of occurrence proportions (`result : occurrence proportion` or `(result, occurrence proportion)`) are also used. The `counts_to_proportions()` and `proportions_to_counts()` functions are used to complete the conversion between counts and proportions.

The prototype of the `counts_to_proportions()` function is:

```python
def counts_to_proportions(count_result : list|dict) -> list|dict:
```

This function converts a running result expressed in counts (a dictionary or a list of 2-tuples) into the corresponding running result expressed in proportions, and returns it. For example, in the following program

```python
from pyquantumkit.result import counts_to_proportions

raw_result = {'00': 8, '01': 4, '10': 4, '11': 16}
print(pqkres.counts_to_proportions(raw_result))
interpreted_result = [({'qnum': 0}, 8), ({'qnum': 1}, 4), ({'qnum': 2}, 4), ({'qnum': 3}, 16)]
print(pqkres.counts_to_proportions(interpreted_result))
```

the output result is:

```
{'00': 0.25, '01': 0.125, '10': 0.125, '11': 0.5}
[({'qnum': 0}, 0.25), ({'qnum': 1}, 0.125), ({'qnum': 2}, 0.125), ({'qnum': 3}, 0.5)]
```

The prototype of the `proportions_to_counts()` function is:

```python
def proportions_to_counts(proportion_result : list|dict, total_shots : int) -> list|dict:
```

This function converts a running result expressed in proportions into the corresponding running result expressed in counts, and needs an additional `total_shots` parameter to specify the total number of shots. For example, in the following program

```python
from pyquantumkit.result import proportions_to_counts

raw_result = {'00' : 0.25, '01' : 0.125, '10' : 0.125, '11' : 0.5}
print(pqkres.proportions_to_counts(raw_result, 32))
interpreted_result = [({'qnum': 0}, 0.25), ({'qnum': 1}, 0.125), ({'qnum': 2}, 0.125), ({'qnum': 3}, 0.5)]
print(pqkres.proportions_to_counts(interpreted_result, 32))
```

the output result is:

```
{'00': 8, '01': 4, '10': 4, '11': 16}
[({'qnum': 0}, 8), ({'qnum': 1}, 4), ({'qnum': 2}, 4), ({'qnum': 3}, 16)]
```

### Counting the total number of shots
The `total_shots()` function is used to count the total number of shots of a running result, and its prototype is:

```python
def total_shots(count_result : dict|list) -> int:
```

where the parameter `count_result` is the running result (a dictionary or a list of 2-tuples).

```python
from pyquantumkit.result import total_shots

raw_result = {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
print(total_shots(raw_result))      # -> 1024
```

### Reversing the order of the 0/1 strings in the result
The `reverse_endianness()` function is used to reverse the order of the `'0'`/`'1'` strings in the result, implementing the mutual conversion between the read-from-the-left convention and the read-from-the-right convention. Its prototype is:

```python
def reverse_endianness(raw_result : dict|list) -> dict|list:
```

where the parameter `raw_result` passes in the raw measurement result (a dictionary composed of `'0'`/`'1'` strings), and returns a new reversed dictionary or list.

```python
from pyquantumkit.result import reverse_endianness

raw_result = {'000111101100': 261, '000111111010': 259, '010011111010': 252, '010011101100': 252}
print(reverse_endianness(raw_result))
# -> {'001101111000': 261, '010111111000': 259, '010111110010': 252, '001101110010': 252}
```

### Sorting by frequency of occurrence of the results
In many cases, we care more about the result entries that occur more frequently. The `sort_by_frequency()` function sorts the result entries in descending order, and its prototype is:

```python
def sort_by_frequency(result : list|dict, inplace : bool = False) -> list:
```

- The parameter `result` is the running result to be sorted, which can be a dictionary of the form `result : occurrence count` or a list composed of 2-tuples of the form `(result, occurrence count)`.
- The `inplace` parameter determines whether it is an in-place operation; this parameter is only effective when the type of the `result` parameter is a list of `(result, occurrence count)`. This parameter defaults to `False`.

    - When this parameter is `True` **and** the type of the `result` parameter is `list`, the sorting operation is performed directly on the `result` parameter. The function returns the `result` object itself.
    - When this parameter is `False` **or** the type of the `result` parameter is `dict`, a new list of 2-tuples is constructed based on `result`, the sorting operation is performed on it, and the function returns this new **list**.

Please note: regardless of whether the passed `result` parameter is a dictionary or a list, the return value of `sort_by_frequency()` after sorting is always a list.

```python
from pyquantumkit.result import sort_by_frequency

raw_result = {'010011101100': 252, '000111111010': 259, '010011111010': 252, '000111101100': 261}
print(sort_by_frequency(raw_result))
# -> [('000111101100', 261), ('000111111010', 259), ('010011101100', 252), ('010011111010', 252)]
```

Sometimes, we only care about the few results that occur more frequently, and do not care about the remaining results (for example running results in the presence of noise). The `highlight_top_k_frequency()` function only displays, in descending order, the top k results by occurrence count, and merges the remaining results into one entry. Its prototype is:

```python
def highlight_top_k_frequency(result : list|dict, k : int, others = "others") -> list:
```

- The parameter `result` is the running result to be analyzed, which can be a dictionary of the form `result : occurrence count` or a list composed of 2-tuples of the form `(result, occurrence count)`.
- The parameter `k` specifies how many top result entries to display. When `k` exceeds the total number of entries of `result`, all entries are displayed.
- The parameter `other_str` specifies the value to display after the remaining entries are merged, and defaults to `"others"`; when this parameter is specified as `None`, the remaining entries are not displayed.
- The function returns the processed result list.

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

### Viewing the results of some qubits/variables
Sometimes, we want to view only the occurrence count results corresponding to some qubits or quantum variables.

The `view_qubits()` function views the measurement results corresponding to certain qubits of a raw measurement result (a dictionary composed of `'0'`/`'1'` strings), ignores the other qubits, and merges identical result entries. Its prototype is:

```python
def view_qubits(raw_result : dict|list, indexlist : list[int], protocol : str) -> dict|list:
```

- The parameter `raw_result` passes in the raw measurement result (a dictionary composed of `'0'`/`'1'` strings).
- The parameter `indexlist` is an integer array used to specify the indices of the qubits to be viewed.
- The parameter `protocol` specifies whether to analyze according to the read-from-the-left convention (`'l'`) or the read-from-the-right convention (`'r'`).

```python
from pyquantumkit.result import view_qubits
raw_result = {'01100' : 12, '01101' : 13, '01110' : 14, '01111' : 15}

# Only display the results of qubits 0, 1, 4, read from the left
print(view_qubits(raw_result, [0, 1, 4], 'l'))
# -> {'010': 26, '011': 28}

# Only display the results of qubits 0, 1, 4, read from the right
print(view_qubits(raw_result, [0, 1, 4], 'r'))
# -> {'000': 12, '001': 13, '010': 14, '011': 15}
```

The `view_qvars()` function views the results corresponding to certain quantum variables of an interpreted running result, ignores the other quantum variables, and merges identical result entries. Its prototype is:

```python
def view_qvars(interpreted_result : list, qvarlist : list[str]) -> list:
```

- The parameter `interpreted_result` is a list composed of entries of the form `(variable value dictionary, occurrence count)`
- The parameter `qvarlist` is a string array specifying a set of variable names to be viewed.

```python
from pyquantumkit.result import view_qvars
interpreted_result = [({'qnum1': 58, 'qnum2': 19}, 252), ({'qnum1': 44, 'qnum2': 7}, 261),
                      ({'qnum1': 58, 'qnum2': 7}, 259), ({'qnum1': 44, 'qnum2': 19}, 252)]

# View the result corresponding to the variable qnum1
print(view_qvars(interpreted_result, ['qnum1']))
# -> [({'qnum1': 58}, 511), ({'qnum1': 44}, 513)]
```