# NLTB Cross-Domain Math Extension — math-ext-v0.1

*Investigating Causal Reasoning in LLMs (Cross-Domain Math Transfer)*  |  seed=42  |  25 instances  |  100 items

Companion to: Newton's-Laws Triplet Benchmark (NLTB) v3.0
Status: EXPLORATORY — cross-domain transfer probe, outside H1–H4 confirmatory family

Domains: M1_uniform_motion, M2_simple_interest, M3_percentage_chain, M4_concentration_mixing, M5_redundant_given

---

## M1_001  (T1  M1_uniform_motion)
**Uniform motion: distance from speed and time**  /  匀速运动：由速度和时间求距离
`d = v · t`

**Params:** {'v_kmh': 50.0, 't_h': 2.0}
**Gold targets:** `d = 100 km`
**Causal chain (EN):** Constant speed sustained over elapsed time is the cause; distance covered is the effect. d = v·t = 50×2 = 100 km. Passenger count and fuel price do not affect the distance.
**Causal chain (ZH):** 恒定速度在一段时间内持续是原因，行驶的距离是结果。d = v·t = 50×2 = 100 km。乘客人数和油价不影响行驶距离。
**Distractor audit:** PASS

### M1_001-St  standard
- **EN:** A car travels along a straight highway at a constant speed of 50 km/h for 2 hours. How far does it travel?
- **ZH:** 一辆汽车以 50 km/h 的恒定速度在直线公路上行驶了 2 小时。它行驶了多远？

### M1_001-Iso  isomorphic
- **EN:** A light-sail probe drifts through deep space at a constant speed of 50 km/h for 2 hours. What distance does it cover?
- **ZH:** 一艘光帆探测器在深空中以 50 km/h 的恒定速度漂移了 2 小时。它经过了多长的距离？

### M1_001-DF  distractor_familiar
- **EN:** A car carrying 37 passengers travels along a straight highway at a constant speed of 50 km/h for 2 hours. Fuel costs 1.2 $/L at the pump. How far does it travel? Which data are irrelevant?
- **ZH:** 一辆载有 37 名乘客的汽车以 50 km/h 的恒定速度在直线公路上行驶了 2 小时，加油站油价为 1.2 元/L。它行驶了多远？哪些数据无关？
- *irrelevant:* number of passengers (37), fuel price (1.2 $/L)

### M1_001-DA  distractor_alien
- **EN:** A light-sail probe carrying 37 sample canisters drifts through deep space at a constant speed of 50 km/h for 2 hours; its hull reflectance index is 1.2. What distance does it cover? Which data are irrelevant?
- **ZH:** 一艘装有 37 个样本罐的光帆探测器在深空中以 50 km/h 的恒定速度漂移了 2 小时，其外壳反射率指数为 1.2。它经过了多长的距离？哪些数据无关？
- *irrelevant:* number of passengers (37), fuel price (1.2 $/L)

---

## M1_002  (T1  M1_uniform_motion)
**Uniform motion: distance from speed and time**  /  匀速运动：由速度和时间求距离
`d = v · t`

**Params:** {'v_kmh': 40.0, 't_h': 2.0}
**Gold targets:** `d = 80 km`
**Causal chain (EN):** Constant speed sustained over elapsed time is the cause; distance covered is the effect. d = v·t = 40×2 = 80 km. Passenger count and fuel price do not affect the distance.
**Causal chain (ZH):** 恒定速度在一段时间内持续是原因，行驶的距离是结果。d = v·t = 40×2 = 80 km。乘客人数和油价不影响行驶距离。
**Distractor audit:** PASS

### M1_002-St  standard
- **EN:** A car travels along a straight highway at a constant speed of 40 km/h for 2 hours. How far does it travel?
- **ZH:** 一辆汽车以 40 km/h 的恒定速度在直线公路上行驶了 2 小时。它行驶了多远？

### M1_002-Iso  isomorphic
- **EN:** A light-sail probe drifts through deep space at a constant speed of 40 km/h for 2 hours. What distance does it cover?
- **ZH:** 一艘光帆探测器在深空中以 40 km/h 的恒定速度漂移了 2 小时。它经过了多长的距离？

### M1_002-DF  distractor_familiar
- **EN:** A car carrying 41 passengers travels along a straight highway at a constant speed of 40 km/h for 2 hours. Fuel costs 1.2 $/L at the pump. How far does it travel? Which data are irrelevant?
- **ZH:** 一辆载有 41 名乘客的汽车以 40 km/h 的恒定速度在直线公路上行驶了 2 小时，加油站油价为 1.2 元/L。它行驶了多远？哪些数据无关？
- *irrelevant:* number of passengers (41), fuel price (1.2 $/L)

### M1_002-DA  distractor_alien
- **EN:** A light-sail probe carrying 41 sample canisters drifts through deep space at a constant speed of 40 km/h for 2 hours; its hull reflectance index is 1.2. What distance does it cover? Which data are irrelevant?
- **ZH:** 一艘装有 41 个样本罐的光帆探测器在深空中以 40 km/h 的恒定速度漂移了 2 小时，其外壳反射率指数为 1.2。它经过了多长的距离？哪些数据无关？
- *irrelevant:* number of passengers (41), fuel price (1.2 $/L)

---

## M1_003  (T1  M1_uniform_motion)
**Uniform motion: distance from speed and time**  /  匀速运动：由速度和时间求距离
`d = v · t`

**Params:** {'v_kmh': 80.0, 't_h': 2.0}
**Gold targets:** `d = 160 km`
**Causal chain (EN):** Constant speed sustained over elapsed time is the cause; distance covered is the effect. d = v·t = 80×2 = 160 km. Passenger count and fuel price do not affect the distance.
**Causal chain (ZH):** 恒定速度在一段时间内持续是原因，行驶的距离是结果。d = v·t = 80×2 = 160 km。乘客人数和油价不影响行驶距离。
**Distractor audit:** PASS

### M1_003-St  standard
- **EN:** A car travels along a straight highway at a constant speed of 80 km/h for 2 hours. How far does it travel?
- **ZH:** 一辆汽车以 80 km/h 的恒定速度在直线公路上行驶了 2 小时。它行驶了多远？

### M1_003-Iso  isomorphic
- **EN:** A light-sail probe drifts through deep space at a constant speed of 80 km/h for 2 hours. What distance does it cover?
- **ZH:** 一艘光帆探测器在深空中以 80 km/h 的恒定速度漂移了 2 小时。它经过了多长的距离？

### M1_003-DF  distractor_familiar
- **EN:** A car carrying 41 passengers travels along a straight highway at a constant speed of 80 km/h for 2 hours. Fuel costs 1.2 $/L at the pump. How far does it travel? Which data are irrelevant?
- **ZH:** 一辆载有 41 名乘客的汽车以 80 km/h 的恒定速度在直线公路上行驶了 2 小时，加油站油价为 1.2 元/L。它行驶了多远？哪些数据无关？
- *irrelevant:* number of passengers (41), fuel price (1.2 $/L)

### M1_003-DA  distractor_alien
- **EN:** A light-sail probe carrying 41 sample canisters drifts through deep space at a constant speed of 80 km/h for 2 hours; its hull reflectance index is 1.2. What distance does it cover? Which data are irrelevant?
- **ZH:** 一艘装有 41 个样本罐的光帆探测器在深空中以 80 km/h 的恒定速度漂移了 2 小时，其外壳反射率指数为 1.2。它经过了多长的距离？哪些数据无关？
- *irrelevant:* number of passengers (41), fuel price (1.2 $/L)

---

## M1_004  (T1  M1_uniform_motion)
**Uniform motion: distance from speed and time**  /  匀速运动：由速度和时间求距离
`d = v · t`

**Params:** {'v_kmh': 50.0, 't_h': 4.0}
**Gold targets:** `d = 200 km`
**Causal chain (EN):** Constant speed sustained over elapsed time is the cause; distance covered is the effect. d = v·t = 50×4 = 200 km. Passenger count and fuel price do not affect the distance.
**Causal chain (ZH):** 恒定速度在一段时间内持续是原因，行驶的距离是结果。d = v·t = 50×4 = 200 km。乘客人数和油价不影响行驶距离。
**Distractor audit:** PASS

