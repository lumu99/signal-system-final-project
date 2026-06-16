# Task1 离散信号卷积实验说明

## 一、实验任务

本实验为《信号与系统》课程期末大作业中的 Task1：离散信号卷积实验。

本实验的主要任务是定义两个有限长离散信号，按照离散卷积的定义手写实现卷积计算，并使用 `numpy.convolve()` 函数进行验证。通过绘制原始信号、卷积结果和对比图，直观理解离散卷积的计算过程和结果含义。

---

## 二、实验环境

| 项目    | 内容                   |
| ----- | -------------------- |
| 操作系统  | Windows              |
| 编程语言  | Python 3.12          |
| 开发工具  | VS Code              |
| 虚拟环境  | `.venv`              |
| 主要依赖库 | `numpy`、`matplotlib` |

安装依赖命令：

```bash
pip install numpy matplotlib
```

如果使用项目根目录中的 `requirements.txt`，也可以执行：

```bash
pip install -r requirements.txt
```

---

## 三、项目结构

```text
task1_convolution
│  README.md
│
├─results
│  ├─step01_signals
│  │      01_x_signal.png
│  │      02_h_signal.png
│  │      03_original_signals.png
│  │
│  ├─step02_manual_convolution
│  │      01_manual_convolution_result.png
│  │      02_manual_convolution_process.txt
│  │
│  └─step03_numpy_convolution
│         01_numpy_convolution_result.png
│         02_manual_vs_numpy_comparison.png
│         03_verification_result.txt
│
└─scripts
       task1_01_plot_signals.py
       task1_02_manual_convolution.py
       task1_03_numpy_convolution.py
```

---

## 四、代码文件说明

| 文件名                              | 功能                                      |
| -------------------------------- | --------------------------------------- |
| `task1_01_plot_signals.py`       | 定义两个离散信号 `x[n]` 和 `h[n]`，并绘制原始序列图       |
| `task1_02_manual_convolution.py` | 按照离散卷积定义，使用循环手写实现卷积计算                   |
| `task1_03_numpy_convolution.py`  | 使用 `numpy.convolve()` 计算卷积，并与手写结果进行对比验证 |

---

## 五、实验信号定义

本实验选取两个有限长离散序列：

```text
x[n] = [1, 2, 3, 2, 1]
h[n] = [1, 1, 1]
```

其中：

* `x[n]` 表示输入离散信号；
* `h[n]` 表示系统的单位冲激响应；
* `y[n] = x[n] * h[n]` 表示输入信号与系统冲激响应的卷积输出。

两个序列的长度分别为：

```text
len(x) = 5
len(h) = 3
```

因此卷积结果长度为：

```text
len(y) = len(x) + len(h) - 1 = 5 + 3 - 1 = 7
```

---

## 六、实验原理

### 1. 离散卷积定义

离散时间信号的卷积定义为：

```text
y[n] = x[n] * h[n] = Σ x[k] h[n-k]
```

其中，`k` 为求和变量，`n` 为输出序列的时间序号。

卷积反映了输入信号 `x[n]` 经过线性时不变系统 `h[n]` 后产生的输出结果。在信号与系统课程中，卷积是分析线性时不变系统输入输出关系的重要工具。

### 2. 手写卷积计算思路

本实验采用双重循环实现卷积计算：

1. 外层循环遍历输出序列的每一个位置 `n`；
2. 内层循环遍历输入信号 `x[k]`；
3. 判断 `h[n-k]` 的下标是否在有效范围内；
4. 若有效，则计算乘积 `x[k]h[n-k]` 并累加；
5. 最终得到当前位置的输出值 `y[n]`。

---

## 七、运行方式

在项目总目录 `signal_final_project` 下依次运行：

```powershell
python task1_convolution\scripts\task1_01_plot_signals.py
python task1_convolution\scripts\task1_02_manual_convolution.py
python task1_convolution\scripts\task1_03_numpy_convolution.py
```

如果在 Linux 或 macOS 环境下运行，可以使用：

```bash
python task1_convolution/scripts/task1_01_plot_signals.py
python task1_convolution/scripts/task1_02_manual_convolution.py
python task1_convolution/scripts/task1_03_numpy_convolution.py
```

---

## 八、实验步骤与输出结果

### Step 01：定义并绘制原始离散信号

运行文件：

```powershell
python task1_convolution\scripts\task1_01_plot_signals.py
```

主要操作：

1. 定义输入信号 `x[n] = [1, 2, 3, 2, 1]`；
2. 定义系统冲激响应 `h[n] = [1, 1, 1]`；
3. 绘制两个离散序列图；
4. 保存单独图像和合并图像。

输出目录：

```text
results/step01_signals
```

输出文件：

