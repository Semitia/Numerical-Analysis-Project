# 大作业报告

## 题目

> 求方程 $x^3 + 4x - 1 = 0$ 在 $[0,1]$ 上的零点

## 问题一

> 用二分法求解.要求误差精确到小数点后 3 位

对 $f(x)$ 在 $[0,1]$ 上应用二分法。由于
$$
f(0)=-1<0,\quad f(1)=4>0
$$

故区间内至少存在一个零点。每一步取中点并保留异号子区间，直到区间半长度不超过 $5\times 10^{-4}$。

**结果**：经过 11 次迭代，程序返回近似根 `0.24658203125`，按小数点后 3 位显示为 `0.247`。

### 迭代过程

| step | x | f(x) | error |
| --- | --- | --- | --- |
| 1 | 0.5 | 1.125 | 0.5 |
| 2 | 0.25 | 0.015625 | 0.25 |
| 3 | 0.125 | -0.498046875 | 0.125 |
| 4 | 0.1875 | -0.243408203125 | 0.0625 |
| 5 | 0.21875 | -0.114532470703125 | 0.03125 |
| 6 | 0.234375 | -0.049625396728515625 | 0.015625 |
| 7 | 0.2421875 | -0.017044544219970703 | 0.0078125 |
| 8 | 0.24609375 | -0.0007210373878479004 | 0.00390625 |
| 9 | 0.248046875 | 0.007449142634868622 | 0.001953125 |
| 10 | 0.2470703125 | 0.0033633457496762276 | 0.0009765625 |
| 11 | 0.24658203125 | 0.0013209778117015958 | 0.00048828125 |

本实验导出的二分法历史表中，`error` 字段定义为当前区间半长度，即

$$
\text{error}=\frac{b_n-a_n}{2}
$$

其中 $[a_n,b_n]$ 是第 $n$ 步二分前的当前区间。因为真实根始终位于该区间内，所以中点 $m_n=\frac{a_n+b_n}{2}$ 满足

$$
|x^{*}-m_n|\le \frac{b_n-a_n}{2}
$$

因此这里的 `error` 表示中点近似值的理论误差上界，而不是“近似根减真实根”的实际误差。

### 结果说明

问题一中二分法显示为 `0.247`，方程

$$
x^3+4x-1=0
$$

的高精度实根约为 `0.246266172167723`。二分法在本实验中的停止条件是“区间半长度不超过 $5\times10^{-4}$”，程序返回的末次中点为 `0.24658203125`，其实际误差约为 $3.16\times10^{-4}$，满足设定容差，但四舍五入到 3 位小数后为 `0.247`。

*程序文件：src/problem1_bisection.py*

## 问题二

> 用如下迭代法求解
> 1) $x_{n+1} = \sqrt[3]{1 - 4x_n}$
> 2) $x_{n+1} = x_n - \frac{x_n^3 + 4x_n - 1}{3x_n^2 + 4}$
> 3) $x_{n+1} = x_n - \frac{(x_n^3 + 4x_n - 1)(x_n - x_{n-1})}{x_n^3 + 4x_n - 1 - (x_{n-1}^3 + 4x_{n-1} - 1)}$ 取定 $x_0$ 后， $x_1 = x_0 + 0.1$

> 试用数值方法求解这些迭代法的收敛范围（画收敛的点的范围，可不仅限于 $[0,1]$ 区间）

*程序文件：src/problem2_iterations.py*

### 公式1

> 1) $x_{n+1} = \sqrt[3]{1 - 4x_n}$

100 次迭代求解没能收敛到解。

### 公式2

> 2) $x_{n+1} = x_n - \frac{x_n^3 + 4x_n - 1}{3x_n^2 + 4}$

**结果**：经过 3 次迭代，求解结果为 `0.246`。


#### 迭代过程

| step | x | f(x) | error |
| --- | --- | --- | --- |
| 0 | 0.0 | -1.0 |  |
| 1 | 0.25 | 0.015625 | 0.25 |
| 2 | 0.2462686567164179 | 1.0390240820834507e-05 | 0.0037313432835821003 |
| 3 | 0.24626617216881327 | 4.560574140555218e-12 | 2.4845476046253534e-06 |

### 公式3

> 3) $x_{n+1} = x_n - \frac{(x_n^3 + 4x_n - 1)(x_n - x_{n-1})}{x_n^3 + 4x_n - 1 - (x_{n-1}^3 + 4x_{n-1} - 1)}$ 取定 $x_0$ 后， $x_1 = x_0 + 0.1$

**结果**：经过 4 次迭代，求解结果为 `0.246`。


#### 迭代过程

| step | x | f(x) | error |
| --- | --- | --- | --- |
| 0 | 0.0 | -1.0 |  |
| 1 | 0.1 | -0.599 | 0.1 |
| 2 | 0.24937655860349128 | 0.013014630419182271 | 0.14937655860349128 |
| 3 | 0.24620003208453828 | -0.00027659069948715587 | 0.0031765265189530045 |
| 4 | 0.2462661356941293 | -1.5253041785179278e-07 | 6.610360959102834e-05 |

