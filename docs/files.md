# 项目文件与接口手册

## 1. 文档目的

本手册用于补充源码中的说明信息，尽量做到以下几点：

1. 说明每个文件的职责和与其他文件的关系。
2. 说明每个对象、函数、脚本入口的用途。
3. 说明各函数的输入、输出、异常和典型使用方式。
4. 说明 `outputs/` 中各结果文件的来源与字段含义。

本项目是一个“按数值分析课程方法手工实现”的求根实验项目，不依赖现成求根函数库。

## 2. 顶层目录说明

### 2.1 `src/`

存放全部 Python 源码，可分为两层：

1. `root_finding/`
   通用算法层，负责方程定义、求根方法、结果分析与导出。
2. 分题脚本
   针对作业问题 1、2、3、4 的实验入口，以及统一总入口。

### 2.2 `docs/`

存放题目、实验报告、文件手册、任务清单和工作留痕。

### 2.3 `outputs/`

存放程序运行后自动生成的中间结果和最终结果，包括：

1. 迭代历史表 `*_history.csv`
2. 收敛域扫描数据 `*_scan.csv`
3. 收敛域图 `*_scan.svg`
4. 汇总比较表 `*_summary.csv`、`problem3_comparison.csv`
5. 二维收敛图数据 `problem4_secant_2d_scan.csv` 与图像 `problem4_secant_2d_scan.svg`
6. `matplotlib` 版本二维图 `problem4_secant_2d_scan_matplotlib.png/.svg`

## 3. 源码文件说明

## 3.1 [equations.py](/d:/STUDY/Numerical_Analysis/Project/src/root_finding/equations.py)

### 文件职责

集中定义题目中涉及的方程、导数和由方程改写得到的迭代函数。

### 主要对象和方法

#### `cbrt(value: float) -> float`

用途：
计算实数立方根，支持正数、负数和零。

设计原因：
Python 直接用 `value ** (1/3)` 处理负数时可能出现复数或数值不稳定，因此单独封装实数立方根。

参数：
`value`，待开立方的实数。

返回值：
`value` 的实数立方根。

典型用法：

```python
from root_finding.equations import cbrt

y = cbrt(-8.0)
```

#### `f1(x: float) -> float`

用途：
定义问题 1、2、3 的目标方程

\[
f_1(x)=x^3+4x-1
\]

参数：
`x`，自变量。

返回值：
函数值 `x**3 + 4*x - 1`。

#### `df1(x: float) -> float`

用途：
定义 `f1` 的导数

\[
f_1'(x)=3x^2+4
\]

主要用于牛顿法迭代。

#### `phi1_problem2(x: float) -> float`

用途：
定义问题 2 的方法 1：

\[
x_{n+1}=\sqrt[3]{1-4x_n}
\]

说明：
这是把原方程改写成不动点格式后的迭代映射。

#### `phi2_problem2(x: float) -> float`

用途：
定义问题 2 的方法 2，即把牛顿法写成不动点映射形式：

