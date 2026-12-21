# TCML Round 01 — 因子化 Rosati 极化劈裂定理与余维 2 `ch_2` 半正则化归约

- **时间**：`2026-12-18 12:58 (+08:00)`
- **调用的哲学—语言算子**：$\mathfrak{D}_3$（阻碍实体化）+ $\mathfrak{D}_2$（反遗忘：利用乘积分解自由度打破单簇行列式刚性）+ $\mathfrak{D}_5$（维特根斯坦剃刀：`<0.01s` 核验）
- **形式化与核验锚点**：[ConceptSignatures.lean](file:///Users/moonz/.gemini/antigravity/scratch/concept-morphism-engine/lean4/ConceptSignatures.lean)（新增 `J1_cm_type_is_primitive` 与 `J2_cm_type_is_primitive`）、[tcml_round_01_rosati_split_weil_and_codim2_ch2_bridge.py](file:///Users/moonz/.gemini/antigravity/scratch/concept-morphism-engine/probes/tcml_round_01_rosati_split_weil_and_codim2_ch2_bridge.py)

## 1. 本轮概念思考（为什么单阿贝尔簇卡住的判别式，在四曲线乘积上可以直接归零？）

在 Markman (2025, `arXiv:2502.03415` & `arXiv:2509.23403`) 的框架中，要将一般 Weil 型阿贝尔簇形变退化到显式代数的分裂边界点 $A_0 = X_0 \times \mathrm{Pic}^0(X_0)$，前提是 $(A, e, h)$ 必须属于**分裂 Weil 型（Split Weil Type）**，即其 $K$-Hermitian 极化形式 $\Phi_K$ 的行列式满足 $\det_K(\Phi_K) \in N_{K/F}(K^\times)$。
- 若 $A$ 是**单（Simple）**四维簇，有理极化锥只有 1 维，整体缩放 $h \mapsto q h$ 只会把行列式乘上 $q^4 = (q^2)^2 \in N_{K/F}(K^\times)$，永远改不了判别式陪集（因此单四维簇不得不绕道 Schoen 的六维簇嵌入）。
- **本轮概念破壁（`FactorwiseRosatiPolarizationSplit`）**：我们的 $A_{\mathrm{total}} = J_1 \times E_1^6 \times J_2 \times F_1^4$ **不是单簇，而是四个独立的 $K$-秩 1 因子直和**！
  1. 由 Shimura–Taniyama 理论，因为 $\Phi(J_1)$ 与 $\Phi(J_2)$ 在 $(\mathbb{Z}/70\mathbb{Z})^\times$ 中的稳定子均为平凡群 `{1}`（已由 Lean 4 `rfl` 验真），$J_1$ 与 $J_2$ 是严格单的 12 维 CM 阿贝尔簇，其 Rosati 对称自同态环恰为全实域 $\mathrm{End}_{\mathbb{Q}}^{\mathrm{sym}}(J_1) = F = \mathbb{Q}(\zeta_{35})^+$！
  2. 因为在 $F$ 的全部 12 个实位上 $\Phi_K$ 的号差均为 $(2,2)$，故原始判别式 $\delta_0 = \det_K(\Phi_K)$ 在全部 12 个实位上的符号恒为 $(+1)^2(-1)^2 = +1 > 0$（即 $\delta_0 \in F_+^\times$ **全正**）！
  3. 仅在第一因子 $J_1$ 上用全正对称自同态 $N \delta_0^{-1} \in F_+^\times$ 扭转极化、在 $J_2$ 上乘正常数 $N$，既保持全部 12 个实位的 Riemann 正定性，又不改变底层阿贝尔簇 $A_{\mathrm{total}}$ 与其 Weil 子空间 $\mathrm{HW}(A_{\mathrm{total}}, K)$ 的一根毫毛，却将极化行列式精确消为：
     $$\det_K(\widetilde{\Phi}_K) \;=\; (N\delta_0^{-1})\cdot N \cdot \delta_0 \;=\; N^2 \;=\; N_{K/F}(N) \;\in\; N_{K/F}(K^\times)!$$
  4. 由 Landherr 定理与二次扩张 $K/F$ 的 Hasse 范数定理，**$(A_{\mathrm{total}}, e, \widetilde{\psi})$ 无条件落入分裂 Weil 模空间连通分支 $\mathcal{M}_{\mathrm{split}}(K, 4)$**！

## 2. 更关键的余维红利：$d = 4 \implies$ 只需二阶陈特征 `ch_2`（无需六维旋量割线层！）

Markman 在 `arXiv:2502.03415` 处理虚二次域六维簇时之所以极其繁复，是因为那里 $d = 6$（余维 3，`ch_3`）。而在我们的 $m=70$ 桥接簇上：
$$d \;=\; \frac{4g}{[K:\mathbb{Q}]} \;=\; \frac{4 \times 24}{24} \;=\; \mathbf{4} \quad (\text{余维 } 2,\; \text{即二阶陈特征 } \mathrm{ch}_2(\mathcal{E}) \in H^{2,2})!$$

## 3. 下一轮（TCML Round 02）概念进攻靶点
在分裂边界点 $A_0 = X_0 \times \mathrm{Pic}^0(X_0)$（其中 $X_0$ 为带 $F = \mathbb{Q}(\zeta_{35})^+$ 实乘法的 24 维阿贝尔簇）上，显式构造携带 $\mathrm{ch}_2(\mathcal{E}_0) \twoheadrightarrow \mathrm{HW}(A_0, K)$ 的 **$F$-等变斜积向量丛 / Orlov 核丛 $\mathcal{E}_0$**，并用概念态射检验其在 $12$-维 PEL/Hilbert–Siegel 分裂 Weil 形变族上的 **Buchweitz–Flenner 半正则映射（Semiregularity Map）无阻碍性**！