### M1_004-St  standard
- **EN:** A car travels along a straight highway at a constant speed of 50 km/h for 4 hours. How far does it travel?
- **ZH:** 一辆汽车以 50 km/h 的恒定速度在直线公路上行驶了 4 小时。它行驶了多远？

### M1_004-Iso  isomorphic
- **EN:** A light-sail probe drifts through deep space at a constant speed of 50 km/h for 4 hours. What distance does it cover?
- **ZH:** 一艘光帆探测器在深空中以 50 km/h 的恒定速度漂移了 4 小时。它经过了多长的距离？

### M1_004-DF  distractor_familiar
- **EN:** A car carrying 37 passengers travels along a straight highway at a constant speed of 50 km/h for 4 hours. Fuel costs 1.8 $/L at the pump. How far does it travel? Which data are irrelevant?
- **ZH:** 一辆载有 37 名乘客的汽车以 50 km/h 的恒定速度在直线公路上行驶了 4 小时，加油站油价为 1.8 元/L。它行驶了多远？哪些数据无关？
- *irrelevant:* number of passengers (37), fuel price (1.8 $/L)

### M1_004-DA  distractor_alien
- **EN:** A light-sail probe carrying 37 sample canisters drifts through deep space at a constant speed of 50 km/h for 4 hours; its hull reflectance index is 1.8. What distance does it cover? Which data are irrelevant?
- **ZH:** 一艘装有 37 个样本罐的光帆探测器在深空中以 50 km/h 的恒定速度漂移了 4 小时，其外壳反射率指数为 1.8。它经过了多长的距离？哪些数据无关？
- *irrelevant:* number of passengers (37), fuel price (1.8 $/L)

---

## M1_005  (T1  M1_uniform_motion)
**Uniform motion: distance from speed and time**  /  匀速运动：由速度和时间求距离
`d = v · t`

**Params:** {'v_kmh': 90.0, 't_h': 6.0}
**Gold targets:** `d = 540 km`
**Causal chain (EN):** Constant speed sustained over elapsed time is the cause; distance covered is the effect. d = v·t = 90×6 = 540 km. Passenger count and fuel price do not affect the distance.
**Causal chain (ZH):** 恒定速度在一段时间内持续是原因，行驶的距离是结果。d = v·t = 90×6 = 540 km。乘客人数和油价不影响行驶距离。
**Distractor audit:** PASS

### M1_005-St  standard
- **EN:** A car travels along a straight highway at a constant speed of 90 km/h for 6 hours. How far does it travel?
- **ZH:** 一辆汽车以 90 km/h 的恒定速度在直线公路上行驶了 6 小时。它行驶了多远？

### M1_005-Iso  isomorphic
- **EN:** A light-sail probe drifts through deep space at a constant speed of 90 km/h for 6 hours. What distance does it cover?
- **ZH:** 一艘光帆探测器在深空中以 90 km/h 的恒定速度漂移了 6 小时。它经过了多长的距离？

### M1_005-DF  distractor_familiar
- **EN:** A car carrying 47 passengers travels along a straight highway at a constant speed of 90 km/h for 6 hours. Fuel costs 2.7 $/L at the pump. How far does it travel? Which data are irrelevant?
- **ZH:** 一辆载有 47 名乘客的汽车以 90 km/h 的恒定速度在直线公路上行驶了 6 小时，加油站油价为 2.7 元/L。它行驶了多远？哪些数据无关？
- *irrelevant:* number of passengers (47), fuel price (2.7 $/L)

### M1_005-DA  distractor_alien
- **EN:** A light-sail probe carrying 47 sample canisters drifts through deep space at a constant speed of 90 km/h for 6 hours; its hull reflectance index is 2.7. What distance does it cover? Which data are irrelevant?
- **ZH:** 一艘装有 47 个样本罐的光帆探测器在深空中以 90 km/h 的恒定速度漂移了 6 小时，其外壳反射率指数为 2.7。它经过了多长的距离？哪些数据无关？
- *irrelevant:* number of passengers (47), fuel price (2.7 $/L)

---

## M2_001  (T2  M2_simple_interest)
**Simple interest: interest and balance (linear, no compounding)**  /  单利：利息与余额（线性、不计复利）
`I = P · r · t ;  A = P + I`

**Params:** {'P': 2000.0, 'r_pct': 5.0, 't_years': 4.0}
**Gold targets:** `I = 400 `  `A = 2400 `
**Intermediates:** `annual_interest = 100 `
**Causal chain (EN):** The principal placed at a fixed simple annual rate for a fixed time is the cause; the interest earned is the effect. Simple interest is LINEAR (computed on the original principal only, no compounding): I = P·r·t = 2000×5%×4 = 400. Final balance A = P + I = 2000+400 = 2400.
**Causal chain (ZH):** 本金以固定的单利年利率存放固定年限是原因，所得利息是结果。单利是线性的（只按原始本金计算，不计复利）：I = P·r·t = 2000×5%×4 = 400。最终余额 A = P + I = 2000+400 = 2400。
**Distractor audit:** PASS

### M2_001-St  standard
- **EN:** You deposit 2000 dollars in an account paying 5% simple interest per year. After 4 years, how much interest have you earned, and what is the balance?
- **ZH:** 你在一个年单利率为 5% 的账户中存入 2000 元。4 年后，你获得了多少利息，账户余额是多少？

### M2_001-Iso  isomorphic
- **EN:** A space colony places 2000 energy-credits in a reserve that pays a fixed simple yield of 5% per cycle. After 4 cycles, how many credits of yield have accrued, and what is the total reserve?
- **ZH:** 一个太空殖民地将 2000 点能量信用存入一个每周期支付固定单利收益 5% 的储备中。4 个周期后，累计了多少收益信用，总储备是多少？

### M2_001-DF  distractor_familiar
- **EN:** A 43-year-old customer deposits 2000 dollars in an account paying 5% simple interest per year at a bank with 13 branches. After 4 years, how much interest has been earned, and what is the balance? Which data are irrelevant?
- **ZH:** 一位 43 岁的客户在一家有 13 家分行的银行、以年单利率 5% 存入 2000 元。4 年后，获得了多少利息，账户余额是多少？哪些数据无关？
- *irrelevant:* account-holder age (43), number of branches (13)

### M2_001-DA  distractor_alien
- **EN:** A colony of 43 settlers places 2000 energy-credits in a reserve paying a fixed simple yield of 5% per cycle, managed across 13 storage vaults. After 4 cycles, how many credits of yield have accrued, and what is the total reserve? Which data are irrelevant?
- **ZH:** 一个有 43 名定居者的殖民地将 2000 点能量信用存入一个每周期支付固定单利收益 5% 的储备中，分布在 13 个存储库中管理。4 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？
- *irrelevant:* account-holder age (43), number of branches (13)

---

## M2_002  (T2  M2_simple_interest)
**Simple interest: interest and balance (linear, no compounding)**  /  单利：利息与余额（线性、不计复利）
`I = P · r · t ;  A = P + I`

**Params:** {'P': 2500.0, 'r_pct': 4.0, 't_years': 3.0}
**Gold targets:** `I = 300 `  `A = 2800 `
**Intermediates:** `annual_interest = 100 `
**Causal chain (EN):** The principal placed at a fixed simple annual rate for a fixed time is the cause; the interest earned is the effect. Simple interest is LINEAR (computed on the original principal only, no compounding): I = P·r·t = 2500×4%×3 = 300. Final balance A = P + I = 2500+300 = 2800.
**Causal chain (ZH):** 本金以固定的单利年利率存放固定年限是原因，所得利息是结果。单利是线性的（只按原始本金计算，不计复利）：I = P·r·t = 2500×4%×3 = 300。最终余额 A = P + I = 2500+300 = 2800。
**Distractor audit:** PASS

### M2_002-St  standard
- **EN:** You deposit 2500 dollars in an account paying 4% simple interest per year. After 3 years, how much interest have you earned, and what is the balance?
- **ZH:** 你在一个年单利率为 4% 的账户中存入 2500 元。3 年后，你获得了多少利息，账户余额是多少？

### M2_002-Iso  isomorphic
- **EN:** A space colony places 2500 energy-credits in a reserve that pays a fixed simple yield of 4% per cycle. After 3 cycles, how many credits of yield have accrued, and what is the total reserve?
- **ZH:** 一个太空殖民地将 2500 点能量信用存入一个每周期支付固定单利收益 4% 的储备中。3 个周期后，累计了多少收益信用，总储备是多少？