| 文件名                       | 含义                     |
| ------------------------- | ---------------------- |
| `01_x_signal.png`         | 输入信号 `x[n]` 的离散序列图     |
| `02_h_signal.png`         | 系统冲激响应 `h[n]` 的离散序列图   |
| `03_original_signals.png` | `x[n]` 与 `h[n]` 的合并展示图 |

---

### Step 02：手写卷积计算

运行文件：

```powershell
python task1_convolution\scripts\task1_02_manual_convolution.py
```

主要操作：

1. 按照卷积定义 `y[n] = Σ x[k]h[n-k]` 逐点计算；
2. 输出每一个 `y[n]` 的计算过程；
3. 绘制手写卷积结果图；
4. 保存完整卷积计算过程文本文件。

输出目录：

```text
results/step02_manual_convolution
```

输出文件：

| 文件名                                 | 含义            |
| ----------------------------------- | ------------- |
| `01_manual_convolution_result.png`  | 手写卷积计算得到的结果图  |
| `02_manual_convolution_process.txt` | 每一个输出点的详细计算过程 |

手写卷积得到的结果为：

```text
y[n] = [1, 3, 6, 7, 6, 3, 1]
```

---

### Step 03：使用 numpy.convolve 进行验证

运行文件：

```powershell
python task1_convolution\scripts\task1_03_numpy_convolution.py
```

主要操作：

1. 使用 `numpy.convolve(x, h, mode="full")` 计算卷积；
2. 将 `numpy` 计算结果与手写卷积结果进行对比；
3. 判断两种结果是否一致；
4. 保存 `numpy` 卷积结果图、对比图和验证文本。

输出目录：

```text
results/step03_numpy_convolution
```

输出文件：

| 文件名                                 | 含义                            |
| ----------------------------------- | ----------------------------- |
| `01_numpy_convolution_result.png`   | `numpy.convolve()` 计算得到的卷积结果图 |
| `02_manual_vs_numpy_comparison.png` | 手写卷积结果与 `numpy` 卷积结果的对比图      |
| `03_verification_result.txt`        | 卷积结果验证说明                      |

验证结果为：

```text
手写卷积结果 y_manual[n] = [1, 3, 6, 7, 6, 3, 1]
numpy 卷积结果 y_numpy[n] = [1, 3, 6, 7, 6, 3, 1]
两种结果是否一致：True
```

---

## 九、实验结果分析

### 1. 原始信号分析

输入信号 `x[n] = [1, 2, 3, 2, 1]` 是一个有限长离散序列，其幅值先增大后减小，整体呈现对称趋势。系统冲激响应 `h[n] = [1, 1, 1]` 可以看作一个长度为 3 的滑动求和窗口。

因此，卷积结果可以理解为输入信号在该系统作用下进行局部累加后的输出。

### 2. 手写卷积结果分析

根据离散卷积定义逐点计算后，得到：

```text
y[n] = [1, 3, 6, 7, 6, 3, 1]
```

该结果长度为 7，符合有限长序列卷积长度公式：

```text
len(y) = len(x) + len(h) - 1
```

从结果可以看出，输出序列先增大后减小，中间达到最大值 7。这是因为在卷积过程中，两个序列重叠部分的样本数量和幅值先逐渐增加，随后又逐渐减少。

### 3. numpy 验证分析

使用 `numpy.convolve()` 计算得到的结果为：

```text
[1, 3, 6, 7, 6, 3, 1]
```

该结果与手写卷积结果完全一致，说明手写卷积过程正确。

通过手写计算与函数验证相结合，可以同时体现对卷积定义的理解和对程序计算结果的验证。

---

## 十、实验结论

本实验完成了有限长离散信号的卷积计算与结果验证。通过自定义输入信号 `x[n]` 和系统冲激响应 `h[n]`，根据离散卷积公式逐点计算得到了输出序列 `y[n]`。随后使用 `numpy.convolve()` 对手写卷积结果进行验证，结果完全一致。

实验说明，离散卷积可以反映输入信号与系统冲激响应之间的叠加关系。对于有限长离散序列，卷积结果长度等于两个序列长度之和减一。通过本实验，可以更加直观地理解卷积运算在信号与系统中的基本意义。

---

## 十一、注意事项

1. 本实验中的卷积为一维离散卷积；
2. 手写卷积时需要注意 `h[n-k]` 的下标范围；
3. 当 `h[n-k]` 下标超出有效范围时，该项不参与求和；
4. `numpy.convolve(x, h, mode="full")` 对应完整卷积结果；
5. 绘制离散信号时使用 `matplotlib.pyplot.stem()` 更符合离散序列的表达方式；
6. 本实验不再额外设置 `final_results` 文件夹，结果按照步骤分别保存在对应目录中。