## 问题三

> 通过数值计算，比较这些求根方法（收敛性，收敛范围，收敛速度）

*程序文件：src/problem3_compare.py*

### 收敛速度

对几种方法的收敛速度比较如下：

1. 二分法（问题一）
   收敛，近似根为 `0.24658203125`，共迭代 11 次，目标根命中比例为 `1.0`。其优点是稳定、可靠，并且能够保证区间持续缩小；缺点是收敛速度相对较慢。

2. 不动点迭代公式 1（问题二、三）
   未收敛，100 次迭代后结果为 `-1.9344338324433437`，目标根命中比例为 `0.0`。说明所选不动点映射在目标根附近不具压缩性，因此在所扫描区间内未能稳定收敛到目标根。

3. 牛顿法对应迭代公式（问题二、三）
   收敛，近似根为 `0.24626617216881327`，共迭代 3 次，目标根命中比例为 `1.0`。该方法具有较快的局部二次收敛速度，并且在数值扫描中表现出较宽的收敛范围。

4. 割线法（问题二、三）
   收敛，近似根为 `0.2462661356941293`，共迭代 4 次，目标根命中比例为 `0.8902743142144638`。该方法不需要导数，具有超线性收敛速度，但在本题中整体略慢于牛顿法。

### 收敛范围与收敛性

为了考察收敛范围，分别在区间 $[-2,2]$ 上均匀取 401 个初值点：

1. 对单点启动的方法，逐一取 $x_0$。
2. 对割线法，逐一取 $x_0$，并令 $x_1=x_0+0.1$。
3. 若迭代在给定步数内满足误差阈值，则记为收敛；若最终落在目标根附近，则记为“收敛到目标根”。
4. 将各初值点导出为 SVG 图，蓝点表示收敛到目标根，灰点表示未收敛。

对于牛顿法、不动点迭代和割线法导出的历史表，`error` 字段采用相邻两次迭代差值的绝对值，即

$$
\text{error}=|x_{n+1}-x_n|
$$

它主要用于描述迭代序列是否稳定收敛。

#### 公式1

![公式1](../outputs/problem2_phi1_scan.svg)

公式1不收敛。

#### 公式2

![公式2](../outputs/problem2_phi2_scan.svg)

公式2在 $[-2,2]$ 区间内均收敛。

#### 公式3

![公式3](../outputs/problem2_phi3_scan.svg)

公式3在 $[-2,2]$ 区间内能收敛，但不稳定。

## 问题四

> 若用如下方法求方程 $x^3 - 2x^2 + x = 0$ 的零点 $x = 1$
> 1) $x_{n+1} = x_n - \frac{x_n^3 - 2x_n^2 + x_n}{3x_n^2 - 4x_n + 1}$
> 2) $x_{n+1} = x_n - \frac{(x_n^3 - 2x_n^2 + x_n)(x_n - x_{n-1})}{x_n^3 - 2x_n^2 + x_n - (x_{n-1}^3 - 2x_{n-1}^2 + x_{n-1})}$ 取定 $x_0$ 后， $x_1 = x_0 + 0.1$

> 请问，你能用数值方法验证这些方法的收敛性和收敛速度吗？

*程序文件：src/problem4_multiple_root.py*

**设置误差精确到小数点后 3 位**

### 公式1

> 1) $x_{n+1} = x_n - \frac{x_n^3 - 2x_n^2 + x_n}{3x_n^2 - 4x_n + 1}$

**结果**：经过 9 次迭代，求解结果为 `1.000`。

#### 迭代过程

| step | x | f(x) | error |
| --- | --- | --- | --- |
| 0 | 1.2 | 0.04799999999999982 |  |
| 1 | 1.107692307692308 | 0.012846609012289623 | 0.09230769230769198 |
| 2 | 1.056342333163525 | 0.003353314905086169 | 0.05134997452878287 |
| 3 | 1.028902936750379 | 0.0008595246809539603 | 0.027439396413146078 |
| 4 | 1.0146516351997836 | 0.00021781568662193607 | 0.014251301550595397 |
| 5 | 1.0073783310906386 | 5.484144432821303e-05 | 0.007273304109145062 |
| 6 | 1.0037026265085804 | 1.3760204009116705e-05 | 0.0036757045820581258 |
| 7 | 1.001854721684868 | 3.4463727569544744e-06 | 0.0018479048237123319 |
| 8 | 1.0009282184546462 | 8.623892429060476e-07 | 0.00092650323022192 |
| 9 | 1.0004643243251647 | 2.1569718611225142e-07 | 0.0004638941294814458 |

### 公式2

> 2) $x_{n+1} = x_n - \frac{(x_n^3 - 2x_n^2 + x_n)(x_n - x_{n-1})}{x_n^3 - 2x_n^2 + x_n - (x_{n-1}^3 - 2x_{n-1}^2 + x_{n-1})}$ 取定 $x_0$ 后， $x_1 = x_0 + 0.1$

**结果**：经过 14 次迭代，求解结果为 `1.001`。

#### 迭代过程