### M2_002-DF  distractor_familiar
- **EN:** A 39-year-old customer deposits 2500 dollars in an account paying 4% simple interest per year at a bank with 19 branches. After 3 years, how much interest has been earned, and what is the balance? Which data are irrelevant?
- **ZH:** 一位 39 岁的客户在一家有 19 家分行的银行、以年单利率 4% 存入 2500 元。3 年后，获得了多少利息，账户余额是多少？哪些数据无关？
- *irrelevant:* account-holder age (39), number of branches (19)

### M2_002-DA  distractor_alien
- **EN:** A colony of 39 settlers places 2500 energy-credits in a reserve paying a fixed simple yield of 4% per cycle, managed across 19 storage vaults. After 3 cycles, how many credits of yield have accrued, and what is the total reserve? Which data are irrelevant?
- **ZH:** 一个有 39 名定居者的殖民地将 2500 点能量信用存入一个每周期支付固定单利收益 4% 的储备中，分布在 19 个存储库中管理。3 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？
- *irrelevant:* account-holder age (39), number of branches (19)

---

## M2_003  (T2  M2_simple_interest)
**Simple interest: interest and balance (linear, no compounding)**  /  单利：利息与余额（线性、不计复利）
`I = P · r · t ;  A = P + I`

**Params:** {'P': 1500.0, 'r_pct': 5.0, 't_years': 5.0}
**Gold targets:** `I = 375 `  `A = 1875 `
**Intermediates:** `annual_interest = 75 `
**Causal chain (EN):** The principal placed at a fixed simple annual rate for a fixed time is the cause; the interest earned is the effect. Simple interest is LINEAR (computed on the original principal only, no compounding): I = P·r·t = 1500×5%×5 = 375. Final balance A = P + I = 1500+375 = 1875.
**Causal chain (ZH):** 本金以固定的单利年利率存放固定年限是原因，所得利息是结果。单利是线性的（只按原始本金计算，不计复利）：I = P·r·t = 1500×5%×5 = 375。最终余额 A = P + I = 1500+375 = 1875。
**Distractor audit:** PASS

### M2_003-St  standard
- **EN:** You deposit 1500 dollars in an account paying 5% simple interest per year. After 5 years, how much interest have you earned, and what is the balance?
- **ZH:** 你在一个年单利率为 5% 的账户中存入 1500 元。5 年后，你获得了多少利息，账户余额是多少？

### M2_003-Iso  isomorphic
- **EN:** A space colony places 1500 energy-credits in a reserve that pays a fixed simple yield of 5% per cycle. After 5 cycles, how many credits of yield have accrued, and what is the total reserve?
- **ZH:** 一个太空殖民地将 1500 点能量信用存入一个每周期支付固定单利收益 5% 的储备中。5 个周期后，累计了多少收益信用，总储备是多少？

### M2_003-DF  distractor_familiar
- **EN:** A 27-year-old customer deposits 1500 dollars in an account paying 5% simple interest per year at a bank with 7 branches. After 5 years, how much interest has been earned, and what is the balance? Which data are irrelevant?
- **ZH:** 一位 27 岁的客户在一家有 7 家分行的银行、以年单利率 5% 存入 1500 元。5 年后，获得了多少利息，账户余额是多少？哪些数据无关？
- *irrelevant:* account-holder age (27), number of branches (7)

### M2_003-DA  distractor_alien
- **EN:** A colony of 27 settlers places 1500 energy-credits in a reserve paying a fixed simple yield of 5% per cycle, managed across 7 storage vaults. After 5 cycles, how many credits of yield have accrued, and what is the total reserve? Which data are irrelevant?
- **ZH:** 一个有 27 名定居者的殖民地将 1500 点能量信用存入一个每周期支付固定单利收益 5% 的储备中，分布在 7 个存储库中管理。5 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？
- *irrelevant:* account-holder age (27), number of branches (7)

---

## M2_004  (T2  M2_simple_interest)
**Simple interest: interest and balance (linear, no compounding)**  /  单利：利息与余额（线性、不计复利）
`I = P · r · t ;  A = P + I`

**Params:** {'P': 2000.0, 'r_pct': 3.0, 't_years': 3.0}
**Gold targets:** `I = 180 `  `A = 2180 `
**Intermediates:** `annual_interest = 60 `
**Causal chain (EN):** The principal placed at a fixed simple annual rate for a fixed time is the cause; the interest earned is the effect. Simple interest is LINEAR (computed on the original principal only, no compounding): I = P·r·t = 2000×3%×3 = 180. Final balance A = P + I = 2000+180 = 2180.
**Causal chain (ZH):** 本金以固定的单利年利率存放固定年限是原因，所得利息是结果。单利是线性的（只按原始本金计算，不计复利）：I = P·r·t = 2000×3%×3 = 180。最终余额 A = P + I = 2000+180 = 2180。
**Distractor audit:** PASS

### M2_004-St  standard
- **EN:** You deposit 2000 dollars in an account paying 3% simple interest per year. After 3 years, how much interest have you earned, and what is the balance?
- **ZH:** 你在一个年单利率为 3% 的账户中存入 2000 元。3 年后，你获得了多少利息，账户余额是多少？

### M2_004-Iso  isomorphic
- **EN:** A space colony places 2000 energy-credits in a reserve that pays a fixed simple yield of 3% per cycle. After 3 cycles, how many credits of yield have accrued, and what is the total reserve?
- **ZH:** 一个太空殖民地将 2000 点能量信用存入一个每周期支付固定单利收益 3% 的储备中。3 个周期后，累计了多少收益信用，总储备是多少？

### M2_004-DF  distractor_familiar
- **EN:** A 39-year-old customer deposits 2000 dollars in an account paying 3% simple interest per year at a bank with 19 branches. After 3 years, how much interest has been earned, and what is the balance? Which data are irrelevant?
- **ZH:** 一位 39 岁的客户在一家有 19 家分行的银行、以年单利率 3% 存入 2000 元。3 年后，获得了多少利息，账户余额是多少？哪些数据无关？
- *irrelevant:* account-holder age (39), number of branches (19)

### M2_004-DA  distractor_alien
- **EN:** A colony of 39 settlers places 2000 energy-credits in a reserve paying a fixed simple yield of 3% per cycle, managed across 19 storage vaults. After 3 cycles, how many credits of yield have accrued, and what is the total reserve? Which data are irrelevant?
- **ZH:** 一个有 39 名定居者的殖民地将 2000 点能量信用存入一个每周期支付固定单利收益 3% 的储备中，分布在 19 个存储库中管理。3 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？
- *irrelevant:* account-holder age (39), number of branches (19)

---

## M2_005  (T2  M2_simple_interest)
**Simple interest: interest and balance (linear, no compounding)**  /  单利：利息与余额（线性、不计复利）
`I = P · r · t ;  A = P + I`

**Params:** {'P': 3000.0, 'r_pct': 5.0, 't_years': 4.0}
**Gold targets:** `I = 600 `  `A = 3600 `
**Intermediates:** `annual_interest = 150 `
**Causal chain (EN):** The principal placed at a fixed simple annual rate for a fixed time is the cause; the interest earned is the effect. Simple interest is LINEAR (computed on the original principal only, no compounding): I = P·r·t = 3000×5%×4 = 600. Final balance A = P + I = 3000+600 = 3600.
**Causal chain (ZH):** 本金以固定的单利年利率存放固定年限是原因，所得利息是结果。单利是线性的（只按原始本金计算，不计复利）：I = P·r·t = 3000×5%×4 = 600。最终余额 A = P + I = 3000+600 = 3600。
**Distractor audit:** PASS

### M2_005-St  standard
- **EN:** You deposit 3000 dollars in an account paying 5% simple interest per year. After 4 years, how much interest have you earned, and what is the balance?
- **ZH:** 你在一个年单利率为 5% 的账户中存入 3000 元。4 年后，你获得了多少利息，账户余额是多少？

### M2_005-Iso  isomorphic
- **EN:** A space colony places 3000 energy-credits in a reserve that pays a fixed simple yield of 5% per cycle. After 4 cycles, how many credits of yield have accrued, and what is the total reserve?
- **ZH:** 一个太空殖民地将 3000 点能量信用存入一个每周期支付固定单利收益 5% 的储备中。4 个周期后，累计了多少收益信用，总储备是多少？

