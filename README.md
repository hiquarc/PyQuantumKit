# PyQuantumKit

As a developer who wants to use quantum computing technology, are you facing the following problems?

- Different platforms have their own independent software packages and frameworks, so switching to another platform forces you to rewrite the code. In addition, the quantum gates supported and the APIs provided by different quantum platforms differ, so converting code between platforms requires extra effort for adaptation.
- **The current level of quantum programming is low, requiring you to manipulate individual qubits as if writing assembly language to operate registers, and the running results are 0/1 strings that users must interpret themselves.**
- There is a lack of tools for verifying the correctness of quantum circuits.

## Design Goals

To solve the above problems and realize high-level-language quantum programming and cross-(quantum hardware)-platform development of quantum computing applications, we designed PyQuantumKit. It is a Python-based cross-platform quantum program development tool, and can also be used as middleware for building cross-platform quantum applications. The design goals of PyQuantumKit include:

- **Provide high-level-language quantum programming capabilities, allowing users to use Python syntax to write high-level-language quantum programs;**
- **Provide multiple quantum data types, and support users in defining custom quantum data types based on Python syntax;**
- High-level-language quantum programs can be compiled into quantum circuits on different quantum development frameworks, achieving **cross-platform development**;
- The software architecture is **extensible**, making it convenient to add more features and support for more quantum development frameworks in the future;
- **Clean dependencies.** The software itself does not depend on any specific quantum development framework, and depends on as few third-party libraries as possible.
- The source code is **fully open source**, providing an experimental platform for research on new quantum software technologies.

### Featured Functions

- **High-level-language quantum programming:** Provides Python-based high-level-language quantum program design, with support for quantum data types (arrays, structs, tuples, unions, etc.), and enables interpretation of the 0/1 string running results;
- **Cross-platform development:** Write code once and compile it into quantum circuits on different quantum development frameworks, enabling execution on different quantum platforms;
- **Platform extensibility:** Provides several built-in quantum development framework supports, and also supports users in adding custom quantum development platforms/programming languages;
- **Symbolic representation:** Generates the symbolic matrix representation of quantum circuits (based on sympy);

## Installing PyQuantumKit

Use the `pip install` command to install PyQuantumKit.

```sh
pip install pyquantumkit
```

PyQuantumKit requires Python version >= 3.8 and depends on the following Python packages:

- sympy >= 1.8
- numpy >= 1.22.0
- packaging >= 20.0

Use the `git clone` command to copy the PyQuantumKit repository locally:

```sh
git clone https://github.com/hiquarc/PyQuantumKit.git
```

## Contact Us
PyQuantumKit is developed by the Computing Center of the Institute of High Energy Physics, Chinese Academy of Sciences, with support from the National High Energy Physics Science Data Center.

Project leader: Long Peixun [longpx@ihep.ac.cn](mailto:longpx@ihep.ac.cn)

**2026/12/9 v.0.2.2**

- Now, when calling the functions that interpret the output results of a high-level quantum program, the user needs to specify the protocol (a default protocol is no longer provided), and identical interpretation results are merged;
- Added a series of tools for analyzing running results (the pyquantumkit.result module);
- Added support for the OriginIR language to the built-in translation scripts;

**2026/11/12 v.0.2.1**

- Adjusted the writing rules of the code translation module to accommodate user-defined translation scripts;
- Allowed users to write custom translation scripts to support translating quantum circuits to more quantum programming languages or Python-based quantum development frameworks, and to modify the built-in translation scripts;
- Added support for the OpenQASM 2.0 language to the built-in translation scripts;
- Experimentally introduced the concept of quantum subroutines.

**2026/9/15 v.0.2.0**

- **Major update: high-level-language quantum programming (pyquantumkit.program module)**
- Modified the software architecture to support high-level-language quantum programming. Code previously written with PyQuantumKit v.0.1.* may need its module names and function names adjusted.

    - Adjusted the directory structure and retrieval method of the code translation module;
    - The function naming related to circuits containing measurements was changed to mixed_circuit (replacing the original program, because program is now used for high-level-language quantum programming);
    - The program_check, program_relation modules were renamed to circuit_check, circuit_relation;

**2026/4/15 v.0.1.6**

- Added documentation for the project.

**2026/3/27 v.0.1.5**

- Added a new supported quantum development framework: cqlib
- The CircuitIO class can now export circuits as QSharp and isQ language code
- Added new circuit equivalence and identity checking functions based on the matrix representation of quantum circuits

**2026/1/20 v.0.1.4**

- Added a symbolic computation library (pyquantumkit.symbol) for constructing the matrix representation of quantum circuits
- The CircuitIO class can now use sympy symbols as gate parameters to build quantum circuits
- Added support for the $CS$, $CS^{\dagger}$, $\sqrt{X}$, and $\sqrt{X}^{\dagger}$ gates

**2025/12/4 v.0.1.3**

- Added the `apply_exp_pauli` function to support quantum Hamiltonian simulation algorithms (experimental)
- Added a quantum Hamiltonian simulation algorithm library (experimental) (pyquantumkit.library.hamiltonian)

**2025/7/25 v.0.1.2**

- Added the CircuitIO class for formatting operations on quantum circuits
- Modified the translation method of gate-application code to accommodate the feature of exporting human-readable code through the CircuitIO class

**2025/7/10 v.0.1.1**

- Released the first preview version (v.0.1.1)


---------

# PyQuantumKit简介

作为想要使用量子计算技术的开发者，你是否正在面临如下问题：

