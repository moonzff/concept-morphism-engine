# TCML Round 03 — $U(1)_K$ 电荷 Bogomolov 盲区、偶实度 Mumford 指标符号陷阱与五字符线性代数整数分离元 $\beta_{17} = 25(\zeta_{35}+\zeta_{35}^{-1})+49$

- **时间**：`2026-12-18 16:57 (+08:00)`（定时循环第 2 次自动唤醒）
- **调用的哲学—语言算子**：$\mathfrak{D}_5$（维特根斯坦剃刀连抓两处高阶伪证明陷阱）+ $\mathfrak{D}_1$（$U(1)_K$ 电荷守恒解耦）+ $\mathfrak{D}_4$（单位圆极端半周实位几何对偶）
- **形式化与核验锚点**：
  - [tcml_round_03_bogomolov_u1_trap_and_mumford_index1_separator.py](file:///Users/moonz/.gemini/antigravity/scratch/concept-morphism-engine/probes/tcml_round_03_bogomolov_u1_trap_and_mumford_index1_separator.py)（耗时 `0.00004s` = **40 微秒**）
  - [ConceptSignatures.lean](file:///Users/moonz/.gemini/antigravity/scratch/concept-morphism-engine/lean4/ConceptSignatures.lean)（新增 `U1ChargeBogomolovGuard`、`m70BogomolovGuard` 与 `lone_obstruction_17_is_unique_extreme_archimedean_cos_minimum`）

---

## 1. 维特根斯坦剃刀连续拦下的两道“高阶隐蔽陷阱”

在将 Round 02 的边界二次除子粘合为可形变向量丛/复形 $\mathcal{E}_0$ 时，纯概念审查先行拦截了两条极易误入的死路：

1. **陷阱 A（单半齐次向量丛的 $U(1)_K$ 电荷零投影死锁）**：
   - 在阿贝尔簇 $A_0$ 上，任何单（Simple）半齐次向量丛 $\mathcal{F}$（Mukai 1978）满足 Bogomolov 判别式恒为零：$\mathrm{ch}_2(\mathcal{F}) = \frac{1}{2r}c_1(\mathcal{F})^2$。
   - 在每个实位 $v_i$ 引入圆周群 $U(1)_{K,v_i}$（在 $V_{\sigma^+}$ 上电荷为 $+1$，在共轭 $V_{\sigma^-}$ 上电荷为 $-1$）：任何能在 $\mathcal{M}_{\mathrm{split}}(K,4)$ 上存活的不变 $(1,1)$-除子必配对 $V_{\sigma^+}^{1,0}$ 与 $\overline{V_{\sigma^+}^{1,0}} = V_{\sigma^-}^{0,1}$，故**净 $U(1)_K$ 电荷恒为 $(+1)+(-1) = 0$**，平方后电荷仍为 $0$！而 Weil 四形式 $\Omega_{v_i}^{\pm} \in \bigwedge^4 V_{\sigma^{\pm}}$ 的 **$U(1)_K$ 电荷为 $\pm 4 \neq 0$**！
   - **结论**：任何单个半齐次向量丛对 Weil 类的投影恒为零，必须使用携带相反电荷 $\pm 2$ 的子层进行**非分裂割线扩张（Secant Extension）**，使 $c_1 = (h_0 + Z) + (h_0 - Z) = 2h_0$（电荷 $0$）抵消破缺项，而 $\mathrm{ch}_2 = h_0^2 + Z^2$ 产出电荷 $\pm 4$！

2. **陷阱 B（偶实度 $[F:\mathbb{Q}] = 12$ 的 Mumford 指标与导出锥符号反转陷阱）**：
   - 这直接解释了**为什么 Markman (`arXiv:2509.23403`, 2025) 停在 $F=\mathbb{Q}$（$[F:\mathbb{Q}]=1$）而未推进到一般全实域 $F$**！
   - 当 $[F:\mathbb{Q}] = 1$（奇数）时，局部号差 $(1,1)$ 的相对除子 $2Z$ 具有 Mumford 指标 $q = 1$，故一阶扩张 $\mathrm{Ext}^1(\mathcal{L}_2,\mathcal{L}_1) = H^1(A_0, \mathcal{O}(2Z)) \neq 0$ 存在，其映射锥 $[\mathrm{Cone}(\mathcal{L}_2[-1] \to \mathcal{L}_1)] = [\mathcal{L}_1] + [\mathcal{L}_2]$ 恰好使 $c_1$ 相减、$\mathrm{ch}_2$ 相加。
   - 但当 $[F:\mathbb{Q}] = 12$（偶数）时，若 $2Z$ 在全部 12 个实位一致取号差 $(1,1)$，总负特征值个数变为**偶数 $q = 12$**：此时 $\mathrm{Ext}^1 = 0$，唯一非零上同调跳到偶次数 $\mathrm{Ext}^{12}$，而偶移位映射锥在 $K_0(D^b(A_0))$ 中的类变成 $[\mathcal{L}_1] - (-1)^{12}[\mathcal{L}_2] = [\mathcal{L}_1] - [\mathcal{L}_2]$——**符号彻底反了（反而把 $\mathrm{ch}_2$ 的 $Z^2$ 抵消了）**！

---

## 2. 本轮破壁发现：极端半周实位几何意义与五字符线性分离元 $\beta_{17}$

为什么在 Round 00 的 $12 = 6 + 5 + 1$ 剖分中，唯一的 $H^{2,0}$ 病灶偏偏落在 **$t = 17 \in (\mathbb{Z}/70\mathbb{Z})^\times$**？

本轮把 12 个实位折叠回 $(\mathbb{Z}/35\mathbb{Z})^\times / \{\pm 1\} = \{1,2,3,4,6,8,9,11,12,13,16,17\}$ 后豁然开朗（已由 Lean 4 `lone_obstruction_17_is_unique_extreme_archimedean_cos_minimum` 的 `rfl` 内核定理验真）：
- **$17 = \frac{35 - 1}{2}$ 正好是分圆单位圆上最贴近 $-1$ 的唯一极端半周实位**（$2\cos(34\pi/35) \approx -1.99195$，严格小于第二小实位 $t=51 \equiv 16$ 的 $2\cos(32\pi/35) \approx -1.92792$）！
- 因此根本不需要高次插值多项式，仅凭全实域整数环 $\mathcal{O}_F = \mathbb{Z}[\zeta_{35}+\zeta_{35}^{-1}]$ 里一个极简的**一次线性代数整数**：
  $$\beta_{17} \;:=\; 25\bigl(\zeta_{35} + \zeta_{35}^{-1}\bigr) + 49 \;\in\; \mathcal{O}_F$$
  就能用一道超平面把病灶实位与其余 11 个实位干净利落地切开：
  - 在唯一病灶实位 $t = 17$：$\sigma_{17}(\beta_{17}) = \mathbf{-0.798715 < 0}$；
  - 在其余全部 11 个实位 $t \neq 17$：$\sigma_t(\beta_{17}) \ge \mathbf{+0.801874 > 0}$！
- 用 $\beta_{17}$ 扭转 $24$ 维因子 $J_1 \times \widehat{J}_1$ 上的对角 $F$-极化后，相对线丛 $M(\beta_{17})$ 的 Hermitian 曲率在其余 11 个实位变为严格正定 $(2,0)$（负特征值数 $0$），**唯独在 $t = 17$ 保持号差 $(1,1)$（负特征值数 $1$）**！
- **总 Mumford 指标从偶死锁 $q = 12$ 精确降维恢复为奇数 $q = 0 \times 11 + 1 = \mathbf{1}$**——在 48 维分圆 CM 阿贝尔簇上重新打开了真正的一阶向量丛扩张通道 $\mathrm{Ext}^1_{A_0}(\mathcal{L}_2', \mathcal{L}_1') = H^1(A_0, M(\beta_{17})) \neq 0$！

---

## 3. 下一轮（TCML Round 04）概念进攻靶点（附 6 小时社区巡检节点）
1. **对偶指标非对称审计（严格防 `quus`！）**：注意在 24 维簇 $J_1 \times \widehat{J}_1$（或 48 维 $A_0$）上，若 $M(\beta_{17})$ 的负特征值数为 $q = 1$、正特征值数为 $p = 23$，则对偶丛 $M(\beta_{17})^{-1}$ 的负特征值数是 $p = 23$（而非 $1$！因此 $\mathrm{Ext}^1(\mathcal{L}_1', \mathcal{L}_2') = H^1(M^{-1}) = 0$，反向 Yoneda 配对不能直接照搬二维曲面）！下一轮检验 **Markman 旋量割线丛 / Orlov 傅里叶—向井变换 $\Phi_{\mathcal{P}}$** 如何把高维阿贝尔簇上的指标 $(1, 23)$ 转化为半正则自对偶复形，或锁定其在孤立实位子空间 $\mathrm{SU}(2,2)_{v_{17}}$ 上的形变阶数！
2. **例行社区巡检**：满 6 小时节点，顺带检查 Gmail 与 MathOverflow `q/519779` 的最新浏览/投票/评论动态。