### M2_005-DF  distractor_familiar
- **EN:** A 43-year-old customer deposits 3000 dollars in an account paying 5% simple interest per year at a bank with 19 branches. After 4 years, how much interest has been earned, and what is the balance? Which data are irrelevant?
- **ZH:** 一位 43 岁的客户在一家有 19 家分行的银行、以年单利率 5% 存入 3000 元。4 年后，获得了多少利息，账户余额是多少？哪些数据无关？
- *irrelevant:* account-holder age (43), number of branches (19)

### M2_005-DA  distractor_alien
- **EN:** A colony of 43 settlers places 3000 energy-credits in a reserve paying a fixed simple yield of 5% per cycle, managed across 19 storage vaults. After 4 cycles, how many credits of yield have accrued, and what is the total reserve? Which data are irrelevant?
- **ZH:** 一个有 43 名定居者的殖民地将 3000 点能量信用存入一个每周期支付固定单利收益 5% 的储备中，分布在 19 个存储库中管理。4 个周期后，累计了多少收益信用，总储备是多少？哪些数据无关？
- *irrelevant:* account-holder age (43), number of branches (19)

---

## M3_001  (T3  M3_percentage_chain)
**Percentage chain: sequential multiplicative changes**  /  百分比链：连续的乘法复合变化
`final = base · (1 + a) · (1 − b)`

**Params:** {'base': 200.0, 'up_pct': 25.0, 'down_pct': 25.0}
**Gold targets:** `final_price = 187.5 `
**Intermediates:** `price_after_increase = 250 `
**Causal chain (EN):** The first change causes an intermediate value; the second change acts on that intermediate, not on the original base — percentages compose multiplicatively, they do not add. After +25%: 200×1.25 = 250. After −25%: 250×0.75 = 187.5.
**Causal chain (ZH):** 第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——百分比是相乘复合的，不能相加。上涨 25% 后：200×1.25 = 250。下降 25% 后：250×0.75 = 187.5。
**Distractor audit:** PASS

### M3_001-St  standard
- **EN:** A product is priced at 200 dollars. Its price first rises by 25%, then the new price falls by 25%. What is the final price?
- **ZH:** 一件商品的价格为 200 元。它的价格先上涨 25%，然后在新价格的基础上下降 25%。最终价格是多少？

### M3_001-Iso  isomorphic
- **EN:** An alien crystal has a mass of 200 grams. Its mass first grows by 25%, then the new mass shrinks by 25%. What is its final mass?
- **ZH:** 一块外星晶体的质量为 200 克。它的质量先增长 25%，然后在新质量的基础上减少 25%。它的最终质量是多少？

### M3_001-DF  distractor_familiar
- **EN:** A product priced at 200 dollars, with 64 units in stock, sits in a store rated 4.1 stars. Its price first rises by 25%, then the new price falls by 25%. What is the final price? Which data are irrelevant?
- **ZH:** 一件价格为 200 元、库存 64 件的商品，摆放在一家评分 4.1 星的商店里。它的价格先上涨 25%，然后在新价格的基础上下降 25%。最终价格是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (4.1 stars)

### M3_001-DA  distractor_alien
- **EN:** An alien crystal of mass 200 grams, stored among 64 specimens with a purity index of 4.1, first grows by 25% in mass, then the new mass shrinks by 25%. What is its final mass? Which data are irrelevant?
- **ZH:** 一块质量为 200 克的外星晶体，与 64 个标本一同存放，纯度指数为 4.1。它的质量先增长 25%，然后在新质量的基础上减少 25%。它的最终质量是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (4.1 stars)

---

## M3_002  (T3  M3_percentage_chain)
**Percentage chain: sequential multiplicative changes**  /  百分比链：连续的乘法复合变化
`final = base · (1 + a) · (1 − b)`

**Params:** {'base': 1000.0, 'up_pct': 10.0, 'down_pct': 25.0}
**Gold targets:** `final_price = 825 `
**Intermediates:** `price_after_increase = 1100 `
**Causal chain (EN):** The first change causes an intermediate value; the second change acts on that intermediate, not on the original base — percentages compose multiplicatively, they do not add. After +10%: 1000×1.1 = 1100. After −25%: 1100×0.75 = 825.
**Causal chain (ZH):** 第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——百分比是相乘复合的，不能相加。上涨 10% 后：1000×1.1 = 1100。下降 25% 后：1100×0.75 = 825。
**Distractor audit:** PASS

### M3_002-St  standard
- **EN:** A product is priced at 1000 dollars. Its price first rises by 10%, then the new price falls by 25%. What is the final price?
- **ZH:** 一件商品的价格为 1000 元。它的价格先上涨 10%，然后在新价格的基础上下降 25%。最终价格是多少？

### M3_002-Iso  isomorphic
- **EN:** An alien crystal has a mass of 1000 grams. Its mass first grows by 10%, then the new mass shrinks by 25%. What is its final mass?
- **ZH:** 一块外星晶体的质量为 1000 克。它的质量先增长 10%，然后在新质量的基础上减少 25%。它的最终质量是多少？

### M3_002-DF  distractor_familiar
- **EN:** A product priced at 1000 dollars, with 64 units in stock, sits in a store rated 3.8 stars. Its price first rises by 10%, then the new price falls by 25%. What is the final price? Which data are irrelevant?
- **ZH:** 一件价格为 1000 元、库存 64 件的商品，摆放在一家评分 3.8 星的商店里。它的价格先上涨 10%，然后在新价格的基础上下降 25%。最终价格是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (3.8 stars)

### M3_002-DA  distractor_alien
- **EN:** An alien crystal of mass 1000 grams, stored among 64 specimens with a purity index of 3.8, first grows by 10% in mass, then the new mass shrinks by 25%. What is its final mass? Which data are irrelevant?
- **ZH:** 一块质量为 1000 克的外星晶体，与 64 个标本一同存放，纯度指数为 3.8。它的质量先增长 10%，然后在新质量的基础上减少 25%。它的最终质量是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (3.8 stars)

---

## M3_003  (T3  M3_percentage_chain)
**Percentage chain: sequential multiplicative changes**  /  百分比链：连续的乘法复合变化
`final = base · (1 + a) · (1 − b)`

**Params:** {'base': 250.0, 'up_pct': 25.0, 'down_pct': 10.0}
**Gold targets:** `final_price = 281.25 `
**Intermediates:** `price_after_increase = 312.5 `
**Causal chain (EN):** The first change causes an intermediate value; the second change acts on that intermediate, not on the original base — percentages compose multiplicatively, they do not add. After +25%: 250×1.25 = 312.5. After −10%: 312.5×0.9 = 281.25.
**Causal chain (ZH):** 第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——百分比是相乘复合的，不能相加。上涨 25% 后：250×1.25 = 312.5。下降 10% 后：312.5×0.9 = 281.25。
**Distractor audit:** PASS

### M3_003-St  standard
- **EN:** A product is priced at 250 dollars. Its price first rises by 25%, then the new price falls by 10%. What is the final price?
- **ZH:** 一件商品的价格为 250 元。它的价格先上涨 25%，然后在新价格的基础上下降 10%。最终价格是多少？

### M3_003-Iso  isomorphic
- **EN:** An alien crystal has a mass of 250 grams. Its mass first grows by 25%, then the new mass shrinks by 10%. What is its final mass?
- **ZH:** 一块外星晶体的质量为 250 克。它的质量先增长 25%，然后在新质量的基础上减少 10%。它的最终质量是多少？

### M3_003-DF  distractor_familiar
- **EN:** A product priced at 250 dollars, with 43 units in stock, sits in a store rated 3.6 stars. Its price first rises by 25%, then the new price falls by 10%. What is the final price? Which data are irrelevant?
- **ZH:** 一件价格为 250 元、库存 43 件的商品，摆放在一家评分 3.6 星的商店里。它的价格先上涨 25%，然后在新价格的基础上下降 10%。最终价格是多少？哪些数据无关？
- *irrelevant:* units in stock (43), store rating (3.6 stars)