- 国际通用的IBM量子硬件平台，无法在国内使用；
- 想要使用国内的量子硬件平台，但不同的平台拥有各自自独立的软件包和框架，切换到另一个平台时，不得不重新编写代码。此外不同量子平台支持的量子门和提供的API有区别，平台之间代码转换需要花费额外的精力进行适配。
- **目前量子编程的层级较低，需要像写汇编语言操作寄存器一样操作单个量子比特，且运行结果为0/1串，需要用户自行从中解读信息。要是量子应用开发能像写C或Python一样编写高级语言代码，然后再编译为量子线路，并且能自动从运行结果0/1串中解读信息就好了。**
- 写好量子线路后，没有工具可以检验是否存在编写问题；

## 设计目标

为了解决上述问题，实现高级语言级量子编程和量子计算应用的跨（量子硬件）平台开发，我们设计了PyQuantumKit。它是一个基于Python的跨平台量子程序开发工具，也可用作构建跨平台量子应用的中间件。PyQuantumKit的设计目标包括：

- **提供高级语言级量子编程能力，用户可以利用Python的语法来编写高级语言级量子程序；**
- **提供多种量子数据类型，并支持用户基于Python语法来自定义量子数据类型；**
- 高级语言级量子程序可以编译为不同的量子开发框架上构建量子线路，实现**跨平台开发**；
- 软件架构具有**扩展性**，未来可方便地添加更多的功能和量子开发框架的支持；
- **依赖干净**，软件本身不依赖于任何具体的量子开发框架，且尽可能少依赖第三方库；
- 源代码**完全开源**，为量子软件新技术的研究提供实验平台。

## 特色功能

- **高级语言级量子编程：** 提供基于Python的高级语言级量子程序设计，提供量子数据类型支持（数组、结构体、元组、联合体等），可实现对运行结果0/1串的解读；
- **跨平台开发：** 编写一次代码，可编译为不同量子开发框架上的量子线路，进而实现在不同量子平台上运行；
- **平台扩展性：** 提供若干内置的量子开发框架支持，同时也支持用户添加自定义的量子开发平台/编程语言；
- **符号表示：** 生成量子线路的矩阵符号表示（基于sympy）。

# 安装和使用

使用`pip install`命令可安装PyQuantumKit

```sh
pip install pyquantumkit
```

PyQuantumKit要求Python版本>=3.8，且依赖如下Python包：

- sympy >= 1.8
- numpy >= 1.22.0
- packaging >= 20.0

使用`git clone`命令将PyQuantumKit仓库复制到本地：

```sh
git clone https://github.com/hiquarc/PyQuantumKit.git
```

用户文档参见：[https://pyquantumkit.readthedocs.io/](https://pyquantumkit.readthedocs.io/)

# 联系我们

PyQuantumKit由中国科学院高能物理研究所计算中心研发，得到了国家高能物理科学数据中心的支持。

项目负责人：龙沛洵
longpx@ihep.ac.cn

# 版本历史

**2026/12/9 v.0.2.2**

- 现在调用解读高级语言级程序的输出结果的函数时需要用户指定protocol（不再提供默认protocol），同时会对相同的解读结果进行合并；
- 增加一系列用于分析运行结果的工具（pyquantumkit.result模块）；
- 内建翻译脚本增加对OriginIR语言的支持；

2026/11/12 v.0.2.1

- 调整了代码翻译模块的编写规则，以适应用户自定义翻译脚本；
- 允许用户编写自定义翻译脚本，以支持将量子线路翻译到更多的量子编程语言或基于Python量子开发框架，也可修改内建的翻译脚本；
- 内建翻译脚本增加对OpenQASM 2.0语言的支持；
- 实验性引入量子子例程（Quantum Subroutine）概念。

2026/9/15 v.0.2.0

- 重磅更新：高级语言级量子编程（pyquantumkit.program模块）
- 对软件架构进行了改动，以支持高级语言级量子编程。之前用PyQuantumKit v.0.1.*编写的代码可能需要对模块名和函数名进行调整。

    - 调整了代码翻译模块的目录结构和检索方式；
    - 代表含有测量的量子线路相关的函数命名改为mixed_circuit（替换原有的program，因为program要用于高级语言级量子编程）；
    - program_check, program_relation模块更名为circuit_check, circuit_relation；

2026/4/15 v.0.1.6
- 为项目添加说明文档

2026/3/27 v.0.1.5
- 新增一个支持的量子开发框架：cqlib
- CircuitIO类现在可以将线路导出为QSharp和isQ语言的代码
- 新增基于量子线路矩阵表示的线路等价性和恒等性检验函数

2026/1/20 v.0.1.4
- 新增符号运算库 (/symbol) ，用于构建量子线路的矩阵表示
- CircuitIO类现在能支持以sympy符号作为门的参数来构建量子线路
- 增加支持 $CS$ 、$CS^{\dagger}$ 、 $\sqrt{X}$ 和 $\sqrt{X}^{\dagger}$ 门

2025/12/04 v.0.1.3
- 新增apply_exp_pauli函数用于支持量子哈密顿模拟算法
- 新增量子哈密顿模拟算法库（实验性） (/library/hamiltonian.py)

2025/7/25 v.0.1.2
- 新增CircuitIO类，用于量子线路的格式化操作
- 修改了应用门的代码的翻译方式，以适应CircuitIO类输出为用户可读代码的功能

2025/7/10 v.0.1.1
- 首个预览版本 (v.0.1.1) 发布