| step | x | f(x) | error |
| --- | --- | --- | --- |
| 0 | 1.2 | 0.04799999999999982 |  |
| 1 | 1.3 | 0.11699999999999977 | 0.10000000000000009 |
| 2 | 1.1304347826086958 | 0.019232349798635973 | 0.16956521739130426 |
| 3 | 1.0970787843021534 | 0.01033918901279729 | 0.033355998306542345 |
| 4 | 1.058299099608826 | 0.0035969311213499555 | 0.03877968469332749 |
| 5 | 1.0376105028515719 | 0.001467751858726718 | 0.020688596757254096 |
| 6 | 1.023348797941157 | 0.0005578953446048196 | 0.014261704910414785 |
| 7 | 1.014603969880738 | 0.00021639061162748163 | 0.008744828060418985 |
| 8 | 1.009062908484389 | 8.288070405892967e-05 | 0.005541061396349134 |
| 9 | 1.0056231108084945 | 3.1797174414816e-05 | 0.003439797675894418 |
| 10 | 1.0034819931642345 | 1.2166493043475057e-05 | 0.00214111764426006 |
| 11 | 1.0021549942470098 | 4.6540079985391e-06 | 0.0013269989172246532 |
| 12 | 1.0013329142644374 | 1.779028572457264e-06 | 0.0008220799825724434 |
| 13 | 1.0008242136578962 | 6.798880651803785e-07 | 0.0005087006065411792 |
| 14 | 1.000509550092276 | 2.597735968556947e-07 | 0.00031466356562015463 |

### 分析

对两种方法的分析如下：

1. 牛顿法
   已收敛，近似根为 `1.0004643243251647`，共迭代 9 次。估计收敛阶约为 `1.000665976622651`，线性收敛因子约为 `0.5008597653132085`。这说明在重根情形下，牛顿法已不再表现为简单根附近常见的二次收敛，而更接近线性收敛。

2. 割线法
   已收敛，近似根为 `1.000509550092276`，共迭代 14 次。估计收敛阶约为 `1.0004335717518629`，线性收敛因子约为 `0.6185001064076532`。与牛顿法相比，它同样受到重根影响而趋于线性收敛，并且在本题中迭代次数更多、收敛更慢。

### 结果说明

问题四中牛顿法显示为 `1.000`，割线法显示为 `1.001`，这同样可以由数值方法本身解释。由于

$$
x^3-2x^2+x=x(x-1)^2
$$

可见 `x=1` 是一个二重根。对于重根，靠近根时函数值满足

$$
|f(x)|\approx C|x-1|^2
$$

这意味着函数值会比点位误差下降得更快。程序对牛顿法和割线法采用的停止条件是同时满足“相邻两次迭代差足够小”和“函数值足够小”。在重根情形下，即使 `f(x)` 已经达到很小的量级，近似点本身也仍可能离 `1` 还有约 $5\times10^{-4}$ 的距离。

本实验中，牛顿法最终得到 `1.0004643243251647`，与真根的距离约为 $4.64\times10^{-4}$，按 3 位小数显示为 `1.000`；割线法最终得到 `1.000509550092276`，与真根的距离约为 $5.10\times10^{-4}$，按 3 位小数显示为 `1.001`。两者都满足程序设定的停止准则，因此认为这是可以解释的正确结果。

## 附录

### 附录 A 核心代码目录结构

由于当前无法单独提交源码文件，现将报告涉及的核心代码结构整理如下。附录中仅保留 `src/` 下与实验结果直接相关的核心源码文件，不包含缓存目录。

```text
src/
|-- problem1_bisection.py
|-- problem2_iterations.py
|-- problem3_compare.py
|-- problem4_multiple_root.py
|-- problem4_secant_2d_map.py
`-- root_finding/
    |-- __init__.py
    |-- analysis.py
    |-- equations.py
    `-- methods.py
```

### 附录 B 核心代码原文

#### B.1 `src/problem1_bisection.py`

```python
"""Problem 1: solve x^3 + 4x - 1 = 0 on [0, 1] with bisection."""

from __future__ import annotations

from root_finding.analysis import write_history_csv
from root_finding.equations import f1
from root_finding.methods import MethodResult, bisection


def run(output_dir: str = "outputs") -> MethodResult:
    """Execute Problem 1 and save iteration details."""
    result = bisection(f1, 0.0, 1.0, tolerance=5e-4, max_iterations=200)
    write_history_csv(result, f"{output_dir}/problem1_bisection_history.csv")
    return result


if __name__ == "__main__":
    outcome = run()
    print(f"Converged: {outcome.converged}")
    print(f"Root ≈ {outcome.root:.10f}")
    print(f"Iterations: {outcome.iterations}")

```

#### B.2 `src/problem2_iterations.py`