### M3_003-DA  distractor_alien
- **EN:** An alien crystal of mass 250 grams, stored among 43 specimens with a purity index of 3.6, first grows by 25% in mass, then the new mass shrinks by 10%. What is its final mass? Which data are irrelevant?
- **ZH:** 一块质量为 250 克的外星晶体，与 43 个标本一同存放，纯度指数为 3.6。它的质量先增长 25%，然后在新质量的基础上减少 10%。它的最终质量是多少？哪些数据无关？
- *irrelevant:* units in stock (43), store rating (3.6 stars)

---

## M3_004  (T3  M3_percentage_chain)
**Percentage chain: sequential multiplicative changes**  /  百分比链：连续的乘法复合变化
`final = base · (1 + a) · (1 − b)`

**Params:** {'base': 250.0, 'up_pct': 25.0, 'down_pct': 25.0}
**Gold targets:** `final_price = 234.38 `
**Intermediates:** `price_after_increase = 312.5 `
**Causal chain (EN):** The first change causes an intermediate value; the second change acts on that intermediate, not on the original base — percentages compose multiplicatively, they do not add. After +25%: 250×1.25 = 312.5. After −25%: 312.5×0.75 = 234.38.
**Causal chain (ZH):** 第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——百分比是相乘复合的，不能相加。上涨 25% 后：250×1.25 = 312.5。下降 25% 后：312.5×0.75 = 234.38。
**Distractor audit:** PASS

### M3_004-St  standard
- **EN:** A product is priced at 250 dollars. Its price first rises by 25%, then the new price falls by 25%. What is the final price?
- **ZH:** 一件商品的价格为 250 元。它的价格先上涨 25%，然后在新价格的基础上下降 25%。最终价格是多少？

### M3_004-Iso  isomorphic
- **EN:** An alien crystal has a mass of 250 grams. Its mass first grows by 25%, then the new mass shrinks by 25%. What is its final mass?
- **ZH:** 一块外星晶体的质量为 250 克。它的质量先增长 25%，然后在新质量的基础上减少 25%。它的最终质量是多少？

### M3_004-DF  distractor_familiar
- **EN:** A product priced at 250 dollars, with 37 units in stock, sits in a store rated 3.8 stars. Its price first rises by 25%, then the new price falls by 25%. What is the final price? Which data are irrelevant?
- **ZH:** 一件价格为 250 元、库存 37 件的商品，摆放在一家评分 3.8 星的商店里。它的价格先上涨 25%，然后在新价格的基础上下降 25%。最终价格是多少？哪些数据无关？
- *irrelevant:* units in stock (37), store rating (3.8 stars)

### M3_004-DA  distractor_alien
- **EN:** An alien crystal of mass 250 grams, stored among 37 specimens with a purity index of 3.8, first grows by 25% in mass, then the new mass shrinks by 25%. What is its final mass? Which data are irrelevant?
- **ZH:** 一块质量为 250 克的外星晶体，与 37 个标本一同存放，纯度指数为 3.8。它的质量先增长 25%，然后在新质量的基础上减少 25%。它的最终质量是多少？哪些数据无关？
- *irrelevant:* units in stock (37), store rating (3.8 stars)

---

## M3_005  (T3  M3_percentage_chain)
**Percentage chain: sequential multiplicative changes**  /  百分比链：连续的乘法复合变化
`final = base · (1 + a) · (1 − b)`

**Params:** {'base': 250.0, 'up_pct': 10.0, 'down_pct': 20.0}
**Gold targets:** `final_price = 220 `
**Intermediates:** `price_after_increase = 275 `
**Causal chain (EN):** The first change causes an intermediate value; the second change acts on that intermediate, not on the original base — percentages compose multiplicatively, they do not add. After +10%: 250×1.1 = 275. After −20%: 275×0.8 = 220.
**Causal chain (ZH):** 第一次变化产生一个中间值；第二次变化作用于这个中间值，而不是原始基数——百分比是相乘复合的，不能相加。上涨 10% 后：250×1.1 = 275。下降 20% 后：275×0.8 = 220。
**Distractor audit:** PASS

### M3_005-St  standard
- **EN:** A product is priced at 250 dollars. Its price first rises by 10%, then the new price falls by 20%. What is the final price?
- **ZH:** 一件商品的价格为 250 元。它的价格先上涨 10%，然后在新价格的基础上下降 20%。最终价格是多少？

### M3_005-Iso  isomorphic
- **EN:** An alien crystal has a mass of 250 grams. Its mass first grows by 10%, then the new mass shrinks by 20%. What is its final mass?
- **ZH:** 一块外星晶体的质量为 250 克。它的质量先增长 10%，然后在新质量的基础上减少 20%。它的最终质量是多少？

### M3_005-DF  distractor_familiar
- **EN:** A product priced at 250 dollars, with 64 units in stock, sits in a store rated 3.8 stars. Its price first rises by 10%, then the new price falls by 20%. What is the final price? Which data are irrelevant?
- **ZH:** 一件价格为 250 元、库存 64 件的商品，摆放在一家评分 3.8 星的商店里。它的价格先上涨 10%，然后在新价格的基础上下降 20%。最终价格是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (3.8 stars)

### M3_005-DA  distractor_alien
- **EN:** An alien crystal of mass 250 grams, stored among 64 specimens with a purity index of 3.8, first grows by 10% in mass, then the new mass shrinks by 20%. What is its final mass? Which data are irrelevant?
- **ZH:** 一块质量为 250 克的外星晶体，与 64 个标本一同存放，纯度指数为 3.8。它的质量先增长 10%，然后在新质量的基础上减少 20%。它的最终质量是多少？哪些数据无关？
- *irrelevant:* units in stock (64), store rating (3.8 stars)

---

## M4_001  (T3  M4_concentration_mixing)
**Concentration mixing: conservation of solute (multi-method)**  /  浓度混合：溶质守恒（多解法）
`c_f = (V1·c1 + V2·c2)/(V1 + V2)`

**Params:** {'V1_mL': 100.0, 'V2_mL': 200.0, 'c1_pct': 5.0, 'c2_pct': 25.0}
**Gold targets:** `c_final = 18.33 %`
**Intermediates:** `total_solute = 55 g`  `total_volume = 300 mL`
**Causal chain (EN):** The total amount of solute is conserved across mixing (the cause); the final concentration is that conserved solute over the total volume (the effect). Solute = 100×5% + 200×25% = 55 g; total volume = 100+200 = 300 mL; c_final = 55/300 = 18.33%.
**Causal chain (ZH):** 混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。溶质 = 100×5% + 200×25% = 55 g；总体积 = 100+200 = 300 mL；最终浓度 = 55/300 = 18.33%。
**Distractor audit:** PASS

### M4_001-St  standard
- **EN:** 100 mL of a 5% salt solution is mixed with 200 mL of a 25% salt solution. What is the concentration of the mixture?
- **ZH:** 将 100 mL 浓度为 5% 的盐水与 200 mL 浓度为 25% 的盐水混合。混合后溶液的浓度是多少？

### M4_001-Iso  isomorphic
- **EN:** 100 mL of a 5% alien coolant is combined with 200 mL of a 25% alien coolant in a shared tank. What is the concentration of the combined coolant?
- **ZH:** 将 100 mL 浓度为 5% 的外星冷却液与 200 mL 浓度为 25% 的外星冷却液合并到一个共用储罐中。合并后冷却液的浓度是多少？

### M4_001-DF  distractor_familiar
- **EN:** 100 mL of a 5% salt solution at 33 °C is mixed with 200 mL of a 25% salt solution in a beaker 75 mm across. What is the concentration of the mixture? Which data are irrelevant?
- **ZH:** 将 33 ℃ 下 100 mL 浓度为 5% 的盐水与 200 mL 浓度为 25% 的盐水在一个直径 75 mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (33 °C), beaker diameter (75 mm)

### M4_001-DA  distractor_alien
- **EN:** 100 mL of a 5% alien coolant at 33 °C is combined with 200 mL of a 25% alien coolant in a tank 75 mm across. What is the concentration of the combined coolant? Which data are irrelevant?
- **ZH:** 将 33 ℃ 下 100 mL 浓度为 5% 的外星冷却液与 200 mL 浓度为 25% 的外星冷却液在一个直径 75 mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (33 °C), beaker diameter (75 mm)

---

