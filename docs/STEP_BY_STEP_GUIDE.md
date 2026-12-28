# ACT247 / ACT348 Life Contingencies — Step-by-Step Worked Examples & Study Walkthrough
# 多伦多大学 ACT247 / ACT348 寿险精算手把手分步解题与复习手册

> **How to Use This Guide | 使用方法**  
> Master the 5 core problem archetypes of UofT **ACT247 / ACT348** and **SOA FAM-L / ALTAM**. Every walkthrough separates **Step 1 (Probabilistic Setup)**, **Step 2 (Actuarial Formula)**, **Step 3 (Numerical Calculation)**, and **Step 4 (Python Verification)**.  
> 涵盖多伦多大学 ACT247/ACT348 与 SOA FAM-L 最核心的 5 类大题，每道题均拆解为“概率建模 → 精算公式 → 数值计算 → Python 验算”四步。

---

## Walkthrough 1: Survival Probabilities & Force of Mortality (生存概率与死亡力)

**Problem**: Under a Gompertz-Makeham mortality law $\mu_x = A + B c^x$, how do you compute the 10-year survival probability ${}_{10}p_{40}$ and deferred death probability ${}_{5|5}q_{40}$?
- **Step 1 — Understand the deferred notation (${}_{u|t}q_x$ 递延死亡概率)**:  
  ${}_{5|5}q_{40}$ means *"alive at 40, survives 5 years to age 45, AND THEN dies between age 45 and 50"*.
- **Step 2 — Express using survival probabilities (全部统一转成生存概率 $p$)**:
  $${}_{5|5}q_{40} = {}_{5}p_{40} - {}_{10}p_{40} = {}_{5}p_{40} \cdot {}_{5}q_{45}$$
- **Step 3 — Integral formula from $\mu_x$**:
  $${}_t p_x = \exp\!\left(-\int_0^t \mu_{x+s}\,ds\right) = \exp\!\left(-At - \frac{B c^x(c^t - 1)}{\ln c}\right)$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act247_helper import LifeContingencyTable; t=LifeContingencyTable(0.05); print('5p40:', round(t.t_p_x(40,5),6), '5|5q40:', round(t.t_p_x(40,5)-t.t_p_x(40,10),6))"
  ```

---

## Walkthrough 2: Fractional Ages — UDD vs. Constant Force (分数年龄双假设对比)

**Problem**: Given integer-age mortality $q_{60} = 0.08$, calculate the probability that a life aged $60.25$ dies before reaching age $60.75$ (i.e., ${}_{0.5}q_{60.25}$) under both **UDD** and **Constant Force (CF)**.
- **Step 1 — Write conditional survival from $60.25$ to $60.75$**:
  $${}_{0.5}p_{60.25} = \frac{{}_{0.75}p_{60}}{{}_{0.25}p_{60}} \implies {}_{0.5}q_{60.25} = 1 - \frac{{}_{0.75}p_{60}}{{}_{0.25}p_{60}}$$
- **Step 2 — Under UDD (${}_s p_x = 1 - s q_x$)**:
  $${}_{0.5}q_{60.25}^{\text{UDD}} = \frac{0.5 \cdot q_{60}}{1 - 0.25 \cdot q_{60}} = \frac{0.04}{1 - 0.02} = 0.040816$$
  *(Notice UDD makes the force of mortality **increase** within the year, so dying later in the year has higher hazard!)*
- **Step 3 — Under Constant Force (${}_s p_x = (p_x)^s$)**:
  $${}_{0.5}q_{60.25}^{\text{CF}} = 1 - (1 - 0.08)^{0.5} = 0.040834$$
  *(Under CF, the starting fractional offset $0.25$ cancels completely because hazard is flat all year!)*
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act247_helper import fractional_death_prob_udd, fractional_death_prob_cf; print('UDD 0.5q:', fractional_death_prob_udd(0.08,0.5), 'CF 0.5q:', round(fractional_death_prob_cf(0.08,0.5),6))"
  ```

---

## Walkthrough 3: Equivalence Principle & Net Level Premium $P_x$ (收支平衡原则求净保费)

