# UofT ACT247 / ACT348 Life Contingencies Study Helper (Beginner-Friendly Edition)

[![CI](https://github.com/TurkeyKai/uoft-act247-life-contingencies-helper/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/uoft-act247-life-contingencies-helper/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-orange.svg)](LICENSE)

> **Beginner-Friendly Guide (English + 中文详解)**  
> Built for students starting **University of Toronto ACT247 / ACT348 (Life Contingencies)** and **SOA FAM-L / ALTAM**.  
> 专为刚入门多伦多大学 **ACT247 / ACT348（寿险精算 / 生命或有事件）** 的同学打造的零基础分步讲解与代码验算工具。
>
> 📖 **Full Step-by-Step Worked Examples & Exam Walkthrough | 完整手把手分步解题手册**: [docs/STEP_BY_STEP_GUIDE.md](docs/STEP_BY_STEP_GUIDE.md)

---

## 1. What Is Life Contingencies? | 寿险精算到底在学什么？

In ACT240 (Financial Mathematics), cash flows happen with **100% certainty**. In **Life Contingencies (ACT247 / ACT348)**, cash flows depend on **whether a person aged $x$ is alive or has died** — so we combine **Time Value of Money** ($v^t$) with **Survival / Mortality Probabilities** (${}_t p_x, {}_t q_x$)!  
在金融数学中，现金流是确定发生的；而**寿险精算（Life Contingencies）**把“货币时间价值”和“人的生存/死亡概率”结合起来：
- **Life Insurance (人寿保险 $A_x$)**: Pays \$1 **when the policyholder dies**.
- **Life Annuity (生存年金 $\ddot{a}_x$)**: Pays \$1 each year **as long as the policyholder stays alive**.
- **Net Premium Reserve (净保费准备金 ${}_t V_x$)**: How much money the insurer must set aside at year $t$ so future premiums + reserves can cover future death benefits.

---

## 2. Step-by-Step Quick Start | 零基础运行步骤

1. **Step 1 — Offline Browser Calculator (浏览器离线计算器)**:  
   Open `docs/index.html` in any browser to compare **UDD vs. Constant Force** fractional-age death probabilities interactively.  
   直接双击打开 `docs/index.html`，对比 UDD 与常死亡力（Constant Force）在分数年龄下的死亡概率差异。
2. **Step 2 — Run the Python CLI (命令行一键验算)**:  
   ```bash
   PYTHONPATH=src python3 -m act247_helper --age 40 --partner-age 38 --rate 0.05
   ```
   This computes $A_x, \ddot{a}_x, P_x$, 10-year reserves (both Prospective & Recursive), and Joint-Life / Last-Survivor values for ages $(40, 38)$ at $i = 5\%$.
3. **Step 3 — Run Unit Tests (运行单元测试验证恒等式)**:
   ```bash
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

---

## 3. Core Concepts & Step-by-Step Worked Examples | 核心概念与分步推导

### Concept 1: Survival Table & Commutation Functions (生命表与换算函数)
We model mortality using the **Gompertz-Makeham law** ($\mu_x = A + B c^x$), where $A$ represents accident mortality and $B c^x$ represents aging mortality:
- ${}_t p_x = \exp\left(-\int_0^t \mu_{x+s}\,ds\right)$: Probability a life aged $x$ survives $t$ more years.
- $q_x = 1 - p_x$: Probability a life aged $x$ dies within 1 year.
- **Commutation Shortcuts (换算函数捷径)**:
  - $D_x = l_x v^x$, $N_x = \sum_{k=x}^{\omega} D_k$ $\implies \ddot{a}_x = \frac{N_x}{D_x}$
  - $C_x = d_x v^{x+1}$, $M_x = \sum_{k=x}^{\omega} C_k$ $\implies A_x = \frac{M_x}{D_x}$

> **中文直观理解**：换算函数 $D_x, N_x, M_x$ 本质上就是把“活到某岁的人数 $\times$ 折现因子”提前算好存成表，考试和编程时做个除法就能秒出 $A_x$ 和 $\ddot{a}_x$！

---

### Concept 2: Fractional Age Assumptions — UDD vs. Constant Force (分数年龄假设)
Life tables only give integer-age mortality $q_x$. What if we need the probability of dying within half a year (${}_{0.5} q_x$)?
- **UDD (Uniform Distribution of Deaths / 死亡均匀分布)**: Deaths occur uniformly across the year:
  $${}_s q_x = s \cdot q_x \quad (0 \le s \le 1)$$
- **Constant Force (CF / 常死亡力)**: Force of mortality $\mu$ is constant over $[x, x+1]$:
  $${}_s q_x = 1 - (1 - q_x)^s$$

**Worked Example (分步例题)**: Given $q_x = 0.10$ and $s = 0.5$:
- **Step 1 (UDD)**: ${}_{0.5} q_x = 0.5 \times 0.10 = 0.050000$.
- **Step 2 (CF)**: ${}_{0.5} q_x = 1 - (0.90)^{0.5} = 0.051317$.
- **Takeaway (考试必背结论)**: For $0 < s < 1$, **CF always gives a slightly higher death probability than UDD** (${}_s q_x^{\text{CF}} > {}_s q_x^{\text{UDD}}$).

---

### Concept 3: Net Premium Reserves — Prospective vs. Recursive (准备金的两种算法)
For a whole-life policy issued at age $x = 40$ with annual net level premium $P_{40} = A_{40} / \ddot{a}_{40}$:
- **Method 1 — Prospective Formula (未来法)**: *"PV of future benefits minus PV of future premiums"*
  $${}_t V_x = A_{x+t} - P_x \cdot \ddot{a}_{x+t}$$
- **Method 2 — Fackler / Thiele Recursion (递推法)**: *"Start at ${}_0 V_x = 0$; each year add premium, earn interest $(1+i)$, pay death claim $q_{x+k}$, and divide among survivors $p_{x+k}$"*
  $${}_{k+1} V_x = \frac{({}_k V_x + P_x)(1 + i) - q_{x+k}}{p_{x+k}}$$

**Verification (代码验证)**: Both methods produce the **exact same reserve** to 9 decimal places (`0.077649` at $t = 10$ for age 40, $i = 5\%$).

---

### Concept 4: Joint-Life vs. Last-Survivor (联合生命 vs 最后生存者)
For two independent lives aged $(x, y)$:
- **Joint-Life ($A_{xy}$ / 联合生命)**: Pays \$1 upon the **first death**.
- **Last-Survivor ($A_{\overline{xy}}$ / 最后生存者)**: Pays \$1 upon the **second (last) death**.
- **Golden Identity (必考恒等式)**:
  $$A_{xy} + A_{\overline{xy}} = A_x + A_y$$
  > **中文直觉**：两个独立的人总会先后去世，所以“第一次去世赔付 + 第二次去世赔付”一定等于“各自单独买一份寿险的赔付之和”！

---

## 4. Python API Walkthrough | Python 代码调用示例

```python
from act247_helper import (
    LifeContingencyTable,
    fractional_death_prob_udd,
    fractional_death_prob_cf,
    joint_life_whole_life,
    last_survivor_whole_life,
)

# Step 1: Create life table at 5% interest (创建 5% 利率生命表)
tbl = LifeContingencyTable(interest_rate=0.05)

# Step 2: Check single-life insurance, annuity & net premium (单生命保险、年金与净保费)
print(f"A_40 = {tbl.A_x(40):.6f}, a_ddot_40 = {tbl.a_ddot_x(40):.5f}, P_40 = {tbl.P_x(40):.6f}")

# Step 3: Verify Prospective Reserve == Recursive Reserve (验证未来法与递推法准备金相等)
v10_prosp = tbl.net_premium_reserve_prospective(issue_age=40, t=10)
v10_recur = tbl.net_premium_reserve_recursive(issue_age=40, t=10)
print(f"10Y Reserve: Prospective={v10_prosp:.6f}, Recursive={v10_recur:.6f}")

# Step 4: Joint-life & last-survivor valuation (联合生命与最后生存者)
print(f"A_40:38 = {joint_life_whole_life(tbl, 40, 38):.6f}, Last-Survivor = {last_survivor_whole_life(tbl, 40, 38):.6f}")
```

---

## 5. Common Beginner Pitfalls | 新手常见易错点
1. **Confusing $A_x$ and $\ddot{a}_x$ Timing**: Whole-life insurance $A_x$ pays at the **end** of the year of death ($v^{k+1}$), while life annuity-due $\ddot{a}_x$ pays at the **start** of each year ($v^k$). Always verify $A_x = 1 - d \cdot \ddot{a}_x$!
2. **Forgetting $p_{x+k}$ in Reserve Recursion**: When rolling a reserve forward by 1 year, you MUST divide by $p_{x+k}$ because the reserve only belongs to policyholders who **survived** the year (survivorship benefit / 生存红利).