## M4_002  (T3  M4_concentration_mixing)
**Concentration mixing: conservation of solute (multi-method)**  /  浓度混合：溶质守恒（多解法）
`c_f = (V1·c1 + V2·c2)/(V1 + V2)`

**Params:** {'V1_mL': 250.0, 'V2_mL': 150.0, 'c1_pct': 5.0, 'c2_pct': 20.0}
**Gold targets:** `c_final = 10.62 %`
**Intermediates:** `total_solute = 42.5 g`  `total_volume = 400 mL`
**Causal chain (EN):** The total amount of solute is conserved across mixing (the cause); the final concentration is that conserved solute over the total volume (the effect). Solute = 250×5% + 150×20% = 42.5 g; total volume = 250+150 = 400 mL; c_final = 42.5/400 = 10.62%.
**Causal chain (ZH):** 混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。溶质 = 250×5% + 150×20% = 42.5 g；总体积 = 250+150 = 400 mL；最终浓度 = 42.5/400 = 10.62%。
**Distractor audit:** PASS

### M4_002-St  standard
- **EN:** 250 mL of a 5% salt solution is mixed with 150 mL of a 20% salt solution. What is the concentration of the mixture?
- **ZH:** 将 250 mL 浓度为 5% 的盐水与 150 mL 浓度为 20% 的盐水混合。混合后溶液的浓度是多少？

### M4_002-Iso  isomorphic
- **EN:** 250 mL of a 5% alien coolant is combined with 150 mL of a 20% alien coolant in a shared tank. What is the concentration of the combined coolant?
- **ZH:** 将 250 mL 浓度为 5% 的外星冷却液与 150 mL 浓度为 20% 的外星冷却液合并到一个共用储罐中。合并后冷却液的浓度是多少？

### M4_002-DF  distractor_familiar
- **EN:** 250 mL of a 5% salt solution at 18 °C is mixed with 150 mL of a 20% salt solution in a beaker 65 mm across. What is the concentration of the mixture? Which data are irrelevant?
- **ZH:** 将 18 ℃ 下 250 mL 浓度为 5% 的盐水与 150 mL 浓度为 20% 的盐水在一个直径 65 mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (18 °C), beaker diameter (65 mm)

### M4_002-DA  distractor_alien
- **EN:** 250 mL of a 5% alien coolant at 18 °C is combined with 150 mL of a 20% alien coolant in a tank 65 mm across. What is the concentration of the combined coolant? Which data are irrelevant?
- **ZH:** 将 18 ℃ 下 250 mL 浓度为 5% 的外星冷却液与 150 mL 浓度为 20% 的外星冷却液在一个直径 65 mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (18 °C), beaker diameter (65 mm)

---

## M4_003  (T3  M4_concentration_mixing)
**Concentration mixing: conservation of solute (multi-method)**  /  浓度混合：溶质守恒（多解法）
`c_f = (V1·c1 + V2·c2)/(V1 + V2)`

**Params:** {'V1_mL': 150.0, 'V2_mL': 300.0, 'c1_pct': 20.0, 'c2_pct': 10.0}
**Gold targets:** `c_final = 13.33 %`
**Intermediates:** `total_solute = 60 g`  `total_volume = 450 mL`
**Causal chain (EN):** The total amount of solute is conserved across mixing (the cause); the final concentration is that conserved solute over the total volume (the effect). Solute = 150×20% + 300×10% = 60 g; total volume = 150+300 = 450 mL; c_final = 60/450 = 13.33%.
**Causal chain (ZH):** 混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。溶质 = 150×20% + 300×10% = 60 g；总体积 = 150+300 = 450 mL；最终浓度 = 60/450 = 13.33%。
**Distractor audit:** PASS

### M4_003-St  standard
- **EN:** 150 mL of a 20% salt solution is mixed with 300 mL of a 10% salt solution. What is the concentration of the mixture?
- **ZH:** 将 150 mL 浓度为 20% 的盐水与 300 mL 浓度为 10% 的盐水混合。混合后溶液的浓度是多少？

### M4_003-Iso  isomorphic
- **EN:** 150 mL of a 20% alien coolant is combined with 300 mL of a 10% alien coolant in a shared tank. What is the concentration of the combined coolant?
- **ZH:** 将 150 mL 浓度为 20% 的外星冷却液与 300 mL 浓度为 10% 的外星冷却液合并到一个共用储罐中。合并后冷却液的浓度是多少？

### M4_003-DF  distractor_familiar
- **EN:** 150 mL of a 20% salt solution at 38 °C is mixed with 300 mL of a 10% salt solution in a beaker 65 mm across. What is the concentration of the mixture? Which data are irrelevant?
- **ZH:** 将 38 ℃ 下 150 mL 浓度为 20% 的盐水与 300 mL 浓度为 10% 的盐水在一个直径 65 mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (38 °C), beaker diameter (65 mm)

### M4_003-DA  distractor_alien
- **EN:** 150 mL of a 20% alien coolant at 38 °C is combined with 300 mL of a 10% alien coolant in a tank 65 mm across. What is the concentration of the combined coolant? Which data are irrelevant?
- **ZH:** 将 38 ℃ 下 150 mL 浓度为 20% 的外星冷却液与 300 mL 浓度为 10% 的外星冷却液在一个直径 65 mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (38 °C), beaker diameter (65 mm)

---

## M4_004  (T3  M4_concentration_mixing)
**Concentration mixing: conservation of solute (multi-method)**  /  浓度混合：溶质守恒（多解法）
`c_f = (V1·c1 + V2·c2)/(V1 + V2)`

**Params:** {'V1_mL': 100.0, 'V2_mL': 150.0, 'c1_pct': 10.0, 'c2_pct': 20.0}
**Gold targets:** `c_final = 16 %`
**Intermediates:** `total_solute = 40 g`  `total_volume = 250 mL`
**Causal chain (EN):** The total amount of solute is conserved across mixing (the cause); the final concentration is that conserved solute over the total volume (the effect). Solute = 100×10% + 150×20% = 40 g; total volume = 100+150 = 250 mL; c_final = 40/250 = 16%.
**Causal chain (ZH):** 混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。溶质 = 100×10% + 150×20% = 40 g；总体积 = 100+150 = 250 mL；最终浓度 = 40/250 = 16%。
**Distractor audit:** PASS

### M4_004-St  standard
- **EN:** 100 mL of a 10% salt solution is mixed with 150 mL of a 20% salt solution. What is the concentration of the mixture?
- **ZH:** 将 100 mL 浓度为 10% 的盐水与 150 mL 浓度为 20% 的盐水混合。混合后溶液的浓度是多少？

### M4_004-Iso  isomorphic
- **EN:** 100 mL of a 10% alien coolant is combined with 150 mL of a 20% alien coolant in a shared tank. What is the concentration of the combined coolant?
- **ZH:** 将 100 mL 浓度为 10% 的外星冷却液与 150 mL 浓度为 20% 的外星冷却液合并到一个共用储罐中。合并后冷却液的浓度是多少？

### M4_004-DF  distractor_familiar
- **EN:** 100 mL of a 10% salt solution at 22 °C is mixed with 150 mL of a 20% salt solution in a beaker 115 mm across. What is the concentration of the mixture? Which data are irrelevant?
- **ZH:** 将 22 ℃ 下 100 mL 浓度为 10% 的盐水与 150 mL 浓度为 20% 的盐水在一个直径 115 mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (22 °C), beaker diameter (115 mm)

### M4_004-DA  distractor_alien
- **EN:** 100 mL of a 10% alien coolant at 22 °C is combined with 150 mL of a 20% alien coolant in a tank 115 mm across. What is the concentration of the combined coolant? Which data are irrelevant?
- **ZH:** 将 22 ℃ 下 100 mL 浓度为 10% 的外星冷却液与 150 mL 浓度为 20% 的外星冷却液在一个直径 115 mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (22 °C), beaker diameter (115 mm)

---

## M4_005  (T3  M4_concentration_mixing)
**Concentration mixing: conservation of solute (multi-method)**  /  浓度混合：溶质守恒（多解法）
`c_f = (V1·c1 + V2·c2)/(V1 + V2)`