```python
"""Problem 2: compare three iterations and analyze convergence ranges."""

from __future__ import annotations

from root_finding.analysis import (
    estimate_order,
    scan_secant_convergence,
    scan_single_start_convergence,
    summarize_scan,
    write_convergence_svg,
    write_history_csv,
    write_summary_csv,
)
from root_finding.equations import f1, phi1_problem2, phi2_problem2
from root_finding.methods import MethodResult, fixed_point_iteration, secant_method


TARGET_ROOT = 0.2462661722


def run_phi1(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi1_problem2,
        func=f1,
        x0=x0,
        tolerance=5e-4,
        max_iterations=100,
        method_name="phi1_fixed_point",
    )


def run_phi2(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi2_problem2,
        func=f1,
        x0=x0,
        tolerance=5e-4,
        max_iterations=50,
        method_name="phi2_newton",
    )


def run_secant(x0: float, x1: float) -> MethodResult:
    return secant_method(
        func=f1,
        x0=x0,
        x1=x1,
        tolerance=5e-4,
        max_iterations=50,
        method_name="phi3_secant",
    )


def run(output_dir: str = "outputs") -> dict[str, object]:
    """Execute Problem 2 experiments."""
    single_runs = {
        "phi1_fixed_point": run_phi1(0.0),
        "phi2_newton": run_phi2(0.0),
        "phi3_secant": run_secant(0.0, 0.1),
    }
    
    # 迭代法求解
    for name, result in single_runs.items():
        write_history_csv(result, f"{output_dir}/{name}_history.csv")

    # 判断收敛域
    scan_phi1 = scan_single_start_convergence(run_phi1, -2.0, 2.0, 401, TARGET_ROOT)
    scan_phi2 = scan_single_start_convergence(run_phi2, -2.0, 2.0, 401, TARGET_ROOT)
    scan_phi3 = scan_secant_convergence(run_secant, -2.0, 2.0, 401, 0.1, TARGET_ROOT)

    write_summary_csv(scan_phi1, f"{output_dir}/problem2_phi1_scan.csv")
    write_summary_csv(scan_phi2, f"{output_dir}/problem2_phi2_scan.csv")
    write_summary_csv(scan_phi3, f"{output_dir}/problem2_phi3_scan.csv")

    write_convergence_svg(scan_phi1, f"{output_dir}/problem2_phi1_scan.svg", "Problem 2 Method 1 Convergence Range")
    write_convergence_svg(scan_phi2, f"{output_dir}/problem2_phi2_scan.svg", "Problem 2 Method 2 Convergence Range")
    write_convergence_svg(scan_phi3, f"{output_dir}/problem2_phi3_scan.svg", "Problem 2 Method 3 Convergence Range")

    summary_rows = []
    for name, result in single_runs.items():
        errors = [row.error for row in result.history if row.error is not None]
        summary_rows.append(
            {
                "method": name,
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "estimated_order": estimate_order(errors),
                "message": result.message,
            }
        )

    write_summary_csv(summary_rows, f"{output_dir}/problem2_single_run_summary.csv")

    scan_summaries = {
        "phi1_fixed_point": summarize_scan(scan_phi1),
        "phi2_newton": summarize_scan(scan_phi2),
        "phi3_secant": summarize_scan(scan_phi3),
    }

    return {
        "single_runs": single_runs,
        "scan_summaries": scan_summaries,
    }


if __name__ == "__main__":
    data = run()
    for name, result in data["single_runs"].items():
        print(f"{name}: converged={result.converged}, root={result.root:.10f}, iterations={result.iterations}")


```

#### B.3 `src/problem3_compare.py`

```python
"""Problem 3: compare convergence, convergence range, and speed."""

from __future__ import annotations

from problem1_bisection import run as run_problem1
from problem2_iterations import run as run_problem2
from root_finding.analysis import write_summary_csv


def run(output_dir: str = "outputs") -> list[dict[str, object]]:
    """Collect a concise comparison table for Problems 1-3."""
    problem1 = run_problem1(output_dir=output_dir)
    problem2 = run_problem2(output_dir=output_dir)

    rows = [
        {
            "method": "bisection",
            "problem": "problem1",
            "converged": int(problem1.converged),
            "root": problem1.root,
            "iterations": problem1.iterations,
            "target_ratio": 1.0,
            "note": "Robust but relatively slow; guarantees interval shrinkage.",
        }
    ]

    notes = {
        "phi1_fixed_point": "The chosen fixed-point map is not contractive near the root and fails to converge on the scanned interval.",
        "phi2_newton": "Fast local quadratic convergence; also shows a wide convergence range in the numerical scan.",
        "phi3_secant": "Superlinear convergence without derivatives; slightly slower than Newton in this problem.",
    }

    for name, result in problem2["single_runs"].items():
        rows.append(
            {
                "method": name,
                "problem": "problem2-3",
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "target_ratio": problem2["scan_summaries"][name]["target_ratio"],
                "note": notes[name],
            }
        )

    write_summary_csv(rows, f"{output_dir}/problem3_comparison.csv")
    return rows


if __name__ == "__main__":
    for row in run():
        print(row)

```

#### B.4 `src/problem4_multiple_root.py`

