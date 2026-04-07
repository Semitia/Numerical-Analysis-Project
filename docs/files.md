# 文件说明

## 目录结构

### `src/`

1. `root_finding/equations.py`
   定义题目中的两个方程、导数以及不动点迭代函数。
2. `root_finding/methods.py`
   实现二分法、不动点迭代、割线法和统一结果数据结构。
3. `root_finding/analysis.py`
   提供 CSV 导出、收敛域扫描、收敛阶/线性收敛因子估计、SVG 作图。
4. `problem1_bisection.py`
   问题一实验入口。
5. `problem2_iterations.py`
   问题二实验入口，包含三种迭代法的收敛域分析。
6. `problem3_compare.py`
   问题三比较脚本，汇总问题一和问题二的结果。
7. `problem4_multiple_root.py`
   问题四实验入口，分析重根情形下的收敛性与速度。
8. `run_all.py`
   一次性执行全部实验的总入口。

### `docs/`

1. `homework.md`
   原始作业题目。
2. `report.md`
   实验报告正文。
3. `files.md`
   本文件，说明各目录和脚本的作用。
4. `worklog.md`
   工作留痕，记录任务分解、实现和验证过程。
5. `Todo.md`
   当前项目任务完成情况与验证记录。

### `outputs/`

1. `problem1_bisection_history.csv`
   问题一二分法的每步迭代记录。
2. `phi1_fixed_point_history.csv`
   问题二方法 1 的迭代历史。
3. `phi2_newton_history.csv`
   问题二方法 2 的迭代历史。
4. `phi3_secant_history.csv`
   问题二方法 3 的迭代历史。
5. `problem2_phi1_scan.csv/.svg`
   问题二方法 1 的初值扫描数据和收敛范围图。
6. `problem2_phi2_scan.csv/.svg`
   问题二方法 2 的初值扫描数据和收敛范围图。
7. `problem2_phi3_scan.csv/.svg`
   问题二方法 3 的初值扫描数据和收敛范围图。
8. `problem2_single_run_summary.csv`
   问题二代表性初值的结果汇总。
9. `problem3_comparison.csv`
   问题三的综合比较表。
10. `problem4_newton_history.csv`
    问题四牛顿法的迭代历史。
11. `problem4_secant_history.csv`
    问题四割线法的迭代历史。
12. `problem4_newton_scan.csv/.svg`
    问题四牛顿法收敛域数据和图。
13. `problem4_secant_scan.csv/.svg`
    问题四割线法收敛域数据和图。
14. `problem4_summary.csv`
    问题四收敛速度对比汇总。

## 运行方法

在项目根目录执行：

```powershell
$env:PYTHONIOENCODING='utf-8'
$env:CONDA_NO_PLUGINS='true'
conda run --no-capture-output -n csm python src\run_all.py
```

执行后会自动更新 `outputs/` 目录中的结果文件。