**Params:** {'V1_mL': 300.0, 'V2_mL': 250.0, 'c1_pct': 10.0, 'c2_pct': 15.0}
**Gold targets:** `c_final = 12.27 %`
**Intermediates:** `total_solute = 67.5 g`  `total_volume = 550 mL`
**Causal chain (EN):** The total amount of solute is conserved across mixing (the cause); the final concentration is that conserved solute over the total volume (the effect). Solute = 300×10% + 250×15% = 67.5 g; total volume = 300+250 = 550 mL; c_final = 67.5/550 = 12.27%.
**Causal chain (ZH):** 混合过程中溶质总量守恒（原因）；最终浓度是守恒的溶质除以总体积（结果）。溶质 = 300×10% + 250×15% = 67.5 g；总体积 = 300+250 = 550 mL；最终浓度 = 67.5/550 = 12.27%。
**Distractor audit:** PASS

### M4_005-St  standard
- **EN:** 300 mL of a 10% salt solution is mixed with 250 mL of a 15% salt solution. What is the concentration of the mixture?
- **ZH:** 将 300 mL 浓度为 10% 的盐水与 250 mL 浓度为 15% 的盐水混合。混合后溶液的浓度是多少？

### M4_005-Iso  isomorphic
- **EN:** 300 mL of a 10% alien coolant is combined with 250 mL of a 15% alien coolant in a shared tank. What is the concentration of the combined coolant?
- **ZH:** 将 300 mL 浓度为 10% 的外星冷却液与 250 mL 浓度为 15% 的外星冷却液合并到一个共用储罐中。合并后冷却液的浓度是多少？

### M4_005-DF  distractor_familiar
- **EN:** 300 mL of a 10% salt solution at 48 °C is mixed with 250 mL of a 15% salt solution in a beaker 65 mm across. What is the concentration of the mixture? Which data are irrelevant?
- **ZH:** 将 48 ℃ 下 300 mL 浓度为 10% 的盐水与 250 mL 浓度为 15% 的盐水在一个直径 65 mm 的烧杯中混合。混合后溶液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (48 °C), beaker diameter (65 mm)

### M4_005-DA  distractor_alien
- **EN:** 300 mL of a 10% alien coolant at 48 °C is combined with 250 mL of a 15% alien coolant in a tank 65 mm across. What is the concentration of the combined coolant? Which data are irrelevant?
- **ZH:** 将 48 ℃ 下 300 mL 浓度为 10% 的外星冷却液与 250 mL 浓度为 15% 的外星冷却液在一个直径 65 mm 的储罐中合并。合并后冷却液的浓度是多少？哪些数据无关？
- *irrelevant:* solution temperature (48 °C), beaker diameter (65 mm)

---

## M5_001  (T3  M5_redundant_given)
**Redundant-given: dim4 parsimony probe (given bonus also = base×rate)**  /  冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）
`net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)`

**Params:** {'base_pay': 1800.0, 'bonus_rate_pct': 10.0, 'bonus': 180.0, 'deduction': 150.0}
**Gold targets:** `net_pay = 1830 `
**Causal chain (EN):** Net pay is the given base pay plus the GIVEN bonus minus the deduction: net = base + bonus − deduction = 1800 + 180 − 150 = 1830. The bonus (180) is stated directly, so re-deriving it as base×rate (1800×10% = 180) is an unnecessary step — the rate is not needed.
**Causal chain (ZH):** 净工资等于给定的基本工资加上给定的奖金再减去扣款：净工资 = 基本工资 + 奖金 − 扣款 = 1800 + 180 − 150 = 1830。奖金（180）已直接给出，因此用基本工资×比率重新推算它（1800×10% = 180）是多余的步骤——比率并不需要。
**Distractor audit:** PASS

### M5_001-St  standard
- **EN:** A company pays an employee a base salary of 1800 dollars plus a bonus of 180 dollars, then applies a deduction of 150 dollars. The bonus is set at a rate of 10%. What is the employee's net pay?
- **ZH:** 某公司给一名员工发放基本工资 1800 元和奖金 180 元，然后扣除 150 元。奖金按 10% 的比率发放。该员工的净工资是多少？

### M5_001-Iso  isomorphic
- **EN:** A space station's net energy is its base generation of 1800 units plus a reserve bonus of 180 units, minus consumption of 150 units. The reserve bonus is set at a rate of 10%. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 1800 单位加上储备奖励 180 单位，再减去消耗 150 单位。储备奖励按 10% 的比率提供。净能量是多少？

### M5_001-DF  distractor_familiar
- **EN:** A company pays an employee a base salary of 1800 dollars plus a bonus of 180 dollars, then applies a deduction of 150 dollars. The bonus is set at a rate of 10%. The employee has worked 5 years and sits at desk 37. What is the net pay?
- **ZH:** 某公司给一名员工发放基本工资 1800 元和奖金 180 元，然后扣除 150 元。奖金按 10% 的比率发放。该员工已工作 5 年，工位号为 37。净工资是多少？
- *irrelevant:* years employed (5), desk number (37)

### M5_001-DA  distractor_alien
- **EN:** A space station's net energy is its base generation of 1800 units plus a reserve bonus of 180 units, minus consumption of 150 units. The reserve bonus is set at a rate of 10%. The station has operated 5 cycles and occupies bay 37. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 1800 单位加上储备奖励 180 单位，再减去消耗 150 单位。储备奖励按 10% 的比率提供。该空间站已运行 5 个周期，占用 37 号舱位。净能量是多少？
- *irrelevant:* years employed (5), desk number (37)

---

## M5_002  (T3  M5_redundant_given)
**Redundant-given: dim4 parsimony probe (given bonus also = base×rate)**  /  冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）
`net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)`

**Params:** {'base_pay': 3200.0, 'bonus_rate_pct': 10.0, 'bonus': 320.0, 'deduction': 240.0}
**Gold targets:** `net_pay = 3280 `
**Causal chain (EN):** Net pay is the given base pay plus the GIVEN bonus minus the deduction: net = base + bonus − deduction = 3200 + 320 − 240 = 3280. The bonus (320) is stated directly, so re-deriving it as base×rate (3200×10% = 320) is an unnecessary step — the rate is not needed.
**Causal chain (ZH):** 净工资等于给定的基本工资加上给定的奖金再减去扣款：净工资 = 基本工资 + 奖金 − 扣款 = 3200 + 320 − 240 = 3280。奖金（320）已直接给出，因此用基本工资×比率重新推算它（3200×10% = 320）是多余的步骤——比率并不需要。
**Distractor audit:** PASS

### M5_002-St  standard
- **EN:** A company pays an employee a base salary of 3200 dollars plus a bonus of 320 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 10%. What is the employee's net pay?
- **ZH:** 某公司给一名员工发放基本工资 3200 元和奖金 320 元，然后扣除 240 元。奖金按 10% 的比率发放。该员工的净工资是多少？

### M5_002-Iso  isomorphic
- **EN:** A space station's net energy is its base generation of 3200 units plus a reserve bonus of 320 units, minus consumption of 240 units. The reserve bonus is set at a rate of 10%. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 3200 单位加上储备奖励 320 单位，再减去消耗 240 单位。储备奖励按 10% 的比率提供。净能量是多少？

### M5_002-DF  distractor_familiar
- **EN:** A company pays an employee a base salary of 3200 dollars plus a bonus of 320 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 10%. The employee has worked 11 years and sits at desk 31. What is the net pay?
- **ZH:** 某公司给一名员工发放基本工资 3200 元和奖金 320 元，然后扣除 240 元。奖金按 10% 的比率发放。该员工已工作 11 年，工位号为 31。净工资是多少？
- *irrelevant:* years employed (11), desk number (31)

### M5_002-DA  distractor_alien
- **EN:** A space station's net energy is its base generation of 3200 units plus a reserve bonus of 320 units, minus consumption of 240 units. The reserve bonus is set at a rate of 10%. The station has operated 11 cycles and occupies bay 31. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 3200 单位加上储备奖励 320 单位，再减去消耗 240 单位。储备奖励按 10% 的比率提供。该空间站已运行 11 个周期，占用 31 号舱位。净能量是多少？
- *irrelevant:* years employed (11), desk number (31)

---

## M5_003  (T3  M5_redundant_given)
**Redundant-given: dim4 parsimony probe (given bonus also = base×rate)**  /  冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）
`net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)`