```python
"""Problem 4: verify convergence properties near the multiple root x = 1."""

from __future__ import annotations

from root_finding.analysis import (
    estimate_linear_rate,
    estimate_order,
    scan_secant_convergence,
    scan_single_start_convergence,
    summarize_scan,
    write_convergence_svg,
    write_history_csv,
    write_summary_csv,
)
from root_finding.equations import f2, phi1_problem4
from root_finding.methods import MethodResult, fixed_point_iteration, secant_method


TARGET_ROOT = 1.0


def run_newton_multiple(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi1_problem4,
        func=f2,
        x0=x0,
        tolerance=5e-4,
        max_iterations=80,
        method_name="problem4_newton",
    )


def run_secant_multiple(x0: float, x1: float) -> MethodResult:
    return secant_method(
        func=f2,
        x0=x0,
        x1=x1,
        tolerance=5e-4,
        max_iterations=80,
        method_name="problem4_secant",
    )


def run(output_dir: str = "outputs") -> dict[str, object]:
    """Execute Problem 4 experiments."""
    sample_runs = {
        "problem4_newton": run_newton_multiple(1.2),
        "problem4_secant": run_secant_multiple(1.2, 1.3),
    }

    for name, result in sample_runs.items():
        write_history_csv(result, f"{output_dir}/{name}_history.csv")

    scan_newton = scan_single_start_convergence(run_newton_multiple, 0.5, 1.5, 401, TARGET_ROOT)
    scan_secant = scan_secant_convergence(run_secant_multiple, 0.5, 1.5, 401, 0.1, TARGET_ROOT)

    write_summary_csv(scan_newton, f"{output_dir}/problem4_newton_scan.csv")
    write_summary_csv(scan_secant, f"{output_dir}/problem4_secant_scan.csv")
    write_convergence_svg(scan_newton, f"{output_dir}/problem4_newton_scan.svg", "Problem 4 Newton Convergence Range")
    write_convergence_svg(scan_secant, f"{output_dir}/problem4_secant_scan.svg", "Problem 4 Secant Convergence Range")

    comparison_rows = []
    for name, result in sample_runs.items():
        errors = [abs(row.x - TARGET_ROOT) for row in result.history if row.step >= 1]
        comparison_rows.append(
            {
                "method": name,
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "estimated_order": estimate_order(errors),
                "linear_rate": estimate_linear_rate(errors),
                "message": result.message,
            }
        )

    write_summary_csv(comparison_rows, f"{output_dir}/problem4_summary.csv")

    return {
        "sample_runs": sample_runs,
        "scan_summaries": {
            "problem4_newton": summarize_scan(scan_newton),
            "problem4_secant": summarize_scan(scan_secant),
        },
    }


if __name__ == "__main__":
    data = run()
    for name, result in data["sample_runs"].items():
        print(f"{name}: converged={result.converged}, root={result.root:.10f}, iterations={result.iterations}")

```

#### B.5 `src/root_finding/equations.py`

```python
"""Equation definitions used in the homework experiments."""

from __future__ import annotations

import math


def cbrt(value: float) -> float:
    """Return the real cube root for positive and negative inputs."""
    if value == 0:
        return 0.0
    return math.copysign(abs(value) ** (1.0 / 3.0), value)


def f1(x: float) -> float:
    """Target function for Problems 1-3."""
    return x**3 + 4.0 * x - 1.0


def df1(x: float) -> float:
    """Derivative of f1."""
    return 3.0 * x**2 + 4.0


def phi1_problem2(x: float) -> float:
    """Fixed-point map x_{n+1} = cbrt(1 - 4 x_n)."""
    return cbrt(1.0 - 4.0 * x)


def phi2_problem2(x: float) -> float:
    """Newton iteration for f1 written as a fixed-point map."""
    return x - f1(x) / df1(x)


def f2(x: float) -> float:
    """Target function for Problem 4."""
    return x**3 - 2.0 * x**2 + x


def df2(x: float) -> float:
    """Derivative of f2."""
    return 3.0 * x**2 - 4.0 * x + 1.0


def phi1_problem4(x: float) -> float:
    """Newton iteration for the multiple-root example."""
    derivative = df2(x)
    if derivative == 0:
        raise ZeroDivisionError("Derivative is zero in the Newton iteration.")
    return x - f2(x) / derivative


```

#### B.6 `src/root_finding/methods.py`