**Problem**: A 40-year-old purchases a whole-life policy paying $\$100,000$ at the end of the year of death, funded by level annual premiums at the beginning of each year while alive ($i = 5\%$). Find the annual net level premium.
- **Step 1 — State the Equivalence Principle (收支平衡原则)**:
  $$\mathbb{E}[\text{PV of Future Benefits}] = \mathbb{E}[\text{PV of Future Premiums}] \implies 100{,}000 \cdot A_{40} = \pi \cdot \ddot{a}_{40}$$
- **Step 2 — Apply the Golden Identity $A_x = 1 - d\ddot{a}_x$ (用恒等式快速化简)**:
  $$P_{40} = \frac{A_{40}}{\ddot{a}_{40}} = \frac{1}{\ddot{a}_{40}} - d \quad \text{where } d = \frac{0.05}{1.05} = 0.047619$$
- **Step 3 — Multiply by face amount $\$100,000$**:
  $$\pi = 100{,}000 \cdot P_{40}$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act247_helper import LifeContingencyTable; t=LifeContingencyTable(0.05); print('Annual Net Premium ($):', round(100000*t.P_x(40), 2))"
  ```

---

## Walkthrough 4: Prospective vs. Recursive Reserve (${}_t V_x$ 责任准备金双法验证)

**Problem**: For the policy in Walkthrough 3, compute the 10th-year net premium reserve ${}_{10}V_{40}$ (per $\$1$ face) via both the Prospective formula and Fackler/Thiele recursion.
- **Step 1 — Prospective Method (未来法：未来给付现值 − 未来保费现值)**:
  $${}_{10}V_{40} = A_{50} - P_{40} \cdot \ddot{a}_{50} = 1 - \frac{\ddot{a}_{50}}{\ddot{a}_{40}}$$
- **Step 2 — Recursive Method (递推法：逐年滚存利息、扣除死亡赔付、分摊给生存者)**:
  Starting from ${}_0 V_{40} = 0$, iterate for $k = 0, 1, \dots, 9$:
  $${}_{k+1}V_{40} = \frac{({}_k V_{40} + P_{40})(1 + i) - q_{40+k}}{p_{40+k}}$$
- **Step 3 — Why they MUST match**: Any mismatch between Prospective and Recursive reserves immediately reveals a bug in either $P_x$ or the survival factor $p_{x+k}$!
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act247_helper import LifeContingencyTable; t=LifeContingencyTable(0.05); print('Prosp:', round(t.net_premium_reserve_prospective(40,10),6), 'Recur:', round(t.net_premium_reserve_recursive(40,10),6))"
  ```

---

## Walkthrough 5: Joint-Life & Last-Survivor Valuation (联合生命与最后生存者)

**Problem**: For two independent lives aged $(40, 38)$ at $i = 5\%$, explain why $A_{40:38} > A_{\overline{40:38}}$ and verify the symmetry law.
- **Step 1 — Intuition (直觉对比)**: The **first death** always occurs **earlier** than (or equal to) the **second death**. An earlier $\$1$ payout is discounted less, so **$A_{xy} > A_{\overline{xy}}$** always!
- **Step 2 — Exact Survival Functions**:
  $${}_t p_{xy} = {}_t p_x \cdot {}_t p_y, \qquad {}_t p_{\overline{xy}} = {}_t p_x + {}_t p_y - {}_t p_{xy}$$
- **Step 3 — Golden Exam Identity (必考恒等式)**:
  $$A_{xy} + A_{\overline{xy}} = A_x + A_y \qquad \text{and} \qquad \ddot{a}_{xy} + \ddot{a}_{\overline{xy}} = \ddot{a}_x + \ddot{a}_y$$
- **Step 4 — Verify in Python**:
  ```bash
  PYTHONPATH=src python3 -c "from act247_helper import LifeContingencyTable, joint_life_whole_life, last_survivor_whole_life; t=LifeContingencyTable(0.05); print('A_xy:', round(joint_life_whole_life(t,40,38),6), 'A_bar:', round(last_survivor_whole_life(t,40,38),6))"
  ```