\[
x_{n+1}=x_n-\frac{f_1(x_n)}{f_1'(x_n)}
\]

#### `f2(x: float) -> float`

用途：
定义问题 4 的目标方程

\[
f_2(x)=x^3-2x^2+x=x(x-1)^2
\]

说明：
该方程在 `x=1` 处是重根，本题用来观察重根对收敛速度的影响。

#### `df2(x: float) -> float`

用途：
定义 `f2` 的导数

\[
f_2'(x)=3x^2-4x+1
\]

#### `phi1_problem4(x: float) -> float`

用途：
定义问题 4 的牛顿法迭代：

\[
x_{n+1}=x_n-\frac{f_2(x_n)}{f_2'(x_n)}
\]

异常：
当 `df2(x) == 0` 时抛出 `ZeroDivisionError`，避免除零。

### 使用建议

1. 需要“题目中的数学定义”时优先从本文件取。
2. 若后续扩展更多方程，应继续放在本文件，保持“方程定义”和“算法实现”分离。

## 3.2 [methods.py](/d:/STUDY/Numerical_Analysis/Project/src/root_finding/methods.py)

### 文件职责

实现通用求根算法与统一结果对象，是本项目最核心的算法文件。

### 数据对象

#### `IterationRecord`

用途：
表示“某一步迭代的单条记录”。

字段：
1. `step: int`
   当前迭代步号。
2. `x: float`
   当前步得到的近似值。
3. `fx: Optional[float]`
   当前近似值代回原函数后的函数值。
4. `error: Optional[float]`
   当前步误差指标。

说明：
不同算法里 `error` 的定义不同，详见本手册第 5 节。

#### `MethodResult`

用途：
表示“一次完整求根运行”的结果对象。

字段：
1. `method: str`
   方法名称，如 `bisection`、`phi2_newton`。
2. `converged: bool`
   是否在给定条件内判定为收敛。
3. `root: float`
   最终返回的近似根。
4. `iterations: int`
   实际迭代步数。
5. `history: list[IterationRecord]`
   该次运行的完整历史记录。
6. `message: str`
   结果说明，如 `Converged.`、`Maximum iterations reached.`。

### 算法方法

#### `bisection(func, left, right, tolerance=5e-4, max_iterations=200) -> MethodResult`

用途：
实现经典二分法。

参数：
1. `func`
   待求根函数。
2. `left`
   初始区间左端点。
3. `right`
   初始区间右端点。
4. `tolerance`
   误差容限。程序中使用“区间半长度 <= tolerance”作为停止条件。
5. `max_iterations`
   最大迭代次数。

返回值：
`MethodResult` 对象。

停止条件：
1. 当前区间半长度不超过 `tolerance`
2. 当前中点函数值恰好为 0

异常：
当 `func(left)` 与 `func(right)` 同号时抛出 `ValueError`。

误差定义：
`error = (right - left) / 2`

典型用法：

```python
from root_finding.equations import f1
from root_finding.methods import bisection

result = bisection(f1, 0.0, 1.0)
print(result.root)
```

#### `fixed_point_iteration(phi, func, x0, tolerance=1e-10, max_iterations=100, divergence_limit=1e6, method_name="fixed_point") -> MethodResult`

用途：
实现统一的一步不动点迭代框架：

\[
x_{n+1}=\phi(x_n)
\]

这个框架既可用于普通不动点迭代，也可用于把牛顿法包装成不动点形式后的调用。

参数：
1. `phi`
   迭代映射函数。
2. `func`
   原始目标函数，用于记录 `f(x)` 和辅助判断是否已到根附近。
3. `x0`
   初始值。
4. `tolerance`
   误差容限。
5. `max_iterations`
   最大迭代次数。
6. `divergence_limit`
   发散阈值。若 `|x_n|` 或 `|f(x_n)|` 过大，视为发散。
7. `method_name`
   写入结果对象的算法名。

返回值：
`MethodResult` 对象。

停止条件：
同时满足：
1. `|x_(n+1) - x_n| <= tolerance`
2. `|f(x_(n+1))| <= max(tolerance, 1e-12)`

异常处理：
若 `phi` 计算过程中触发 `OverflowError`、`ZeroDivisionError`、`ValueError`，方法会终止并把失败信息写入 `message`。

误差定义：
`error = |x_(n+1) - x_n|`

#### `secant_method(func, x0, x1, tolerance=1e-10, max_iterations=100, divergence_limit=1e6, method_name="secant") -> MethodResult`

用途：
实现经典割线法。

参数：
1. `func`
   待求根函数。
2. `x0`
   第一个初值。
3. `x1`
   第二个初值。
4. `tolerance`
   误差容限。
5. `max_iterations`
   最大迭代次数。
6. `divergence_limit`
   发散阈值。
7. `method_name`
   写入结果对象的算法名。

返回值：
`MethodResult` 对象。

停止条件：
同时满足：
1. `|x_(n+1)-x_n| <= tolerance`
2. `|f(x_(n+1))| <= max(tolerance, 1e-12)`

异常或失败情况：
1. 若割线更新分母为 0，则终止并记录失败信息。
2. 若迭代值或函数值超出发散阈值，则视为发散。

误差定义：
`error = |x_(n+1) - x_n|`

### 使用建议

1. 只要是“求根算法”本身的修改，应优先改本文件。
2. 若要新增课堂中的其他算法，如弦截法、Steffensen 方法，也建议继续放在本文件。

## 3.3 [analysis.py](/d:/STUDY/Numerical_Analysis/Project/src/root_finding/analysis.py)

### 文件职责

负责结果导出、收敛域扫描、简单统计量估计和 SVG 图绘制。

### 方法说明

#### `ensure_directory(path: str) -> None`

用途：
确保目录存在，不存在则自动创建。

说明：
虽然注释写的是“创建父目录”，但当前实现是直接对传入路径执行 `os.makedirs(path, exist_ok=True)`，因此调用者通常传入目录路径。

#### `write_history_csv(result: MethodResult, file_path: str) -> None`

用途：
把一次运行的 `history` 写成 CSV 文件。

输入：
1. `result`
   一个完整的 `MethodResult`。
2. `file_path`
   输出 CSV 路径。

输出文件表头：
`step,x,f(x),error`

#### `write_summary_csv(rows: Iterable[dict[str, object]], file_path: str) -> None`

用途：
把字典列表写成汇总 CSV。

约束：
1. `rows` 不能为空。
2. 所有字典应具有一致字段结构。

异常：
若 `rows` 为空，会抛出 `ValueError`。

#### `estimate_order(errors: list[float]) -> float | None`

用途：
根据最近三个正误差估计局部收敛阶。

适用场景：
更适合简单根附近的高阶或超线性收敛分析，如问题 2 的牛顿法和割线法。

返回值：
1. 能估计时返回浮点数。
2. 数据不足或不适合估计时返回 `None`。

#### `estimate_linear_rate(errors: list[float]) -> float | None`

用途：
估计线性收敛因子

\[
\frac{e_{n+1}}{e_n}
\]

适用场景：
用于问题 4 的重根情形，因为此时方法常由高阶收敛退化为线性收敛。

#### `scan_single_start_convergence(runner, x_min, x_max, samples, target_root, root_tolerance=1e-6) -> list[dict[str, object]]`

用途：
对“单初值启动”的迭代方法进行收敛域扫描。

适用方法：
1. 普通不动点迭代
2. 牛顿法

参数：
1. `runner`
   形如 `runner(x0) -> MethodResult` 的函数。
2. `x_min`, `x_max`
   扫描区间。
3. `samples`
   均匀采样点个数。
4. `target_root`
   目标根，用于判定是否“收敛到目标根”。
5. `root_tolerance`
   判定接近目标根的阈值。

每行输出字段：
1. `x0`
2. `converged`
3. `target_root`
4. `iterations`
5. `root`
6. `message`

#### `scan_secant_convergence(runner, x_min, x_max, samples, offset, target_root, root_tolerance=1e-6) -> list[dict[str, object]]`

用途：
对割线法做收敛域扫描。

特点：
因为割线法需要两个初值，所以本方法自动令

\[
x_1=x_0+\text{offset}
\]

并对全部 `x0` 做统一扫描。

额外输出字段：
相较于单初值扫描，多一个 `x1`。

#### `summarize_scan(rows: list[dict[str, object]]) -> dict[str, float]`

用途：
把收敛域扫描数据压缩成几个核心统计量。

返回字段：
1. `total_samples`
2. `converged_samples`
3. `target_samples`
4. `converged_ratio`
5. `target_ratio`

#### `write_convergence_svg(rows, file_path, title, x_key="x0", width=960, height=260) -> None`

用途：
把 1 维初值扫描结果画成 SVG 图。

颜色约定：
1. 蓝色：收敛到目标根
2. 红色：收敛但落到其他根
3. 灰色：未收敛

使用场景：
用于生成问题 2、问题 4 的“收敛点范围图”。

## 3.4 [problem1_bisection.py](/d:/STUDY/Numerical_Analysis/Project/src/problem1_bisection.py)

### 文件职责

问题 1 的专用入口脚本。

### 公开方法

#### `run(output_dir: str = "outputs") -> MethodResult`

用途：
执行一次问题 1 实验，并保存二分法历史表。

固定实验配置：
1. 方程：`f1`
2. 区间：`[0, 1]`
3. 容差：`5e-4`
4. 最大迭代：`200`

输出文件：
`problem1_bisection_history.csv`

### 命令行用法

```powershell
conda run --no-capture-output -n csm python src\problem1_bisection.py
```

### 适用时机

只想重跑问题 1，不想触发所有实验时使用本脚本。

## 3.5 [problem2_iterations.py](/d:/STUDY/Numerical_Analysis/Project/src/problem2_iterations.py)

### 文件职责

问题 2 的专用入口脚本，负责三种方法的单次实验、收敛域扫描和汇总。

### 常量

#### `TARGET_ROOT = 0.2462661722`

用途：
作为问题 2 中目标根的高精度参考值，用于判断扫描点是否收敛到目标根。

### 公开方法

#### `run_phi1(x0: float) -> MethodResult`

用途：
执行问题 2 方法 1，即不动点迭代。

#### `run_phi2(x0: float) -> MethodResult`

用途：
执行问题 2 方法 2，即牛顿法。

#### `run_secant(x0: float, x1: float) -> MethodResult`

用途：
执行问题 2 方法 3，即割线法。

#### `run(output_dir: str = "outputs") -> dict[str, object]`

用途：
一键完成问题 2 的全部计算。

内部执行内容：
1. 以代表性初值运行三种方法。
2. 导出三份历史表。
3. 在 `[-2, 2]` 上做 401 点收敛域扫描。
4. 导出三份扫描 CSV。
5. 导出三张扫描 SVG。
6. 导出单次实验汇总表。
7. 返回单次实验结果和扫描统计结果。

返回结构：

```python
{
    "single_runs": {
        "phi1_fixed_point": MethodResult,
        "phi2_newton": MethodResult,
        "phi3_secant": MethodResult,
    },
    "scan_summaries": {
        "phi1_fixed_point": {...},
        "phi2_newton": {...},
        "phi3_secant": {...},
    },
}
```

输出文件：
1. `phi1_fixed_point_history.csv`
2. `phi2_newton_history.csv`
3. `phi3_secant_history.csv`
4. `problem2_phi1_scan.csv`
5. `problem2_phi2_scan.csv`
6. `problem2_phi3_scan.csv`
7. `problem2_phi1_scan.svg`
8. `problem2_phi2_scan.svg`
9. `problem2_phi3_scan.svg`
10. `problem2_single_run_summary.csv`

## 3.6 [problem3_compare.py](/d:/STUDY/Numerical_Analysis/Project/src/problem3_compare.py)

### 文件职责

问题 3 的专用比较脚本，汇总问题 1 和问题 2 的结果，形成“方法比较表”。

### 公开方法

#### `run(output_dir: str = "outputs") -> list[dict[str, object]]`

用途：
生成问题 3 的比较结果表。

内部依赖：
1. 调用 `problem1_bisection.run()`
2. 调用 `problem2_iterations.run()`

输出字段：
1. `method`
2. `problem`
3. `converged`
4. `root`
5. `iterations`
6. `target_ratio`
7. `note`

输出文件：
`problem3_comparison.csv`

说明：
该脚本本质上是“汇总层”，不直接实现新的求根算法。

## 3.7 [problem4_multiple_root.py](/d:/STUDY/Numerical_Analysis/Project/src/problem4_multiple_root.py)

### 文件职责

问题 4 的专用入口脚本，用来研究重根 `x=1` 附近的方法收敛性和速度变化。

### 常量

#### `TARGET_ROOT = 1.0`

用途：
作为问题 4 的目标根参考值。

### 公开方法

#### `run_newton_multiple(x0: float) -> MethodResult`

用途：
执行问题 4 的牛顿法实验。

#### `run_secant_multiple(x0: float, x1: float) -> MethodResult`

用途：
执行问题 4 的割线法实验。

#### `run(output_dir: str = "outputs") -> dict[str, object]`

用途：
完成问题 4 的全部计算。

内部执行内容：
1. 运行两组代表性初值实验。
2. 导出两份历史表。
3. 在 `[0.5, 1.5]` 上做 401 点扫描。
4. 导出两份扫描 CSV 与两张 SVG 图。
5. 计算收敛阶和线性收敛因子。
6. 导出问题 4 汇总表。

返回结构：

```python
{
    "sample_runs": {
        "problem4_newton": MethodResult,
        "problem4_secant": MethodResult,
    },
    "scan_summaries": {
        "problem4_newton": {...},
        "problem4_secant": {...},
    },
}
```

输出文件：
1. `problem4_newton_history.csv`
2. `problem4_secant_history.csv`
3. `problem4_newton_scan.csv`
4. `problem4_secant_scan.csv`
5. `problem4_newton_scan.svg`
6. `problem4_secant_scan.svg`
7. `problem4_summary.csv`

## 3.8 [run_all.py](/d:/STUDY/Numerical_Analysis/Project/src/run_all.py)

### 文件职责

项目总入口，一次性运行全部问题实验。

### 公开方法

#### `main() -> None`

用途：
按顺序调用：

1. 问题 1 脚本
2. 问题 2 脚本
3. 问题 3 脚本
4. 问题 4 脚本

并将关键摘要打印到终端。

使用时机：
当需要完整复现实验结果，或交付前做总检查时使用。

## 3.9 [problem4_secant_2d_map.py](/d:/STUDY/Numerical_Analysis/Project/src/problem4_secant_2d_map.py)

### 文件职责

为问题 4 的割线法补充二维初值平面收敛图，用于观察 `(x0, x1)` 双初值结构。

### 公开方法

#### `run(output_dir: str = "outputs") -> dict[str, object]`

用途：
在 `x0 ∈ [0.5, 1.5]`、`x1 ∈ [0.5, 1.5]` 上做二维网格扫描，并导出 CSV 与 SVG。

内部执行内容：
1. 调用二维扫描函数，对 161×161 个初值对进行测试。
2. 导出 `problem4_secant_2d_scan.csv`。
3. 导出 `problem4_secant_2d_scan.svg`。
4. 返回总体收敛比例统计。

输出文件：
1. `problem4_secant_2d_scan.csv`
2. `problem4_secant_2d_scan.svg`
3. `problem4_secant_2d_scan_matplotlib.png`
4. `problem4_secant_2d_scan_matplotlib.svg`

## 4. 文档文件说明

## 4.1 [homework.md](/d:/STUDY/Numerical_Analysis/Project/docs/homework.md)

原始作业题目，不应随意改动。

## 4.2 [report.md](/d:/STUDY/Numerical_Analysis/Project/docs/report.md)

实验报告正文，面向课程作业提交。

主要内容：
1. 问题描述
2. 计算方法
3. 结果分析
4. 结论
5. 程序与结果文件说明

当前版本补充说明：
1. 已将报告中的迭代历史表和汇总表统一整理为 Markdown 表格，便于直接渲染与提交。
2. 已补充问题一与问题四中“相同容差下显示结果不同”的数值解释，避免把正常的舍入差异误判为程序错误。

## 4.3 [files.md](/d:/STUDY/Numerical_Analysis/Project/docs/files.md)

当前文档，作为项目手册和接口说明使用。

## 4.4 [Todo.md](/d:/STUDY/Numerical_Analysis/Project/docs/Todo.md)

记录任务完成情况和关键验证信息。

## 4.5 [worklog.md](/d:/STUDY/Numerical_Analysis/Project/docs/worklog.md)

记录工作留痕，包括：
1. 任务分解
2. 实现过程
3. 验证过程
4. 文档补充过程

## 5. 结果文件说明

## 5.1 历史文件 `*_history.csv`

用途：
记录单次运行的逐步迭代过程。

通用字段：
1. `step`
   步号。
2. `x`
   当前近似值。
3. `f(x)`
   代回原方程后的函数值。
4. `error`
   当前误差指标。

### `error` 的具体定义

1. 对二分法：

\[
\text{error}=\frac{b_n-a_n}{2}
\]

表示当前二分区间半长度，也就是理论误差上界。

2. 对不动点迭代、牛顿法、割线法：

\[
\text{error}=|x_{n+1}-x_n|
\]

表示相邻两次近似值的差。

## 5.2 扫描文件 `*_scan.csv`

用途：
记录不同初值下是否收敛、收敛到哪个根、迭代步数等。

单初值扫描通用字段：
1. `x0`
2. `converged`
3. `target_root`
4. `iterations`
5. `root`
6. `message`

割线法扫描额外字段：
1. `x1`

字段含义：
1. `converged`
   取值 `0` 或 `1`，表示是否判定收敛。
2. `target_root`
   取值 `0` 或 `1`，表示是否收敛到当前实验指定的目标根。
3. `message`
   记录终止原因，如 `Converged.`、`Iteration diverged.` 等。

## 5.3 图形文件 `*_scan.svg`

用途：
显示初值扫描后的收敛范围。

颜色定义：
1. 蓝色点：收敛到目标根。
2. 红色点：收敛，但落在其他根。
3. 灰色点：未收敛。

## 5.4 汇总文件

### `problem2_single_run_summary.csv`

问题 2 三种方法在代表性初值下的单次结果汇总。

### `problem3_comparison.csv`

问题 3 的方法比较表，便于直接写报告中的“比较分析”。

### `problem4_summary.csv`

问题 4 的速度分析汇总，包含：
1. `estimated_order`
2. `linear_rate`

其中：
1. `estimated_order` 更适合简单根附近的阶数趋势观察。
2. `linear_rate` 更适合重根情形下的线性收敛分析。

### `problem4_secant_2d_scan.csv`

问题 4 割线法二维初值扫描数据。每一行对应一个初值对 `(x0, x1)`。

### `problem4_secant_2d_scan.svg`

问题 4 割线法二维收敛图，用于观察双初值方法的完整收敛结构。

### `problem4_secant_2d_scan_matplotlib.png` / `problem4_secant_2d_scan_matplotlib.svg`

使用 `matplotlib` 生成的二维收敛图。

说明：
1. `png` 适合直接查看像素块分布，能更清楚地区分“采样栅格感”和“真实边界结构”。
2. `svg` 适合放大查看边界区域细节。

## 6. 典型使用方式

## 6.1 运行全部实验

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:CONDA_NO_PLUGINS='true'
conda run --no-capture-output -n csm python src\run_all.py
```

## 6.2 只运行某一个问题

```powershell
conda run --no-capture-output -n csm python src\problem1_bisection.py
conda run --no-capture-output -n csm python src\problem2_iterations.py
conda run --no-capture-output -n csm python src\problem3_compare.py
conda run --no-capture-output -n csm python src\problem4_multiple_root.py
conda run --no-capture-output -n csm python src\problem4_secant_2d_map.py
```

## 6.3 在 Python 中复用算法

```python
from root_finding.equations import f1
from root_finding.methods import bisection

result = bisection(f1, 0.0, 1.0, tolerance=5e-4)
print(result.root)
print(result.history[-1].error)
```

## 7. 维护建议

1. 新增方程时，优先修改 `equations.py`。
2. 新增算法时，优先修改 `methods.py`。
3. 新增统计分析或作图逻辑时，优先修改 `analysis.py`。
4. 新增单个作业问题时，新增一个独立入口脚本，不要把所有逻辑堆进 `run_all.py`。
5. 若修改输出字段，必须同步更新：
   `report.md`、`files.md`、相关 CSV 的解释说明。