```python
"""Root-finding algorithms implemented without external libraries."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional


@dataclass
class IterationRecord:
    """One row in the iteration history."""

    step: int
    x: float
    fx: Optional[float]
    error: Optional[float]


@dataclass
class MethodResult:
    """Result of one numerical root-finding run."""

    method: str
    converged: bool
    root: float
    iterations: int
    history: list[IterationRecord]
    message: str


def bisection(
    func: Callable[[float], float],
    left: float,
    right: float,
    tolerance: float = 5e-4,
    max_iterations: int = 200,
) -> MethodResult:
    """Classical bisection method."""
    f_left = func(left)
    f_right = func(right)
    history: list[IterationRecord] = []

    if f_left == 0:
        history.append(IterationRecord(0, left, f_left, 0.0))
        return MethodResult("bisection", True, left, 0, history, "Left endpoint is the root.")
    if f_right == 0:
        history.append(IterationRecord(0, right, f_right, 0.0))
        return MethodResult("bisection", True, right, 0, history, "Right endpoint is the root.")
    if f_left * f_right > 0:
        raise ValueError("Bisection requires function values of opposite signs at the endpoints.")

    for step in range(1, max_iterations + 1):
        midpoint = (left + right) / 2.0
        f_mid = func(midpoint)
        error = (right - left) / 2.0
        history.append(IterationRecord(step, midpoint, f_mid, error))

        if error <= tolerance or f_mid == 0:
            return MethodResult("bisection", True, midpoint, step, history, "Converged.")

        if f_left * f_mid < 0:
            right = midpoint
            f_right = f_mid
        else:
            left = midpoint
            f_left = f_mid

    return MethodResult("bisection", False, midpoint, max_iterations, history, "Maximum iterations reached.")


def fixed_point_iteration(
    phi: Callable[[float], float],
    func: Callable[[float], float],
    x0: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
    divergence_limit: float = 1e6,
    method_name: str = "fixed_point",
) -> MethodResult:
    """One-step fixed-point iteration x_{n+1} = phi(x_n)."""
    history = [IterationRecord(0, x0, func(x0), None)]
    current = x0

    for step in range(1, max_iterations + 1):
        try:
            nxt = phi(current)
        except (OverflowError, ZeroDivisionError, ValueError) as exc:
            return MethodResult(method_name, False, current, step - 1, history, f"Iteration failed: {exc}")

        fx = func(nxt)
        error = abs(nxt - current)
        history.append(IterationRecord(step, nxt, fx, error))

        if abs(nxt) > divergence_limit or abs(fx) > divergence_limit:
            return MethodResult(method_name, False, nxt, step, history, "Iteration diverged.")
        if error <= tolerance and abs(fx) <= max(tolerance, 1e-12):
            return MethodResult(method_name, True, nxt, step, history, "Converged.")

        current = nxt

    return MethodResult(method_name, False, current, max_iterations, history, "Maximum iterations reached.")


def secant_method(
    func: Callable[[float], float],
    x0: float,
    x1: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
    divergence_limit: float = 1e6,
    method_name: str = "secant",
) -> MethodResult:
    """Classical secant iteration."""
    f0 = func(x0)
    f1 = func(x1)
    history = [
        IterationRecord(0, x0, f0, None),
        IterationRecord(1, x1, f1, abs(x1 - x0)),
    ]

    previous = x0
    current = x1

    if abs(f1) <= tolerance and abs(x1 - x0) <= tolerance:
        return MethodResult(method_name, True, x1, 1, history, "Converged.")

    for step in range(2, max_iterations + 1):
        denominator = f1 - f0
        if denominator == 0:
            return MethodResult(method_name, False, current, step - 1, history, "Zero denominator in secant update.")

        nxt = current - f1 * (current - previous) / denominator
        fn = func(nxt)
        error = abs(nxt - current)
        history.append(IterationRecord(step, nxt, fn, error))

        if abs(nxt) > divergence_limit or abs(fn) > divergence_limit:
            return MethodResult(method_name, False, nxt, step, history, "Iteration diverged.")
        if error <= tolerance and abs(fn) <= max(tolerance, 1e-12):
            return MethodResult(method_name, True, nxt, step, history, "Converged.")

        previous, current = current, nxt
        f0, f1 = f1, fn

    return MethodResult(method_name, False, current, max_iterations, history, "Maximum iterations reached.")


```

#### B.7 `src/root_finding/analysis.py`