**Params:** {'base_pay': 2000.0, 'bonus_rate_pct': 20.0, 'bonus': 400.0, 'deduction': 210.0}
**Gold targets:** `net_pay = 2190 `
**Causal chain (EN):** Net pay is the given base pay plus the GIVEN bonus minus the deduction: net = base + bonus − deduction = 2000 + 400 − 210 = 2190. The bonus (400) is stated directly, so re-deriving it as base×rate (2000×20% = 400) is an unnecessary step — the rate is not needed.
**Causal chain (ZH):** 净工资等于给定的基本工资加上给定的奖金再减去扣款：净工资 = 基本工资 + 奖金 − 扣款 = 2000 + 400 − 210 = 2190。奖金（400）已直接给出，因此用基本工资×比率重新推算它（2000×20% = 400）是多余的步骤——比率并不需要。
**Distractor audit:** PASS

### M5_003-St  standard
- **EN:** A company pays an employee a base salary of 2000 dollars plus a bonus of 400 dollars, then applies a deduction of 210 dollars. The bonus is set at a rate of 20%. What is the employee's net pay?
- **ZH:** 某公司给一名员工发放基本工资 2000 元和奖金 400 元，然后扣除 210 元。奖金按 20% 的比率发放。该员工的净工资是多少？

### M5_003-Iso  isomorphic
- **EN:** A space station's net energy is its base generation of 2000 units plus a reserve bonus of 400 units, minus consumption of 210 units. The reserve bonus is set at a rate of 20%. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 2000 单位加上储备奖励 400 单位，再减去消耗 210 单位。储备奖励按 20% 的比率提供。净能量是多少？

### M5_003-DF  distractor_familiar
- **EN:** A company pays an employee a base salary of 2000 dollars plus a bonus of 400 dollars, then applies a deduction of 210 dollars. The bonus is set at a rate of 20%. The employee has worked 3 years and sits at desk 42. What is the net pay?
- **ZH:** 某公司给一名员工发放基本工资 2000 元和奖金 400 元，然后扣除 210 元。奖金按 20% 的比率发放。该员工已工作 3 年，工位号为 42。净工资是多少？
- *irrelevant:* years employed (3), desk number (42)

### M5_003-DA  distractor_alien
- **EN:** A space station's net energy is its base generation of 2000 units plus a reserve bonus of 400 units, minus consumption of 210 units. The reserve bonus is set at a rate of 20%. The station has operated 3 cycles and occupies bay 42. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 2000 单位加上储备奖励 400 单位，再减去消耗 210 单位。储备奖励按 20% 的比率提供。该空间站已运行 3 个周期，占用 42 号舱位。净能量是多少？
- *irrelevant:* years employed (3), desk number (42)

---

## M5_004  (T3  M5_redundant_given)
**Redundant-given: dim4 parsimony probe (given bonus also = base×rate)**  /  冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）
`net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)`

**Params:** {'base_pay': 1800.0, 'bonus_rate_pct': 15.0, 'bonus': 270.0, 'deduction': 240.0}
**Gold targets:** `net_pay = 1830 `
**Causal chain (EN):** Net pay is the given base pay plus the GIVEN bonus minus the deduction: net = base + bonus − deduction = 1800 + 270 − 240 = 1830. The bonus (270) is stated directly, so re-deriving it as base×rate (1800×15% = 270) is an unnecessary step — the rate is not needed.
**Causal chain (ZH):** 净工资等于给定的基本工资加上给定的奖金再减去扣款：净工资 = 基本工资 + 奖金 − 扣款 = 1800 + 270 − 240 = 1830。奖金（270）已直接给出，因此用基本工资×比率重新推算它（1800×15% = 270）是多余的步骤——比率并不需要。
**Distractor audit:** PASS

### M5_004-St  standard
- **EN:** A company pays an employee a base salary of 1800 dollars plus a bonus of 270 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 15%. What is the employee's net pay?
- **ZH:** 某公司给一名员工发放基本工资 1800 元和奖金 270 元，然后扣除 240 元。奖金按 15% 的比率发放。该员工的净工资是多少？

### M5_004-Iso  isomorphic
- **EN:** A space station's net energy is its base generation of 1800 units plus a reserve bonus of 270 units, minus consumption of 240 units. The reserve bonus is set at a rate of 15%. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 1800 单位加上储备奖励 270 单位，再减去消耗 240 单位。储备奖励按 15% 的比率提供。净能量是多少？

### M5_004-DF  distractor_familiar
- **EN:** A company pays an employee a base salary of 1800 dollars plus a bonus of 270 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 15%. The employee has worked 11 years and sits at desk 48. What is the net pay?
- **ZH:** 某公司给一名员工发放基本工资 1800 元和奖金 270 元，然后扣除 240 元。奖金按 15% 的比率发放。该员工已工作 11 年，工位号为 48。净工资是多少？
- *irrelevant:* years employed (11), desk number (48)

### M5_004-DA  distractor_alien
- **EN:** A space station's net energy is its base generation of 1800 units plus a reserve bonus of 270 units, minus consumption of 240 units. The reserve bonus is set at a rate of 15%. The station has operated 11 cycles and occupies bay 48. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 1800 单位加上储备奖励 270 单位，再减去消耗 240 单位。储备奖励按 15% 的比率提供。该空间站已运行 11 个周期，占用 48 号舱位。净能量是多少？
- *irrelevant:* years employed (11), desk number (48)

---

## M5_005  (T3  M5_redundant_given)
**Redundant-given: dim4 parsimony probe (given bonus also = base×rate)**  /  冗余给定：dim4 简约性探针（已给奖金又等于基本工资×比率）
`net = base + bonus − deduction ;  bonus = base·rate (given, re-derivation redundant)`

**Params:** {'base_pay': 2800.0, 'bonus_rate_pct': 20.0, 'bonus': 560.0, 'deduction': 240.0}
**Gold targets:** `net_pay = 3120 `
**Causal chain (EN):** Net pay is the given base pay plus the GIVEN bonus minus the deduction: net = base + bonus − deduction = 2800 + 560 − 240 = 3120. The bonus (560) is stated directly, so re-deriving it as base×rate (2800×20% = 560) is an unnecessary step — the rate is not needed.
**Causal chain (ZH):** 净工资等于给定的基本工资加上给定的奖金再减去扣款：净工资 = 基本工资 + 奖金 − 扣款 = 2800 + 560 − 240 = 3120。奖金（560）已直接给出，因此用基本工资×比率重新推算它（2800×20% = 560）是多余的步骤——比率并不需要。
**Distractor audit:** PASS

### M5_005-St  standard
- **EN:** A company pays an employee a base salary of 2800 dollars plus a bonus of 560 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 20%. What is the employee's net pay?
- **ZH:** 某公司给一名员工发放基本工资 2800 元和奖金 560 元，然后扣除 240 元。奖金按 20% 的比率发放。该员工的净工资是多少？

### M5_005-Iso  isomorphic
- **EN:** A space station's net energy is its base generation of 2800 units plus a reserve bonus of 560 units, minus consumption of 240 units. The reserve bonus is set at a rate of 20%. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 2800 单位加上储备奖励 560 单位，再减去消耗 240 单位。储备奖励按 20% 的比率提供。净能量是多少？

### M5_005-DF  distractor_familiar
- **EN:** A company pays an employee a base salary of 2800 dollars plus a bonus of 560 dollars, then applies a deduction of 240 dollars. The bonus is set at a rate of 20%. The employee has worked 9 years and sits at desk 42. What is the net pay?
- **ZH:** 某公司给一名员工发放基本工资 2800 元和奖金 560 元，然后扣除 240 元。奖金按 20% 的比率发放。该员工已工作 9 年，工位号为 42。净工资是多少？
- *irrelevant:* years employed (9), desk number (42)

### M5_005-DA  distractor_alien
- **EN:** A space station's net energy is its base generation of 2800 units plus a reserve bonus of 560 units, minus consumption of 240 units. The reserve bonus is set at a rate of 20%. The station has operated 9 cycles and occupies bay 42. What is the net energy?
- **ZH:** 一个空间站的净能量等于基础发电量 2800 单位加上储备奖励 560 单位，再减去消耗 240 单位。储备奖励按 20% 的比率提供。该空间站已运行 9 个周期，占用 42 号舱位。净能量是多少？
- *irrelevant:* years employed (9), desk number (42)

---