```python
"""Helpers for convergence analysis, tables, and lightweight SVG plots."""

from __future__ import annotations

import csv
import math
import os
from typing import Callable, Iterable

from root_finding.methods import MethodResult


def ensure_directory(path: str) -> None:
    """Create the parent directory when needed."""
    os.makedirs(path, exist_ok=True)


def write_history_csv(result: MethodResult, file_path: str) -> None:
    """Save one iteration history as a CSV file."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["step", "x", "f(x)", "error"])
        for row in result.history:
            writer.writerow([row.step, row.x, row.fx, row.error])


def write_summary_csv(rows: Iterable[dict[str, object]], file_path: str) -> None:
    """Save a list of dictionaries to CSV."""
    rows = list(rows)
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    if not rows:
        raise ValueError("No rows were provided for summary CSV output.")

    headers = list(rows[0].keys())
    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def estimate_order(errors: list[float]) -> float | None:
    """Estimate local convergence order using the last three positive errors."""
    cleaned = [abs(value) for value in errors if value not in (None, 0) and abs(value) < 1]
    if len(cleaned) < 3:
        return None

    e_n2, e_n1, e_n = cleaned[-3], cleaned[-2], cleaned[-1]
    if e_n2 == 0 or e_n1 == 0 or e_n == 0:
        return None
    denominator = math.log(e_n1 / e_n2)
    if denominator == 0:
        return None
    return math.log(e_n / e_n1) / denominator


def estimate_linear_rate(errors: list[float]) -> float | None:
    """Estimate the asymptotic linear rate e_(n+1) / e_n from recent errors."""
    cleaned = [abs(value) for value in errors if value not in (None, 0)]
    if len(cleaned) < 2:
        return None

    rates: list[float] = []
    for previous, current in zip(cleaned[-5:-1], cleaned[-4:]):
        if previous != 0:
            rates.append(current / previous)

    if not rates:
        return None
    return sum(rates) / len(rates)


def scan_single_start_convergence(
    runner: Callable[[float], MethodResult],
    x_min: float,
    x_max: float,
    samples: int,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate convergence for one-start iterations on a uniform grid."""
    if samples < 2:
        raise ValueError("samples must be at least 2.")

    step = (x_max - x_min) / (samples - 1)
    rows: list[dict[str, object]] = []
    for index in range(samples):
        x0 = x_min + index * step
        result = runner(x0)
        hits_target = result.converged and abs(result.root - target_root) <= root_tolerance
        rows.append(
            {
                "x0": x0,
                "converged": int(result.converged),
                "target_root": int(hits_target),
                "iterations": result.iterations,
                "root": result.root,
                "message": result.message,
            }
        )
    return rows


def scan_secant_convergence(
    runner: Callable[[float, float], MethodResult],
    x_min: float,
    x_max: float,
    samples: int,
    offset: float,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate convergence for secant iterations with x1 = x0 + offset."""
    if samples < 2:
        raise ValueError("samples must be at least 2.")

    step = (x_max - x_min) / (samples - 1)
    rows: list[dict[str, object]] = []
    for index in range(samples):
        x0 = x_min + index * step
        x1 = x0 + offset
        result = runner(x0, x1)
        hits_target = result.converged and abs(result.root - target_root) <= root_tolerance
        rows.append(
            {
                "x0": x0,
                "x1": x1,
                "converged": int(result.converged),
                "target_root": int(hits_target),
                "iterations": result.iterations,
                "root": result.root,
                "message": result.message,
            }
        )
    return rows


def summarize_scan(rows: list[dict[str, object]]) -> dict[str, float]:
    """Compute coarse statistics from a convergence scan."""
    total = len(rows)
    converged_rows = [row for row in rows if row["converged"]]
    target_rows = [row for row in rows if row["target_root"]]
    return {
        "total_samples": float(total),
        "converged_samples": float(len(converged_rows)),
        "target_samples": float(len(target_rows)),
        "converged_ratio": len(converged_rows) / total if total else 0.0,
        "target_ratio": len(target_rows) / total if total else 0.0,
    }


def write_convergence_svg(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    x_key: str = "x0",
    width: int = 960,
    height: int = 260,
) -> None:
    """Draw a simple 1D convergence-range plot as SVG."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x_values = [float(row[x_key]) for row in rows]
    x_min = min(x_values)
    x_max = max(x_values)
    plot_left = 70
    plot_right = width - 30
    axis_y = height // 2

    def map_x(value: float) -> float:
        if x_max == x_min:
            return (plot_left + plot_right) / 2
        ratio = (value - x_min) / (x_max - x_min)
        return plot_left + ratio * (plot_right - plot_left)

    points: list[str] = []
    for row in rows:
        value = float(row[x_key])
        color = "#1f77b4" if row["target_root"] else "#d62728" if row["converged"] else "#999999"
        points.append(f'<circle cx="{map_x(value):.2f}" cy="{axis_y}" r="3" fill="{color}" />')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <rect width="100%" height="100%" fill="#ffffff" />
  <text x="{width / 2:.1f}" y="28" text-anchor="middle" font-size="20" font-family="Arial">{title}</text>
  <text x="{width / 2:.1f}" y="52" text-anchor="middle" font-size="12" font-family="Arial" fill="#555555">Blue: converges to target root, red: converges elsewhere, gray: no convergence</text>
  <line x1="{plot_left}" y1="{axis_y}" x2="{plot_right}" y2="{axis_y}" stroke="#333333" stroke-width="2" />
  <text x="{plot_left}" y="{axis_y + 24}" text-anchor="middle" font-size="12" font-family="Arial">{x_min:.2f}</text>
  <text x="{plot_right}" y="{axis_y + 24}" text-anchor="middle" font-size="12" font-family="Arial">{x_max:.2f}</text>
  {"".join(points)}
</svg>
"""

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(svg)


def scan_secant_convergence_2d(
    runner: Callable[[float, float], MethodResult],
    x0_min: float,
    x0_max: float,
    x1_min: float,
    x1_max: float,
    samples_x0: int,
    samples_x1: int,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate secant convergence on a 2D initial-value grid."""
    if samples_x0 < 2 or samples_x1 < 2:
        raise ValueError("samples_x0 and samples_x1 must both be at least 2.")

    step_x0 = (x0_max - x0_min) / (samples_x0 - 1)
    step_x1 = (x1_max - x1_min) / (samples_x1 - 1)
    rows: list[dict[str, object]] = []

    for row_index in range(samples_x1):
        x1 = x1_min + row_index * step_x1
        for col_index in range(samples_x0):
            x0 = x0_min + col_index * step_x0
            result = runner(x0, x1)
            hits_target = result.converged and abs(result.root - target_root) <= root_tolerance
            rows.append(
                {
                    "x0": x0,
                    "x1": x1,
                    "converged": int(result.converged),
                    "target_root": int(hits_target),
                    "iterations": result.iterations,
                    "root": result.root,
                    "message": result.message,
                }
            )
    return rows


def write_convergence_svg_2d(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    width: int = 760,
    height: int = 760,
) -> None:
    """Draw a 2D convergence map for secant initial pairs."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x0_values = sorted({float(row["x0"]) for row in rows})
    x1_values = sorted({float(row["x1"]) for row in rows})
    x0_min, x0_max = min(x0_values), max(x0_values)
    x1_min, x1_max = min(x1_values), max(x1_values)

    plot_left = 90
    plot_top = 80
    plot_width = width - 150
    plot_height = height - 150
    cell_width = plot_width / len(x0_values)
    cell_height = plot_height / len(x1_values)

    def map_x0(value: float) -> float:
        index = x0_values.index(value)
        return plot_left + index * cell_width

    def map_x1(value: float) -> float:
        index = x1_values.index(value)
        return plot_top + (len(x1_values) - 1 - index) * cell_height

    rects: list[str] = []
    for row in rows:
        x0 = float(row["x0"])
        x1 = float(row["x1"])
        color = "#1f77b4" if row["target_root"] else "#d62728" if row["converged"] else "#bdbdbd"
        rects.append(
            f'<rect x="{map_x0(x0):.2f}" y="{map_x1(x1):.2f}" '
            f'width="{cell_width + 0.15:.2f}" height="{cell_height + 0.15:.2f}" '
            f'fill="{color}" stroke="none" />'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <rect width="100%" height="100%" fill="#ffffff" />
  <text x="{width / 2:.1f}" y="30" text-anchor="middle" font-size="22" font-family="Arial">{title}</text>
  <text x="{width / 2:.1f}" y="54" text-anchor="middle" font-size="12" font-family="Arial" fill="#555555">Blue: converges to target root, red: converges elsewhere, gray: no convergence</text>
  <rect x="{plot_left}" y="{plot_top}" width="{plot_width}" height="{plot_height}" fill="none" stroke="#333333" stroke-width="1.5" />
  {"".join(rects)}
  <text x="{plot_left}" y="{plot_top + plot_height + 28}" text-anchor="middle" font-size="12" font-family="Arial">{x0_min:.2f}</text>
  <text x="{plot_left + plot_width}" y="{plot_top + plot_height + 28}" text-anchor="middle" font-size="12" font-family="Arial">{x0_max:.2f}</text>
  <text x="{plot_left - 18}" y="{plot_top + plot_height}" text-anchor="end" font-size="12" font-family="Arial">{x1_min:.2f}</text>
  <text x="{plot_left - 18}" y="{plot_top + 4}" text-anchor="end" font-size="12" font-family="Arial">{x1_max:.2f}</text>
  <text x="{plot_left + plot_width / 2:.1f}" y="{height - 22}" text-anchor="middle" font-size="14" font-family="Arial">Initial value x0</text>
  <text x="24" y="{plot_top + plot_height / 2:.1f}" text-anchor="middle" font-size="14" font-family="Arial" transform="rotate(-90 24,{plot_top + plot_height / 2:.1f})">Initial value x1</text>
</svg>
"""

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(svg)


def write_convergence_matplotlib_2d(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    dpi: int = 220,
) -> None:
    """Draw a 2D convergence map with matplotlib using nearest-neighbor pixels."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap

    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x0_values = sorted({float(row["x0"]) for row in rows})
    x1_values = sorted({float(row["x1"]) for row in rows})
    x0_index = {value: idx for idx, value in enumerate(x0_values)}
    x1_index = {value: idx for idx, value in enumerate(x1_values)}

    grid = [[0 for _ in x0_values] for _ in x1_values]
    for row in rows:
        x0 = float(row["x0"])
        x1 = float(row["x1"])
        # 0 gray: no convergence, 1 red: converges elsewhere, 2 blue: target root
        category = 2 if row["target_root"] else 1 if row["converged"] else 0
        grid[x1_index[x1]][x0_index[x0]] = category

    # origin="lower" expects y increasing upward, so grid order matches sorted x1_values
    cmap = ListedColormap(["#bdbdbd", "#d62728", "#1f77b4"])

    fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=dpi)
    ax.imshow(
        grid,
        origin="lower",
        interpolation="nearest",
        cmap=cmap,
        extent=[x0_values[0], x0_values[-1], x1_values[0], x1_values[-1]],
        aspect="equal",
    )
    ax.set_title(title)
    ax.set_xlabel("Initial value x0")
    ax.set_ylabel("Initial value x1")
    ax.set_xticks([x0_values[0], x0_values[-1]])
    ax.set_yticks([x1_values[0], x1_values[-1]])
    ax.set_facecolor("white")
    fig.tight_layout()
    fig.savefig(file_path, bbox_inches="tight")
    plt.close(fig)

```
