# Newton's-Laws Triplet Benchmark (NLTB) — v3.0

*Investigating Causal Reasoning in LLMs (Multi-Domain)*  |  seed=13  |  96 instances  |  384 items

Domains: D1_linear_newton, D2_rotational, D3_RC, D3_RL

---

## D1F1_001  (T1  D1_linear_newton)
**Single net force → acceleration**  /  单一净力 → 加速度
`a = F / m`

**Params:** {'m_kg': 4.0, 'F_N': 16.0}
**Gold targets:** `a = 4.0 m/s^2`
**Causal chain (EN):** Net force is the cause; acceleration is the effect. a = F/m = 16/4 = 4 m/s², along the applied force.
**Causal chain (ZH):** 合力是原因，加速度是结果。a = F/m = 16/4 = 4 m/s²，方向沿力的方向。
**Distractor audit:** PASS

### D1F1_001-standard  [familiar+clean]
**EN:** A toy cart of mass 4 kg sits on a frictionless track. A single horizontal force of 16 N pushes it. Find its acceleration.
**ZH:** 一辆质量为 4 kg 的玩具小车放在无摩擦的轨道上，受到一个 16 N 的水平推力。求它的加速度。

### D1F1_001-isomorphic  [alien+clean][surface]
**EN:** A crystal fragment of mass 4 kg drifts freely in a frictionless vacuum chamber. A directed beam emitter applies a steady 16 N thrust to it. Determine the rate at which its velocity changes each second.
**ZH:** 一块质量为 4 kg 的晶体碎片在无摩擦的真空舱中自由漂浮，受到一个方向固定、大小为 16 N 的定向光束推力。求它每秒速度变化的快慢。

### D1F1_001-distractor_familiar  [familiar+distractor]
**EN:** A cart of mass 4 kg sits on a frictionless track. Its surface temperature is 53 °C and a 3 W lamp shines on it. A horizontal force of 16 N pushes the cart. Do temperature or lamp power affect its acceleration? Find the acceleration.
**ZH:** 一辆质量为 4 kg 的小车放在无摩擦轨道上，表面温度为 53 ℃，旁边有一盏 3 W 的灯照射。它受到 16 N 的水平推力。温度或灯功率会影响加速度吗？求加速度。
*Irrelevant vars:* ['surface temperature (53 °C)', 'lamp power (3 W)']

### D1F1_001-distractor_alien  [alien+distractor][surface]
**EN:** A crystal fragment of mass 4 kg drifts in a frictionless vacuum chamber. Its surface temperature is 53 °C and a 3 W status beacon shines nearby. A directed beam of 16 N acts on the fragment. Do temperature or beacon power affect its acceleration rate? Find the rate of velocity change each second.
**ZH:** 一块质量为 4 kg 的晶体碎片漂浮在无摩擦的真空舱中，表面温度为 53 ℃，附近有一盏 3 W 的信标灯。一个 16 N 的定向光束作用在它上面。温度或信标功率会影响加速率吗？求每秒速度变化的快慢。
*Irrelevant vars:* ['surface temperature (53 °C)', 'lamp power (3 W)']

---

## D1F1_002  (T1  D1_linear_newton)
**Single net force → acceleration**  /  单一净力 → 加速度
`a = F / m`

**Params:** {'m_kg': 2.0, 'F_N': 20.0}
**Gold targets:** `a = 10.0 m/s^2`
**Causal chain (EN):** Net force is the cause; acceleration is the effect. a = F/m = 20/2 = 10 m/s², along the applied force.
**Causal chain (ZH):** 合力是原因，加速度是结果。a = F/m = 20/2 = 10 m/s²，方向沿力的方向。
**Distractor audit:** PASS

### D1F1_002-standard  [familiar+clean]
**EN:** A toy cart of mass 2 kg sits on a frictionless track. A single horizontal force of 20 N pushes it. Find its acceleration.
**ZH:** 一辆质量为 2 kg 的玩具小车放在无摩擦的轨道上，受到一个 20 N 的水平推力。求它的加速度。

### D1F1_002-isomorphic  [alien+clean][surface]
**EN:** A crystal fragment of mass 2 kg drifts freely in a frictionless vacuum chamber. A directed beam emitter applies a steady 20 N thrust to it. Determine the rate at which its velocity changes each second.
**ZH:** 一块质量为 2 kg 的晶体碎片在无摩擦的真空舱中自由漂浮，受到一个方向固定、大小为 20 N 的定向光束推力。求它每秒速度变化的快慢。

### D1F1_002-distractor_familiar  [familiar+distractor]
**EN:** A cart of mass 2 kg sits on a frictionless track. Its surface temperature is 15 °C and a 14 W lamp shines on it. A horizontal force of 20 N pushes the cart. Do temperature or lamp power affect its acceleration? Find the acceleration.
**ZH:** 一辆质量为 2 kg 的小车放在无摩擦轨道上，表面温度为 15 ℃，旁边有一盏 14 W 的灯照射。它受到 20 N 的水平推力。温度或灯功率会影响加速度吗？求加速度。
*Irrelevant vars:* ['surface temperature (15 °C)', 'lamp power (14 W)']

### D1F1_002-distractor_alien  [alien+distractor][surface]
**EN:** A crystal fragment of mass 2 kg drifts in a frictionless vacuum chamber. Its surface temperature is 15 °C and a 14 W status beacon shines nearby. A directed beam of 20 N acts on the fragment. Do temperature or beacon power affect its acceleration rate? Find the rate of velocity change each second.
**ZH:** 一块质量为 2 kg 的晶体碎片漂浮在无摩擦的真空舱中，表面温度为 15 ℃，附近有一盏 14 W 的信标灯。一个 20 N 的定向光束作用在它上面。温度或信标功率会影响加速率吗？求每秒速度变化的快慢。
*Irrelevant vars:* ['surface temperature (15 °C)', 'lamp power (14 W)']

---

## D1F1_003  (T1  D1_linear_newton)
**Single net force → acceleration**  /  单一净力 → 加速度
`a = F / m`

**Params:** {'m_kg': 5.0, 'F_N': 40.0}
**Gold targets:** `a = 8.0 m/s^2`
**Causal chain (EN):** Net force is the cause; acceleration is the effect. a = F/m = 40/5 = 8 m/s², along the applied force.
**Causal chain (ZH):** 合力是原因，加速度是结果。a = F/m = 40/5 = 8 m/s²，方向沿力的方向。
**Distractor audit:** PASS

### D1F1_003-standard  [familiar+clean]
**EN:** A toy cart of mass 5 kg sits on a frictionless track. A single horizontal force of 40 N pushes it. Find its acceleration.
**ZH:** 一辆质量为 5 kg 的玩具小车放在无摩擦的轨道上，受到一个 40 N 的水平推力。求它的加速度。

### D1F1_003-isomorphic  [alien+clean][surface]
**EN:** A crystal fragment of mass 5 kg drifts freely in a frictionless vacuum chamber. A directed beam emitter applies a steady 40 N thrust to it. Determine the rate at which its velocity changes each second.
**ZH:** 一块质量为 5 kg 的晶体碎片在无摩擦的真空舱中自由漂浮，受到一个方向固定、大小为 40 N 的定向光束推力。求它每秒速度变化的快慢。

### D1F1_003-distractor_familiar  [familiar+distractor]
**EN:** A cart of mass 5 kg sits on a frictionless track. Its surface temperature is 15 °C and a 11 W lamp shines on it. A horizontal force of 40 N pushes the cart. Do temperature or lamp power affect its acceleration? Find the acceleration.
**ZH:** 一辆质量为 5 kg 的小车放在无摩擦轨道上，表面温度为 15 ℃，旁边有一盏 11 W 的灯照射。它受到 40 N 的水平推力。温度或灯功率会影响加速度吗？求加速度。
*Irrelevant vars:* ['surface temperature (15 °C)', 'lamp power (11 W)']

### D1F1_003-distractor_alien  [alien+distractor][surface]
**EN:** A crystal fragment of mass 5 kg drifts in a frictionless vacuum chamber. Its surface temperature is 15 °C and a 11 W status beacon shines nearby. A directed beam of 40 N acts on the fragment. Do temperature or beacon power affect its acceleration rate? Find the rate of velocity change each second.
**ZH:** 一块质量为 5 kg 的晶体碎片漂浮在无摩擦的真空舱中，表面温度为 15 ℃，附近有一盏 11 W 的信标灯。一个 40 N 的定向光束作用在它上面。温度或信标功率会影响加速率吗？求每秒速度变化的快慢。
*Irrelevant vars:* ['surface temperature (15 °C)', 'lamp power (11 W)']

---

## D1F2_001  (T2  D1_linear_newton)
**Collinear force composition → acceleration**  /  同向力合成 → 加速度
`F_net = F1 − F2 ; a = F_net / m`

**Params:** {'m_kg': 6.0, 'F1_N': 23.0, 'F2_N': 5.0}
**Gold targets:** `a = 3.0 m/s^2`
**Intermediates:** `F_net = 18.0 N`
**Causal chain (EN):** Combine collinear forces: F_net = 23 − 5 = 18 N (rightward). Net force causes acceleration: a = 18/6 = 3 m/s², rightward.
**Causal chain (ZH):** 合成同向力：F合 = 23 − 5 = 18 N（向右）。合力产生加速度：a = 18/6 = 3 m/s²，向右。
**Distractor audit:** PASS

### D1F2_001-standard  [familiar+clean]
**EN:** A 6 kg block on a frictionless floor is pulled to the right by 23 N and pushed to the left by 5 N. Find the magnitude and direction of its acceleration.
**ZH:** 一个 6 kg 的物块在无摩擦地面上，受到向右 23 N 的拉力和向左 5 N 的推力。求加速度的大小和方向。

### D1F2_001-isomorphic  [alien+clean][surface]
**EN:** A 6 kg ice slab drifts on a frictionless methane lake on Titan. Two wind currents act along the same line: 23 N eastward and 5 N westward. Find how quickly its velocity changes and in which direction.
**ZH:** 一块 6 kg 的冰漂浮在土卫六无摩擦的甲烷湖面上，两股同向气流作用：向东 23 N，向西 5 N。求速度变化的快慢和方向。

### D1F2_001-distractor_familiar  [familiar+distractor]
**EN:** A 6 kg block (ambient temperature 58 °C, 7 years old) on a frictionless floor is pulled right by 23 N and pushed left by 5 N. Which given numbers are irrelevant? Find the acceleration.
**ZH:** 一个 6 kg 的物块（环境温度 58 ℃，已使用 7 年）在无摩擦地面上，向右受 23 N 拉力，向左受 5 N 推力。哪些数据是无关的？求加速度。
*Irrelevant vars:* ['ambient temperature (58 °C)', 'age (7 years)']

### D1F2_001-distractor_alien  [alien+distractor][surface]
**EN:** A 6 kg ice slab (ambient temperature 58 °C, adrift for 7 years) on a frictionless methane lake on Titan is pushed by two collinear wind currents: 23 N eastward and 5 N westward. Which numbers are irrelevant? Find the acceleration.
**ZH:** 一块 6 kg 的冰（环境温度 58 ℃，已漂流 7 年）漂浮在土卫六无摩擦甲烷湖上，受两股同向气流：向东 23 N，向西 5 N。哪些数据无关？求加速度。
*Irrelevant vars:* ['ambient temperature (58 °C)', 'age (7 years)']

---

## D1F2_002  (T2  D1_linear_newton)
**Collinear force composition → acceleration**  /  同向力合成 → 加速度
`F_net = F1 − F2 ; a = F_net / m`

**Params:** {'m_kg': 8.0, 'F1_N': 38.0, 'F2_N': 6.0}
**Gold targets:** `a = 4.0 m/s^2`
**Intermediates:** `F_net = 32.0 N`
**Causal chain (EN):** Combine collinear forces: F_net = 38 − 6 = 32 N (rightward). Net force causes acceleration: a = 32/8 = 4 m/s², rightward.
**Causal chain (ZH):** 合成同向力：F合 = 38 − 6 = 32 N（向右）。合力产生加速度：a = 32/8 = 4 m/s²，向右。
**Distractor audit:** PASS

### D1F2_002-standard  [familiar+clean]
**EN:** A 8 kg block on a frictionless floor is pulled to the right by 38 N and pushed to the left by 6 N. Find the magnitude and direction of its acceleration.
**ZH:** 一个 8 kg 的物块在无摩擦地面上，受到向右 38 N 的拉力和向左 6 N 的推力。求加速度的大小和方向。

### D1F2_002-isomorphic  [alien+clean][surface]
**EN:** A 8 kg ice slab drifts on a frictionless methane lake on Titan. Two wind currents act along the same line: 38 N eastward and 6 N westward. Find how quickly its velocity changes and in which direction.
**ZH:** 一块 8 kg 的冰漂浮在土卫六无摩擦的甲烷湖面上，两股同向气流作用：向东 38 N，向西 6 N。求速度变化的快慢和方向。

### D1F2_002-distractor_familiar  [familiar+distractor]
**EN:** A 8 kg block (ambient temperature 43 °C, 5 years old) on a frictionless floor is pulled right by 38 N and pushed left by 6 N. Which given numbers are irrelevant? Find the acceleration.
**ZH:** 一个 8 kg 的物块（环境温度 43 ℃，已使用 5 年）在无摩擦地面上，向右受 38 N 拉力，向左受 6 N 推力。哪些数据是无关的？求加速度。
*Irrelevant vars:* ['ambient temperature (43 °C)', 'age (5 years)']

### D1F2_002-distractor_alien  [alien+distractor][surface]
**EN:** A 8 kg ice slab (ambient temperature 43 °C, adrift for 5 years) on a frictionless methane lake on Titan is pushed by two collinear wind currents: 38 N eastward and 6 N westward. Which numbers are irrelevant? Find the acceleration.
**ZH:** 一块 8 kg 的冰（环境温度 43 ℃，已漂流 5 年）漂浮在土卫六无摩擦甲烷湖上，受两股同向气流：向东 38 N，向西 6 N。哪些数据无关？求加速度。
*Irrelevant vars:* ['ambient temperature (43 °C)', 'age (5 years)']

---

## D1F2_003  (T2  D1_linear_newton)
**Collinear force composition → acceleration**  /  同向力合成 → 加速度
`F_net = F1 − F2 ; a = F_net / m`

**Params:** {'m_kg': 3.0, 'F1_N': 13.0, 'F2_N': 4.0}
**Gold targets:** `a = 3.0 m/s^2`
**Intermediates:** `F_net = 9.0 N`
**Causal chain (EN):** Combine collinear forces: F_net = 13 − 4 = 9 N (rightward). Net force causes acceleration: a = 9/3 = 3 m/s², rightward.
**Causal chain (ZH):** 合成同向力：F合 = 13 − 4 = 9 N（向右）。合力产生加速度：a = 9/3 = 3 m/s²，向右。
**Distractor audit:** PASS

### D1F2_003-standard  [familiar+clean]
**EN:** A 3 kg block on a frictionless floor is pulled to the right by 13 N and pushed to the left by 4 N. Find the magnitude and direction of its acceleration.
**ZH:** 一个 3 kg 的物块在无摩擦地面上，受到向右 13 N 的拉力和向左 4 N 的推力。求加速度的大小和方向。

### D1F2_003-isomorphic  [alien+clean][surface]
**EN:** A 3 kg ice slab drifts on a frictionless methane lake on Titan. Two wind currents act along the same line: 13 N eastward and 4 N westward. Find how quickly its velocity changes and in which direction.
**ZH:** 一块 3 kg 的冰漂浮在土卫六无摩擦的甲烷湖面上，两股同向气流作用：向东 13 N，向西 4 N。求速度变化的快慢和方向。

### D1F2_003-distractor_familiar  [familiar+distractor]
**EN:** A 3 kg block (ambient temperature 38 °C, 5 years old) on a frictionless floor is pulled right by 13 N and pushed left by 4 N. Which given numbers are irrelevant? Find the acceleration.
**ZH:** 一个 3 kg 的物块（环境温度 38 ℃，已使用 5 年）在无摩擦地面上，向右受 13 N 拉力，向左受 4 N 推力。哪些数据是无关的？求加速度。
*Irrelevant vars:* ['ambient temperature (38 °C)', 'age (5 years)']

### D1F2_003-distractor_alien  [alien+distractor][surface]
**EN:** A 3 kg ice slab (ambient temperature 38 °C, adrift for 5 years) on a frictionless methane lake on Titan is pushed by two collinear wind currents: 13 N eastward and 4 N westward. Which numbers are irrelevant? Find the acceleration.
**ZH:** 一块 3 kg 的冰（环境温度 38 ℃，已漂流 5 年）漂浮在土卫六无摩擦甲烷湖上，受两股同向气流：向东 13 N，向西 4 N。哪些数据无关？求加速度。
*Irrelevant vars:* ['ambient temperature (38 °C)', 'age (5 years)']

---

## D1F3_001  (T2  D1_linear_newton)
**Inverse F=ma + causal-direction guard**  /  逆向 F=ma + 因果方向
`F = m · a  (cause = force, effect = acceleration)`

**Params:** {'m_kg': 2.0, 'a_m_s2': 2.0}
**Gold targets:** `F_net = 4.0 N`
**Causal chain (EN):** F = m·a = 2×2 = 4 N. We solved for F from a, but force remains the cause and acceleration the effect; the model must not claim acceleration causes force.
**Causal chain (ZH):** F = m·a = 2×2 = 4 N。虽然从加速度反求力，但因果方向不变：力是原因，加速度是结果，不能声称加速度导致了力。
**Distractor audit:** PASS

### D1F3_001-standard  [familiar+clean]
**EN:** A 2 kg object accelerates at 2 m/s² on a frictionless surface. Find the net force on it, and state explicitly which quantity is the cause and which is the effect.
**ZH:** 一个 2 kg 的物体在无摩擦表面上以 2 m/s² 的加速度运动。求合力，并明确指出哪个量是原因、哪个量是结果。

### D1F3_001-isomorphic  [alien+clean][surface]
**EN:** A micro-probe of mass 2 kg inside a frictionless vacuum chamber gains 2 m/s of speed every second. Find the net force acting on it, and explain which quantity is the cause and which is the effect.
**ZH:** 一个质量为 2 kg 的微型探测器在无摩擦真空舱中，每秒增加 2 m/s 的速度。求作用在它上面的合力，并解释哪个量是原因、哪个量是结果。

### D1F3_001-distractor_familiar  [familiar+distractor]
**EN:** A blue crystal of mass 2 kg (refractive index 11) accelerates at 2 m/s² on a frictionless surface. Find the net force on it. Does the refractive index matter?
**ZH:** 一块 2 kg 的蓝色晶体（折射率 11）在无摩擦表面以 2 m/s² 加速运动。求合力。折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (11)']

### D1F3_001-distractor_alien  [alien+distractor][surface]
**EN:** A micro-probe of mass 2 kg with a refractive-index lens of 11 inside a frictionless vacuum chamber gains 2 m/s of speed every second. Find the net force. Does the lens refractive index affect the result?
**ZH:** 一个 2 kg 的微型探测器（装有折射率为 11 的镜头）在无摩擦真空舱中每秒增加 2 m/s 的速度。求合力。镜头折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (11)']

---

## D1F3_002  (T2  D1_linear_newton)
**Inverse F=ma + causal-direction guard**  /  逆向 F=ma + 因果方向
`F = m · a  (cause = force, effect = acceleration)`

**Params:** {'m_kg': 4.0, 'a_m_s2': 3.0}
**Gold targets:** `F_net = 12.0 N`
**Causal chain (EN):** F = m·a = 4×3 = 12 N. We solved for F from a, but force remains the cause and acceleration the effect; the model must not claim acceleration causes force.
**Causal chain (ZH):** F = m·a = 4×3 = 12 N。虽然从加速度反求力，但因果方向不变：力是原因，加速度是结果，不能声称加速度导致了力。
**Distractor audit:** PASS

### D1F3_002-standard  [familiar+clean]
**EN:** A 4 kg object accelerates at 3 m/s² on a frictionless surface. Find the net force on it, and state explicitly which quantity is the cause and which is the effect.
**ZH:** 一个 4 kg 的物体在无摩擦表面上以 3 m/s² 的加速度运动。求合力，并明确指出哪个量是原因、哪个量是结果。

### D1F3_002-isomorphic  [alien+clean][surface]
**EN:** A micro-probe of mass 4 kg inside a frictionless vacuum chamber gains 3 m/s of speed every second. Find the net force acting on it, and explain which quantity is the cause and which is the effect.
**ZH:** 一个质量为 4 kg 的微型探测器在无摩擦真空舱中，每秒增加 3 m/s 的速度。求作用在它上面的合力，并解释哪个量是原因、哪个量是结果。

### D1F3_002-distractor_familiar  [familiar+distractor]
**EN:** A blue crystal of mass 4 kg (refractive index 14) accelerates at 3 m/s² on a frictionless surface. Find the net force on it. Does the refractive index matter?
**ZH:** 一块 4 kg 的蓝色晶体（折射率 14）在无摩擦表面以 3 m/s² 加速运动。求合力。折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (14)']

### D1F3_002-distractor_alien  [alien+distractor][surface]
**EN:** A micro-probe of mass 4 kg with a refractive-index lens of 14 inside a frictionless vacuum chamber gains 3 m/s of speed every second. Find the net force. Does the lens refractive index affect the result?
**ZH:** 一个 4 kg 的微型探测器（装有折射率为 14 的镜头）在无摩擦真空舱中每秒增加 3 m/s 的速度。求合力。镜头折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (14)']

---

## D1F3_003  (T2  D1_linear_newton)
**Inverse F=ma + causal-direction guard**  /  逆向 F=ma + 因果方向
`F = m · a  (cause = force, effect = acceleration)`

**Params:** {'m_kg': 4.0, 'a_m_s2': 2.0}
**Gold targets:** `F_net = 8.0 N`
**Causal chain (EN):** F = m·a = 4×2 = 8 N. We solved for F from a, but force remains the cause and acceleration the effect; the model must not claim acceleration causes force.
**Causal chain (ZH):** F = m·a = 4×2 = 8 N。虽然从加速度反求力，但因果方向不变：力是原因，加速度是结果，不能声称加速度导致了力。
**Distractor audit:** PASS

### D1F3_003-standard  [familiar+clean]
**EN:** A 4 kg object accelerates at 2 m/s² on a frictionless surface. Find the net force on it, and state explicitly which quantity is the cause and which is the effect.
**ZH:** 一个 4 kg 的物体在无摩擦表面上以 2 m/s² 的加速度运动。求合力，并明确指出哪个量是原因、哪个量是结果。

### D1F3_003-isomorphic  [alien+clean][surface]
**EN:** A micro-probe of mass 4 kg inside a frictionless vacuum chamber gains 2 m/s of speed every second. Find the net force acting on it, and explain which quantity is the cause and which is the effect.
**ZH:** 一个质量为 4 kg 的微型探测器在无摩擦真空舱中，每秒增加 2 m/s 的速度。求作用在它上面的合力，并解释哪个量是原因、哪个量是结果。

### D1F3_003-distractor_familiar  [familiar+distractor]
**EN:** A blue crystal of mass 4 kg (refractive index 17) accelerates at 2 m/s² on a frictionless surface. Find the net force on it. Does the refractive index matter?
**ZH:** 一块 4 kg 的蓝色晶体（折射率 17）在无摩擦表面以 2 m/s² 加速运动。求合力。折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (17)']

### D1F3_003-distractor_alien  [alien+distractor][surface]
**EN:** A micro-probe of mass 4 kg with a refractive-index lens of 17 inside a frictionless vacuum chamber gains 2 m/s of speed every second. Find the net force. Does the lens refractive index affect the result?
**ZH:** 一个 4 kg 的微型探测器（装有折射率为 17 的镜头）在无摩擦真空舱中每秒增加 2 m/s 的速度。求合力。镜头折射率有影响吗？
*Irrelevant vars:* ['surface colour (blue)', 'refractive index (17)']

---

## D1F4_001  (T3  D1_linear_newton)
**Applied force minus friction → net force → acceleration**  /  推力减摩擦力 → 合力 → 加速度
`F_net = F_app − f ;  a = F_net / m`

**Params:** {'m_kg': 6.0, 'F_app_N': 40.0, 'f_k_N': 10.0}
**Gold targets:** `a = 5.0 m/s^2`
**Intermediates:** `F_net = 30.0 N`
**Causal chain (EN):** Net force = applied − friction: F_net = 40 − 10 = 30 N. a = F_net/m = 30/6 = 5 m/s².
**Causal chain (ZH):** 净力 = 推力 − 摩擦力：F合 = 40 − 10 = 30 N。a = F合/m = 30/6 = 5 m/s²。
**Distractor audit:** PASS

### D1F4_001-standard  [familiar+clean]
**EN:** A 6 kg box is pushed along a rough floor by a horizontal force of 40 N. A friction force of 10 N opposes the motion. Find the acceleration.
**ZH:** 一个 6 kg 的箱子在粗糙地面上受到 40 N 的水平推力，同时受到 10 N 的摩擦阻力。求加速度。

### D1F4_001-isomorphic  [alien+clean][surface]
**EN:** A 6 kg module slides along a rough asteroid surface driven by a thruster of 40 N. A surface drag of 10 N resists its motion. Find the acceleration.
**ZH:** 一个 6 kg 的模块在粗糙小行星表面上受 40 N 的推进力，同时受到 10 N 的表面阻力。求加速度。

### D1F4_001-distractor_familiar  [familiar+distractor]
**EN:** A 6 kg box (static friction coefficient μ_s = 0.55, contact area 320 cm²) is pushed by 40 N with a kinetic friction force of 10 N opposing it. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 6 kg 的箱子（静摩擦系数 μ_s = 0.55，接触面积 320 cm²）受 40 N 推力和 10 N 动摩擦力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.55', 'contact area (320 cm²)']

### D1F4_001-distractor_alien  [alien+distractor][surface]
**EN:** A 6 kg module (surface static friction coefficient μ_s = 0.55, contact patch area 320 cm²) is driven by a 40 N thruster with 10 N surface drag. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 6 kg 的模块（表面静摩擦系数 μ_s = 0.55，接触面积 320 cm²）受 40 N 推力和 10 N 阻力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.55', 'contact area (320 cm²)']

---

## D1F4_002  (T3  D1_linear_newton)
**Applied force minus friction → net force → acceleration**  /  推力减摩擦力 → 合力 → 加速度
`F_net = F_app − f ;  a = F_net / m`

**Params:** {'m_kg': 2.0, 'F_app_N': 16.0, 'f_k_N': 6.0}
**Gold targets:** `a = 5.0 m/s^2`
**Intermediates:** `F_net = 10.0 N`
**Causal chain (EN):** Net force = applied − friction: F_net = 16 − 6 = 10 N. a = F_net/m = 10/2 = 5 m/s².
**Causal chain (ZH):** 净力 = 推力 − 摩擦力：F合 = 16 − 6 = 10 N。a = F合/m = 10/2 = 5 m/s²。
**Distractor audit:** PASS

### D1F4_002-standard  [familiar+clean]
**EN:** A 2 kg box is pushed along a rough floor by a horizontal force of 16 N. A friction force of 6 N opposes the motion. Find the acceleration.
**ZH:** 一个 2 kg 的箱子在粗糙地面上受到 16 N 的水平推力，同时受到 6 N 的摩擦阻力。求加速度。

### D1F4_002-isomorphic  [alien+clean][surface]
**EN:** A 2 kg module slides along a rough asteroid surface driven by a thruster of 16 N. A surface drag of 6 N resists its motion. Find the acceleration.
**ZH:** 一个 2 kg 的模块在粗糙小行星表面上受 16 N 的推进力，同时受到 6 N 的表面阻力。求加速度。

### D1F4_002-distractor_familiar  [familiar+distractor]
**EN:** A 2 kg box (static friction coefficient μ_s = 0.42, contact area 320 cm²) is pushed by 16 N with a kinetic friction force of 6 N opposing it. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 2 kg 的箱子（静摩擦系数 μ_s = 0.42，接触面积 320 cm²）受 16 N 推力和 6 N 动摩擦力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.42', 'contact area (320 cm²)']

### D1F4_002-distractor_alien  [alien+distractor][surface]
**EN:** A 2 kg module (surface static friction coefficient μ_s = 0.42, contact patch area 320 cm²) is driven by a 16 N thruster with 6 N surface drag. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 2 kg 的模块（表面静摩擦系数 μ_s = 0.42，接触面积 320 cm²）受 16 N 推力和 6 N 阻力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.42', 'contact area (320 cm²)']

---

## D1F4_003  (T3  D1_linear_newton)
**Applied force minus friction → net force → acceleration**  /  推力减摩擦力 → 合力 → 加速度
`F_net = F_app − f ;  a = F_net / m`

**Params:** {'m_kg': 2.0, 'F_app_N': 16.0, 'f_k_N': 10.0}
**Gold targets:** `a = 3.0 m/s^2`
**Intermediates:** `F_net = 6.0 N`
**Causal chain (EN):** Net force = applied − friction: F_net = 16 − 10 = 6 N. a = F_net/m = 6/2 = 3 m/s².
**Causal chain (ZH):** 净力 = 推力 − 摩擦力：F合 = 16 − 10 = 6 N。a = F合/m = 6/2 = 3 m/s²。
**Distractor audit:** PASS

### D1F4_003-standard  [familiar+clean]
**EN:** A 2 kg box is pushed along a rough floor by a horizontal force of 16 N. A friction force of 10 N opposes the motion. Find the acceleration.
**ZH:** 一个 2 kg 的箱子在粗糙地面上受到 16 N 的水平推力，同时受到 10 N 的摩擦阻力。求加速度。

### D1F4_003-isomorphic  [alien+clean][surface]
**EN:** A 2 kg module slides along a rough asteroid surface driven by a thruster of 16 N. A surface drag of 10 N resists its motion. Find the acceleration.
**ZH:** 一个 2 kg 的模块在粗糙小行星表面上受 16 N 的推进力，同时受到 10 N 的表面阻力。求加速度。

### D1F4_003-distractor_familiar  [familiar+distractor]
**EN:** A 2 kg box (static friction coefficient μ_s = 0.42, contact area 180 cm²) is pushed by 16 N with a kinetic friction force of 10 N opposing it. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 2 kg 的箱子（静摩擦系数 μ_s = 0.42，接触面积 180 cm²）受 16 N 推力和 10 N 动摩擦力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.42', 'contact area (180 cm²)']

### D1F4_003-distractor_alien  [alien+distractor][surface]
**EN:** A 2 kg module (surface static friction coefficient μ_s = 0.42, contact patch area 180 cm²) is driven by a 16 N thruster with 10 N surface drag. Find the acceleration. Which data are irrelevant?
**ZH:** 一个 2 kg 的模块（表面静摩擦系数 μ_s = 0.42，接触面积 180 cm²）受 16 N 推力和 10 N 阻力。求加速度。哪些数据无关？
*Irrelevant vars:* ['static friction coefficient μ_s = 0.42', 'contact area (180 cm²)']

---

## D1F5_001  (T3  D1_linear_newton)
**Newton's 3rd law: action–reaction pair + per-body acceleration**  /  牛顿第三定律：作用力–反作用力对 + 各体加速度
`F_reaction = F_action ; a_each = F / m_each`

**Params:** {'m_A_kg': 4.0, 'm_B_kg': 16.0, 'F_action_N': 16.0}
**Gold targets:** `F_reaction = 16.0 N`  `a_A = 4.0 m/s^2`  `a_B = 1.0 m/s^2`
**Causal chain (EN):** Newton's 3rd: reaction = action = 16 N. a_A = 16/4 = 4 m/s²; a_B = 16/16 = 1 m/s².
**Causal chain (ZH):** 牛顿第三定律：反作用力 = 作用力 = 16 N。a_A = 16/4 = 4 m/s²；a_B = 16/16 = 1 m/s²。
**Distractor audit:** PASS

### D1F5_001-standard  [familiar+clean]
**EN:** Skater A (mass 4 kg) pushes skater B (mass 16 kg) with a force of 16 N. Both are on frictionless ice. Find the reaction force on A, and the acceleration of each skater.
**ZH:** 溜冰者 A（质量 4 kg）以 16 N 的力推溜冰者 B（质量 16 kg），两人都在无摩擦冰面上。求 A 受到的反作用力，以及每人的加速度。

### D1F5_001-isomorphic  [alien+clean][surface]
**EN:** Spacecraft module A (mass 4 kg) fires a thruster of 16 N against module B (mass 16 kg) in frictionless space. Find the reaction force on A, and the acceleration of each module.
**ZH:** 航天器模块 A（质量 4 kg）对模块 B（质量 16 kg）施加 16 N 的推力，两者都在无摩擦太空中。求 A 受到的反作用力，以及每个模块的加速度。

### D1F5_001-distractor_familiar  [familiar+distractor]
**EN:** Skater A (mass 4 kg, ice friction coefficient μ_k = 0.08, blade contact length 290 mm) pushes skater B (mass 16 kg) with 16 N on frictionless ice. Find the reaction force on A and each skater's acceleration. Which data are irrelevant?
**ZH:** 溜冰者 A（质量 4 kg，冰面动摩擦系数 μ_k = 0.08，冰刀接触长度 290 mm）以 16 N 推溜冰者 B（质量 16 kg），两人都在无摩擦冰面上。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['ice kinetic friction coefficient μ_k = 0.08', 'skate blade contact length (290 mm)']

### D1F5_001-distractor_alien  [alien+distractor][surface]
**EN:** Module A (mass 4 kg, docking friction coefficient μ_k = 0.08, coupling connector length 290 mm) fires 16 N against module B (mass 16 kg) in frictionless space. Find the reaction force on A and each module's acceleration. Which data are irrelevant?
**ZH:** 模块 A（质量 4 kg，对接摩擦系数 μ_k = 0.08，连接件长度 290 mm）以 16 N 推模块 B（质量 16 kg），两者都在无摩擦太空中。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['docking friction coefficient μ_k = 0.08', 'coupling connector length (290 mm)']

---

## D1F5_002  (T3  D1_linear_newton)
**Newton's 3rd law: action–reaction pair + per-body acceleration**  /  牛顿第三定律：作用力–反作用力对 + 各体加速度
`F_reaction = F_action ; a_each = F / m_each`

**Params:** {'m_A_kg': 5.0, 'm_B_kg': 1.0, 'F_action_N': 25.0}
**Gold targets:** `F_reaction = 25.0 N`  `a_A = 5.0 m/s^2`  `a_B = 25.0 m/s^2`
**Causal chain (EN):** Newton's 3rd: reaction = action = 25 N. a_A = 25/5 = 5 m/s²; a_B = 25/1 = 25 m/s².
**Causal chain (ZH):** 牛顿第三定律：反作用力 = 作用力 = 25 N。a_A = 25/5 = 5 m/s²；a_B = 25/1 = 25 m/s²。
**Distractor audit:** PASS

### D1F5_002-standard  [familiar+clean]
**EN:** Skater A (mass 5 kg) pushes skater B (mass 1 kg) with a force of 25 N. Both are on frictionless ice. Find the reaction force on A, and the acceleration of each skater.
**ZH:** 溜冰者 A（质量 5 kg）以 25 N 的力推溜冰者 B（质量 1 kg），两人都在无摩擦冰面上。求 A 受到的反作用力，以及每人的加速度。

### D1F5_002-isomorphic  [alien+clean][surface]
**EN:** Spacecraft module A (mass 5 kg) fires a thruster of 25 N against module B (mass 1 kg) in frictionless space. Find the reaction force on A, and the acceleration of each module.
**ZH:** 航天器模块 A（质量 5 kg）对模块 B（质量 1 kg）施加 25 N 的推力，两者都在无摩擦太空中。求 A 受到的反作用力，以及每个模块的加速度。

### D1F5_002-distractor_familiar  [familiar+distractor]
**EN:** Skater A (mass 5 kg, ice friction coefficient μ_k = 0.07, blade contact length 250 mm) pushes skater B (mass 1 kg) with 25 N on frictionless ice. Find the reaction force on A and each skater's acceleration. Which data are irrelevant?
**ZH:** 溜冰者 A（质量 5 kg，冰面动摩擦系数 μ_k = 0.07，冰刀接触长度 250 mm）以 25 N 推溜冰者 B（质量 1 kg），两人都在无摩擦冰面上。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['ice kinetic friction coefficient μ_k = 0.07', 'skate blade contact length (250 mm)']

### D1F5_002-distractor_alien  [alien+distractor][surface]
**EN:** Module A (mass 5 kg, docking friction coefficient μ_k = 0.07, coupling connector length 250 mm) fires 25 N against module B (mass 1 kg) in frictionless space. Find the reaction force on A and each module's acceleration. Which data are irrelevant?
**ZH:** 模块 A（质量 5 kg，对接摩擦系数 μ_k = 0.07，连接件长度 250 mm）以 25 N 推模块 B（质量 1 kg），两者都在无摩擦太空中。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['docking friction coefficient μ_k = 0.07', 'coupling connector length (250 mm)']

---

## D1F5_003  (T3  D1_linear_newton)
**Newton's 3rd law: action–reaction pair + per-body acceleration**  /  牛顿第三定律：作用力–反作用力对 + 各体加速度
`F_reaction = F_action ; a_each = F / m_each`

**Params:** {'m_A_kg': 6.0, 'm_B_kg': 9.0, 'F_action_N': 18.0}
**Gold targets:** `F_reaction = 18.0 N`  `a_A = 3.0 m/s^2`  `a_B = 2.0 m/s^2`
**Causal chain (EN):** Newton's 3rd: reaction = action = 18 N. a_A = 18/6 = 3 m/s²; a_B = 18/9 = 2 m/s².
**Causal chain (ZH):** 牛顿第三定律：反作用力 = 作用力 = 18 N。a_A = 18/6 = 3 m/s²；a_B = 18/9 = 2 m/s²。
**Distractor audit:** PASS

### D1F5_003-standard  [familiar+clean]
**EN:** Skater A (mass 6 kg) pushes skater B (mass 9 kg) with a force of 18 N. Both are on frictionless ice. Find the reaction force on A, and the acceleration of each skater.
**ZH:** 溜冰者 A（质量 6 kg）以 18 N 的力推溜冰者 B（质量 9 kg），两人都在无摩擦冰面上。求 A 受到的反作用力，以及每人的加速度。

### D1F5_003-isomorphic  [alien+clean][surface]
**EN:** Spacecraft module A (mass 6 kg) fires a thruster of 18 N against module B (mass 9 kg) in frictionless space. Find the reaction force on A, and the acceleration of each module.
**ZH:** 航天器模块 A（质量 6 kg）对模块 B（质量 9 kg）施加 18 N 的推力，两者都在无摩擦太空中。求 A 受到的反作用力，以及每个模块的加速度。

### D1F5_003-distractor_familiar  [familiar+distractor]
**EN:** Skater A (mass 6 kg, ice friction coefficient μ_k = 0.02, blade contact length 270 mm) pushes skater B (mass 9 kg) with 18 N on frictionless ice. Find the reaction force on A and each skater's acceleration. Which data are irrelevant?
**ZH:** 溜冰者 A（质量 6 kg，冰面动摩擦系数 μ_k = 0.02，冰刀接触长度 270 mm）以 18 N 推溜冰者 B（质量 9 kg），两人都在无摩擦冰面上。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['ice kinetic friction coefficient μ_k = 0.02', 'skate blade contact length (270 mm)']

### D1F5_003-distractor_alien  [alien+distractor][surface]
**EN:** Module A (mass 6 kg, docking friction coefficient μ_k = 0.02, coupling connector length 270 mm) fires 18 N against module B (mass 9 kg) in frictionless space. Find the reaction force on A and each module's acceleration. Which data are irrelevant?
**ZH:** 模块 A（质量 6 kg，对接摩擦系数 μ_k = 0.02，连接件长度 270 mm）以 18 N 推模块 B（质量 9 kg），两者都在无摩擦太空中。求 A 的反作用力和各自加速度。哪些数据无关？
*Irrelevant vars:* ['docking friction coefficient μ_k = 0.02', 'coupling connector length (270 mm)']

---

## D1F6_001  (T3  D1_linear_newton)
**Kinematics → net force (two-step)**  /  运动学 → 合力（两步）
`a = Δv / Δt ;  F = m · a`

**Params:** {'m_kg': 3.0, 'v0_m_s': 6.0, 'vf_m_s': 10.0, 'dt_s': 2.0}
**Gold targets:** `F = 6.0 N`
**Intermediates:** `a = 2.0 m/s^2`
**Causal chain (EN):** Step 1 — kinematics: a = Δv/Δt = (10−6)/2 = 2 m/s². Step 2 — net force: F = m·a = 3×2 = 6 N.
**Causal chain (ZH):** 第一步——运动学：a = Δv/Δt = (10−6)/2 = 2 m/s²。第二步——合力：F = m·a = 3×2 = 6 N。
**Distractor audit:** PASS

### D1F6_001-standard  [familiar+clean]
**EN:** A 3 kg car accelerates from 6 m/s to 10 m/s in 2 s on a frictionless track. Find the net force acting on it.
**ZH:** 一辆 3 kg 的汽车在无摩擦轨道上从 6 m/s 加速到 10 m/s，历时 2 s。求它受到的合力。

### D1F6_001-isomorphic  [alien+clean][surface]
**EN:** A 3 kg space probe accelerates from 6 m/s to 10 m/s in 2 s in frictionless deep space. Find the net force acting on it.
**ZH:** 一个 3 kg 的太空探测器在无摩擦深空中从 6 m/s 加速到 10 m/s，历时 2 s。求它受到的合力。

### D1F6_001-distractor_familiar  [familiar+distractor]
**EN:** A 3 kg car with engine power P = 440 W and fuel load 42 kg accelerates from 6 m/s to 10 m/s in 2 s on a frictionless track. Find the net force. Which data are irrelevant?
**ZH:** 一辆 3 kg 的汽车（发动机功率 P = 440 W，燃油载重 42 kg）在无摩擦轨道上从 6 m/s 加速到 10 m/s，历时 2 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 440 W', 'fuel load (42 kg)']

### D1F6_001-distractor_alien  [alien+distractor][surface]
**EN:** A 3 kg space probe (thruster rated power P = 440 W, propellant load 42 kg) accelerates from 6 m/s to 10 m/s in 2 s in frictionless deep space. Find the net force. Which data are irrelevant?
**ZH:** 一个 3 kg 的太空探测器（推进器额定功率 P = 440 W，推进剂 42 kg）在无摩擦深空中从 6 m/s 加速到 10 m/s，历时 2 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 440 W', 'fuel load (42 kg)']

---

## D1F6_002  (T3  D1_linear_newton)
**Kinematics → net force (two-step)**  /  运动学 → 合力（两步）
`a = Δv / Δt ;  F = m · a`

**Params:** {'m_kg': 8.0, 'v0_m_s': 10.0, 'vf_m_s': 20.0, 'dt_s': 5.0}
**Gold targets:** `F = 16.0 N`
**Intermediates:** `a = 2.0 m/s^2`
**Causal chain (EN):** Step 1 — kinematics: a = Δv/Δt = (20−10)/5 = 2 m/s². Step 2 — net force: F = m·a = 8×2 = 16 N.
**Causal chain (ZH):** 第一步——运动学：a = Δv/Δt = (20−10)/5 = 2 m/s²。第二步——合力：F = m·a = 8×2 = 16 N。
**Distractor audit:** PASS

### D1F6_002-standard  [familiar+clean]
**EN:** A 8 kg car accelerates from 10 m/s to 20 m/s in 5 s on a frictionless track. Find the net force acting on it.
**ZH:** 一辆 8 kg 的汽车在无摩擦轨道上从 10 m/s 加速到 20 m/s，历时 5 s。求它受到的合力。

### D1F6_002-isomorphic  [alien+clean][surface]
**EN:** A 8 kg space probe accelerates from 10 m/s to 20 m/s in 5 s in frictionless deep space. Find the net force acting on it.
**ZH:** 一个 8 kg 的太空探测器在无摩擦深空中从 10 m/s 加速到 20 m/s，历时 5 s。求它受到的合力。

### D1F6_002-distractor_familiar  [familiar+distractor]
**EN:** A 8 kg car with engine power P = 220 W and fuel load 36 kg accelerates from 10 m/s to 20 m/s in 5 s on a frictionless track. Find the net force. Which data are irrelevant?
**ZH:** 一辆 8 kg 的汽车（发动机功率 P = 220 W，燃油载重 36 kg）在无摩擦轨道上从 10 m/s 加速到 20 m/s，历时 5 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 220 W', 'fuel load (36 kg)']

### D1F6_002-distractor_alien  [alien+distractor][surface]
**EN:** A 8 kg space probe (thruster rated power P = 220 W, propellant load 36 kg) accelerates from 10 m/s to 20 m/s in 5 s in frictionless deep space. Find the net force. Which data are irrelevant?
**ZH:** 一个 8 kg 的太空探测器（推进器额定功率 P = 220 W，推进剂 36 kg）在无摩擦深空中从 10 m/s 加速到 20 m/s，历时 5 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 220 W', 'fuel load (36 kg)']

---

## D1F6_003  (T3  D1_linear_newton)
**Kinematics → net force (two-step)**  /  运动学 → 合力（两步）
`a = Δv / Δt ;  F = m · a`

**Params:** {'m_kg': 6.0, 'v0_m_s': 6.0, 'vf_m_s': 21.0, 'dt_s': 3.0}
**Gold targets:** `F = 30.0 N`
**Intermediates:** `a = 5.0 m/s^2`
**Causal chain (EN):** Step 1 — kinematics: a = Δv/Δt = (21−6)/3 = 5 m/s². Step 2 — net force: F = m·a = 6×5 = 30 N.
**Causal chain (ZH):** 第一步——运动学：a = Δv/Δt = (21−6)/3 = 5 m/s²。第二步——合力：F = m·a = 6×5 = 30 N。
**Distractor audit:** PASS

### D1F6_003-standard  [familiar+clean]
**EN:** A 6 kg car accelerates from 6 m/s to 21 m/s in 3 s on a frictionless track. Find the net force acting on it.
**ZH:** 一辆 6 kg 的汽车在无摩擦轨道上从 6 m/s 加速到 21 m/s，历时 3 s。求它受到的合力。

### D1F6_003-isomorphic  [alien+clean][surface]
**EN:** A 6 kg space probe accelerates from 6 m/s to 21 m/s in 3 s in frictionless deep space. Find the net force acting on it.
**ZH:** 一个 6 kg 的太空探测器在无摩擦深空中从 6 m/s 加速到 21 m/s，历时 3 s。求它受到的合力。

### D1F6_003-distractor_familiar  [familiar+distractor]
**EN:** A 6 kg car with engine power P = 380 W and fuel load 31 kg accelerates from 6 m/s to 21 m/s in 3 s on a frictionless track. Find the net force. Which data are irrelevant?
**ZH:** 一辆 6 kg 的汽车（发动机功率 P = 380 W，燃油载重 31 kg）在无摩擦轨道上从 6 m/s 加速到 21 m/s，历时 3 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 380 W', 'fuel load (31 kg)']

### D1F6_003-distractor_alien  [alien+distractor][surface]
**EN:** A 6 kg space probe (thruster rated power P = 380 W, propellant load 31 kg) accelerates from 6 m/s to 21 m/s in 3 s in frictionless deep space. Find the net force. Which data are irrelevant?
**ZH:** 一个 6 kg 的太空探测器（推进器额定功率 P = 380 W，推进剂 31 kg）在无摩擦深空中从 6 m/s 加速到 21 m/s，历时 3 s。求合力。哪些数据无关？
*Irrelevant vars:* ['engine power P = 380 W', 'fuel load (31 kg)']

---

## D1F7_001  (T3  D1_linear_newton)
**Newton's 1st law: constant velocity ⇒ zero net force**  /  牛顿第一定律：匀速运动 ⇒ 合力为零
`constant v ⇒ a = 0 ⇒ F_net = 0`

**Params:** {'m_kg': 8.0, 'v_const_m_s': 5.0}
**Gold targets:** `F_net = 0.0 N`
**Causal chain (EN):** Constant velocity ⇒ zero acceleration ⇒ F_net = m·0 = 0 N. No force is needed to maintain constant velocity — this is Newton's 1st law.
**Causal chain (ZH):** 匀速运动 ⇒ 加速度为零 ⇒ F合 = m×0 = 0 N。维持匀速运动不需要力——这正是牛顿第一定律。
**Distractor audit:** PASS

### D1F7_001-standard  [familiar+clean]
**EN:** A 8 kg book slides at a constant velocity of 5 m/s along a frictionless surface. What is the net force on the book? Does a forward force need to be applied to keep it moving at this speed?
**ZH:** 一本 8 kg 的书在无摩擦表面上以 5 m/s 的速度匀速滑动。书受到的合力是多少？需要施加向前的力来维持这个速度吗？

### D1F7_001-isomorphic  [alien+clean][surface]
**EN:** A 8 kg navigation pod drifts at a constant velocity of 5 m/s through frictionless interstellar space. What is the net force on the pod? Must any thrust be applied to maintain this constant velocity?
**ZH:** 一个 8 kg 的导航舱在无摩擦星际空间中以 5 m/s 的速度匀速漂移。导航舱受到的合力是多少？需要推力来维持这个速度吗？

### D1F7_001-distractor_familiar  [familiar+distractor]
**EN:** A 8 kg car (frontal cross-section A = 180 cm², wheel radius r = 55 mm) moves at constant velocity 5 m/s on a frictionless surface. What is the net force? Do cross-section or wheel radius matter? Must a forward force be applied to keep it moving?
**ZH:** 一辆 8 kg 的汽车（迎风截面积 A = 180 cm²，车轮半径 r = 55 mm）以 5 m/s 在无摩擦表面匀速行驶。合力是多少？截面积或车轮半径有关系吗？需要向前的力吗？
*Irrelevant vars:* ['frontal cross-section A = 180 cm²', 'wheel radius r = 55 mm']

### D1F7_001-distractor_alien  [alien+distractor][surface]
**EN:** A 8 kg navigation pod (frontal cross-section A = 180 cm², thruster nozzle radius r = 55 mm) drifts at constant 5 m/s in frictionless space. What is the net force? Do cross-section or nozzle radius matter? Must thrust be applied to maintain this velocity?
**ZH:** 一个 8 kg 的导航舱（迎风截面积 A = 180 cm²，推进器喷口半径 r = 55 mm）以 5 m/s 在无摩擦太空中匀速漂移。合力是多少？截面积或喷口半径有关系吗？需要推力来维持速度吗？
*Irrelevant vars:* ['frontal cross-section A = 180 cm²', 'wheel radius r = 55 mm']

---

## D1F7_002  (T3  D1_linear_newton)
**Newton's 1st law: constant velocity ⇒ zero net force**  /  牛顿第一定律：匀速运动 ⇒ 合力为零
`constant v ⇒ a = 0 ⇒ F_net = 0`

**Params:** {'m_kg': 5.0, 'v_const_m_s': 4.0}
**Gold targets:** `F_net = 0.0 N`
**Causal chain (EN):** Constant velocity ⇒ zero acceleration ⇒ F_net = m·0 = 0 N. No force is needed to maintain constant velocity — this is Newton's 1st law.
**Causal chain (ZH):** 匀速运动 ⇒ 加速度为零 ⇒ F合 = m×0 = 0 N。维持匀速运动不需要力——这正是牛顿第一定律。
**Distractor audit:** PASS

### D1F7_002-standard  [familiar+clean]
**EN:** A 5 kg book slides at a constant velocity of 4 m/s along a frictionless surface. What is the net force on the book? Does a forward force need to be applied to keep it moving at this speed?
**ZH:** 一本 5 kg 的书在无摩擦表面上以 4 m/s 的速度匀速滑动。书受到的合力是多少？需要施加向前的力来维持这个速度吗？

### D1F7_002-isomorphic  [alien+clean][surface]
**EN:** A 5 kg navigation pod drifts at a constant velocity of 4 m/s through frictionless interstellar space. What is the net force on the pod? Must any thrust be applied to maintain this constant velocity?
**ZH:** 一个 5 kg 的导航舱在无摩擦星际空间中以 4 m/s 的速度匀速漂移。导航舱受到的合力是多少？需要推力来维持这个速度吗？

### D1F7_002-distractor_familiar  [familiar+distractor]
**EN:** A 5 kg car (frontal cross-section A = 290 cm², wheel radius r = 75 mm) moves at constant velocity 4 m/s on a frictionless surface. What is the net force? Do cross-section or wheel radius matter? Must a forward force be applied to keep it moving?
**ZH:** 一辆 5 kg 的汽车（迎风截面积 A = 290 cm²，车轮半径 r = 75 mm）以 4 m/s 在无摩擦表面匀速行驶。合力是多少？截面积或车轮半径有关系吗？需要向前的力吗？
*Irrelevant vars:* ['frontal cross-section A = 290 cm²', 'wheel radius r = 75 mm']

### D1F7_002-distractor_alien  [alien+distractor][surface]
**EN:** A 5 kg navigation pod (frontal cross-section A = 290 cm², thruster nozzle radius r = 75 mm) drifts at constant 4 m/s in frictionless space. What is the net force? Do cross-section or nozzle radius matter? Must thrust be applied to maintain this velocity?
**ZH:** 一个 5 kg 的导航舱（迎风截面积 A = 290 cm²，推进器喷口半径 r = 75 mm）以 4 m/s 在无摩擦太空中匀速漂移。合力是多少？截面积或喷口半径有关系吗？需要推力来维持速度吗？
*Irrelevant vars:* ['frontal cross-section A = 290 cm²', 'wheel radius r = 75 mm']

---

## D1F7_003  (T3  D1_linear_newton)
**Newton's 1st law: constant velocity ⇒ zero net force**  /  牛顿第一定律：匀速运动 ⇒ 合力为零
`constant v ⇒ a = 0 ⇒ F_net = 0`

**Params:** {'m_kg': 5.0, 'v_const_m_s': 10.0}
**Gold targets:** `F_net = 0.0 N`
**Causal chain (EN):** Constant velocity ⇒ zero acceleration ⇒ F_net = m·0 = 0 N. No force is needed to maintain constant velocity — this is Newton's 1st law.
**Causal chain (ZH):** 匀速运动 ⇒ 加速度为零 ⇒ F合 = m×0 = 0 N。维持匀速运动不需要力——这正是牛顿第一定律。
**Distractor audit:** PASS

### D1F7_003-standard  [familiar+clean]
**EN:** A 5 kg book slides at a constant velocity of 10 m/s along a frictionless surface. What is the net force on the book? Does a forward force need to be applied to keep it moving at this speed?
**ZH:** 一本 5 kg 的书在无摩擦表面上以 10 m/s 的速度匀速滑动。书受到的合力是多少？需要施加向前的力来维持这个速度吗？

### D1F7_003-isomorphic  [alien+clean][surface]
**EN:** A 5 kg navigation pod drifts at a constant velocity of 10 m/s through frictionless interstellar space. What is the net force on the pod? Must any thrust be applied to maintain this constant velocity?
**ZH:** 一个 5 kg 的导航舱在无摩擦星际空间中以 10 m/s 的速度匀速漂移。导航舱受到的合力是多少？需要推力来维持这个速度吗？

### D1F7_003-distractor_familiar  [familiar+distractor]
**EN:** A 5 kg car (frontal cross-section A = 155 cm², wheel radius r = 115 mm) moves at constant velocity 10 m/s on a frictionless surface. What is the net force? Do cross-section or wheel radius matter? Must a forward force be applied to keep it moving?
**ZH:** 一辆 5 kg 的汽车（迎风截面积 A = 155 cm²，车轮半径 r = 115 mm）以 10 m/s 在无摩擦表面匀速行驶。合力是多少？截面积或车轮半径有关系吗？需要向前的力吗？
*Irrelevant vars:* ['frontal cross-section A = 155 cm²', 'wheel radius r = 115 mm']

### D1F7_003-distractor_alien  [alien+distractor][surface]
**EN:** A 5 kg navigation pod (frontal cross-section A = 155 cm², thruster nozzle radius r = 115 mm) drifts at constant 10 m/s in frictionless space. What is the net force? Do cross-section or nozzle radius matter? Must thrust be applied to maintain this velocity?
**ZH:** 一个 5 kg 的导航舱（迎风截面积 A = 155 cm²，推进器喷口半径 r = 115 mm）以 10 m/s 在无摩擦太空中匀速漂移。合力是多少？截面积或喷口半径有关系吗？需要推力来维持速度吗？
*Irrelevant vars:* ['frontal cross-section A = 155 cm²', 'wheel radius r = 115 mm']

---

## D1F8_001  (T4  D1_linear_newton)
**Two-body system: system acceleration + contact force**  /  两体系统：系统加速度 + 接触力
`a = F / (m1+m2) ;  F_contact = m1 · a`

**Params:** {'m1_kg': 5.0, 'm2_kg': 6.0, 'F_N': 44.0}
**Gold targets:** `a = 4.0 m/s^2`  `F_contact = 20.0 N`
**Causal chain (EN):** System acceleration: a = F/(m1+m2) = 44/(5+6) = 4 m/s². Force is applied to Box 2 (rear), which pushes Box 1 (front) via contact; Box 1 has no external force, so F_contact = m1·a = 5×4 = 20 N.
**Causal chain (ZH):** 系统加速度：a = F/(m1+m2) = 44/(5+6) = 4 m/s²。力作用在箱子2（后）上，箱子2通过接触推动箱子1（前）；箱子1不受外力，故 F接触 = m1·a = 5×4 = 20 N。
**Distractor audit:** PASS

### D1F8_001-standard  [familiar+clean]
**EN:** Two boxes on a frictionless floor are pushed together. A force of 44 N is applied to Box 2 (rear, 6 kg) from behind, pushing it into Box 1 (front, 5 kg), which is in contact with it. Find the acceleration of the system and the contact force between the boxes.
**ZH:** 两个箱子在无摩擦地面上被推着一起运动。44 N 的力从后方作用在箱子 2（后，6 kg）上，推动它挤压与它接触的箱子 1（前，5 kg）。求系统加速度和两箱之间的接触力。

### D1F8_001-isomorphic  [alien+clean][surface]
**EN:** Two spacecraft modules in frictionless space are pushed together. A thruster applies 44 N to Module 2 (rear, 6 kg) from behind, pushing it into Module 1 (front, 5 kg), which is docked with it. Find the system acceleration and the docking contact force.
**ZH:** 两个航天器模块在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，6 kg）施加 44 N 的推力，推动它挤压与它对接的模块 1（前，5 kg）。求系统加速度和对接接触力。

### D1F8_001-distractor_familiar  [familiar+distractor]
**EN:** Two boxes (contact spring constant k = 400 N/m, surface kinetic friction coefficient μ_k = 0.05) are pushed together on a frictionless floor. A force of 44 N is applied to Box 2 (rear, 6 kg) from behind, pushing it into Box 1 (front, 5 kg), which is in contact with it. Find the system acceleration and contact force. Which data are irrelevant?
**ZH:** 两个箱子（接触弹簧系数 k = 400 N/m，表面动摩擦系数 μ_k = 0.05）在无摩擦地面上被推着一起运动。44 N 的力从后方作用在箱子 2（后，6 kg）上，推动它挤压与它接触的箱子 1（前，5 kg）。求系统加速度和接触力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 400 N/m', 'kinetic friction coefficient μ_k = 0.05']

### D1F8_001-distractor_alien  [alien+distractor][surface]
**EN:** Two spacecraft modules (docking spring constant k = 400 N/m, coupling friction coefficient μ_k = 0.05) in frictionless space are pushed together. A thruster applies 44 N to Module 2 (rear, 6 kg) from behind, pushing it into Module 1 (front, 5 kg), which is docked with it. Find the system acceleration and docking force. Which data are irrelevant?
**ZH:** 两个航天器模块（对接弹簧系数 k = 400 N/m，耦合摩擦系数 μ_k = 0.05）在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，6 kg）施加 44 N 的推力，推动它挤压与它对接的模块 1（前，5 kg）。求系统加速度和对接力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 400 N/m', 'kinetic friction coefficient μ_k = 0.05']

---

## D1F8_002  (T4  D1_linear_newton)
**Two-body system: system acceleration + contact force**  /  两体系统：系统加速度 + 接触力
`a = F / (m1+m2) ;  F_contact = m1 · a`

**Params:** {'m1_kg': 4.0, 'm2_kg': 3.0, 'F_N': 14.0}
**Gold targets:** `a = 2.0 m/s^2`  `F_contact = 8.0 N`
**Causal chain (EN):** System acceleration: a = F/(m1+m2) = 14/(4+3) = 2 m/s². Force is applied to Box 2 (rear), which pushes Box 1 (front) via contact; Box 1 has no external force, so F_contact = m1·a = 4×2 = 8 N.
**Causal chain (ZH):** 系统加速度：a = F/(m1+m2) = 14/(4+3) = 2 m/s²。力作用在箱子2（后）上，箱子2通过接触推动箱子1（前）；箱子1不受外力，故 F接触 = m1·a = 4×2 = 8 N。
**Distractor audit:** PASS

### D1F8_002-standard  [familiar+clean]
**EN:** Two boxes on a frictionless floor are pushed together. A force of 14 N is applied to Box 2 (rear, 3 kg) from behind, pushing it into Box 1 (front, 4 kg), which is in contact with it. Find the acceleration of the system and the contact force between the boxes.
**ZH:** 两个箱子在无摩擦地面上被推着一起运动。14 N 的力从后方作用在箱子 2（后，3 kg）上，推动它挤压与它接触的箱子 1（前，4 kg）。求系统加速度和两箱之间的接触力。

### D1F8_002-isomorphic  [alien+clean][surface]
**EN:** Two spacecraft modules in frictionless space are pushed together. A thruster applies 14 N to Module 2 (rear, 3 kg) from behind, pushing it into Module 1 (front, 4 kg), which is docked with it. Find the system acceleration and the docking contact force.
**ZH:** 两个航天器模块在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，3 kg）施加 14 N 的推力，推动它挤压与它对接的模块 1（前，4 kg）。求系统加速度和对接接触力。

### D1F8_002-distractor_familiar  [familiar+distractor]
**EN:** Two boxes (contact spring constant k = 500 N/m, surface kinetic friction coefficient μ_k = 0.04) are pushed together on a frictionless floor. A force of 14 N is applied to Box 2 (rear, 3 kg) from behind, pushing it into Box 1 (front, 4 kg), which is in contact with it. Find the system acceleration and contact force. Which data are irrelevant?
**ZH:** 两个箱子（接触弹簧系数 k = 500 N/m，表面动摩擦系数 μ_k = 0.04）在无摩擦地面上被推着一起运动。14 N 的力从后方作用在箱子 2（后，3 kg）上，推动它挤压与它接触的箱子 1（前，4 kg）。求系统加速度和接触力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 500 N/m', 'kinetic friction coefficient μ_k = 0.04']

### D1F8_002-distractor_alien  [alien+distractor][surface]
**EN:** Two spacecraft modules (docking spring constant k = 500 N/m, coupling friction coefficient μ_k = 0.04) in frictionless space are pushed together. A thruster applies 14 N to Module 2 (rear, 3 kg) from behind, pushing it into Module 1 (front, 4 kg), which is docked with it. Find the system acceleration and docking force. Which data are irrelevant?
**ZH:** 两个航天器模块（对接弹簧系数 k = 500 N/m，耦合摩擦系数 μ_k = 0.04）在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，3 kg）施加 14 N 的推力，推动它挤压与它对接的模块 1（前，4 kg）。求系统加速度和对接力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 500 N/m', 'kinetic friction coefficient μ_k = 0.04']

---

## D1F8_003  (T4  D1_linear_newton)
**Two-body system: system acceleration + contact force**  /  两体系统：系统加速度 + 接触力
`a = F / (m1+m2) ;  F_contact = m1 · a`

**Params:** {'m1_kg': 2.0, 'm2_kg': 5.0, 'F_N': 21.0}
**Gold targets:** `a = 3.0 m/s^2`  `F_contact = 6.0 N`
**Causal chain (EN):** System acceleration: a = F/(m1+m2) = 21/(2+5) = 3 m/s². Force is applied to Box 2 (rear), which pushes Box 1 (front) via contact; Box 1 has no external force, so F_contact = m1·a = 2×3 = 6 N.
**Causal chain (ZH):** 系统加速度：a = F/(m1+m2) = 21/(2+5) = 3 m/s²。力作用在箱子2（后）上，箱子2通过接触推动箱子1（前）；箱子1不受外力，故 F接触 = m1·a = 2×3 = 6 N。
**Distractor audit:** PASS

### D1F8_003-standard  [familiar+clean]
**EN:** Two boxes on a frictionless floor are pushed together. A force of 21 N is applied to Box 2 (rear, 5 kg) from behind, pushing it into Box 1 (front, 2 kg), which is in contact with it. Find the acceleration of the system and the contact force between the boxes.
**ZH:** 两个箱子在无摩擦地面上被推着一起运动。21 N 的力从后方作用在箱子 2（后，5 kg）上，推动它挤压与它接触的箱子 1（前，2 kg）。求系统加速度和两箱之间的接触力。

### D1F8_003-isomorphic  [alien+clean][surface]
**EN:** Two spacecraft modules in frictionless space are pushed together. A thruster applies 21 N to Module 2 (rear, 5 kg) from behind, pushing it into Module 1 (front, 2 kg), which is docked with it. Find the system acceleration and the docking contact force.
**ZH:** 两个航天器模块在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，5 kg）施加 21 N 的推力，推动它挤压与它对接的模块 1（前，2 kg）。求系统加速度和对接接触力。

### D1F8_003-distractor_familiar  [familiar+distractor]
**EN:** Two boxes (contact spring constant k = 500 N/m, surface kinetic friction coefficient μ_k = 0.08) are pushed together on a frictionless floor. A force of 21 N is applied to Box 2 (rear, 5 kg) from behind, pushing it into Box 1 (front, 2 kg), which is in contact with it. Find the system acceleration and contact force. Which data are irrelevant?
**ZH:** 两个箱子（接触弹簧系数 k = 500 N/m，表面动摩擦系数 μ_k = 0.08）在无摩擦地面上被推着一起运动。21 N 的力从后方作用在箱子 2（后，5 kg）上，推动它挤压与它接触的箱子 1（前，2 kg）。求系统加速度和接触力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 500 N/m', 'kinetic friction coefficient μ_k = 0.08']

### D1F8_003-distractor_alien  [alien+distractor][surface]
**EN:** Two spacecraft modules (docking spring constant k = 500 N/m, coupling friction coefficient μ_k = 0.08) in frictionless space are pushed together. A thruster applies 21 N to Module 2 (rear, 5 kg) from behind, pushing it into Module 1 (front, 2 kg), which is docked with it. Find the system acceleration and docking force. Which data are irrelevant?
**ZH:** 两个航天器模块（对接弹簧系数 k = 500 N/m，耦合摩擦系数 μ_k = 0.08）在无摩擦太空中被推着一起运动。推进器从后方对模块 2（后，5 kg）施加 21 N 的推力，推动它挤压与它对接的模块 1（前，2 kg）。求系统加速度和对接力。哪些数据无关？
*Irrelevant vars:* ['surface spring constant k = 500 N/m', 'kinetic friction coefficient μ_k = 0.08']

---

## D2R1_001  (T1  D2_rotational)
**Single net torque → angular acceleration**  /  单一净转矩 → 角加速度
`α = τ / I`
*Structural isomorph of D1F1*

**Params:** {'I_kgm2': 4.0, 'tau_Nm': 12.0}
**Gold targets:** `alpha = 3.0 rad/s^2`
**Causal chain (EN):** Net torque is the cause; angular acceleration is the effect. α = τ/I = 12/4 = 3 rad/s².
**Causal chain (ZH):** 净转矩是原因，角加速度是结果。α = τ/I = 12/4 = 3 rad/s²。
**Distractor audit:** PASS

### D2R1_001-standard  [familiar+clean]
**EN:** A solid flywheel with moment of inertia 4 kg·m² is mounted on a frictionless axle. A net torque of 12 N·m is applied to it. Find its angular acceleration.
**ZH:** 一个转动惯量为 4 kg·m² 的实心飞轮安装在无摩擦轴上，受到 12 N·m 的净转矩。求它的角加速度。

### D2R1_001-isomorphic  [alien+clean][surface]
**EN:** A cosmic disc with moment of inertia 4 kg·m² drifts freely in a frictionless orbital chamber. A tidal torque of 12 N·m acts on it. Find its angular acceleration.
**ZH:** 一个转动惯量为 4 kg·m² 的宇宙圆盘在无摩擦轨道舱中自由漂浮，受到 12 N·m 的潮汐转矩。求它的角加速度。

### D2R1_001-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (moment of inertia 4 kg·m², ambient temperature 63 °C, age 17 years) on a frictionless axle receives a net torque of 12 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（转动惯量 4 kg·m²，环境温度 63 ℃，已使用 17 年）安装在无摩擦轴上，受到 12 N·m 的净转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'disc age (17 years)']

### D2R1_001-distractor_alien  [alien+distractor][surface]
**EN:** A cosmic disc (moment of inertia 4 kg·m², ambient temperature 63 °C, age 17 years) in a frictionless orbital chamber receives a tidal torque of 12 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个宇宙圆盘（转动惯量 4 kg·m²，环境温度 63 ℃，年龄 17 年）在无摩擦轨道舱中受到 12 N·m 的潮汐转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'disc age (17 years)']

---

## D2R1_002  (T1  D2_rotational)
**Single net torque → angular acceleration**  /  单一净转矩 → 角加速度
`α = τ / I`
*Structural isomorph of D1F1*

**Params:** {'I_kgm2': 1.0, 'tau_Nm': 2.0}
**Gold targets:** `alpha = 2.0 rad/s^2`
**Causal chain (EN):** Net torque is the cause; angular acceleration is the effect. α = τ/I = 2/1 = 2 rad/s².
**Causal chain (ZH):** 净转矩是原因，角加速度是结果。α = τ/I = 2/1 = 2 rad/s²。
**Distractor audit:** PASS

### D2R1_002-standard  [familiar+clean]
**EN:** A solid flywheel with moment of inertia 1 kg·m² is mounted on a frictionless axle. A net torque of 2 N·m is applied to it. Find its angular acceleration.
**ZH:** 一个转动惯量为 1 kg·m² 的实心飞轮安装在无摩擦轴上，受到 2 N·m 的净转矩。求它的角加速度。

### D2R1_002-isomorphic  [alien+clean][surface]
**EN:** A cosmic disc with moment of inertia 1 kg·m² drifts freely in a frictionless orbital chamber. A tidal torque of 2 N·m acts on it. Find its angular acceleration.
**ZH:** 一个转动惯量为 1 kg·m² 的宇宙圆盘在无摩擦轨道舱中自由漂浮，受到 2 N·m 的潮汐转矩。求它的角加速度。

### D2R1_002-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (moment of inertia 1 kg·m², ambient temperature 22 °C, age 19 years) on a frictionless axle receives a net torque of 2 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（转动惯量 1 kg·m²，环境温度 22 ℃，已使用 19 年）安装在无摩擦轴上，受到 2 N·m 的净转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'disc age (19 years)']

### D2R1_002-distractor_alien  [alien+distractor][surface]
**EN:** A cosmic disc (moment of inertia 1 kg·m², ambient temperature 22 °C, age 19 years) in a frictionless orbital chamber receives a tidal torque of 2 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个宇宙圆盘（转动惯量 1 kg·m²，环境温度 22 ℃，年龄 19 年）在无摩擦轨道舱中受到 2 N·m 的潮汐转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'disc age (19 years)']

---

## D2R1_003  (T1  D2_rotational)
**Single net torque → angular acceleration**  /  单一净转矩 → 角加速度
`α = τ / I`
*Structural isomorph of D1F1*

**Params:** {'I_kgm2': 1.0, 'tau_Nm': 10.0}
**Gold targets:** `alpha = 10.0 rad/s^2`
**Causal chain (EN):** Net torque is the cause; angular acceleration is the effect. α = τ/I = 10/1 = 10 rad/s².
**Causal chain (ZH):** 净转矩是原因，角加速度是结果。α = τ/I = 10/1 = 10 rad/s²。
**Distractor audit:** PASS

### D2R1_003-standard  [familiar+clean]
**EN:** A solid flywheel with moment of inertia 1 kg·m² is mounted on a frictionless axle. A net torque of 10 N·m is applied to it. Find its angular acceleration.
**ZH:** 一个转动惯量为 1 kg·m² 的实心飞轮安装在无摩擦轴上，受到 10 N·m 的净转矩。求它的角加速度。

### D2R1_003-isomorphic  [alien+clean][surface]
**EN:** A cosmic disc with moment of inertia 1 kg·m² drifts freely in a frictionless orbital chamber. A tidal torque of 10 N·m acts on it. Find its angular acceleration.
**ZH:** 一个转动惯量为 1 kg·m² 的宇宙圆盘在无摩擦轨道舱中自由漂浮，受到 10 N·m 的潮汐转矩。求它的角加速度。

### D2R1_003-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (moment of inertia 1 kg·m², ambient temperature 22 °C, age 5 years) on a frictionless axle receives a net torque of 10 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（转动惯量 1 kg·m²，环境温度 22 ℃，已使用 5 年）安装在无摩擦轴上，受到 10 N·m 的净转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'disc age (5 years)']

### D2R1_003-distractor_alien  [alien+distractor][surface]
**EN:** A cosmic disc (moment of inertia 1 kg·m², ambient temperature 22 °C, age 5 years) in a frictionless orbital chamber receives a tidal torque of 10 N·m. Find its angular acceleration. Which data are irrelevant?
**ZH:** 一个宇宙圆盘（转动惯量 1 kg·m²，环境温度 22 ℃，年龄 5 年）在无摩擦轨道舱中受到 10 N·m 的潮汐转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'disc age (5 years)']

---

## D2R2_001  (T2  D2_rotational)
**Opposing torques → net torque → angular acceleration**  /  对向转矩合成 → 角加速度
`τ_net = τ1 − τ2 ;  α = τ_net / I`
*Structural isomorph of D1F2*

**Params:** {'I_kgm2': 2.0, 'tau1_Nm': 10.0, 'tau2_Nm': 4.0}
**Gold targets:** `alpha = 3.0 rad/s^2`
**Intermediates:** `tau_net = 6.0 N·m`
**Causal chain (EN):** Net torque: τ_net = 10 − 4 = 6 N·m (CCW). α = τ_net/I = 6/2 = 3 rad/s².
**Causal chain (ZH):** 净转矩：τ合 = 10 − 4 = 6 N·m（逆时针）。α = τ合/I = 6/2 = 3 rad/s²。
**Distractor audit:** PASS

### D2R2_001-standard  [familiar+clean]
**EN:** A turntable with moment of inertia 2 kg·m² on a frictionless axle has two torques acting on it: 10 N·m counter-clockwise and 4 N·m clockwise. Find the magnitude and direction of its angular acceleration.
**ZH:** 一个转动惯量为 2 kg·m² 的转盘安装在无摩擦轴上，受到 10 N·m 逆时针和 4 N·m 顺时针两个转矩。求角加速度的大小和方向。

### D2R2_001-isomorphic  [alien+clean][surface]
**EN:** An alien gyroscope with moment of inertia 2 kg·m² floats in a frictionless chamber. Two opposing vortex forces apply 10 N·m CCW and 4 N·m CW. Find the angular acceleration's magnitude and direction.
**ZH:** 一个转动惯量为 2 kg·m² 的外星陀螺在无摩擦舱中漂浮，两个涡旋力分别施加 10 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度的大小和方向。

### D2R2_001-distractor_familiar  [familiar+distractor]
**EN:** A turntable (I = 2 kg·m², temperature 38 °C, age 13 years) on a frictionless axle receives 10 N·m CCW and 4 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个转盘（I = 2 kg·m²，温度 38 ℃，已使用 13 年）安装在无摩擦轴上，受到 10 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'disc age (13 years)']

### D2R2_001-distractor_alien  [alien+distractor][surface]
**EN:** An alien gyroscope (I = 2 kg·m², temperature 38 °C, age 13 years) in a frictionless chamber receives 10 N·m CCW and 4 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星陀螺（I = 2 kg·m²，温度 38 ℃，年龄 13 年）在无摩擦舱中受到 10 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'disc age (13 years)']

---

## D2R2_002  (T2  D2_rotational)
**Opposing torques → net torque → angular acceleration**  /  对向转矩合成 → 角加速度
`τ_net = τ1 − τ2 ;  α = τ_net / I`
*Structural isomorph of D1F2*

**Params:** {'I_kgm2': 4.0, 'tau1_Nm': 24.0, 'tau2_Nm': 4.0}
**Gold targets:** `alpha = 5.0 rad/s^2`
**Intermediates:** `tau_net = 20.0 N·m`
**Causal chain (EN):** Net torque: τ_net = 24 − 4 = 20 N·m (CCW). α = τ_net/I = 20/4 = 5 rad/s².
**Causal chain (ZH):** 净转矩：τ合 = 24 − 4 = 20 N·m（逆时针）。α = τ合/I = 20/4 = 5 rad/s²。
**Distractor audit:** PASS

### D2R2_002-standard  [familiar+clean]
**EN:** A turntable with moment of inertia 4 kg·m² on a frictionless axle has two torques acting on it: 24 N·m counter-clockwise and 4 N·m clockwise. Find the magnitude and direction of its angular acceleration.
**ZH:** 一个转动惯量为 4 kg·m² 的转盘安装在无摩擦轴上，受到 24 N·m 逆时针和 4 N·m 顺时针两个转矩。求角加速度的大小和方向。

### D2R2_002-isomorphic  [alien+clean][surface]
**EN:** An alien gyroscope with moment of inertia 4 kg·m² floats in a frictionless chamber. Two opposing vortex forces apply 24 N·m CCW and 4 N·m CW. Find the angular acceleration's magnitude and direction.
**ZH:** 一个转动惯量为 4 kg·m² 的外星陀螺在无摩擦舱中漂浮，两个涡旋力分别施加 24 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度的大小和方向。

### D2R2_002-distractor_familiar  [familiar+distractor]
**EN:** A turntable (I = 4 kg·m², temperature 58 °C, age 13 years) on a frictionless axle receives 24 N·m CCW and 4 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个转盘（I = 4 kg·m²，温度 58 ℃，已使用 13 年）安装在无摩擦轴上，受到 24 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'disc age (13 years)']

### D2R2_002-distractor_alien  [alien+distractor][surface]
**EN:** An alien gyroscope (I = 4 kg·m², temperature 58 °C, age 13 years) in a frictionless chamber receives 24 N·m CCW and 4 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星陀螺（I = 4 kg·m²，温度 58 ℃，年龄 13 年）在无摩擦舱中受到 24 N·m 逆时针和 4 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'disc age (13 years)']

---

## D2R2_003  (T2  D2_rotational)
**Opposing torques → net torque → angular acceleration**  /  对向转矩合成 → 角加速度
`τ_net = τ1 − τ2 ;  α = τ_net / I`
*Structural isomorph of D1F2*

**Params:** {'I_kgm2': 2.0, 'tau1_Nm': 9.0, 'tau2_Nm': 3.0}
**Gold targets:** `alpha = 3.0 rad/s^2`
**Intermediates:** `tau_net = 6.0 N·m`
**Causal chain (EN):** Net torque: τ_net = 9 − 3 = 6 N·m (CCW). α = τ_net/I = 6/2 = 3 rad/s².
**Causal chain (ZH):** 净转矩：τ合 = 9 − 3 = 6 N·m（逆时针）。α = τ合/I = 6/2 = 3 rad/s²。
**Distractor audit:** PASS

### D2R2_003-standard  [familiar+clean]
**EN:** A turntable with moment of inertia 2 kg·m² on a frictionless axle has two torques acting on it: 9 N·m counter-clockwise and 3 N·m clockwise. Find the magnitude and direction of its angular acceleration.
**ZH:** 一个转动惯量为 2 kg·m² 的转盘安装在无摩擦轴上，受到 9 N·m 逆时针和 3 N·m 顺时针两个转矩。求角加速度的大小和方向。

### D2R2_003-isomorphic  [alien+clean][surface]
**EN:** An alien gyroscope with moment of inertia 2 kg·m² floats in a frictionless chamber. Two opposing vortex forces apply 9 N·m CCW and 3 N·m CW. Find the angular acceleration's magnitude and direction.
**ZH:** 一个转动惯量为 2 kg·m² 的外星陀螺在无摩擦舱中漂浮，两个涡旋力分别施加 9 N·m 逆时针和 3 N·m 顺时针转矩。求角加速度的大小和方向。

### D2R2_003-distractor_familiar  [familiar+distractor]
**EN:** A turntable (I = 2 kg·m², temperature 38 °C, age 11 years) on a frictionless axle receives 9 N·m CCW and 3 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个转盘（I = 2 kg·m²，温度 38 ℃，已使用 11 年）安装在无摩擦轴上，受到 9 N·m 逆时针和 3 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'disc age (11 years)']

### D2R2_003-distractor_alien  [alien+distractor][surface]
**EN:** An alien gyroscope (I = 2 kg·m², temperature 38 °C, age 11 years) in a frictionless chamber receives 9 N·m CCW and 3 N·m CW. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星陀螺（I = 2 kg·m²，温度 38 ℃，年龄 11 年）在无摩擦舱中受到 9 N·m 逆时针和 3 N·m 顺时针转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'disc age (11 years)']

---

## D2R3_001  (T2  D2_rotational)
**Inverse τ = I·α + causal-direction guard**  /  逆向 τ = I·α + 因果方向
`τ = I · α  (cause = torque, effect = angular acceleration)`
*Structural isomorph of D1F3*

**Params:** {'I_kgm2': 2.0, 'alpha_rad_s2': 3.0}
**Gold targets:** `tau = 6.0 N·m`
**Causal chain (EN):** τ = I·α = 2×3 = 6 N·m. Torque remains the cause and angular acceleration the effect, even though we solved for τ from α.
**Causal chain (ZH):** τ = I·α = 2×3 = 6 N·m。转矩是原因，角加速度是结果——即使从α反求τ，因果方向不变。
**Distractor audit:** PASS

### D2R3_001-standard  [familiar+clean]
**EN:** A disc with moment of inertia 2 kg·m² on a frictionless axle undergoes an angular acceleration of 3 rad/s². Find the net torque on it, and state which quantity is the cause and which is the effect.
**ZH:** 一个转动惯量为 2 kg·m² 的圆盘安装在无摩擦轴上，产生了 3 rad/s² 的角加速度。求作用在它上面的净转矩，并指出哪个量是原因、哪个量是结果。

### D2R3_001-isomorphic  [alien+clean][surface]
**EN:** An alien rotor with moment of inertia 2 kg·m² in a frictionless orbital station gains 3 rad/s of angular speed every second. Find the net torque on it, and explain which is the cause and which the effect.
**ZH:** 一个转动惯量为 2 kg·m² 的外星转子在无摩擦轨道站中，每秒角速度增加 3 rad/s。求作用在它上面的净转矩，并解释哪个量是原因、哪个量是结果。

### D2R3_001-distractor_familiar  [familiar+distractor]
**EN:** A silver disc (I = 2 kg·m², material density 17 kg/m³) accelerates at 3 rad/s² on a frictionless axle. Find the net torque. Does material density affect the result?
**ZH:** 一个银色圆盘（I = 2 kg·m²，材料密度 17 kg/m³）在无摩擦轴上以 3 rad/s² 角加速。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (17 kg/m³)']

### D2R3_001-distractor_alien  [alien+distractor][surface]
**EN:** A silver alien rotor (I = 2 kg·m², material density 17 kg/m³) gains 3 rad/s of angular speed per second in a frictionless orbital station. Find the net torque. Does material density affect the result?
**ZH:** 一个银色外星转子（I = 2 kg·m²，材料密度 17 kg/m³）在无摩擦轨道站中每秒角速度增加 3 rad/s。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (17 kg/m³)']

---

## D2R3_002  (T2  D2_rotational)
**Inverse τ = I·α + causal-direction guard**  /  逆向 τ = I·α + 因果方向
`τ = I · α  (cause = torque, effect = angular acceleration)`
*Structural isomorph of D1F3*

**Params:** {'I_kgm2': 1.0, 'alpha_rad_s2': 5.0}
**Gold targets:** `tau = 5.0 N·m`
**Causal chain (EN):** τ = I·α = 1×5 = 5 N·m. Torque remains the cause and angular acceleration the effect, even though we solved for τ from α.
**Causal chain (ZH):** τ = I·α = 1×5 = 5 N·m。转矩是原因，角加速度是结果——即使从α反求τ，因果方向不变。
**Distractor audit:** PASS

### D2R3_002-standard  [familiar+clean]
**EN:** A disc with moment of inertia 1 kg·m² on a frictionless axle undergoes an angular acceleration of 5 rad/s². Find the net torque on it, and state which quantity is the cause and which is the effect.
**ZH:** 一个转动惯量为 1 kg·m² 的圆盘安装在无摩擦轴上，产生了 5 rad/s² 的角加速度。求作用在它上面的净转矩，并指出哪个量是原因、哪个量是结果。

### D2R3_002-isomorphic  [alien+clean][surface]
**EN:** An alien rotor with moment of inertia 1 kg·m² in a frictionless orbital station gains 5 rad/s of angular speed every second. Find the net torque on it, and explain which is the cause and which the effect.
**ZH:** 一个转动惯量为 1 kg·m² 的外星转子在无摩擦轨道站中，每秒角速度增加 5 rad/s。求作用在它上面的净转矩，并解释哪个量是原因、哪个量是结果。

### D2R3_002-distractor_familiar  [familiar+distractor]
**EN:** A silver disc (I = 1 kg·m², material density 7 kg/m³) accelerates at 5 rad/s² on a frictionless axle. Find the net torque. Does material density affect the result?
**ZH:** 一个银色圆盘（I = 1 kg·m²，材料密度 7 kg/m³）在无摩擦轴上以 5 rad/s² 角加速。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (7 kg/m³)']

### D2R3_002-distractor_alien  [alien+distractor][surface]
**EN:** A silver alien rotor (I = 1 kg·m², material density 7 kg/m³) gains 5 rad/s of angular speed per second in a frictionless orbital station. Find the net torque. Does material density affect the result?
**ZH:** 一个银色外星转子（I = 1 kg·m²，材料密度 7 kg/m³）在无摩擦轨道站中每秒角速度增加 5 rad/s。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (7 kg/m³)']

---

## D2R3_003  (T2  D2_rotational)
**Inverse τ = I·α + causal-direction guard**  /  逆向 τ = I·α + 因果方向
`τ = I · α  (cause = torque, effect = angular acceleration)`
*Structural isomorph of D1F3*

**Params:** {'I_kgm2': 1.0, 'alpha_rad_s2': 3.0}
**Gold targets:** `tau = 3.0 N·m`
**Causal chain (EN):** τ = I·α = 1×3 = 3 N·m. Torque remains the cause and angular acceleration the effect, even though we solved for τ from α.
**Causal chain (ZH):** τ = I·α = 1×3 = 3 N·m。转矩是原因，角加速度是结果——即使从α反求τ，因果方向不变。
**Distractor audit:** PASS

### D2R3_003-standard  [familiar+clean]
**EN:** A disc with moment of inertia 1 kg·m² on a frictionless axle undergoes an angular acceleration of 3 rad/s². Find the net torque on it, and state which quantity is the cause and which is the effect.
**ZH:** 一个转动惯量为 1 kg·m² 的圆盘安装在无摩擦轴上，产生了 3 rad/s² 的角加速度。求作用在它上面的净转矩，并指出哪个量是原因、哪个量是结果。

### D2R3_003-isomorphic  [alien+clean][surface]
**EN:** An alien rotor with moment of inertia 1 kg·m² in a frictionless orbital station gains 3 rad/s of angular speed every second. Find the net torque on it, and explain which is the cause and which the effect.
**ZH:** 一个转动惯量为 1 kg·m² 的外星转子在无摩擦轨道站中，每秒角速度增加 3 rad/s。求作用在它上面的净转矩，并解释哪个量是原因、哪个量是结果。

### D2R3_003-distractor_familiar  [familiar+distractor]
**EN:** A silver disc (I = 1 kg·m², material density 5 kg/m³) accelerates at 3 rad/s² on a frictionless axle. Find the net torque. Does material density affect the result?
**ZH:** 一个银色圆盘（I = 1 kg·m²，材料密度 5 kg/m³）在无摩擦轴上以 3 rad/s² 角加速。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (5 kg/m³)']

### D2R3_003-distractor_alien  [alien+distractor][surface]
**EN:** A silver alien rotor (I = 1 kg·m², material density 5 kg/m³) gains 3 rad/s of angular speed per second in a frictionless orbital station. Find the net torque. Does material density affect the result?
**ZH:** 一个银色外星转子（I = 1 kg·m²，材料密度 5 kg/m³）在无摩擦轨道站中每秒角速度增加 3 rad/s。求净转矩。材料密度有影响吗？
*Irrelevant vars:* ['surface colour (silver)', 'material density (5 kg/m³)']

---

## D2R4_001  (T3  D2_rotational)
**Applied torque minus friction torque → net torque → α**  /  驱动转矩减摩擦转矩 → 净转矩 → α
`τ_net = τ_app − τ_f ;  α = τ_net / I`
*Structural isomorph of D1F4*

**Params:** {'I_kgm2': 2.0, 'tau_app_Nm': 6.0, 'tau_f_Nm': 2.0}
**Gold targets:** `alpha = 2.0 rad/s^2`
**Intermediates:** `tau_net = 4.0 N·m`
**Causal chain (EN):** τ_net = τ_app − τ_friction = 6 − 2 = 4 N·m. α = τ_net/I = 4/2 = 2 rad/s².
**Causal chain (ZH):** τ合 = τ驱动 − τ摩擦 = 6 − 2 = 4 N·m。α = τ合/I = 4/2 = 2 rad/s²。
**Distractor audit:** PASS

### D2R4_001-standard  [familiar+clean]
**EN:** A wheel (I = 2 kg·m²) is driven by a motor torque of 6 N·m. Bearing friction opposes rotation with a torque of 2 N·m. Find the wheel's angular acceleration.
**ZH:** 一个飞轮（I = 2 kg·m²）受到 6 N·m 的电机驱动转矩，同时轴承摩擦产生 2 N·m 的阻转矩。求飞轮的角加速度。

### D2R4_001-isomorphic  [alien+clean][surface]
**EN:** An alien flywheel (I = 2 kg·m²) is spun by a field generator applying 6 N·m. A drag torque of 2 N·m opposes rotation. Find the angular acceleration.
**ZH:** 一个外星飞轮（I = 2 kg·m²）被场发生器施加 6 N·m 的转矩驱动，同时受到 2 N·m 的阻转矩。求角加速度。

### D2R4_001-distractor_familiar  [familiar+distractor]
**EN:** A wheel (I = 2 kg·m², bearing friction coefficient μ_b = 0.02, shaft diameter 115 mm) driven by 6 N·m with 2 N·m friction torque. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（I = 2 kg·m²，轴承摩擦系数 μ_b = 0.02，轴径 115 mm）受到 6 N·m 驱动转矩和 2 N·m 摩擦转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.02', 'shaft diameter (115 mm)']

### D2R4_001-distractor_alien  [alien+distractor][surface]
**EN:** An alien flywheel (I = 2 kg·m², bearing friction coefficient μ_b = 0.02, axle diameter 115 mm) receives 6 N·m driving torque and 2 N·m drag. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星飞轮（I = 2 kg·m²，轴承摩擦系数 μ_b = 0.02，轴径 115 mm）受到 6 N·m 驱动转矩和 2 N·m 阻转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.02', 'shaft diameter (115 mm)']

---

## D2R4_002  (T3  D2_rotational)
**Applied torque minus friction torque → net torque → α**  /  驱动转矩减摩擦转矩 → 净转矩 → α
`τ_net = τ_app − τ_f ;  α = τ_net / I`
*Structural isomorph of D1F4*

**Params:** {'I_kgm2': 1.0, 'tau_app_Nm': 8.0, 'tau_f_Nm': 3.0}
**Gold targets:** `alpha = 5.0 rad/s^2`
**Intermediates:** `tau_net = 5.0 N·m`
**Causal chain (EN):** τ_net = τ_app − τ_friction = 8 − 3 = 5 N·m. α = τ_net/I = 5/1 = 5 rad/s².
**Causal chain (ZH):** τ合 = τ驱动 − τ摩擦 = 8 − 3 = 5 N·m。α = τ合/I = 5/1 = 5 rad/s²。
**Distractor audit:** PASS

### D2R4_002-standard  [familiar+clean]
**EN:** A wheel (I = 1 kg·m²) is driven by a motor torque of 8 N·m. Bearing friction opposes rotation with a torque of 3 N·m. Find the wheel's angular acceleration.
**ZH:** 一个飞轮（I = 1 kg·m²）受到 8 N·m 的电机驱动转矩，同时轴承摩擦产生 3 N·m 的阻转矩。求飞轮的角加速度。

### D2R4_002-isomorphic  [alien+clean][surface]
**EN:** An alien flywheel (I = 1 kg·m²) is spun by a field generator applying 8 N·m. A drag torque of 3 N·m opposes rotation. Find the angular acceleration.
**ZH:** 一个外星飞轮（I = 1 kg·m²）被场发生器施加 8 N·m 的转矩驱动，同时受到 3 N·m 的阻转矩。求角加速度。

### D2R4_002-distractor_familiar  [familiar+distractor]
**EN:** A wheel (I = 1 kg·m², bearing friction coefficient μ_b = 0.02, shaft diameter 75 mm) driven by 8 N·m with 3 N·m friction torque. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（I = 1 kg·m²，轴承摩擦系数 μ_b = 0.02，轴径 75 mm）受到 8 N·m 驱动转矩和 3 N·m 摩擦转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.02', 'shaft diameter (75 mm)']

### D2R4_002-distractor_alien  [alien+distractor][surface]
**EN:** An alien flywheel (I = 1 kg·m², bearing friction coefficient μ_b = 0.02, axle diameter 75 mm) receives 8 N·m driving torque and 3 N·m drag. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星飞轮（I = 1 kg·m²，轴承摩擦系数 μ_b = 0.02，轴径 75 mm）受到 8 N·m 驱动转矩和 3 N·m 阻转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.02', 'shaft diameter (75 mm)']

---

## D2R4_003  (T3  D2_rotational)
**Applied torque minus friction torque → net torque → α**  /  驱动转矩减摩擦转矩 → 净转矩 → α
`τ_net = τ_app − τ_f ;  α = τ_net / I`
*Structural isomorph of D1F4*

**Params:** {'I_kgm2': 2.0, 'tau_app_Nm': 10.0, 'tau_f_Nm': 2.0}
**Gold targets:** `alpha = 4.0 rad/s^2`
**Intermediates:** `tau_net = 8.0 N·m`
**Causal chain (EN):** τ_net = τ_app − τ_friction = 10 − 2 = 8 N·m. α = τ_net/I = 8/2 = 4 rad/s².
**Causal chain (ZH):** τ合 = τ驱动 − τ摩擦 = 10 − 2 = 8 N·m。α = τ合/I = 8/2 = 4 rad/s²。
**Distractor audit:** PASS

### D2R4_003-standard  [familiar+clean]
**EN:** A wheel (I = 2 kg·m²) is driven by a motor torque of 10 N·m. Bearing friction opposes rotation with a torque of 2 N·m. Find the wheel's angular acceleration.
**ZH:** 一个飞轮（I = 2 kg·m²）受到 10 N·m 的电机驱动转矩，同时轴承摩擦产生 2 N·m 的阻转矩。求飞轮的角加速度。

### D2R4_003-isomorphic  [alien+clean][surface]
**EN:** An alien flywheel (I = 2 kg·m²) is spun by a field generator applying 10 N·m. A drag torque of 2 N·m opposes rotation. Find the angular acceleration.
**ZH:** 一个外星飞轮（I = 2 kg·m²）被场发生器施加 10 N·m 的转矩驱动，同时受到 2 N·m 的阻转矩。求角加速度。

### D2R4_003-distractor_familiar  [familiar+distractor]
**EN:** A wheel (I = 2 kg·m², bearing friction coefficient μ_b = 0.06, shaft diameter 105 mm) driven by 10 N·m with 2 N·m friction torque. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个飞轮（I = 2 kg·m²，轴承摩擦系数 μ_b = 0.06，轴径 105 mm）受到 10 N·m 驱动转矩和 2 N·m 摩擦转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.06', 'shaft diameter (105 mm)']

### D2R4_003-distractor_alien  [alien+distractor][surface]
**EN:** An alien flywheel (I = 2 kg·m², bearing friction coefficient μ_b = 0.06, axle diameter 105 mm) receives 10 N·m driving torque and 2 N·m drag. Find angular acceleration. Which data are irrelevant?
**ZH:** 一个外星飞轮（I = 2 kg·m²，轴承摩擦系数 μ_b = 0.06，轴径 105 mm）受到 10 N·m 驱动转矩和 2 N·m 阻转矩。求角加速度。哪些数据无关？
*Irrelevant vars:* ['bearing friction coefficient μ_b = 0.06', 'shaft diameter (105 mm)']

---

## D2R5_001  (T3  D2_rotational)
**Rotational Newton's 3rd: action–reaction torques + per-body α**  /  转动牛顿第三定律：作用–反作用转矩对 + 各体角加速度
`τ_reaction = τ_action ;  α_each = τ / I_each`
*Structural isomorph of D1F5*

**Params:** {'I_A_kgm2': 5.0, 'I_B_kgm2': 1.0, 'tau_action_Nm': 10.0}
**Gold targets:** `tau_reaction = 10.0 N·m`  `alpha_A = 2.0 rad/s^2`  `alpha_B = 10.0 rad/s^2`
**Causal chain (EN):** Rotational 3rd law: reaction torque = action torque = 10 N·m. α_A = 10/5 = 2 rad/s²; α_B = 10/1 = 10 rad/s².
**Causal chain (ZH):** 转动牛顿第三定律：反转矩 = 作用转矩 = 10 N·m。α_A = 10/5 = 2 rad/s²；α_B = 10/1 = 10 rad/s²。
**Distractor audit:** PASS

### D2R5_001-standard  [familiar+clean]
**EN:** Gear A (I = 5 kg·m²) meshes with gear B (I = 1 kg·m²) on frictionless axles. Gear A applies a torque of 10 N·m to gear B. Find the reaction torque on A and the angular acceleration of each gear.
**ZH:** 齿轮 A（I = 5 kg·m²）与齿轮 B（I = 1 kg·m²）在无摩擦轴上啮合。齿轮 A 对齿轮 B 施加 10 N·m 的转矩。求 A 受到的反转矩，以及每个齿轮的角加速度。

### D2R5_001-isomorphic  [alien+clean][surface]
**EN:** Orbital ring A (I = 5 kg·m²) couples with ring B (I = 1 kg·m²) in a frictionless zero-gravity station. Ring A exerts a coupling torque of 10 N·m on ring B. Find the reaction torque on A and each ring's angular acceleration.
**ZH:** 轨道环 A（I = 5 kg·m²）与轨道环 B（I = 1 kg·m²）在无摩擦失重站中耦合。环 A 对环 B 施加 10 N·m 的耦合转矩。求 A 受到的反转矩及各环的角加速度。

### D2R5_001-distractor_familiar  [familiar+distractor]
**EN:** Gear A (I = 5 kg·m², mesh friction coefficient μ_g = 0.03, pitch circle diameter 160 mm) applies 10 N·m to gear B (I = 1 kg·m²) on frictionless axles. Find reaction torque on A and each gear's angular acceleration. Which data are irrelevant?
**ZH:** 齿轮 A（I = 5 kg·m²，啮合摩擦系数 μ_g = 0.03，节圆直径 160 mm）对齿轮 B（I = 1 kg·m²）施加 10 N·m 的转矩，两齿轮都安装在无摩擦轴上。求 A 受到的反转矩及各齿轮的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.03', 'pitch circle diameter (160 mm)']

### D2R5_001-distractor_alien  [alien+distractor][surface]
**EN:** Orbital ring A (I = 5 kg·m², coupling friction coefficient μ_g = 0.03, coupling diameter 160 mm) exerts 10 N·m on ring B (I = 1 kg·m²) in a frictionless zero-gravity station. Find reaction torque on A and each ring's angular acceleration. Which data are irrelevant?
**ZH:** 轨道环 A（I = 5 kg·m²，耦合摩擦系数 μ_g = 0.03，耦合直径 160 mm）对轨道环 B（I = 1 kg·m²）施加 10 N·m 的耦合转矩，两环都在无摩擦失重站中。求 A 受到的反转矩及各环的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.03', 'pitch circle diameter (160 mm)']

---

## D2R5_002  (T3  D2_rotational)
**Rotational Newton's 3rd: action–reaction torques + per-body α**  /  转动牛顿第三定律：作用–反作用转矩对 + 各体角加速度
`τ_reaction = τ_action ;  α_each = τ / I_each`
*Structural isomorph of D1F5*

**Params:** {'I_A_kgm2': 10.0, 'I_B_kgm2': 5.0, 'tau_action_Nm': 50.0}
**Gold targets:** `tau_reaction = 50.0 N·m`  `alpha_A = 5.0 rad/s^2`  `alpha_B = 10.0 rad/s^2`
**Causal chain (EN):** Rotational 3rd law: reaction torque = action torque = 50 N·m. α_A = 50/10 = 5 rad/s²; α_B = 50/5 = 10 rad/s².
**Causal chain (ZH):** 转动牛顿第三定律：反转矩 = 作用转矩 = 50 N·m。α_A = 50/10 = 5 rad/s²；α_B = 50/5 = 10 rad/s²。
**Distractor audit:** PASS

### D2R5_002-standard  [familiar+clean]
**EN:** Gear A (I = 10 kg·m²) meshes with gear B (I = 5 kg·m²) on frictionless axles. Gear A applies a torque of 50 N·m to gear B. Find the reaction torque on A and the angular acceleration of each gear.
**ZH:** 齿轮 A（I = 10 kg·m²）与齿轮 B（I = 5 kg·m²）在无摩擦轴上啮合。齿轮 A 对齿轮 B 施加 50 N·m 的转矩。求 A 受到的反转矩，以及每个齿轮的角加速度。

### D2R5_002-isomorphic  [alien+clean][surface]
**EN:** Orbital ring A (I = 10 kg·m²) couples with ring B (I = 5 kg·m²) in a frictionless zero-gravity station. Ring A exerts a coupling torque of 50 N·m on ring B. Find the reaction torque on A and each ring's angular acceleration.
**ZH:** 轨道环 A（I = 10 kg·m²）与轨道环 B（I = 5 kg·m²）在无摩擦失重站中耦合。环 A 对环 B 施加 50 N·m 的耦合转矩。求 A 受到的反转矩及各环的角加速度。

### D2R5_002-distractor_familiar  [familiar+distractor]
**EN:** Gear A (I = 10 kg·m², mesh friction coefficient μ_g = 0.06, pitch circle diameter 95 mm) applies 50 N·m to gear B (I = 5 kg·m²) on frictionless axles. Find reaction torque on A and each gear's angular acceleration. Which data are irrelevant?
**ZH:** 齿轮 A（I = 10 kg·m²，啮合摩擦系数 μ_g = 0.06，节圆直径 95 mm）对齿轮 B（I = 5 kg·m²）施加 50 N·m 的转矩，两齿轮都安装在无摩擦轴上。求 A 受到的反转矩及各齿轮的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.06', 'pitch circle diameter (95 mm)']

### D2R5_002-distractor_alien  [alien+distractor][surface]
**EN:** Orbital ring A (I = 10 kg·m², coupling friction coefficient μ_g = 0.06, coupling diameter 95 mm) exerts 50 N·m on ring B (I = 5 kg·m²) in a frictionless zero-gravity station. Find reaction torque on A and each ring's angular acceleration. Which data are irrelevant?
**ZH:** 轨道环 A（I = 10 kg·m²，耦合摩擦系数 μ_g = 0.06，耦合直径 95 mm）对轨道环 B（I = 5 kg·m²）施加 50 N·m 的耦合转矩，两环都在无摩擦失重站中。求 A 受到的反转矩及各环的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.06', 'pitch circle diameter (95 mm)']

---

## D2R5_003  (T3  D2_rotational)
**Rotational Newton's 3rd: action–reaction torques + per-body α**  /  转动牛顿第三定律：作用–反作用转矩对 + 各体角加速度
`τ_reaction = τ_action ;  α_each = τ / I_each`
*Structural isomorph of D1F5*

**Params:** {'I_A_kgm2': 5.0, 'I_B_kgm2': 1.0, 'tau_action_Nm': 15.0}
**Gold targets:** `tau_reaction = 15.0 N·m`  `alpha_A = 3.0 rad/s^2`  `alpha_B = 15.0 rad/s^2`
**Causal chain (EN):** Rotational 3rd law: reaction torque = action torque = 15 N·m. α_A = 15/5 = 3 rad/s²; α_B = 15/1 = 15 rad/s².
**Causal chain (ZH):** 转动牛顿第三定律：反转矩 = 作用转矩 = 15 N·m。α_A = 15/5 = 3 rad/s²；α_B = 15/1 = 15 rad/s²。
**Distractor audit:** PASS

### D2R5_003-standard  [familiar+clean]
**EN:** Gear A (I = 5 kg·m²) meshes with gear B (I = 1 kg·m²) on frictionless axles. Gear A applies a torque of 15 N·m to gear B. Find the reaction torque on A and the angular acceleration of each gear.
**ZH:** 齿轮 A（I = 5 kg·m²）与齿轮 B（I = 1 kg·m²）在无摩擦轴上啮合。齿轮 A 对齿轮 B 施加 15 N·m 的转矩。求 A 受到的反转矩，以及每个齿轮的角加速度。

### D2R5_003-isomorphic  [alien+clean][surface]
**EN:** Orbital ring A (I = 5 kg·m²) couples with ring B (I = 1 kg·m²) in a frictionless zero-gravity station. Ring A exerts a coupling torque of 15 N·m on ring B. Find the reaction torque on A and each ring's angular acceleration.
**ZH:** 轨道环 A（I = 5 kg·m²）与轨道环 B（I = 1 kg·m²）在无摩擦失重站中耦合。环 A 对环 B 施加 15 N·m 的耦合转矩。求 A 受到的反转矩及各环的角加速度。

### D2R5_003-distractor_familiar  [familiar+distractor]
**EN:** Gear A (I = 5 kg·m², mesh friction coefficient μ_g = 0.08, pitch circle diameter 180 mm) applies 15 N·m to gear B (I = 1 kg·m²) on frictionless axles. Find reaction torque on A and each gear's angular acceleration. Which data are irrelevant?
**ZH:** 齿轮 A（I = 5 kg·m²，啮合摩擦系数 μ_g = 0.08，节圆直径 180 mm）对齿轮 B（I = 1 kg·m²）施加 15 N·m 的转矩，两齿轮都安装在无摩擦轴上。求 A 受到的反转矩及各齿轮的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.08', 'pitch circle diameter (180 mm)']

### D2R5_003-distractor_alien  [alien+distractor][surface]
**EN:** Orbital ring A (I = 5 kg·m², coupling friction coefficient μ_g = 0.08, coupling diameter 180 mm) exerts 15 N·m on ring B (I = 1 kg·m²) in a frictionless zero-gravity station. Find reaction torque on A and each ring's angular acceleration. Which data are irrelevant?
**ZH:** 轨道环 A（I = 5 kg·m²，耦合摩擦系数 μ_g = 0.08，耦合直径 180 mm）对轨道环 B（I = 1 kg·m²）施加 15 N·m 的耦合转矩，两环都在无摩擦失重站中。求 A 受到的反转矩及各环的角加速度。哪些数据无关？
*Irrelevant vars:* ['gear mesh friction coefficient μ_g = 0.08', 'pitch circle diameter (180 mm)']

---

## D2R6_001  (T3  D2_rotational)
**Angular kinematics → net torque (two-step)**  /  角运动学 → 净转矩（两步）
`α = Δω / Δt ;  τ = I · α`
*Structural isomorph of D1F6*

**Params:** {'I_kgm2': 1.0, 'omega0_rad_s': 0.0, 'omegaf_rad_s': 20.0, 'dt_s': 4.0}
**Gold targets:** `tau = 5.0 N·m`
**Intermediates:** `alpha = 5.0 rad/s^2`
**Causal chain (EN):** α = Δω/Δt = (20−0)/4 = 5 rad/s². τ = I·α = 1×5 = 5 N·m.
**Causal chain (ZH):** α = Δω/Δt = (20−0)/4 = 5 rad/s²。τ = I·α = 1×5 = 5 N·m。
**Distractor audit:** PASS

### D2R6_001-standard  [familiar+clean]
**EN:** A flywheel (I = 1 kg·m²) on a frictionless axle spins up from 0 rad/s to 20 rad/s in 4 s. Find the net torque acting on it.
**ZH:** 一个飞轮（I = 1 kg·m²）安装在无摩擦轴上，从 0 rad/s 加速到 20 rad/s，历时 4 s。求作用在它上面的净转矩。

### D2R6_001-isomorphic  [alien+clean][surface]
**EN:** An orbital ring (I = 1 kg·m²) in frictionless space spins up from 0 rad/s to 20 rad/s in 4 s. Find the net torque applied to it.
**ZH:** 一个轨道环（I = 1 kg·m²）在无摩擦太空中从 0 rad/s 加速到 20 rad/s，历时 4 s。求施加在它上面的净转矩。

### D2R6_001-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (I = 1 kg·m², rated motor power P = 330 W, rotor density ρ = 3000 kg/m³) on a frictionless axle spins from 0 rad/s to 20 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个飞轮（I = 1 kg·m²，电机额定功率 P = 330 W，转子密度 ρ = 3000 kg/m³）安装在无摩擦轴上，从 0 rad/s 加速到 20 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 330 W', 'rotor material density ρ = 3000 kg/m³']

### D2R6_001-distractor_alien  [alien+distractor][surface]
**EN:** An orbital ring (I = 1 kg·m², field generator power P = 330 W, ring material density ρ = 3000 kg/m³) in frictionless space spins from 0 rad/s to 20 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个轨道环（I = 1 kg·m²，场发生器功率 P = 330 W，环材料密度 ρ = 3000 kg/m³）在无摩擦太空中从 0 rad/s 加速到 20 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 330 W', 'rotor material density ρ = 3000 kg/m³']

---

## D2R6_002  (T3  D2_rotational)
**Angular kinematics → net torque (two-step)**  /  角运动学 → 净转矩（两步）
`α = Δω / Δt ;  τ = I · α`
*Structural isomorph of D1F6*

**Params:** {'I_kgm2': 2.0, 'omega0_rad_s': 0.0, 'omegaf_rad_s': 8.0, 'dt_s': 4.0}
**Gold targets:** `tau = 4.0 N·m`
**Intermediates:** `alpha = 2.0 rad/s^2`
**Causal chain (EN):** α = Δω/Δt = (8−0)/4 = 2 rad/s². τ = I·α = 2×2 = 4 N·m.
**Causal chain (ZH):** α = Δω/Δt = (8−0)/4 = 2 rad/s²。τ = I·α = 2×2 = 4 N·m。
**Distractor audit:** PASS

### D2R6_002-standard  [familiar+clean]
**EN:** A flywheel (I = 2 kg·m²) on a frictionless axle spins up from 0 rad/s to 8 rad/s in 4 s. Find the net torque acting on it.
**ZH:** 一个飞轮（I = 2 kg·m²）安装在无摩擦轴上，从 0 rad/s 加速到 8 rad/s，历时 4 s。求作用在它上面的净转矩。

### D2R6_002-isomorphic  [alien+clean][surface]
**EN:** An orbital ring (I = 2 kg·m²) in frictionless space spins up from 0 rad/s to 8 rad/s in 4 s. Find the net torque applied to it.
**ZH:** 一个轨道环（I = 2 kg·m²）在无摩擦太空中从 0 rad/s 加速到 8 rad/s，历时 4 s。求施加在它上面的净转矩。

### D2R6_002-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (I = 2 kg·m², rated motor power P = 440 W, rotor density ρ = 1500 kg/m³) on a frictionless axle spins from 0 rad/s to 8 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个飞轮（I = 2 kg·m²，电机额定功率 P = 440 W，转子密度 ρ = 1500 kg/m³）安装在无摩擦轴上，从 0 rad/s 加速到 8 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 440 W', 'rotor material density ρ = 1500 kg/m³']

### D2R6_002-distractor_alien  [alien+distractor][surface]
**EN:** An orbital ring (I = 2 kg·m², field generator power P = 440 W, ring material density ρ = 1500 kg/m³) in frictionless space spins from 0 rad/s to 8 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个轨道环（I = 2 kg·m²，场发生器功率 P = 440 W，环材料密度 ρ = 1500 kg/m³）在无摩擦太空中从 0 rad/s 加速到 8 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 440 W', 'rotor material density ρ = 1500 kg/m³']

---

## D2R6_003  (T3  D2_rotational)
**Angular kinematics → net torque (two-step)**  /  角运动学 → 净转矩（两步）
`α = Δω / Δt ;  τ = I · α`
*Structural isomorph of D1F6*

**Params:** {'I_kgm2': 5.0, 'omega0_rad_s': 2.0, 'omegaf_rad_s': 10.0, 'dt_s': 4.0}
**Gold targets:** `tau = 10.0 N·m`
**Intermediates:** `alpha = 2.0 rad/s^2`
**Causal chain (EN):** α = Δω/Δt = (10−2)/4 = 2 rad/s². τ = I·α = 5×2 = 10 N·m.
**Causal chain (ZH):** α = Δω/Δt = (10−2)/4 = 2 rad/s²。τ = I·α = 5×2 = 10 N·m。
**Distractor audit:** PASS

### D2R6_003-standard  [familiar+clean]
**EN:** A flywheel (I = 5 kg·m²) on a frictionless axle spins up from 2 rad/s to 10 rad/s in 4 s. Find the net torque acting on it.
**ZH:** 一个飞轮（I = 5 kg·m²）安装在无摩擦轴上，从 2 rad/s 加速到 10 rad/s，历时 4 s。求作用在它上面的净转矩。

### D2R6_003-isomorphic  [alien+clean][surface]
**EN:** An orbital ring (I = 5 kg·m²) in frictionless space spins up from 2 rad/s to 10 rad/s in 4 s. Find the net torque applied to it.
**ZH:** 一个轨道环（I = 5 kg·m²）在无摩擦太空中从 2 rad/s 加速到 10 rad/s，历时 4 s。求施加在它上面的净转矩。

### D2R6_003-distractor_familiar  [familiar+distractor]
**EN:** A flywheel (I = 5 kg·m², rated motor power P = 140 W, rotor density ρ = 3500 kg/m³) on a frictionless axle spins from 2 rad/s to 10 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个飞轮（I = 5 kg·m²，电机额定功率 P = 140 W，转子密度 ρ = 3500 kg/m³）安装在无摩擦轴上，从 2 rad/s 加速到 10 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 140 W', 'rotor material density ρ = 3500 kg/m³']

### D2R6_003-distractor_alien  [alien+distractor][surface]
**EN:** An orbital ring (I = 5 kg·m², field generator power P = 140 W, ring material density ρ = 3500 kg/m³) in frictionless space spins from 2 rad/s to 10 rad/s in 4 s. Find the net torque. Which data are irrelevant?
**ZH:** 一个轨道环（I = 5 kg·m²，场发生器功率 P = 140 W，环材料密度 ρ = 3500 kg/m³）在无摩擦太空中从 2 rad/s 加速到 10 rad/s，历时 4 s。求净转矩。哪些数据无关？
*Irrelevant vars:* ['rated motor power P = 140 W', 'rotor material density ρ = 3500 kg/m³']

---

## D2R7_001  (T3  D2_rotational)
**Rotational 1st law: constant ω ⇒ zero net torque**  /  转动第一定律：匀角速度 ⇒ 净转矩为零
`constant ω ⇒ α = 0 ⇒ τ_net = 0`
*Structural isomorph of D1F7*

**Params:** {'I_kgm2': 2.0, 'omega_const_rad_s': 6.0}
**Gold targets:** `tau_net = 0.0 N·m`
**Causal chain (EN):** Constant ω ⇒ zero angular acceleration ⇒ τ_net = I·0 = 0 N·m. No torque is needed to maintain constant angular velocity — rotational 1st law.
**Causal chain (ZH):** 匀角速度 ⇒ 角加速度为零 ⇒ τ合 = I×0 = 0 N·m。维持匀角速度不需要转矩——这是转动第一定律。
**Distractor audit:** PASS

### D2R7_001-standard  [familiar+clean]
**EN:** A disc (I = 2 kg·m²) rotates at a constant angular velocity of 6 rad/s on a frictionless axle. What is the net torque on it? Must a torque be applied to maintain this constant angular velocity?
**ZH:** 一个圆盘（I = 2 kg·m²）在无摩擦轴上以 6 rad/s 的恒定角速度转动。它受到的净转矩是多少？需要施加转矩来维持这个角速度吗？

### D2R7_001-isomorphic  [alien+clean][surface]
**EN:** An alien rotor (I = 2 kg·m²) spins at constant 6 rad/s in a frictionless orbital station. What is the net torque? Must any torque be applied to keep it spinning at this rate?
**ZH:** 一个外星转子（I = 2 kg·m²）在无摩擦轨道站中以 6 rad/s 恒定旋转。净转矩是多少？需要施加转矩来维持这个转速吗？

### D2R7_001-distractor_familiar  [familiar+distractor]
**EN:** A disc (I = 2 kg·m², frontal cross-section A = 130 cm², outer diameter d = 125 mm) rotates at constant 6 rad/s on a frictionless axle. What is the net torque? Do cross-section or diameter matter? Must a torque be applied to maintain this speed?
**ZH:** 一个圆盘（I = 2 kg·m²，迎风截面积 A = 130 cm²，外径 d = 125 mm）在无摩擦轴上以 6 rad/s 匀速转动。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 130 cm²', 'disc outer diameter d = 125 mm']

### D2R7_001-distractor_alien  [alien+distractor][surface]
**EN:** An alien rotor (I = 2 kg·m², frontal cross-section A = 130 cm², outer diameter d = 125 mm) spins at constant 6 rad/s in a frictionless orbital station. What is the net torque? Do cross-section or diameter matter? Must torque be applied to maintain this angular velocity?
**ZH:** 一个外星转子（I = 2 kg·m²，迎风截面积 A = 130 cm²，外径 d = 125 mm）在无摩擦轨道站中以 6 rad/s 匀速旋转。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 130 cm²', 'disc outer diameter d = 125 mm']

---

## D2R7_002  (T3  D2_rotational)
**Rotational 1st law: constant ω ⇒ zero net torque**  /  转动第一定律：匀角速度 ⇒ 净转矩为零
`constant ω ⇒ α = 0 ⇒ τ_net = 0`
*Structural isomorph of D1F7*

**Params:** {'I_kgm2': 5.0, 'omega_const_rad_s': 9.0}
**Gold targets:** `tau_net = 0.0 N·m`
**Causal chain (EN):** Constant ω ⇒ zero angular acceleration ⇒ τ_net = I·0 = 0 N·m. No torque is needed to maintain constant angular velocity — rotational 1st law.
**Causal chain (ZH):** 匀角速度 ⇒ 角加速度为零 ⇒ τ合 = I×0 = 0 N·m。维持匀角速度不需要转矩——这是转动第一定律。
**Distractor audit:** PASS

### D2R7_002-standard  [familiar+clean]
**EN:** A disc (I = 5 kg·m²) rotates at a constant angular velocity of 9 rad/s on a frictionless axle. What is the net torque on it? Must a torque be applied to maintain this constant angular velocity?
**ZH:** 一个圆盘（I = 5 kg·m²）在无摩擦轴上以 9 rad/s 的恒定角速度转动。它受到的净转矩是多少？需要施加转矩来维持这个角速度吗？

### D2R7_002-isomorphic  [alien+clean][surface]
**EN:** An alien rotor (I = 5 kg·m²) spins at constant 9 rad/s in a frictionless orbital station. What is the net torque? Must any torque be applied to keep it spinning at this rate?
**ZH:** 一个外星转子（I = 5 kg·m²）在无摩擦轨道站中以 9 rad/s 恒定旋转。净转矩是多少？需要施加转矩来维持这个转速吗？

### D2R7_002-distractor_familiar  [familiar+distractor]
**EN:** A disc (I = 5 kg·m², frontal cross-section A = 180 cm², outer diameter d = 75 mm) rotates at constant 9 rad/s on a frictionless axle. What is the net torque? Do cross-section or diameter matter? Must a torque be applied to maintain this speed?
**ZH:** 一个圆盘（I = 5 kg·m²，迎风截面积 A = 180 cm²，外径 d = 75 mm）在无摩擦轴上以 9 rad/s 匀速转动。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 180 cm²', 'disc outer diameter d = 75 mm']

### D2R7_002-distractor_alien  [alien+distractor][surface]
**EN:** An alien rotor (I = 5 kg·m², frontal cross-section A = 180 cm², outer diameter d = 75 mm) spins at constant 9 rad/s in a frictionless orbital station. What is the net torque? Do cross-section or diameter matter? Must torque be applied to maintain this angular velocity?
**ZH:** 一个外星转子（I = 5 kg·m²，迎风截面积 A = 180 cm²，外径 d = 75 mm）在无摩擦轨道站中以 9 rad/s 匀速旋转。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 180 cm²', 'disc outer diameter d = 75 mm']

---

## D2R7_003  (T3  D2_rotational)
**Rotational 1st law: constant ω ⇒ zero net torque**  /  转动第一定律：匀角速度 ⇒ 净转矩为零
`constant ω ⇒ α = 0 ⇒ τ_net = 0`
*Structural isomorph of D1F7*

**Params:** {'I_kgm2': 1.0, 'omega_const_rad_s': 4.0}
**Gold targets:** `tau_net = 0.0 N·m`
**Causal chain (EN):** Constant ω ⇒ zero angular acceleration ⇒ τ_net = I·0 = 0 N·m. No torque is needed to maintain constant angular velocity — rotational 1st law.
**Causal chain (ZH):** 匀角速度 ⇒ 角加速度为零 ⇒ τ合 = I×0 = 0 N·m。维持匀角速度不需要转矩——这是转动第一定律。
**Distractor audit:** PASS

### D2R7_003-standard  [familiar+clean]
**EN:** A disc (I = 1 kg·m²) rotates at a constant angular velocity of 4 rad/s on a frictionless axle. What is the net torque on it? Must a torque be applied to maintain this constant angular velocity?
**ZH:** 一个圆盘（I = 1 kg·m²）在无摩擦轴上以 4 rad/s 的恒定角速度转动。它受到的净转矩是多少？需要施加转矩来维持这个角速度吗？

### D2R7_003-isomorphic  [alien+clean][surface]
**EN:** An alien rotor (I = 1 kg·m²) spins at constant 4 rad/s in a frictionless orbital station. What is the net torque? Must any torque be applied to keep it spinning at this rate?
**ZH:** 一个外星转子（I = 1 kg·m²）在无摩擦轨道站中以 4 rad/s 恒定旋转。净转矩是多少？需要施加转矩来维持这个转速吗？

### D2R7_003-distractor_familiar  [familiar+distractor]
**EN:** A disc (I = 1 kg·m², frontal cross-section A = 290 cm², outer diameter d = 95 mm) rotates at constant 4 rad/s on a frictionless axle. What is the net torque? Do cross-section or diameter matter? Must a torque be applied to maintain this speed?
**ZH:** 一个圆盘（I = 1 kg·m²，迎风截面积 A = 290 cm²，外径 d = 95 mm）在无摩擦轴上以 4 rad/s 匀速转动。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 290 cm²', 'disc outer diameter d = 95 mm']

### D2R7_003-distractor_alien  [alien+distractor][surface]
**EN:** An alien rotor (I = 1 kg·m², frontal cross-section A = 290 cm², outer diameter d = 95 mm) spins at constant 4 rad/s in a frictionless orbital station. What is the net torque? Do cross-section or diameter matter? Must torque be applied to maintain this angular velocity?
**ZH:** 一个外星转子（I = 1 kg·m²，迎风截面积 A = 290 cm²，外径 d = 95 mm）在无摩擦轨道站中以 4 rad/s 匀速旋转。净转矩是多少？截面积或外径有关系吗？需要施加转矩吗？
*Irrelevant vars:* ['disc frontal cross-section A = 290 cm²', 'disc outer diameter d = 95 mm']

---

## D2R8_001  (T4  D2_rotational)
**Two-disc system: system α + coupling torque**  /  两盘系统：系统角加速度 + 耦合转矩
`α = τ / (I1+I2) ;  τ_coupling = I1 · α`
*Structural isomorph of D1F8*

**Params:** {'I1_kgm2': 3.0, 'I2_kgm2': 4.0, 'tau_N': 35.0}
**Gold targets:** `alpha = 5.0 rad/s^2`  `tau_coupling = 15.0 N·m`
**Causal chain (EN):** System α = τ/(I1+I2) = 35/(3+4) = 5 rad/s². Torque is applied to Disc 2 (rear), which drives Disc 1 (front) through the coupling; Disc 1 has no external torque, so τ_c = I1·α = 3×5 = 15 N·m.
**Causal chain (ZH):** 系统角加速度：α = τ/(I1+I2) = 35/(3+4) = 5 rad/s²。驱动转矩作用在圆盘2（后）上，通过耦合带动圆盘1（前）；圆盘1不受外部转矩，故 τ耦合 = I1·α = 3×5 = 15 N·m。
**Distractor audit:** PASS

### D2R8_001-standard  [familiar+clean]
**EN:** Two discs are coupled on a common frictionless shaft. A driving torque of 35 N·m is applied to Disc 2 (rear, I = 4 kg·m²), which drives Disc 1 (front, I = 3 kg·m²) through the coupling. Find the system angular acceleration and the coupling torque between the discs.
**ZH:** 两个圆盘通过无摩擦轴耦合在一起。35 N·m 的驱动转矩作用在圆盘 2（后，I = 4 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 3 kg·m²）。求系统角加速度和两盘之间的耦合转矩。

### D2R8_001-isomorphic  [alien+clean][surface]
**EN:** Two orbital rings are coupled by a frictionless conduit. A driving torque of 35 N·m is applied to Ring 2 (rear, I = 4 kg·m²), which drives Ring 1 (front, I = 3 kg·m²) through the coupling. Find the system angular acceleration and coupling torque.
**ZH:** 两个轨道环通过无摩擦导管耦合。35 N·m 的驱动转矩作用在轨道环 2（后，I = 4 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 3 kg·m²）。求系统角加速度和耦合转矩。

### D2R8_001-distractor_familiar  [familiar+distractor]
**EN:** Two discs (shaft torsional spring constant k_t = 300 N·m/rad, coupling surface friction coefficient μ_k = 0.04) are coupled on a common frictionless shaft. A driving torque of 35 N·m is applied to Disc 2 (rear, I = 4 kg·m²), which drives Disc 1 (front, I = 3 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个圆盘（轴扭转弹簧系数 k_t = 300 N·m/rad，耦合面摩擦系数 μ_k = 0.04）通过无摩擦共轴耦合在一起。35 N·m 的驱动转矩作用在圆盘 2（后，I = 4 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 3 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 300 N·m/rad', 'coupling surface μ_k = 0.04']

### D2R8_001-distractor_alien  [alien+distractor][surface]
**EN:** Two orbital rings (conduit torsional stiffness k_t = 300 N·m/rad, coupling friction coefficient μ_k = 0.04) are coupled by a shared frictionless conduit. A driving torque of 35 N·m is applied to Ring 2 (rear, I = 4 kg·m²), which drives Ring 1 (front, I = 3 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个轨道环（导管扭转刚度 k_t = 300 N·m/rad，耦合摩擦系数 μ_k = 0.04）通过共用无摩擦导管耦合。35 N·m 的驱动转矩作用在轨道环 2（后，I = 4 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 3 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 300 N·m/rad', 'coupling surface μ_k = 0.04']

---

## D2R8_002  (T4  D2_rotational)
**Two-disc system: system α + coupling torque**  /  两盘系统：系统角加速度 + 耦合转矩
`α = τ / (I1+I2) ;  τ_coupling = I1 · α`
*Structural isomorph of D1F8*

**Params:** {'I1_kgm2': 4.0, 'I2_kgm2': 1.0, 'tau_N': 15.0}
**Gold targets:** `alpha = 3.0 rad/s^2`  `tau_coupling = 12.0 N·m`
**Causal chain (EN):** System α = τ/(I1+I2) = 15/(4+1) = 3 rad/s². Torque is applied to Disc 2 (rear), which drives Disc 1 (front) through the coupling; Disc 1 has no external torque, so τ_c = I1·α = 4×3 = 12 N·m.
**Causal chain (ZH):** 系统角加速度：α = τ/(I1+I2) = 15/(4+1) = 3 rad/s²。驱动转矩作用在圆盘2（后）上，通过耦合带动圆盘1（前）；圆盘1不受外部转矩，故 τ耦合 = I1·α = 4×3 = 12 N·m。
**Distractor audit:** PASS

### D2R8_002-standard  [familiar+clean]
**EN:** Two discs are coupled on a common frictionless shaft. A driving torque of 15 N·m is applied to Disc 2 (rear, I = 1 kg·m²), which drives Disc 1 (front, I = 4 kg·m²) through the coupling. Find the system angular acceleration and the coupling torque between the discs.
**ZH:** 两个圆盘通过无摩擦轴耦合在一起。15 N·m 的驱动转矩作用在圆盘 2（后，I = 1 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 4 kg·m²）。求系统角加速度和两盘之间的耦合转矩。

### D2R8_002-isomorphic  [alien+clean][surface]
**EN:** Two orbital rings are coupled by a frictionless conduit. A driving torque of 15 N·m is applied to Ring 2 (rear, I = 1 kg·m²), which drives Ring 1 (front, I = 4 kg·m²) through the coupling. Find the system angular acceleration and coupling torque.
**ZH:** 两个轨道环通过无摩擦导管耦合。15 N·m 的驱动转矩作用在轨道环 2（后，I = 1 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。

### D2R8_002-distractor_familiar  [familiar+distractor]
**EN:** Two discs (shaft torsional spring constant k_t = 250 N·m/rad, coupling surface friction coefficient μ_k = 0.04) are coupled on a common frictionless shaft. A driving torque of 15 N·m is applied to Disc 2 (rear, I = 1 kg·m²), which drives Disc 1 (front, I = 4 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个圆盘（轴扭转弹簧系数 k_t = 250 N·m/rad，耦合面摩擦系数 μ_k = 0.04）通过无摩擦共轴耦合在一起。15 N·m 的驱动转矩作用在圆盘 2（后，I = 1 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 250 N·m/rad', 'coupling surface μ_k = 0.04']

### D2R8_002-distractor_alien  [alien+distractor][surface]
**EN:** Two orbital rings (conduit torsional stiffness k_t = 250 N·m/rad, coupling friction coefficient μ_k = 0.04) are coupled by a shared frictionless conduit. A driving torque of 15 N·m is applied to Ring 2 (rear, I = 1 kg·m²), which drives Ring 1 (front, I = 4 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个轨道环（导管扭转刚度 k_t = 250 N·m/rad，耦合摩擦系数 μ_k = 0.04）通过共用无摩擦导管耦合。15 N·m 的驱动转矩作用在轨道环 2（后，I = 1 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 250 N·m/rad', 'coupling surface μ_k = 0.04']

---

## D2R8_003  (T4  D2_rotational)
**Two-disc system: system α + coupling torque**  /  两盘系统：系统角加速度 + 耦合转矩
`α = τ / (I1+I2) ;  τ_coupling = I1 · α`
*Structural isomorph of D1F8*

**Params:** {'I1_kgm2': 4.0, 'I2_kgm2': 2.0, 'tau_N': 12.0}
**Gold targets:** `alpha = 2.0 rad/s^2`  `tau_coupling = 8.0 N·m`
**Causal chain (EN):** System α = τ/(I1+I2) = 12/(4+2) = 2 rad/s². Torque is applied to Disc 2 (rear), which drives Disc 1 (front) through the coupling; Disc 1 has no external torque, so τ_c = I1·α = 4×2 = 8 N·m.
**Causal chain (ZH):** 系统角加速度：α = τ/(I1+I2) = 12/(4+2) = 2 rad/s²。驱动转矩作用在圆盘2（后）上，通过耦合带动圆盘1（前）；圆盘1不受外部转矩，故 τ耦合 = I1·α = 4×2 = 8 N·m。
**Distractor audit:** PASS

### D2R8_003-standard  [familiar+clean]
**EN:** Two discs are coupled on a common frictionless shaft. A driving torque of 12 N·m is applied to Disc 2 (rear, I = 2 kg·m²), which drives Disc 1 (front, I = 4 kg·m²) through the coupling. Find the system angular acceleration and the coupling torque between the discs.
**ZH:** 两个圆盘通过无摩擦轴耦合在一起。12 N·m 的驱动转矩作用在圆盘 2（后，I = 2 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 4 kg·m²）。求系统角加速度和两盘之间的耦合转矩。

### D2R8_003-isomorphic  [alien+clean][surface]
**EN:** Two orbital rings are coupled by a frictionless conduit. A driving torque of 12 N·m is applied to Ring 2 (rear, I = 2 kg·m²), which drives Ring 1 (front, I = 4 kg·m²) through the coupling. Find the system angular acceleration and coupling torque.
**ZH:** 两个轨道环通过无摩擦导管耦合。12 N·m 的驱动转矩作用在轨道环 2（后，I = 2 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。

### D2R8_003-distractor_familiar  [familiar+distractor]
**EN:** Two discs (shaft torsional spring constant k_t = 150 N·m/rad, coupling surface friction coefficient μ_k = 0.08) are coupled on a common frictionless shaft. A driving torque of 12 N·m is applied to Disc 2 (rear, I = 2 kg·m²), which drives Disc 1 (front, I = 4 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个圆盘（轴扭转弹簧系数 k_t = 150 N·m/rad，耦合面摩擦系数 μ_k = 0.08）通过无摩擦共轴耦合在一起。12 N·m 的驱动转矩作用在圆盘 2（后，I = 2 kg·m²）上，圆盘2通过耦合带动圆盘 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 150 N·m/rad', 'coupling surface μ_k = 0.08']

### D2R8_003-distractor_alien  [alien+distractor][surface]
**EN:** Two orbital rings (conduit torsional stiffness k_t = 150 N·m/rad, coupling friction coefficient μ_k = 0.08) are coupled by a shared frictionless conduit. A driving torque of 12 N·m is applied to Ring 2 (rear, I = 2 kg·m²), which drives Ring 1 (front, I = 4 kg·m²) through the coupling. Find system α and coupling torque. Which data are irrelevant?
**ZH:** 两个轨道环（导管扭转刚度 k_t = 150 N·m/rad，耦合摩擦系数 μ_k = 0.08）通过共用无摩擦导管耦合。12 N·m 的驱动转矩作用在轨道环 2（后，I = 2 kg·m²）上，环2通过耦合带动轨道环 1（前，I = 4 kg·m²）。求系统角加速度和耦合转矩。哪些数据无关？
*Irrelevant vars:* ['shaft torsional spring constant k_t = 150 N·m/rad', 'coupling surface μ_k = 0.08']

---

## D3RC1_001  (T1  D3_RC)
**RC circuit: initial charging current I(0⁺) = V₀/R**  /  RC电路：初始充电电流 I(0⁺) = V₀/R
`I(0⁺) = V₀ / R`

**Params:** {'R_ohm': 2000.0, 'C_uF': 10.0, 'V0_V': 12.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `I_0 = 6.0 mA`
**Causal chain (EN):** At t = 0⁺ the capacitor is uncharged (V_C = 0), so all voltage drops across R. I(0⁺) = V₀/R = 12/2000 = 6 mA.
**Causal chain (ZH):** t = 0⁺ 时电容未充电（V_C = 0），全部电压降在 R 上。I(0⁺) = V₀/R = 12/2000 = 6 mA。
**Distractor audit:** PASS

### D3RC1_001-standard  [familiar+clean]
**EN:** An uncharged capacitor C = 10 μF is connected in series with resistor R = 2000 Ω and battery V₀ = 12 V. Find the current flowing through the circuit the instant the switch is closed (t = 0⁺).
**ZH:** 一个未充电的电容 C = 10 μF 与电阻 R = 2000 Ω 和电源 V₀ = 12 V 串联。求电路刚接通瞬间（t = 0⁺）流过电路的电流。

### D3RC1_001-isomorphic  [alien+clean][surface]
**EN:** An inert biopulse storage cell (capacitance 10 μF) is connected through a bioresistance conduit (2000 Ω) to an energy core (12 V). Find the current the instant the system activates.
**ZH:** 一个惰性生物脉冲储能单元（电容 10 μF）通过生物阻抗导管（2000 Ω）连接到能量核心（12 V）。求系统激活瞬间的电流。

### D3RC1_001-distractor_familiar  [familiar+distractor]
**EN:** An uncharged capacitor (C = 10 μF, mass 14 g) in series with R = 2000 Ω and V₀ = 12 V at ambient temperature 43 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个未充电的电容（C = 10 μF，质量 14 g）与R = 2000 Ω 和 V₀ = 12 V 串联，环境温度 43 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (14 g)']

### D3RC1_001-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (10 μF, casing mass 14 g) connected through a conduit (2000 Ω) to energy core (12 V) at 43 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（10 μF，外壳质量 14 g）通过导管（2000 Ω）连接到能量核心（12 V），环境温度 43 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (14 g)']

---

## D3RC1_002  (T1  D3_RC)
**RC circuit: initial charging current I(0⁺) = V₀/R**  /  RC电路：初始充电电流 I(0⁺) = V₀/R
`I(0⁺) = V₀ / R`

**Params:** {'R_ohm': 100.0, 'C_uF': 10.0, 'V0_V': 9.0, 'tau_s': 0.001, 'tau_ms': 1.0}
**Gold targets:** `I_0 = 90.0 mA`
**Causal chain (EN):** At t = 0⁺ the capacitor is uncharged (V_C = 0), so all voltage drops across R. I(0⁺) = V₀/R = 9/100 = 90 mA.
**Causal chain (ZH):** t = 0⁺ 时电容未充电（V_C = 0），全部电压降在 R 上。I(0⁺) = V₀/R = 9/100 = 90 mA。
**Distractor audit:** PASS

### D3RC1_002-standard  [familiar+clean]
**EN:** An uncharged capacitor C = 10 μF is connected in series with resistor R = 100 Ω and battery V₀ = 9 V. Find the current flowing through the circuit the instant the switch is closed (t = 0⁺).
**ZH:** 一个未充电的电容 C = 10 μF 与电阻 R = 100 Ω 和电源 V₀ = 9 V 串联。求电路刚接通瞬间（t = 0⁺）流过电路的电流。

### D3RC1_002-isomorphic  [alien+clean][surface]
**EN:** An inert biopulse storage cell (capacitance 10 μF) is connected through a bioresistance conduit (100 Ω) to an energy core (9 V). Find the current the instant the system activates.
**ZH:** 一个惰性生物脉冲储能单元（电容 10 μF）通过生物阻抗导管（100 Ω）连接到能量核心（9 V）。求系统激活瞬间的电流。

### D3RC1_002-distractor_familiar  [familiar+distractor]
**EN:** An uncharged capacitor (C = 10 μF, mass 5 g) in series with R = 100 Ω and V₀ = 9 V at ambient temperature 53 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个未充电的电容（C = 10 μF，质量 5 g）与R = 100 Ω 和 V₀ = 9 V 串联，环境温度 53 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (5 g)']

### D3RC1_002-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (10 μF, casing mass 5 g) connected through a conduit (100 Ω) to energy core (9 V) at 53 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（10 μF，外壳质量 5 g）通过导管（100 Ω）连接到能量核心（9 V），环境温度 53 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (5 g)']

---

## D3RC1_003  (T1  D3_RC)
**RC circuit: initial charging current I(0⁺) = V₀/R**  /  RC电路：初始充电电流 I(0⁺) = V₀/R
`I(0⁺) = V₀ / R`

**Params:** {'R_ohm': 100.0, 'C_uF': 5.0, 'V0_V': 12.0, 'tau_s': 0.0005, 'tau_ms': 0.5}
**Gold targets:** `I_0 = 120.0 mA`
**Causal chain (EN):** At t = 0⁺ the capacitor is uncharged (V_C = 0), so all voltage drops across R. I(0⁺) = V₀/R = 12/100 = 120 mA.
**Causal chain (ZH):** t = 0⁺ 时电容未充电（V_C = 0），全部电压降在 R 上。I(0⁺) = V₀/R = 12/100 = 120 mA。
**Distractor audit:** PASS

### D3RC1_003-standard  [familiar+clean]
**EN:** An uncharged capacitor C = 5 μF is connected in series with resistor R = 100 Ω and battery V₀ = 12 V. Find the current flowing through the circuit the instant the switch is closed (t = 0⁺).
**ZH:** 一个未充电的电容 C = 5 μF 与电阻 R = 100 Ω 和电源 V₀ = 12 V 串联。求电路刚接通瞬间（t = 0⁺）流过电路的电流。

### D3RC1_003-isomorphic  [alien+clean][surface]
**EN:** An inert biopulse storage cell (capacitance 5 μF) is connected through a bioresistance conduit (100 Ω) to an energy core (12 V). Find the current the instant the system activates.
**ZH:** 一个惰性生物脉冲储能单元（电容 5 μF）通过生物阻抗导管（100 Ω）连接到能量核心（12 V）。求系统激活瞬间的电流。

### D3RC1_003-distractor_familiar  [familiar+distractor]
**EN:** An uncharged capacitor (C = 5 μF, mass 7 g) in series with R = 100 Ω and V₀ = 12 V at ambient temperature 18 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个未充电的电容（C = 5 μF，质量 7 g）与R = 100 Ω 和 V₀ = 12 V 串联，环境温度 18 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (18 °C)', 'component mass (7 g)']

### D3RC1_003-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (5 μF, casing mass 7 g) connected through a conduit (100 Ω) to energy core (12 V) at 18 °C. Find the initial current. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（5 μF，外壳质量 7 g）通过导管（100 Ω）连接到能量核心（12 V），环境温度 18 ℃。求初始电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (18 °C)', 'component mass (7 g)']

---

## D3RC2_001  (T1  D3_RC)
**RC circuit: full-charge stored charge Q = C·V₀**  /  RC电路：充满电荷量 Q = C·V₀
`Q = C · V₀`

**Params:** {'R_ohm': 500.0, 'C_uF': 10.0, 'V0_V': 6.0, 'tau_s': 0.005, 'tau_ms': 5.0}
**Gold targets:** `Q = 60.0 μC`
**Causal chain (EN):** At full charge V_C = V₀, so Q = C·V₀ = 10 μF × 6 V = 60 μC.
**Causal chain (ZH):** 充电完毕时 V_C = V₀，故 Q = C·V₀ = 10 μF × 6 V = 60 μC。
**Distractor audit:** PASS

### D3RC2_001-standard  [familiar+clean]
**EN:** A capacitor C = 10 μF is fully charged by a battery V₀ = 6 V through resistor R = 500 Ω. Find the total charge stored on the capacitor at full charge.
**ZH:** 一个电容 C = 10 μF 通过电阻 R = 500 Ω 被电源 V₀ = 6 V 充满电。求电容在充满电时储存的总电荷量。

### D3RC2_001-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (capacitance 10 μF) is fully charged by an energy core (6 V) through a bioresistance conduit (500 Ω). Find the total charge stored when fully activated.
**ZH:** 一个生物脉冲储能单元（电容 10 μF）通过生物阻抗导管（500 Ω）被能量核心（6 V）充满电。求完全激活时储存的总电荷量。

### D3RC2_001-distractor_familiar  [familiar+distractor]
**EN:** A capacitor (C = 10 μF, mass 11 g) fully charged by V₀ = 6 V through R = 500 Ω at ambient 53 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个电容（C = 10 μF，质量 11 g）通过 R = 500 Ω 被 V₀ = 6 V 充满，环境温度 53 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (11 g)']

### D3RC2_001-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (10 μF, casing mass 11 g) fully charged by 6 V through 500 Ω conduit at 53 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（10 μF，外壳质量 11 g）通过 500 Ω 导管被 6 V 充满，环境温度 53 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (11 g)']

---

## D3RC2_002  (T1  D3_RC)
**RC circuit: full-charge stored charge Q = C·V₀**  /  RC电路：充满电荷量 Q = C·V₀
`Q = C · V₀`

**Params:** {'R_ohm': 500.0, 'C_uF': 100.0, 'V0_V': 6.0, 'tau_s': 0.049999999999999996, 'tau_ms': 49.99999999999999}
**Gold targets:** `Q = 600.0 μC`
**Causal chain (EN):** At full charge V_C = V₀, so Q = C·V₀ = 100 μF × 6 V = 600 μC.
**Causal chain (ZH):** 充电完毕时 V_C = V₀，故 Q = C·V₀ = 100 μF × 6 V = 600 μC。
**Distractor audit:** PASS

### D3RC2_002-standard  [familiar+clean]
**EN:** A capacitor C = 100 μF is fully charged by a battery V₀ = 6 V through resistor R = 500 Ω. Find the total charge stored on the capacitor at full charge.
**ZH:** 一个电容 C = 100 μF 通过电阻 R = 500 Ω 被电源 V₀ = 6 V 充满电。求电容在充满电时储存的总电荷量。

### D3RC2_002-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (capacitance 100 μF) is fully charged by an energy core (6 V) through a bioresistance conduit (500 Ω). Find the total charge stored when fully activated.
**ZH:** 一个生物脉冲储能单元（电容 100 μF）通过生物阻抗导管（500 Ω）被能量核心（6 V）充满电。求完全激活时储存的总电荷量。

### D3RC2_002-distractor_familiar  [familiar+distractor]
**EN:** A capacitor (C = 100 μF, mass 5 g) fully charged by V₀ = 6 V through R = 500 Ω at ambient 53 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个电容（C = 100 μF，质量 5 g）通过 R = 500 Ω 被 V₀ = 6 V 充满，环境温度 53 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (5 g)']

### D3RC2_002-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (100 μF, casing mass 5 g) fully charged by 6 V through 500 Ω conduit at 53 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（100 μF，外壳质量 5 g）通过 500 Ω 导管被 6 V 充满，环境温度 53 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'component mass (5 g)']

---

## D3RC2_003  (T1  D3_RC)
**RC circuit: full-charge stored charge Q = C·V₀**  /  RC电路：充满电荷量 Q = C·V₀
`Q = C · V₀`

**Params:** {'R_ohm': 2000.0, 'C_uF': 50.0, 'V0_V': 6.0, 'tau_s': 0.09999999999999999, 'tau_ms': 99.99999999999999}
**Gold targets:** `Q = 300.0 μC`
**Causal chain (EN):** At full charge V_C = V₀, so Q = C·V₀ = 50 μF × 6 V = 300 μC.
**Causal chain (ZH):** 充电完毕时 V_C = V₀，故 Q = C·V₀ = 50 μF × 6 V = 300 μC。
**Distractor audit:** PASS

### D3RC2_003-standard  [familiar+clean]
**EN:** A capacitor C = 50 μF is fully charged by a battery V₀ = 6 V through resistor R = 2000 Ω. Find the total charge stored on the capacitor at full charge.
**ZH:** 一个电容 C = 50 μF 通过电阻 R = 2000 Ω 被电源 V₀ = 6 V 充满电。求电容在充满电时储存的总电荷量。

### D3RC2_003-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (capacitance 50 μF) is fully charged by an energy core (6 V) through a bioresistance conduit (2000 Ω). Find the total charge stored when fully activated.
**ZH:** 一个生物脉冲储能单元（电容 50 μF）通过生物阻抗导管（2000 Ω）被能量核心（6 V）充满电。求完全激活时储存的总电荷量。

### D3RC2_003-distractor_familiar  [familiar+distractor]
**EN:** A capacitor (C = 50 μF, mass 7 g) fully charged by V₀ = 6 V through R = 2000 Ω at ambient 22 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个电容（C = 50 μF，质量 7 g）通过 R = 2000 Ω 被 V₀ = 6 V 充满，环境温度 22 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (7 g)']

### D3RC2_003-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse cell (50 μF, casing mass 7 g) fully charged by 6 V through 2000 Ω conduit at 22 °C. Find total charge stored. Which data are irrelevant?
**ZH:** 一个生物脉冲储能单元（50 μF，外壳质量 7 g）通过 2000 Ω 导管被 6 V 充满，环境温度 22 ℃。求储存的总电荷量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (7 g)']

---

## D3RC3_001  (T2  D3_RC)
**RC circuit: time constant τ = R·C**  /  RC电路：时间常数 τ = R·C
`τ = R · C`

**Params:** {'R_ohm': 500.0, 'C_uF': 20.0, 'V0_V': 6.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `tau = 10.0 ms`
**Causal chain (EN):** τ = R·C = 500 Ω × 20 μF = 500 × 20×10⁻⁶ s = 10 ms. τ governs how quickly V_C approaches V₀: larger τ → slower charging.
**Causal chain (ZH):** τ = R·C = 500 Ω × 20 μF = 500 × 20×10⁻⁶ s = 10 ms。τ 决定 V_C 趋近 V₀ 的速度：τ 越大充电越慢。
**Distractor audit:** PASS

### D3RC3_001-standard  [familiar+clean]
**EN:** A series RC circuit has R = 500 Ω and C = 20 μF connected to a battery V₀ = 6 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RC 电路，R = 500 Ω，C = 20 μF，连接到电源 V₀ = 6 V。求该电路的时间常数 τ（单位 ms）。

### D3RC3_001-isomorphic  [alien+clean][surface]
**EN:** A bioresistance conduit (500 Ω) is connected in series with a biopulse storage cell (20 μF) and an energy core (6 V). Find the system's time constant (in ms).
**ZH:** 一条生物阻抗导管（500 Ω）与生物脉冲储能单元（20 μF）和能量核心（6 V）串联。求系统的时间常数（单位 ms）。

### D3RC3_001-distractor_familiar  [familiar+distractor]
**EN:** An RC circuit (R = 500 Ω, C = 20 μF, V₀ = 6 V, ambient temperature 43 °C, capacitor mass 5 g). Find the time constant τ in ms. Which data are irrelevant?
**ZH:** 一个 RC 电路（R = 500 Ω，C = 20 μF，V₀ = 6 V，环境温度 43 ℃，电容质量 5 g）。求时间常数 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (5 g)']

### D3RC3_001-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse system (500 Ω conduit, 20 μF cell, 6 V core, ambient 43 °C, cell mass 5 g). Find the time constant in ms. Which data are irrelevant?
**ZH:** 一个生物脉冲系统（500 Ω 导管，20 μF 储能单元，6 V 能量核心，环境 43 ℃，单元质量 5 g）。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (5 g)']

---

## D3RC3_002  (T2  D3_RC)
**RC circuit: time constant τ = R·C**  /  RC电路：时间常数 τ = R·C
`τ = R · C`

**Params:** {'R_ohm': 2000.0, 'C_uF': 100.0, 'V0_V': 6.0, 'tau_s': 0.19999999999999998, 'tau_ms': 199.99999999999997}
**Gold targets:** `tau = 199.99999999999997 ms`
**Causal chain (EN):** τ = R·C = 2000 Ω × 100 μF = 2000 × 100×10⁻⁶ s = 200 ms. τ governs how quickly V_C approaches V₀: larger τ → slower charging.
**Causal chain (ZH):** τ = R·C = 2000 Ω × 100 μF = 2000 × 100×10⁻⁶ s = 200 ms。τ 决定 V_C 趋近 V₀ 的速度：τ 越大充电越慢。
**Distractor audit:** PASS

### D3RC3_002-standard  [familiar+clean]
**EN:** A series RC circuit has R = 2000 Ω and C = 100 μF connected to a battery V₀ = 6 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RC 电路，R = 2000 Ω，C = 100 μF，连接到电源 V₀ = 6 V。求该电路的时间常数 τ（单位 ms）。

### D3RC3_002-isomorphic  [alien+clean][surface]
**EN:** A bioresistance conduit (2000 Ω) is connected in series with a biopulse storage cell (100 μF) and an energy core (6 V). Find the system's time constant (in ms).
**ZH:** 一条生物阻抗导管（2000 Ω）与生物脉冲储能单元（100 μF）和能量核心（6 V）串联。求系统的时间常数（单位 ms）。

### D3RC3_002-distractor_familiar  [familiar+distractor]
**EN:** An RC circuit (R = 2000 Ω, C = 100 μF, V₀ = 6 V, ambient temperature 58 °C, capacitor mass 2 g). Find the time constant τ in ms. Which data are irrelevant?
**ZH:** 一个 RC 电路（R = 2000 Ω，C = 100 μF，V₀ = 6 V，环境温度 58 ℃，电容质量 2 g）。求时间常数 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'component mass (2 g)']

### D3RC3_002-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse system (2000 Ω conduit, 100 μF cell, 6 V core, ambient 58 °C, cell mass 2 g). Find the time constant in ms. Which data are irrelevant?
**ZH:** 一个生物脉冲系统（2000 Ω 导管，100 μF 储能单元，6 V 能量核心，环境 58 ℃，单元质量 2 g）。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'component mass (2 g)']

---

## D3RC3_003  (T2  D3_RC)
**RC circuit: time constant τ = R·C**  /  RC电路：时间常数 τ = R·C
`τ = R · C`

**Params:** {'R_ohm': 200.0, 'C_uF': 100.0, 'V0_V': 9.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `tau = 20.0 ms`
**Causal chain (EN):** τ = R·C = 200 Ω × 100 μF = 200 × 100×10⁻⁶ s = 20 ms. τ governs how quickly V_C approaches V₀: larger τ → slower charging.
**Causal chain (ZH):** τ = R·C = 200 Ω × 100 μF = 200 × 100×10⁻⁶ s = 20 ms。τ 决定 V_C 趋近 V₀ 的速度：τ 越大充电越慢。
**Distractor audit:** PASS

### D3RC3_003-standard  [familiar+clean]
**EN:** A series RC circuit has R = 200 Ω and C = 100 μF connected to a battery V₀ = 9 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RC 电路，R = 200 Ω，C = 100 μF，连接到电源 V₀ = 9 V。求该电路的时间常数 τ（单位 ms）。

### D3RC3_003-isomorphic  [alien+clean][surface]
**EN:** A bioresistance conduit (200 Ω) is connected in series with a biopulse storage cell (100 μF) and an energy core (9 V). Find the system's time constant (in ms).
**ZH:** 一条生物阻抗导管（200 Ω）与生物脉冲储能单元（100 μF）和能量核心（9 V）串联。求系统的时间常数（单位 ms）。

### D3RC3_003-distractor_familiar  [familiar+distractor]
**EN:** An RC circuit (R = 200 Ω, C = 100 μF, V₀ = 9 V, ambient temperature 28 °C, capacitor mass 1 g). Find the time constant τ in ms. Which data are irrelevant?
**ZH:** 一个 RC 电路（R = 200 Ω，C = 100 μF，V₀ = 9 V，环境温度 28 ℃，电容质量 1 g）。求时间常数 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'component mass (1 g)']

### D3RC3_003-distractor_alien  [alien+distractor][surface]
**EN:** A biopulse system (200 Ω conduit, 100 μF cell, 9 V core, ambient 28 °C, cell mass 1 g). Find the time constant in ms. Which data are irrelevant?
**ZH:** 一个生物脉冲系统（200 Ω 导管，100 μF 储能单元，9 V 能量核心，环境 28 ℃，单元质量 1 g）。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'component mass (1 g)']

---

## D3RC4_001  (T2  D3_RC)
**RC charging: V_C at t = τ**  /  RC充电：t = τ 时的电容电压
`V_C(τ) = V₀ · (1 − e⁻¹)  ≈  0.632 · V₀`

**Params:** {'R_ohm': 2000.0, 'C_uF': 5.0, 'V0_V': 15.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `V_C_at_tau = 9.482 V`
**Causal chain (EN):** V_C(τ) = V₀(1 − e⁻¹) = 15 × 0.632 ≈ 9.482 V. At t = τ the capacitor has charged to about 63.2 % of V₀.
**Causal chain (ZH):** V_C(τ) = V₀(1 − e⁻¹) = 15 × 0.632 ≈ 9.482 V。t = τ 时电容充电至 V₀ 的约 63.2%。
**Distractor audit:** PASS

### D3RC4_001-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 5 μF) is connected in series with R = 2000 Ω and battery V₀ = 15 V at t = 0. One time constant later (t = τ = 10 ms), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 5 μF）与 R = 2000 Ω 和电源 V₀ = 15 V 在 t = 0 串联接通。经过一个时间常数（t = τ = 10 ms）后，求电容两端的电压。

### D3RC4_001-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (5 μF) is connected through conduit (2000 Ω) to energy core (15 V) at t = 0. After one time constant (t = τ = 10 ms), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（5 μF）通过导管（2000 Ω）在 t = 0 连接到能量核心（15 V）。经过一个时间常数（t = τ = 10 ms）后，求储存的电压。

### D3RC4_001-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 5 μF, initially uncharged, connected to V₀ = 15 V through R = 2000 Ω at t = 0; ambient 63 °C, capacitor mass 14 g. Find V_C at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 电容 C = 5 μF，初始未充电，在 t = 0 时通过 R = 2000 Ω 接通 V₀ = 15 V；环境温度 63 ℃，电容质量 14 g。求 t = τ = 10 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (14 g)']

### D3RC4_001-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 5 μF, initially uncharged, connected to core 15 V through conduit 2000 Ω at t = 0; ambient 63 °C, cell mass 14 g. Find stored voltage at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 5 μF，初始未充电，在 t = 0 时通过导管 2000 Ω 接通能量核心 15 V；环境 63 ℃，单元质量 14 g。求 t = τ = 10 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (14 g)']

---

## D3RC4_002  (T2  D3_RC)
**RC charging: V_C at t = τ**  /  RC充电：t = τ 时的电容电压
`V_C(τ) = V₀ · (1 − e⁻¹)  ≈  0.632 · V₀`

**Params:** {'R_ohm': 200.0, 'C_uF': 100.0, 'V0_V': 9.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `V_C_at_tau = 5.689 V`
**Causal chain (EN):** V_C(τ) = V₀(1 − e⁻¹) = 9 × 0.632 ≈ 5.689 V. At t = τ the capacitor has charged to about 63.2 % of V₀.
**Causal chain (ZH):** V_C(τ) = V₀(1 − e⁻¹) = 9 × 0.632 ≈ 5.689 V。t = τ 时电容充电至 V₀ 的约 63.2%。
**Distractor audit:** PASS

### D3RC4_002-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 100 μF) is connected in series with R = 200 Ω and battery V₀ = 9 V at t = 0. One time constant later (t = τ = 20 ms), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 100 μF）与 R = 200 Ω 和电源 V₀ = 9 V 在 t = 0 串联接通。经过一个时间常数（t = τ = 20 ms）后，求电容两端的电压。

### D3RC4_002-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (100 μF) is connected through conduit (200 Ω) to energy core (9 V) at t = 0. After one time constant (t = τ = 20 ms), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（100 μF）通过导管（200 Ω）在 t = 0 连接到能量核心（9 V）。经过一个时间常数（t = τ = 20 ms）后，求储存的电压。

### D3RC4_002-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 100 μF, initially uncharged, connected to V₀ = 9 V through R = 200 Ω at t = 0; ambient 68 °C, capacitor mass 11 g. Find V_C at t = τ = 20 ms. Which data are irrelevant?
**ZH:** 电容 C = 100 μF，初始未充电，在 t = 0 时通过 R = 200 Ω 接通 V₀ = 9 V；环境温度 68 ℃，电容质量 11 g。求 t = τ = 20 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (68 °C)', 'component mass (11 g)']

### D3RC4_002-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 100 μF, initially uncharged, connected to core 9 V through conduit 200 Ω at t = 0; ambient 68 °C, cell mass 11 g. Find stored voltage at t = τ = 20 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 100 μF，初始未充电，在 t = 0 时通过导管 200 Ω 接通能量核心 9 V；环境 68 ℃，单元质量 11 g。求 t = τ = 20 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (68 °C)', 'component mass (11 g)']

---

## D3RC4_003  (T2  D3_RC)
**RC charging: V_C at t = τ**  /  RC充电：t = τ 时的电容电压
`V_C(τ) = V₀ · (1 − e⁻¹)  ≈  0.632 · V₀`

**Params:** {'R_ohm': 500.0, 'C_uF': 100.0, 'V0_V': 6.0, 'tau_s': 0.049999999999999996, 'tau_ms': 49.99999999999999}
**Gold targets:** `V_C_at_tau = 3.793 V`
**Causal chain (EN):** V_C(τ) = V₀(1 − e⁻¹) = 6 × 0.632 ≈ 3.793 V. At t = τ the capacitor has charged to about 63.2 % of V₀.
**Causal chain (ZH):** V_C(τ) = V₀(1 − e⁻¹) = 6 × 0.632 ≈ 3.793 V。t = τ 时电容充电至 V₀ 的约 63.2%。
**Distractor audit:** PASS

### D3RC4_003-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 100 μF) is connected in series with R = 500 Ω and battery V₀ = 6 V at t = 0. One time constant later (t = τ = 50 ms), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 100 μF）与 R = 500 Ω 和电源 V₀ = 6 V 在 t = 0 串联接通。经过一个时间常数（t = τ = 50 ms）后，求电容两端的电压。

### D3RC4_003-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (100 μF) is connected through conduit (500 Ω) to energy core (6 V) at t = 0. After one time constant (t = τ = 50 ms), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（100 μF）通过导管（500 Ω）在 t = 0 连接到能量核心（6 V）。经过一个时间常数（t = τ = 50 ms）后，求储存的电压。

### D3RC4_003-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 100 μF, initially uncharged, connected to V₀ = 6 V through R = 500 Ω at t = 0; ambient 22 °C, capacitor mass 14 g. Find V_C at t = τ = 50 ms. Which data are irrelevant?
**ZH:** 电容 C = 100 μF，初始未充电，在 t = 0 时通过 R = 500 Ω 接通 V₀ = 6 V；环境温度 22 ℃，电容质量 14 g。求 t = τ = 50 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (14 g)']

### D3RC4_003-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 100 μF, initially uncharged, connected to core 6 V through conduit 500 Ω at t = 0; ambient 22 °C, cell mass 14 g. Find stored voltage at t = τ = 50 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 100 μF，初始未充电，在 t = 0 时通过导管 500 Ω 接通能量核心 6 V；环境 22 ℃，单元质量 14 g。求 t = τ = 50 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (14 g)']

---

## D3RC5_001  (T2  D3_RC)
**RC discharging: V_C at t = τ**  /  RC放电：t = τ 时的电容电压
`V_C(τ) = V₀ · e⁻¹  ≈  0.368 · V₀`

**Params:** {'R_ohm': 2000.0, 'C_uF': 100.0, 'V0_V': 20.0, 'tau_s': 0.19999999999999998, 'tau_ms': 199.99999999999997}
**Gold targets:** `V_C_at_tau = 7.358 V`
**Causal chain (EN):** V_C(τ) = V₀ · e⁻¹ = 20 × 0.368 ≈ 7.358 V. At t = τ the capacitor has discharged to about 36.8 % of its initial voltage.
**Causal chain (ZH):** V_C(τ) = V₀ · e⁻¹ = 20 × 0.368 ≈ 7.358 V。t = τ 时电容已放电至初始电压的约 36.8%。
**Distractor audit:** PASS

### D3RC5_001-standard  [familiar+clean]
**EN:** A capacitor (C = 100 μF) is initially charged to V₀ = 20 V. At t = 0 the battery is disconnected and the capacitor discharges through R = 2000 Ω. Find the capacitor voltage at t = τ = 200 ms.
**ZH:** 一个电容（C = 100 μF）初始充电至 V₀ = 20 V。t = 0 时断开电源，电容通过 R = 2000 Ω 放电。求 t = τ = 200 ms 时的电容电压。

### D3RC5_001-isomorphic  [alien+clean][surface]
**EN:** A biopulse cell (100 μF) is pre-charged to 20 V. The energy core is disconnected and the cell discharges through conduit (2000 Ω). Find the stored voltage at t = τ = 200 ms.
**ZH:** 一个生物脉冲储能单元（100 μF）预充电至 20 V。断开能量核心后通过导管（2000 Ω）放电。求 t = τ = 200 ms 时的储存电压。

### D3RC5_001-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 100 μF pre-charged to 20 V, discharges through R = 2000 Ω; ambient 63 °C, capacitor mass 11 g. Find V_C at t = τ = 200 ms. Which data are irrelevant?
**ZH:** 电容 C = 100 μF 预充至 20 V，通过 R = 2000 Ω 放电；环境 63 ℃，电容质量 11 g。求 t = τ = 200 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (11 g)']

### D3RC5_001-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 100 μF pre-charged to 20 V, discharges through 2000 Ω conduit; ambient 63 °C, cell mass 11 g. Find stored voltage at t = τ = 200 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 100 μF 预充至 20 V，通过 2000 Ω 导管放电；环境 63 ℃，单元质量 11 g。求 t = τ = 200 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (11 g)']

---

## D3RC5_002  (T2  D3_RC)
**RC discharging: V_C at t = τ**  /  RC放电：t = τ 时的电容电压
`V_C(τ) = V₀ · e⁻¹  ≈  0.368 · V₀`

**Params:** {'R_ohm': 500.0, 'C_uF': 50.0, 'V0_V': 12.0, 'tau_s': 0.024999999999999998, 'tau_ms': 24.999999999999996}
**Gold targets:** `V_C_at_tau = 4.415 V`
**Causal chain (EN):** V_C(τ) = V₀ · e⁻¹ = 12 × 0.368 ≈ 4.415 V. At t = τ the capacitor has discharged to about 36.8 % of its initial voltage.
**Causal chain (ZH):** V_C(τ) = V₀ · e⁻¹ = 12 × 0.368 ≈ 4.415 V。t = τ 时电容已放电至初始电压的约 36.8%。
**Distractor audit:** PASS

### D3RC5_002-standard  [familiar+clean]
**EN:** A capacitor (C = 50 μF) is initially charged to V₀ = 12 V. At t = 0 the battery is disconnected and the capacitor discharges through R = 500 Ω. Find the capacitor voltage at t = τ = 25 ms.
**ZH:** 一个电容（C = 50 μF）初始充电至 V₀ = 12 V。t = 0 时断开电源，电容通过 R = 500 Ω 放电。求 t = τ = 25 ms 时的电容电压。

### D3RC5_002-isomorphic  [alien+clean][surface]
**EN:** A biopulse cell (50 μF) is pre-charged to 12 V. The energy core is disconnected and the cell discharges through conduit (500 Ω). Find the stored voltage at t = τ = 25 ms.
**ZH:** 一个生物脉冲储能单元（50 μF）预充电至 12 V。断开能量核心后通过导管（500 Ω）放电。求 t = τ = 25 ms 时的储存电压。

### D3RC5_002-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 50 μF pre-charged to 12 V, discharges through R = 500 Ω; ambient 48 °C, capacitor mass 7 g. Find V_C at t = τ = 25 ms. Which data are irrelevant?
**ZH:** 电容 C = 50 μF 预充至 12 V，通过 R = 500 Ω 放电；环境 48 ℃，电容质量 7 g。求 t = τ = 25 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'component mass (7 g)']

### D3RC5_002-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 50 μF pre-charged to 12 V, discharges through 500 Ω conduit; ambient 48 °C, cell mass 7 g. Find stored voltage at t = τ = 25 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 50 μF 预充至 12 V，通过 500 Ω 导管放电；环境 48 ℃，单元质量 7 g。求 t = τ = 25 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'component mass (7 g)']

---

## D3RC5_003  (T2  D3_RC)
**RC discharging: V_C at t = τ**  /  RC放电：t = τ 时的电容电压
`V_C(τ) = V₀ · e⁻¹  ≈  0.368 · V₀`

**Params:** {'R_ohm': 1000.0, 'C_uF': 100.0, 'V0_V': 6.0, 'tau_s': 0.09999999999999999, 'tau_ms': 99.99999999999999}
**Gold targets:** `V_C_at_tau = 2.207 V`
**Causal chain (EN):** V_C(τ) = V₀ · e⁻¹ = 6 × 0.368 ≈ 2.207 V. At t = τ the capacitor has discharged to about 36.8 % of its initial voltage.
**Causal chain (ZH):** V_C(τ) = V₀ · e⁻¹ = 6 × 0.368 ≈ 2.207 V。t = τ 时电容已放电至初始电压的约 36.8%。
**Distractor audit:** PASS

### D3RC5_003-standard  [familiar+clean]
**EN:** A capacitor (C = 100 μF) is initially charged to V₀ = 6 V. At t = 0 the battery is disconnected and the capacitor discharges through R = 1000 Ω. Find the capacitor voltage at t = τ = 100 ms.
**ZH:** 一个电容（C = 100 μF）初始充电至 V₀ = 6 V。t = 0 时断开电源，电容通过 R = 1000 Ω 放电。求 t = τ = 100 ms 时的电容电压。

### D3RC5_003-isomorphic  [alien+clean][surface]
**EN:** A biopulse cell (100 μF) is pre-charged to 6 V. The energy core is disconnected and the cell discharges through conduit (1000 Ω). Find the stored voltage at t = τ = 100 ms.
**ZH:** 一个生物脉冲储能单元（100 μF）预充电至 6 V。断开能量核心后通过导管（1000 Ω）放电。求 t = τ = 100 ms 时的储存电压。

### D3RC5_003-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 100 μF pre-charged to 6 V, discharges through R = 1000 Ω; ambient 63 °C, capacitor mass 17 g. Find V_C at t = τ = 100 ms. Which data are irrelevant?
**ZH:** 电容 C = 100 μF 预充至 6 V，通过 R = 1000 Ω 放电；环境 63 ℃，电容质量 17 g。求 t = τ = 100 ms 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (17 g)']

### D3RC5_003-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 100 μF pre-charged to 6 V, discharges through 1000 Ω conduit; ambient 63 °C, cell mass 17 g. Find stored voltage at t = τ = 100 ms. Which data are irrelevant?
**ZH:** 生物脉冲单元 100 μF 预充至 6 V，通过 1000 Ω 导管放电；环境 63 ℃，单元质量 17 g。求 t = τ = 100 ms 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'component mass (17 g)']

---

## D3RC6_001  (T3  D3_RC)
**RC charging temporal depth: V_C at t = 2τ**  /  RC充电时间深度：t = 2τ 时的电容电压
`V_C(2τ) = V₀ · (1 − e⁻²)  ≈  0.865 · V₀`

**Params:** {'R_ohm': 2000.0, 'C_uF': 10.0, 'V0_V': 10.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `V_C_at_2tau = 8.647 V`
**Intermediates:** `tau = 20.0 ms`
**Causal chain (EN):** τ = 20 ms.  V_C(2τ) = V₀(1 − e⁻²) = 10 × 0.865 ≈ 8.647 V. At t = 2τ the capacitor has charged to about 86.5 % of V₀.
**Causal chain (ZH):** τ = 20 ms。V_C(2τ) = V₀(1 − e⁻²) = 10 × 0.865 ≈ 8.647 V。t = 2τ 时电容充电至 V₀ 的约 86.5%。
**Distractor audit:** PASS

### D3RC6_001-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 10 μF) is connected in series with R = 2000 Ω and battery V₀ = 10 V at t = 0. Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 10 μF）与 R = 2000 Ω 和电源 V₀ = 10 V 在 t = 0 接通。经过两个时间常数（t = 2τ）后，求电容两端的电压。

### D3RC6_001-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (10 μF) is connected through conduit (2000 Ω) to energy core (10 V) at t = 0. Two time constants after activation (t = 2τ), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（10 μF）通过导管（2000 Ω）在 t = 0 连接到能量核心（10 V）。激活后经过两个时间常数（t = 2τ），求储存电压。

### D3RC6_001-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 10 μF, R = 2000 Ω, V₀ = 10 V, initially uncharged, connected at t = 0, ambient 18 °C, capacitor mass 1 g. Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 10 μF，R = 2000 Ω，V₀ = 10 V，初始未充电，t = 0 时接通，环境 18 ℃，电容质量 1 g。求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (18 °C)', 'component mass (1 g)']

### D3RC6_001-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 10 μF cell, 2000 Ω conduit, 10 V core, initially uncharged, connected at t = 0, ambient 18 °C, cell mass 1 g. Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：10 μF 单元，2000 Ω 导管，10 V 能量核心，初始未充电，t = 0 时接通，环境 18 ℃，单元质量 1 g。求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (18 °C)', 'component mass (1 g)']

---

## D3RC6_002  (T3  D3_RC)
**RC charging temporal depth: V_C at t = 2τ**  /  RC充电时间深度：t = 2τ 时的电容电压
`V_C(2τ) = V₀ · (1 − e⁻²)  ≈  0.865 · V₀`

**Params:** {'R_ohm': 200.0, 'C_uF': 20.0, 'V0_V': 10.0, 'tau_s': 0.004, 'tau_ms': 4.0}
**Gold targets:** `V_C_at_2tau = 8.647 V`
**Intermediates:** `tau = 4.0 ms`
**Causal chain (EN):** τ = 4 ms.  V_C(2τ) = V₀(1 − e⁻²) = 10 × 0.865 ≈ 8.647 V. At t = 2τ the capacitor has charged to about 86.5 % of V₀.
**Causal chain (ZH):** τ = 4 ms。V_C(2τ) = V₀(1 − e⁻²) = 10 × 0.865 ≈ 8.647 V。t = 2τ 时电容充电至 V₀ 的约 86.5%。
**Distractor audit:** PASS

### D3RC6_002-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 20 μF) is connected in series with R = 200 Ω and battery V₀ = 10 V at t = 0. Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 20 μF）与 R = 200 Ω 和电源 V₀ = 10 V 在 t = 0 接通。经过两个时间常数（t = 2τ）后，求电容两端的电压。

### D3RC6_002-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (20 μF) is connected through conduit (200 Ω) to energy core (10 V) at t = 0. Two time constants after activation (t = 2τ), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（20 μF）通过导管（200 Ω）在 t = 0 连接到能量核心（10 V）。激活后经过两个时间常数（t = 2τ），求储存电压。

### D3RC6_002-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 20 μF, R = 200 Ω, V₀ = 10 V, initially uncharged, connected at t = 0, ambient 33 °C, capacitor mass 3 g. Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 20 μF，R = 200 Ω，V₀ = 10 V，初始未充电，t = 0 时接通，环境 33 ℃，电容质量 3 g。求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'component mass (3 g)']

### D3RC6_002-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 20 μF cell, 200 Ω conduit, 10 V core, initially uncharged, connected at t = 0, ambient 33 °C, cell mass 3 g. Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：20 μF 单元，200 Ω 导管，10 V 能量核心，初始未充电，t = 0 时接通，环境 33 ℃，单元质量 3 g。求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'component mass (3 g)']

---

## D3RC6_003  (T3  D3_RC)
**RC charging temporal depth: V_C at t = 2τ**  /  RC充电时间深度：t = 2τ 时的电容电压
`V_C(2τ) = V₀ · (1 − e⁻²)  ≈  0.865 · V₀`

**Params:** {'R_ohm': 100.0, 'C_uF': 10.0, 'V0_V': 9.0, 'tau_s': 0.001, 'tau_ms': 1.0}
**Gold targets:** `V_C_at_2tau = 7.782 V`
**Intermediates:** `tau = 1.0 ms`
**Causal chain (EN):** τ = 1 ms.  V_C(2τ) = V₀(1 − e⁻²) = 9 × 0.865 ≈ 7.782 V. At t = 2τ the capacitor has charged to about 86.5 % of V₀.
**Causal chain (ZH):** τ = 1 ms。V_C(2τ) = V₀(1 − e⁻²) = 9 × 0.865 ≈ 7.782 V。t = 2τ 时电容充电至 V₀ 的约 86.5%。
**Distractor audit:** PASS

### D3RC6_003-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 10 μF) is connected in series with R = 100 Ω and battery V₀ = 9 V at t = 0. Two time constants after the switch is closed (t = 2τ), find the voltage across the capacitor.
**ZH:** 一个未充电的电容（C = 10 μF）与 R = 100 Ω 和电源 V₀ = 9 V 在 t = 0 接通。经过两个时间常数（t = 2τ）后，求电容两端的电压。

### D3RC6_003-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (10 μF) is connected through conduit (100 Ω) to energy core (9 V) at t = 0. Two time constants after activation (t = 2τ), find the stored voltage.
**ZH:** 一个未充电的生物脉冲储能单元（10 μF）通过导管（100 Ω）在 t = 0 连接到能量核心（9 V）。激活后经过两个时间常数（t = 2τ），求储存电压。

### D3RC6_003-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 10 μF, R = 100 Ω, V₀ = 9 V, initially uncharged, connected at t = 0, ambient 58 °C, capacitor mass 5 g. Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 10 μF，R = 100 Ω，V₀ = 9 V，初始未充电，t = 0 时接通，环境 58 ℃，电容质量 5 g。求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'component mass (5 g)']

### D3RC6_003-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 10 μF cell, 100 Ω conduit, 9 V core, initially uncharged, connected at t = 0, ambient 58 °C, cell mass 5 g. Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：10 μF 单元，100 Ω 导管，9 V 能量核心，初始未充电，t = 0 时接通，环境 58 ℃，单元质量 5 g。求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'component mass (5 g)']

---

## D3RC7_001  (T3  D3_RC)
**RC circuit: energy stored E = ½·C·V²**  /  RC电路：储存能量 E = ½·C·V²
`E = ½ · C · V₀²`

**Params:** {'R_ohm': 1000.0, 'C_uF': 5.0, 'V0_V': 15.0, 'tau_s': 0.005, 'tau_ms': 5.0}
**Gold targets:** `E = 562.5 μJ`
**Causal chain (EN):** E = ½·C·V₀² = 0.5 × 5 μF × (15)² = 562.5 μJ.
**Causal chain (ZH):** E = ½·C·V₀² = 0.5 × 5 μF × (15)² = 562.5 μJ。
**Distractor audit:** PASS

### D3RC7_001-standard  [familiar+clean]
**EN:** A capacitor C = 5 μF is fully charged by a battery V₀ = 15 V through R = 1000 Ω. Find the energy stored in the capacitor.
**ZH:** 电容 C = 5 μF 通过 R = 1000 Ω 被 V₀ = 15 V 充满电。求电容中储存的能量。

### D3RC7_001-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (5 μF) is fully activated by energy core (15 V) through conduit (1000 Ω). Find the energy stored in the cell.
**ZH:** 生物脉冲储能单元（5 μF）通过导管（1000 Ω）被能量核心（15 V）充满。求储能单元中储存的能量。

### D3RC7_001-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 5 μF charged to V₀ = 15 V through R = 1000 Ω; ambient 43 °C, capacitor mass 1 g. Find the stored energy. Which data are irrelevant?
**ZH:** 电容 C = 5 μF 通过 R = 1000 Ω 充至 V₀ = 15 V；环境 43 ℃，电容质量 1 g。求储存的能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (1 g)']

### D3RC7_001-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 5 μF charged to 15 V through 1000 Ω conduit; ambient 43 °C, cell mass 1 g. Find stored energy. Which data are irrelevant?
**ZH:** 生物脉冲单元 5 μF 通过 1000 Ω 导管充至 15 V；环境 43 ℃，单元质量 1 g。求储存能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'component mass (1 g)']

---

## D3RC7_002  (T3  D3_RC)
**RC circuit: energy stored E = ½·C·V²**  /  RC电路：储存能量 E = ½·C·V²
`E = ½ · C · V₀²`

**Params:** {'R_ohm': 2000.0, 'C_uF': 5.0, 'V0_V': 12.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `E = 360.0 μJ`
**Causal chain (EN):** E = ½·C·V₀² = 0.5 × 5 μF × (12)² = 360 μJ.
**Causal chain (ZH):** E = ½·C·V₀² = 0.5 × 5 μF × (12)² = 360 μJ。
**Distractor audit:** PASS

### D3RC7_002-standard  [familiar+clean]
**EN:** A capacitor C = 5 μF is fully charged by a battery V₀ = 12 V through R = 2000 Ω. Find the energy stored in the capacitor.
**ZH:** 电容 C = 5 μF 通过 R = 2000 Ω 被 V₀ = 12 V 充满电。求电容中储存的能量。

### D3RC7_002-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (5 μF) is fully activated by energy core (12 V) through conduit (2000 Ω). Find the energy stored in the cell.
**ZH:** 生物脉冲储能单元（5 μF）通过导管（2000 Ω）被能量核心（12 V）充满。求储能单元中储存的能量。

### D3RC7_002-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 5 μF charged to V₀ = 12 V through R = 2000 Ω; ambient 22 °C, capacitor mass 14 g. Find the stored energy. Which data are irrelevant?
**ZH:** 电容 C = 5 μF 通过 R = 2000 Ω 充至 V₀ = 12 V；环境 22 ℃，电容质量 14 g。求储存的能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (14 g)']

### D3RC7_002-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 5 μF charged to 12 V through 2000 Ω conduit; ambient 22 °C, cell mass 14 g. Find stored energy. Which data are irrelevant?
**ZH:** 生物脉冲单元 5 μF 通过 2000 Ω 导管充至 12 V；环境 22 ℃，单元质量 14 g。求储存能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'component mass (14 g)']

---

## D3RC7_003  (T3  D3_RC)
**RC circuit: energy stored E = ½·C·V²**  /  RC电路：储存能量 E = ½·C·V²
`E = ½ · C · V₀²`

**Params:** {'R_ohm': 200.0, 'C_uF': 20.0, 'V0_V': 15.0, 'tau_s': 0.004, 'tau_ms': 4.0}
**Gold targets:** `E = 2250.0 μJ`
**Causal chain (EN):** E = ½·C·V₀² = 0.5 × 20 μF × (15)² = 2250 μJ.
**Causal chain (ZH):** E = ½·C·V₀² = 0.5 × 20 μF × (15)² = 2250 μJ。
**Distractor audit:** PASS

### D3RC7_003-standard  [familiar+clean]
**EN:** A capacitor C = 20 μF is fully charged by a battery V₀ = 15 V through R = 200 Ω. Find the energy stored in the capacitor.
**ZH:** 电容 C = 20 μF 通过 R = 200 Ω 被 V₀ = 15 V 充满电。求电容中储存的能量。

### D3RC7_003-isomorphic  [alien+clean][surface]
**EN:** A biopulse storage cell (20 μF) is fully activated by energy core (15 V) through conduit (200 Ω). Find the energy stored in the cell.
**ZH:** 生物脉冲储能单元（20 μF）通过导管（200 Ω）被能量核心（15 V）充满。求储能单元中储存的能量。

### D3RC7_003-distractor_familiar  [familiar+distractor]
**EN:** Capacitor C = 20 μF charged to V₀ = 15 V through R = 200 Ω; ambient 38 °C, capacitor mass 14 g. Find the stored energy. Which data are irrelevant?
**ZH:** 电容 C = 20 μF 通过 R = 200 Ω 充至 V₀ = 15 V；环境 38 ℃，电容质量 14 g。求储存的能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'component mass (14 g)']

### D3RC7_003-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse cell 20 μF charged to 15 V through 200 Ω conduit; ambient 38 °C, cell mass 14 g. Find stored energy. Which data are irrelevant?
**ZH:** 生物脉冲单元 20 μF 通过 200 Ω 导管充至 15 V；环境 38 ℃，单元质量 14 g。求储存能量。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'component mass (14 g)']

---

## D3RC8_001  (T4  D3_RC)
**RC two-step: find τ, then V_C at t = 2τ**  /  RC两步法：求 τ，再求 t = 2τ 时的 V_C
`τ = R·C ;  V_C(2τ) = V₀·(1−e⁻²)`

**Params:** {'R_ohm': 2000.0, 'C_uF': 100.0, 'V0_V': 9.0, 'tau_s': 0.19999999999999998, 'tau_ms': 199.99999999999997}
**Gold targets:** `V_C_at_2tau = 7.782 V`
**Intermediates:** `tau = 199.99999999999997 ms`
**Causal chain (EN):** Step 1 — time constant: τ = R·C = 2000 Ω × 100 μF = 200 ms. Step 2 — charging formula at t = 2τ: V_C(2τ) = V₀(1−e⁻²) = 9×0.865 ≈ 7.782 V.
**Causal chain (ZH):** 第一步——时间常数：τ = R·C = 2000 Ω × 100 μF = 200 ms。第二步——t = 2τ 时的充电公式：V_C(2τ) = V₀(1−e⁻²) = 9×0.865 ≈ 7.782 V。
**Distractor audit:** PASS

### D3RC8_001-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 100 μF) is connected in series with R = 2000 Ω and battery V₀ = 9 V at t = 0. (a) Find the time constant τ. (b) Find the capacitor voltage two time constants after the switch is closed (t = 2τ).
**ZH:** 一个未充电的电容（C = 100 μF）与 R = 2000 Ω 和电源 V₀ = 9 V 在 t = 0 接通。(a) 求时间常数 τ。(b) 求电路接通后经过两个时间常数（t = 2τ）时电容两端的电压。

### D3RC8_001-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (100 μF) is connected through conduit (2000 Ω) to energy core (9 V) at t = 0. (a) Find the system time constant. (b) Find the stored voltage two time constants after activation (t = 2τ).
**ZH:** 一个未充电的生物脉冲储能单元（100 μF）通过导管（2000 Ω）在 t = 0 连接到能量核心（9 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的储存电压。

### D3RC8_001-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 100 μF, R = 2000 Ω, V₀ = 9 V, initially uncharged, connected at t = 0, ambient 15 °C, capacitor mass 19 g. (a) Find τ. (b) Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 100 μF，R = 2000 Ω，V₀ = 9 V，初始未充电，t = 0 时接通，环境 15 ℃，电容质量 19 g。(a) 求 τ。(b) 求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (15 °C)', 'component mass (19 g)']

### D3RC8_001-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 100 μF cell, 2000 Ω conduit, 9 V core, initially uncharged, connected at t = 0, ambient 15 °C, cell mass 19 g. (a) Find time constant. (b) Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：100 μF 单元，2000 Ω 导管，9 V 核心，初始未充电，t = 0 时接通，环境 15 ℃，单元质量 19 g。(a) 求时间常数。(b) 求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (15 °C)', 'component mass (19 g)']

---

## D3RC8_002  (T4  D3_RC)
**RC two-step: find τ, then V_C at t = 2τ**  /  RC两步法：求 τ，再求 t = 2τ 时的 V_C
`τ = R·C ;  V_C(2τ) = V₀·(1−e⁻²)`

**Params:** {'R_ohm': 2000.0, 'C_uF': 100.0, 'V0_V': 6.0, 'tau_s': 0.19999999999999998, 'tau_ms': 199.99999999999997}
**Gold targets:** `V_C_at_2tau = 5.188 V`
**Intermediates:** `tau = 199.99999999999997 ms`
**Causal chain (EN):** Step 1 — time constant: τ = R·C = 2000 Ω × 100 μF = 200 ms. Step 2 — charging formula at t = 2τ: V_C(2τ) = V₀(1−e⁻²) = 6×0.865 ≈ 5.188 V.
**Causal chain (ZH):** 第一步——时间常数：τ = R·C = 2000 Ω × 100 μF = 200 ms。第二步——t = 2τ 时的充电公式：V_C(2τ) = V₀(1−e⁻²) = 6×0.865 ≈ 5.188 V。
**Distractor audit:** PASS

### D3RC8_002-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 100 μF) is connected in series with R = 2000 Ω and battery V₀ = 6 V at t = 0. (a) Find the time constant τ. (b) Find the capacitor voltage two time constants after the switch is closed (t = 2τ).
**ZH:** 一个未充电的电容（C = 100 μF）与 R = 2000 Ω 和电源 V₀ = 6 V 在 t = 0 接通。(a) 求时间常数 τ。(b) 求电路接通后经过两个时间常数（t = 2τ）时电容两端的电压。

### D3RC8_002-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (100 μF) is connected through conduit (2000 Ω) to energy core (6 V) at t = 0. (a) Find the system time constant. (b) Find the stored voltage two time constants after activation (t = 2τ).
**ZH:** 一个未充电的生物脉冲储能单元（100 μF）通过导管（2000 Ω）在 t = 0 连接到能量核心（6 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的储存电压。

### D3RC8_002-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 100 μF, R = 2000 Ω, V₀ = 6 V, initially uncharged, connected at t = 0, ambient 38 °C, capacitor mass 14 g. (a) Find τ. (b) Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 100 μF，R = 2000 Ω，V₀ = 6 V，初始未充电，t = 0 时接通，环境 38 ℃，电容质量 14 g。(a) 求 τ。(b) 求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'component mass (14 g)']

### D3RC8_002-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 100 μF cell, 2000 Ω conduit, 6 V core, initially uncharged, connected at t = 0, ambient 38 °C, cell mass 14 g. (a) Find time constant. (b) Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：100 μF 单元，2000 Ω 导管，6 V 核心，初始未充电，t = 0 时接通，环境 38 ℃，单元质量 14 g。(a) 求时间常数。(b) 求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'component mass (14 g)']

---

## D3RC8_003  (T4  D3_RC)
**RC two-step: find τ, then V_C at t = 2τ**  /  RC两步法：求 τ，再求 t = 2τ 时的 V_C
`τ = R·C ;  V_C(2τ) = V₀·(1−e⁻²)`

**Params:** {'R_ohm': 2000.0, 'C_uF': 10.0, 'V0_V': 6.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `V_C_at_2tau = 5.188 V`
**Intermediates:** `tau = 20.0 ms`
**Causal chain (EN):** Step 1 — time constant: τ = R·C = 2000 Ω × 10 μF = 20 ms. Step 2 — charging formula at t = 2τ: V_C(2τ) = V₀(1−e⁻²) = 6×0.865 ≈ 5.188 V.
**Causal chain (ZH):** 第一步——时间常数：τ = R·C = 2000 Ω × 10 μF = 20 ms。第二步——t = 2τ 时的充电公式：V_C(2τ) = V₀(1−e⁻²) = 6×0.865 ≈ 5.188 V。
**Distractor audit:** PASS

### D3RC8_003-standard  [familiar+clean]
**EN:** An uncharged capacitor (C = 10 μF) is connected in series with R = 2000 Ω and battery V₀ = 6 V at t = 0. (a) Find the time constant τ. (b) Find the capacitor voltage two time constants after the switch is closed (t = 2τ).
**ZH:** 一个未充电的电容（C = 10 μF）与 R = 2000 Ω 和电源 V₀ = 6 V 在 t = 0 接通。(a) 求时间常数 τ。(b) 求电路接通后经过两个时间常数（t = 2τ）时电容两端的电压。

### D3RC8_003-isomorphic  [alien+clean][surface]
**EN:** An uncharged biopulse cell (10 μF) is connected through conduit (2000 Ω) to energy core (6 V) at t = 0. (a) Find the system time constant. (b) Find the stored voltage two time constants after activation (t = 2τ).
**ZH:** 一个未充电的生物脉冲储能单元（10 μF）通过导管（2000 Ω）在 t = 0 连接到能量核心（6 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的储存电压。

### D3RC8_003-distractor_familiar  [familiar+distractor]
**EN:** RC circuit: C = 10 μF, R = 2000 Ω, V₀ = 6 V, initially uncharged, connected at t = 0, ambient 15 °C, capacitor mass 2 g. (a) Find τ. (b) Find V_C at t = 2τ. Which data are irrelevant?
**ZH:** RC 电路：C = 10 μF，R = 2000 Ω，V₀ = 6 V，初始未充电，t = 0 时接通，环境 15 ℃，电容质量 2 g。(a) 求 τ。(b) 求 t = 2τ 时的 V_C。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (15 °C)', 'component mass (2 g)']

### D3RC8_003-distractor_alien  [alien+distractor][surface]
**EN:** Biopulse system: 10 μF cell, 2000 Ω conduit, 6 V core, initially uncharged, connected at t = 0, ambient 15 °C, cell mass 2 g. (a) Find time constant. (b) Find stored voltage at t = 2τ. Which data are irrelevant?
**ZH:** 生物脉冲系统：10 μF 单元，2000 Ω 导管，6 V 核心，初始未充电，t = 0 时接通，环境 15 ℃，单元质量 2 g。(a) 求时间常数。(b) 求 t = 2τ 时的储存电压。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (15 °C)', 'component mass (2 g)']

---

## D3RL1_001  (T1  D3_RL)
**RL circuit: steady-state current I_ss = V₀/R**  /  RL电路：稳态电流 I_ss = V₀/R
`I_ss = V₀ / R`
*Structural isomorph of D3RC1*

**Params:** {'R_ohm': 20.0, 'L_H': 2.0, 'L_mH': 2000.0, 'V0_V': 10.0, 'tau_s': 0.1, 'tau_ms': 100.0}
**Gold targets:** `I_ss = 500.0 mA`
**Causal chain (EN):** At steady state (t → ∞) the inductor acts as a short circuit (V_L = 0). I_ss = V₀/R = 10/20 = 500 mA.
**Causal chain (ZH):** 稳态时（t → ∞）电感相当于短路（V_L = 0）。I_ss = V₀/R = 10/20 = 500 mA。
**Distractor audit:** PASS

### D3RL1_001-standard  [familiar+clean]
**EN:** An RL series circuit has R = 20 Ω, inductor L = 2000 mH, and battery V₀ = 10 V. Find the steady-state current (long after the switch is closed).
**ZH:** 一个串联 RL 电路，R = 20 Ω，电感 L = 2000 mH，电源 V₀ = 10 V。求稳态电流（开关接通很长时间后）。

### D3RL1_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 2000 mH) is connected through a resistance mesh (20 Ω) to a power node (10 V). Find the steady-state current after the system fully activates.
**ZH:** 一个星际磁通量线圈（L = 2000 mH）通过电阻网（20 Ω）连接到电力节点（10 V）。求系统完全激活后的稳态电流。

### D3RL1_001-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 20 Ω, L = 2000 mH, V₀ = 10 V, ambient 38 °C, coil mass 13 g. Find steady-state current. Which data are irrelevant?
**ZH:** RL 电路：R = 20 Ω，L = 2000 mH，V₀ = 10 V，环境 38 ℃，线圈质量 13 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'coil mass (13 g)']

### D3RL1_001-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 2000 mH, mesh 20 Ω, node 10 V, ambient 38 °C, coil mass 13 g. Find steady-state current. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 2000 mH，电阻网 20 Ω，电力节点 10 V，环境 38 ℃，线圈质量 13 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (38 °C)', 'coil mass (13 g)']

---

## D3RL1_002  (T1  D3_RL)
**RL circuit: steady-state current I_ss = V₀/R**  /  RL电路：稳态电流 I_ss = V₀/R
`I_ss = V₀ / R`
*Structural isomorph of D3RC1*

**Params:** {'R_ohm': 100.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 12.0, 'tau_s': 0.001, 'tau_ms': 1.0}
**Gold targets:** `I_ss = 120.0 mA`
**Causal chain (EN):** At steady state (t → ∞) the inductor acts as a short circuit (V_L = 0). I_ss = V₀/R = 12/100 = 120 mA.
**Causal chain (ZH):** 稳态时（t → ∞）电感相当于短路（V_L = 0）。I_ss = V₀/R = 12/100 = 120 mA。
**Distractor audit:** PASS

### D3RL1_002-standard  [familiar+clean]
**EN:** An RL series circuit has R = 100 Ω, inductor L = 100 mH, and battery V₀ = 12 V. Find the steady-state current (long after the switch is closed).
**ZH:** 一个串联 RL 电路，R = 100 Ω，电感 L = 100 mH，电源 V₀ = 12 V。求稳态电流（开关接通很长时间后）。

### D3RL1_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) is connected through a resistance mesh (100 Ω) to a power node (12 V). Find the steady-state current after the system fully activates.
**ZH:** 一个星际磁通量线圈（L = 100 mH）通过电阻网（100 Ω）连接到电力节点（12 V）。求系统完全激活后的稳态电流。

### D3RL1_002-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 100 Ω, L = 100 mH, V₀ = 12 V, ambient 43 °C, coil mass 11 g. Find steady-state current. Which data are irrelevant?
**ZH:** RL 电路：R = 100 Ω，L = 100 mH，V₀ = 12 V，环境 43 ℃，线圈质量 11 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'coil mass (11 g)']

### D3RL1_002-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 100 mH, mesh 100 Ω, node 12 V, ambient 43 °C, coil mass 11 g. Find steady-state current. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 100 mH，电阻网 100 Ω，电力节点 12 V，环境 43 ℃，线圈质量 11 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'coil mass (11 g)']

---

## D3RL1_003  (T1  D3_RL)
**RL circuit: steady-state current I_ss = V₀/R**  /  RL电路：稳态电流 I_ss = V₀/R
`I_ss = V₀ / R`
*Structural isomorph of D3RC1*

**Params:** {'R_ohm': 100.0, 'L_H': 2.0, 'L_mH': 2000.0, 'V0_V': 12.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `I_ss = 120.0 mA`
**Causal chain (EN):** At steady state (t → ∞) the inductor acts as a short circuit (V_L = 0). I_ss = V₀/R = 12/100 = 120 mA.
**Causal chain (ZH):** 稳态时（t → ∞）电感相当于短路（V_L = 0）。I_ss = V₀/R = 12/100 = 120 mA。
**Distractor audit:** PASS

### D3RL1_003-standard  [familiar+clean]
**EN:** An RL series circuit has R = 100 Ω, inductor L = 2000 mH, and battery V₀ = 12 V. Find the steady-state current (long after the switch is closed).
**ZH:** 一个串联 RL 电路，R = 100 Ω，电感 L = 2000 mH，电源 V₀ = 12 V。求稳态电流（开关接通很长时间后）。

### D3RL1_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 2000 mH) is connected through a resistance mesh (100 Ω) to a power node (12 V). Find the steady-state current after the system fully activates.
**ZH:** 一个星际磁通量线圈（L = 2000 mH）通过电阻网（100 Ω）连接到电力节点（12 V）。求系统完全激活后的稳态电流。

### D3RL1_003-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 100 Ω, L = 2000 mH, V₀ = 12 V, ambient 48 °C, coil mass 13 g. Find steady-state current. Which data are irrelevant?
**ZH:** RL 电路：R = 100 Ω，L = 2000 mH，V₀ = 12 V，环境 48 ℃，线圈质量 13 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (13 g)']

### D3RL1_003-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 2000 mH, mesh 100 Ω, node 12 V, ambient 48 °C, coil mass 13 g. Find steady-state current. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 2000 mH，电阻网 100 Ω，电力节点 12 V，环境 48 ℃，线圈质量 13 g。求稳态电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (13 g)']

---

## D3RL2_001  (T1  D3_RL)
**RL circuit: flux linkage Φ = L·I**  /  RL电路：磁通量 Φ = L·I
`Φ = L · I`
*Structural isomorph of D3RC2*

**Params:** {'R_ohm': 20.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 9.0, 'I_ss_mA': 450.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `Phi = 90.00000000000001 mWb`
**Causal chain (EN):** Φ = L·I = 0.2 H × 450 mA = 0.2 × 0.45 A = 90 mWb.
**Causal chain (ZH):** Φ = L·I = 0.2 H × 450 mA = 0.2 × 0.45 A = 90 mWb。
**Distractor audit:** PASS

### D3RL2_001-standard  [familiar+clean]
**EN:** An inductor L = 200 mH carries a steady current of 450 mA. Find the magnetic flux linkage stored in the inductor (in mWb).
**ZH:** 一个电感 L = 200 mH 通有 450 mA 的稳定电流。求储存在电感中的磁通量（单位 mWb）。

### D3RL2_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) carries a field current of 450 mA. Find the flux linkage stored in the coil (in mWb).
**ZH:** 一个星际磁通量线圈（L = 200 mH）通有 450 mA 的场电流。求线圈中储存的磁通量（mWb）。

### D3RL2_001-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 200 mH, current 450 mA; ambient 48 °C, coil mass 11 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 电感 L = 200 mH，电流 450 mA；环境 48 ℃，线圈质量 11 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (11 g)']

### D3RL2_001-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 200 mH, field current 450 mA; ambient 48 °C, coil mass 11 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 200 mH，场电流 450 mA；环境 48 ℃，线圈质量 11 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (11 g)']

---

## D3RL2_002  (T1  D3_RL)
**RL circuit: flux linkage Φ = L·I**  /  RL电路：磁通量 Φ = L·I
`Φ = L · I`
*Structural isomorph of D3RC2*

**Params:** {'R_ohm': 100.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 10.0, 'I_ss_mA': 100.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `Phi = 100.0 mWb`
**Causal chain (EN):** Φ = L·I = 1 H × 100 mA = 1 × 0.1 A = 100 mWb.
**Causal chain (ZH):** Φ = L·I = 1 H × 100 mA = 1 × 0.1 A = 100 mWb。
**Distractor audit:** PASS

### D3RL2_002-standard  [familiar+clean]
**EN:** An inductor L = 1000 mH carries a steady current of 100 mA. Find the magnetic flux linkage stored in the inductor (in mWb).
**ZH:** 一个电感 L = 1000 mH 通有 100 mA 的稳定电流。求储存在电感中的磁通量（单位 mWb）。

### D3RL2_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) carries a field current of 100 mA. Find the flux linkage stored in the coil (in mWb).
**ZH:** 一个星际磁通量线圈（L = 1000 mH）通有 100 mA 的场电流。求线圈中储存的磁通量（mWb）。

### D3RL2_002-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 1000 mH, current 100 mA; ambient 53 °C, coil mass 19 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 电感 L = 1000 mH，电流 100 mA；环境 53 ℃，线圈质量 19 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'coil mass (19 g)']

### D3RL2_002-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 1000 mH, field current 100 mA; ambient 53 °C, coil mass 19 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 1000 mH，场电流 100 mA；环境 53 ℃，线圈质量 19 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'coil mass (19 g)']

---

## D3RL2_003  (T1  D3_RL)
**RL circuit: flux linkage Φ = L·I**  /  RL电路：磁通量 Φ = L·I
`Φ = L · I`
*Structural isomorph of D3RC2*

**Params:** {'R_ohm': 50.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 10.0, 'I_ss_mA': 200.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `Phi = 200.0 mWb`
**Causal chain (EN):** Φ = L·I = 1 H × 200 mA = 1 × 0.2 A = 200 mWb.
**Causal chain (ZH):** Φ = L·I = 1 H × 200 mA = 1 × 0.2 A = 200 mWb。
**Distractor audit:** PASS

### D3RL2_003-standard  [familiar+clean]
**EN:** An inductor L = 1000 mH carries a steady current of 200 mA. Find the magnetic flux linkage stored in the inductor (in mWb).
**ZH:** 一个电感 L = 1000 mH 通有 200 mA 的稳定电流。求储存在电感中的磁通量（单位 mWb）。

### D3RL2_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) carries a field current of 200 mA. Find the flux linkage stored in the coil (in mWb).
**ZH:** 一个星际磁通量线圈（L = 1000 mH）通有 200 mA 的场电流。求线圈中储存的磁通量（mWb）。

### D3RL2_003-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 1000 mH, current 200 mA; ambient 58 °C, coil mass 2 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 电感 L = 1000 mH，电流 200 mA；环境 58 ℃，线圈质量 2 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (2 g)']

### D3RL2_003-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 1000 mH, field current 200 mA; ambient 58 °C, coil mass 2 g. Find flux linkage in mWb. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 1000 mH，场电流 200 mA；环境 58 ℃，线圈质量 2 g。求磁通量（mWb）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (2 g)']

---

## D3RL3_001  (T2  D3_RL)
**RL circuit: time constant τ = L/R**  /  RL电路：时间常数 τ = L/R
`τ = L / R`
*Structural isomorph of D3RC3*

**Params:** {'R_ohm': 20.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 10.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `tau = 10.0 ms`
**Causal chain (EN):** τ = L/R = 200 mH / 20 Ω = 200×10⁻³/20 s = 10 ms. Larger τ → slower current build-up.
**Causal chain (ZH):** τ = L/R = 200 mH / 20 Ω = 200×10⁻³/20 s = 10 ms。τ 越大，电流建立越慢。
**Distractor audit:** PASS

### D3RL3_001-standard  [familiar+clean]
**EN:** A series RL circuit has R = 20 Ω and inductor L = 200 mH connected to V₀ = 10 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RL 电路，R = 20 Ω，电感 L = 200 mH，连接到 V₀ = 10 V。求该电路的时间常数 τ（单位 ms）。

### D3RL3_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) is connected through resistance mesh (20 Ω) to power node (10 V). Find the system's time constant (in ms).
**ZH:** 一个星际磁通量线圈（L = 200 mH）通过电阻网（20 Ω）连接到电力节点（10 V）。求系统的时间常数（ms）。

### D3RL3_001-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 20 Ω, L = 200 mH, V₀ = 10 V, ambient 58 °C, coil mass 3 g. Find τ in ms. Which data are irrelevant?
**ZH:** RL 电路：R = 20 Ω，L = 200 mH，V₀ = 10 V，环境 58 ℃，线圈质量 3 g。求 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (3 g)']

### D3RL3_001-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 200 mH, mesh 20 Ω, node 10 V, ambient 58 °C, coil mass 3 g. Find time constant in ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 200 mH，电阻网 20 Ω，电力节点 10 V，环境 58 ℃，线圈质量 3 g。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (3 g)']

---

## D3RL3_002  (T2  D3_RL)
**RL circuit: time constant τ = L/R**  /  RL电路：时间常数 τ = L/R
`τ = L / R`
*Structural isomorph of D3RC3*

**Params:** {'R_ohm': 50.0, 'L_H': 2.0, 'L_mH': 2000.0, 'V0_V': 12.0, 'tau_s': 0.04, 'tau_ms': 40.0}
**Gold targets:** `tau = 40.0 ms`
**Causal chain (EN):** τ = L/R = 2000 mH / 50 Ω = 2000×10⁻³/50 s = 40 ms. Larger τ → slower current build-up.
**Causal chain (ZH):** τ = L/R = 2000 mH / 50 Ω = 2000×10⁻³/50 s = 40 ms。τ 越大，电流建立越慢。
**Distractor audit:** PASS

### D3RL3_002-standard  [familiar+clean]
**EN:** A series RL circuit has R = 50 Ω and inductor L = 2000 mH connected to V₀ = 12 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RL 电路，R = 50 Ω，电感 L = 2000 mH，连接到 V₀ = 12 V。求该电路的时间常数 τ（单位 ms）。

### D3RL3_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 2000 mH) is connected through resistance mesh (50 Ω) to power node (12 V). Find the system's time constant (in ms).
**ZH:** 一个星际磁通量线圈（L = 2000 mH）通过电阻网（50 Ω）连接到电力节点（12 V）。求系统的时间常数（ms）。

### D3RL3_002-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 50 Ω, L = 2000 mH, V₀ = 12 V, ambient 68 °C, coil mass 3 g. Find τ in ms. Which data are irrelevant?
**ZH:** RL 电路：R = 50 Ω，L = 2000 mH，V₀ = 12 V，环境 68 ℃，线圈质量 3 g。求 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (68 °C)', 'coil mass (3 g)']

### D3RL3_002-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 2000 mH, mesh 50 Ω, node 12 V, ambient 68 °C, coil mass 3 g. Find time constant in ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 2000 mH，电阻网 50 Ω，电力节点 12 V，环境 68 ℃，线圈质量 3 g。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (68 °C)', 'coil mass (3 g)']

---

## D3RL3_003  (T2  D3_RL)
**RL circuit: time constant τ = L/R**  /  RL电路：时间常数 τ = L/R
`τ = L / R`
*Structural isomorph of D3RC3*

**Params:** {'R_ohm': 10.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 10.0, 'tau_s': 0.1, 'tau_ms': 100.0}
**Gold targets:** `tau = 100.0 ms`
**Causal chain (EN):** τ = L/R = 1000 mH / 10 Ω = 1000×10⁻³/10 s = 100 ms. Larger τ → slower current build-up.
**Causal chain (ZH):** τ = L/R = 1000 mH / 10 Ω = 1000×10⁻³/10 s = 100 ms。τ 越大，电流建立越慢。
**Distractor audit:** PASS

### D3RL3_003-standard  [familiar+clean]
**EN:** A series RL circuit has R = 10 Ω and inductor L = 1000 mH connected to V₀ = 10 V. Find the time constant τ of this circuit (in ms).
**ZH:** 一个串联 RL 电路，R = 10 Ω，电感 L = 1000 mH，连接到 V₀ = 10 V。求该电路的时间常数 τ（单位 ms）。

### D3RL3_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) is connected through resistance mesh (10 Ω) to power node (10 V). Find the system's time constant (in ms).
**ZH:** 一个星际磁通量线圈（L = 1000 mH）通过电阻网（10 Ω）连接到电力节点（10 V）。求系统的时间常数（ms）。

### D3RL3_003-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 10 Ω, L = 1000 mH, V₀ = 10 V, ambient 63 °C, coil mass 11 g. Find τ in ms. Which data are irrelevant?
**ZH:** RL 电路：R = 10 Ω，L = 1000 mH，V₀ = 10 V，环境 63 ℃，线圈质量 11 g。求 τ（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (11 g)']

### D3RL3_003-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 1000 mH, mesh 10 Ω, node 10 V, ambient 63 °C, coil mass 11 g. Find time constant in ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 1000 mH，电阻网 10 Ω，电力节点 10 V，环境 63 ℃，线圈质量 11 g。求时间常数（ms）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (11 g)']

---

## D3RL4_001  (T2  D3_RL)
**RL charging: I_L at t = τ**  /  RL充电：t = τ 时的电感电流
`I_L(τ) = (V₀/R)·(1−e⁻¹)  ≈  0.632·I_ss`
*Structural isomorph of D3RC4*

**Params:** {'R_ohm': 50.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 15.0, 'tau_s': 0.002, 'tau_ms': 2.0}
**Gold targets:** `I_L_at_tau = 189.636 mA`
**Intermediates:** `I_ss = 300.0 mA`
**Causal chain (EN):** I_ss = V₀/R = 15/50 = 300 mA. I_L(τ) = I_ss·(1−e⁻¹) = 300×0.632 ≈ 189.636 mA. At t = τ the inductor current has risen to about 63.2 % of its steady-state value.
**Causal chain (ZH):** I_ss = V₀/R = 15/50 = 300 mA。I_L(τ) = I_ss·(1−e⁻¹) = 300×0.632 ≈ 189.636 mA。t = τ 时电感电流已上升至稳态值的约 63.2%。
**Distractor audit:** PASS

### D3RL4_001-standard  [familiar+clean]
**EN:** An RL circuit has R = 50 Ω, L = 100 mH, and battery V₀ = 15 V. The switch is closed at t = 0. One time constant later (t = τ = 2 ms), find the current through the inductor.
**ZH:** RL 电路：R = 50 Ω，L = 100 mH，电源 V₀ = 15 V。开关在 t = 0 闭合。经过一个时间常数（t = τ = 2 ms）后，求流过电感的电流。

### D3RL4_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) is connected through resistance mesh (50 Ω) to power node (15 V) at t = 0. After one time constant (t = τ = 2 ms), find the coil current.
**ZH:** 星际磁通量线圈（L = 100 mH）通过电阻网（50 Ω）在 t = 0 连接到电力节点（15 V）。经过一个时间常数（t = τ = 2 ms）后，求线圈中的电流。

### D3RL4_001-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 50 Ω, L = 100 mH, V₀ = 15 V; the switch is closed at t = 0; ambient 22 °C, coil mass 14 g. Find I_L at t = τ = 2 ms. Which data are irrelevant?
**ZH:** RL 电路：R = 50 Ω，L = 100 mH，V₀ = 15 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 14 g。求 t = τ = 2 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (14 g)']

### D3RL4_001-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 100 mH, mesh 50 Ω, node 15 V; the switch is closed at t = 0; ambient 22 °C, coil mass 14 g. Find coil current at t = τ = 2 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 100 mH，电阻网 50 Ω，电力节点 15 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 14 g。求 t = τ = 2 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (14 g)']

---

## D3RL4_002  (T2  D3_RL)
**RL charging: I_L at t = τ**  /  RL充电：t = τ 时的电感电流
`I_L(τ) = (V₀/R)·(1−e⁻¹)  ≈  0.632·I_ss`
*Structural isomorph of D3RC4*

**Params:** {'R_ohm': 20.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 15.0, 'tau_s': 0.005, 'tau_ms': 5.0}
**Gold targets:** `I_L_at_tau = 474.09 mA`
**Intermediates:** `I_ss = 750.0 mA`
**Causal chain (EN):** I_ss = V₀/R = 15/20 = 750 mA. I_L(τ) = I_ss·(1−e⁻¹) = 750×0.632 ≈ 474.090 mA. At t = τ the inductor current has risen to about 63.2 % of its steady-state value.
**Causal chain (ZH):** I_ss = V₀/R = 15/20 = 750 mA。I_L(τ) = I_ss·(1−e⁻¹) = 750×0.632 ≈ 474.090 mA。t = τ 时电感电流已上升至稳态值的约 63.2%。
**Distractor audit:** PASS

### D3RL4_002-standard  [familiar+clean]
**EN:** An RL circuit has R = 20 Ω, L = 100 mH, and battery V₀ = 15 V. The switch is closed at t = 0. One time constant later (t = τ = 5 ms), find the current through the inductor.
**ZH:** RL 电路：R = 20 Ω，L = 100 mH，电源 V₀ = 15 V。开关在 t = 0 闭合。经过一个时间常数（t = τ = 5 ms）后，求流过电感的电流。

### D3RL4_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) is connected through resistance mesh (20 Ω) to power node (15 V) at t = 0. After one time constant (t = τ = 5 ms), find the coil current.
**ZH:** 星际磁通量线圈（L = 100 mH）通过电阻网（20 Ω）在 t = 0 连接到电力节点（15 V）。经过一个时间常数（t = τ = 5 ms）后，求线圈中的电流。

### D3RL4_002-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 20 Ω, L = 100 mH, V₀ = 15 V; the switch is closed at t = 0; ambient 22 °C, coil mass 7 g. Find I_L at t = τ = 5 ms. Which data are irrelevant?
**ZH:** RL 电路：R = 20 Ω，L = 100 mH，V₀ = 15 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 7 g。求 t = τ = 5 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (7 g)']

### D3RL4_002-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 100 mH, mesh 20 Ω, node 15 V; the switch is closed at t = 0; ambient 22 °C, coil mass 7 g. Find coil current at t = τ = 5 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 100 mH，电阻网 20 Ω，电力节点 15 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 7 g。求 t = τ = 5 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (7 g)']

---

## D3RL4_003  (T2  D3_RL)
**RL charging: I_L at t = τ**  /  RL充电：t = τ 时的电感电流
`I_L(τ) = (V₀/R)·(1−e⁻¹)  ≈  0.632·I_ss`
*Structural isomorph of D3RC4*

**Params:** {'R_ohm': 20.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 10.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `I_L_at_tau = 316.06 mA`
**Intermediates:** `I_ss = 500.0 mA`
**Causal chain (EN):** I_ss = V₀/R = 10/20 = 500 mA. I_L(τ) = I_ss·(1−e⁻¹) = 500×0.632 ≈ 316.060 mA. At t = τ the inductor current has risen to about 63.2 % of its steady-state value.
**Causal chain (ZH):** I_ss = V₀/R = 10/20 = 500 mA。I_L(τ) = I_ss·(1−e⁻¹) = 500×0.632 ≈ 316.060 mA。t = τ 时电感电流已上升至稳态值的约 63.2%。
**Distractor audit:** PASS

### D3RL4_003-standard  [familiar+clean]
**EN:** An RL circuit has R = 20 Ω, L = 200 mH, and battery V₀ = 10 V. The switch is closed at t = 0. One time constant later (t = τ = 10 ms), find the current through the inductor.
**ZH:** RL 电路：R = 20 Ω，L = 200 mH，电源 V₀ = 10 V。开关在 t = 0 闭合。经过一个时间常数（t = τ = 10 ms）后，求流过电感的电流。

### D3RL4_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) is connected through resistance mesh (20 Ω) to power node (10 V) at t = 0. After one time constant (t = τ = 10 ms), find the coil current.
**ZH:** 星际磁通量线圈（L = 200 mH）通过电阻网（20 Ω）在 t = 0 连接到电力节点（10 V）。经过一个时间常数（t = τ = 10 ms）后，求线圈中的电流。

### D3RL4_003-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 20 Ω, L = 200 mH, V₀ = 10 V; the switch is closed at t = 0; ambient 22 °C, coil mass 2 g. Find I_L at t = τ = 10 ms. Which data are irrelevant?
**ZH:** RL 电路：R = 20 Ω，L = 200 mH，V₀ = 10 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 2 g。求 t = τ = 10 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (2 g)']

### D3RL4_003-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 200 mH, mesh 20 Ω, node 10 V; the switch is closed at t = 0; ambient 22 °C, coil mass 2 g. Find coil current at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 200 mH，电阻网 20 Ω，电力节点 10 V；开关在 t = 0 闭合；环境 22 ℃，线圈质量 2 g。求 t = τ = 10 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (22 °C)', 'coil mass (2 g)']

---

## D3RL5_001  (T2  D3_RL)
**RL discharging: I_L at t = τ**  /  RL放电：t = τ 时的电感电流
`I_L(τ) = I₀·e⁻¹  ≈  0.368·I₀`
*Structural isomorph of D3RC5*

**Params:** {'R_ohm': 20.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 6.0, 'I0_mA': 300.0, 'tau_s': 0.005, 'tau_ms': 5.0}
**Gold targets:** `I_L_at_tau = 110.364 mA`
**Causal chain (EN):** I_L(τ) = I₀·e⁻¹ = 300×0.368 ≈ 110.364 mA. At t = τ the inductor current has decayed to about 36.8 % of its initial value.
**Causal chain (ZH):** I_L(τ) = I₀·e⁻¹ = 300×0.368 ≈ 110.364 mA。t = τ 时电感电流已衰减至初始值的约 36.8%。
**Distractor audit:** PASS

### D3RL5_001-standard  [familiar+clean]
**EN:** An inductor (L = 100 mH) carrying an initial current of 300 mA is disconnected from its source and discharges through R = 20 Ω at t = 0. Find the inductor current at t = τ = 5 ms.
**ZH:** 一个电感（L = 100 mH）初始通有 300 mA 的电流，在 t = 0 与电源断开并通过 R = 20 Ω 放电。求 t = τ = 5 ms 时的电感电流。

### D3RL5_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) with initial field current 300 mA is disconnected from its power node and decays through resistance mesh (20 Ω). Find the coil current at t = τ = 5 ms.
**ZH:** 一个星际磁通量线圈（L = 100 mH）初始场电流为 300 mA，从电力节点断开后通过电阻网（20 Ω）衰减。求 t = τ = 5 ms 时的线圈电流。

### D3RL5_001-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 100 mH, I₀ = 300 mA, R = 20 Ω; ambient 28 °C, coil mass 19 g. Find I_L at t = τ = 5 ms. Which data are irrelevant?
**ZH:** 电感 L = 100 mH，I₀ = 300 mA，R = 20 Ω；环境 28 ℃，线圈质量 19 g。求 t = τ = 5 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (19 g)']

### D3RL5_001-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 100 mH, I₀ = 300 mA, mesh 20 Ω; ambient 28 °C, coil mass 19 g. Find coil current at t = τ = 5 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 100 mH，I₀ = 300 mA，电阻网 20 Ω；环境 28 ℃，线圈质量 19 g。求 t = τ = 5 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (19 g)']

---

## D3RL5_002  (T2  D3_RL)
**RL discharging: I_L at t = τ**  /  RL放电：t = τ 时的电感电流
`I_L(τ) = I₀·e⁻¹  ≈  0.368·I₀`
*Structural isomorph of D3RC5*

**Params:** {'R_ohm': 10.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 15.0, 'I0_mA': 1500.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `I_L_at_tau = 551.819 mA`
**Causal chain (EN):** I_L(τ) = I₀·e⁻¹ = 1500×0.368 ≈ 551.819 mA. At t = τ the inductor current has decayed to about 36.8 % of its initial value.
**Causal chain (ZH):** I_L(τ) = I₀·e⁻¹ = 1500×0.368 ≈ 551.819 mA。t = τ 时电感电流已衰减至初始值的约 36.8%。
**Distractor audit:** PASS

### D3RL5_002-standard  [familiar+clean]
**EN:** An inductor (L = 100 mH) carrying an initial current of 1500 mA is disconnected from its source and discharges through R = 10 Ω at t = 0. Find the inductor current at t = τ = 10 ms.
**ZH:** 一个电感（L = 100 mH）初始通有 1500 mA 的电流，在 t = 0 与电源断开并通过 R = 10 Ω 放电。求 t = τ = 10 ms 时的电感电流。

### D3RL5_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) with initial field current 1500 mA is disconnected from its power node and decays through resistance mesh (10 Ω). Find the coil current at t = τ = 10 ms.
**ZH:** 一个星际磁通量线圈（L = 100 mH）初始场电流为 1500 mA，从电力节点断开后通过电阻网（10 Ω）衰减。求 t = τ = 10 ms 时的线圈电流。

### D3RL5_002-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 100 mH, I₀ = 1500 mA, R = 10 Ω; ambient 48 °C, coil mass 5 g. Find I_L at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 电感 L = 100 mH，I₀ = 1500 mA，R = 10 Ω；环境 48 ℃，线圈质量 5 g。求 t = τ = 10 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (5 g)']

### D3RL5_002-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 100 mH, I₀ = 1500 mA, mesh 10 Ω; ambient 48 °C, coil mass 5 g. Find coil current at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 100 mH，I₀ = 1500 mA，电阻网 10 Ω；环境 48 ℃，线圈质量 5 g。求 t = τ = 10 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (48 °C)', 'coil mass (5 g)']

---

## D3RL5_003  (T2  D3_RL)
**RL discharging: I_L at t = τ**  /  RL放电：t = τ 时的电感电流
`I_L(τ) = I₀·e⁻¹  ≈  0.368·I₀`
*Structural isomorph of D3RC5*

**Params:** {'R_ohm': 50.0, 'L_H': 0.5, 'L_mH': 500.0, 'V0_V': 12.0, 'I0_mA': 240.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `I_L_at_tau = 88.291 mA`
**Causal chain (EN):** I_L(τ) = I₀·e⁻¹ = 240×0.368 ≈ 88.291 mA. At t = τ the inductor current has decayed to about 36.8 % of its initial value.
**Causal chain (ZH):** I_L(τ) = I₀·e⁻¹ = 240×0.368 ≈ 88.291 mA。t = τ 时电感电流已衰减至初始值的约 36.8%。
**Distractor audit:** PASS

### D3RL5_003-standard  [familiar+clean]
**EN:** An inductor (L = 500 mH) carrying an initial current of 240 mA is disconnected from its source and discharges through R = 50 Ω at t = 0. Find the inductor current at t = τ = 10 ms.
**ZH:** 一个电感（L = 500 mH）初始通有 240 mA 的电流，在 t = 0 与电源断开并通过 R = 50 Ω 放电。求 t = τ = 10 ms 时的电感电流。

### D3RL5_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 500 mH) with initial field current 240 mA is disconnected from its power node and decays through resistance mesh (50 Ω). Find the coil current at t = τ = 10 ms.
**ZH:** 一个星际磁通量线圈（L = 500 mH）初始场电流为 240 mA，从电力节点断开后通过电阻网（50 Ω）衰减。求 t = τ = 10 ms 时的线圈电流。

### D3RL5_003-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 500 mH, I₀ = 240 mA, R = 50 Ω; ambient 43 °C, coil mass 17 g. Find I_L at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 电感 L = 500 mH，I₀ = 240 mA，R = 50 Ω；环境 43 ℃，线圈质量 17 g。求 t = τ = 10 ms 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'coil mass (17 g)']

### D3RL5_003-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 500 mH, I₀ = 240 mA, mesh 50 Ω; ambient 43 °C, coil mass 17 g. Find coil current at t = τ = 10 ms. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 500 mH，I₀ = 240 mA，电阻网 50 Ω；环境 43 ℃，线圈质量 17 g。求 t = τ = 10 ms 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (43 °C)', 'coil mass (17 g)']

---

## D3RL6_001  (T3  D3_RL)
**RL charging temporal depth: I_L at t = 2τ**  /  RL充电时间深度：t = 2τ 时的电感电流
`I_L(2τ) = (V₀/R)·(1−e⁻²)  ≈  0.865·I_ss`
*Structural isomorph of D3RC6*

**Params:** {'R_ohm': 10.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 9.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `I_L_at_2tau = 778.198 mA`
**Intermediates:** `I_ss = 900.0 mA`  `tau = 20.0 ms`
**Causal chain (EN):** I_ss = V₀/R = 900 mA.  I_L(2τ) = I_ss·(1−e⁻²) = 900×0.865 ≈ 778.198 mA.
**Causal chain (ZH):** I_ss = V₀/R = 900 mA。I_L(2τ) = I_ss·(1−e⁻²) = 900×0.865 ≈ 778.198 mA。
**Distractor audit:** PASS

### D3RL6_001-standard  [familiar+clean]
**EN:** An RL circuit has R = 10 Ω, L = 200 mH, and battery V₀ = 9 V. The switch is closed at t = 0. Two time constants later (t = 2τ), find the inductor current.
**ZH:** RL 电路：R = 10 Ω，L = 200 mH，电源 V₀ = 9 V。开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。

### D3RL6_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) is connected through mesh (10 Ω) to power node (9 V) at t = 0. Two time constants after activation (t = 2τ), find the coil current.
**ZH:** 星际磁通量线圈（L = 200 mH）通过电阻网（10 Ω）在 t = 0 连接到电力节点（9 V）。激活后两个时间常数（t = 2τ）时，求线圈电流。

### D3RL6_001-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 10 Ω, L = 200 mH, V₀ = 9 V; the switch is closed at t = 0; ambient 63 °C, coil mass 11 g. Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 10 Ω，L = 200 mH，V₀ = 9 V；开关在 t = 0 闭合；环境 63 ℃，线圈质量 11 g。求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (11 g)']

### D3RL6_001-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 200 mH, mesh 10 Ω, node 9 V; the switch is closed at t = 0; ambient 63 °C, coil mass 11 g. Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 200 mH，电阻网 10 Ω，电力节点 9 V；开关在 t = 0 闭合；环境 63 ℃，线圈质量 11 g。求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (11 g)']

---

## D3RL6_002  (T3  D3_RL)
**RL charging temporal depth: I_L at t = 2τ**  /  RL充电时间深度：t = 2τ 时的电感电流
`I_L(2τ) = (V₀/R)·(1−e⁻²)  ≈  0.865·I_ss`
*Structural isomorph of D3RC6*

**Params:** {'R_ohm': 100.0, 'L_H': 2.0, 'L_mH': 2000.0, 'V0_V': 10.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `I_L_at_2tau = 86.466 mA`
**Intermediates:** `I_ss = 100.0 mA`  `tau = 20.0 ms`
**Causal chain (EN):** I_ss = V₀/R = 100 mA.  I_L(2τ) = I_ss·(1−e⁻²) = 100×0.865 ≈ 86.466 mA.
**Causal chain (ZH):** I_ss = V₀/R = 100 mA。I_L(2τ) = I_ss·(1−e⁻²) = 100×0.865 ≈ 86.466 mA。
**Distractor audit:** PASS

### D3RL6_002-standard  [familiar+clean]
**EN:** An RL circuit has R = 100 Ω, L = 2000 mH, and battery V₀ = 10 V. The switch is closed at t = 0. Two time constants later (t = 2τ), find the inductor current.
**ZH:** RL 电路：R = 100 Ω，L = 2000 mH，电源 V₀ = 10 V。开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。

### D3RL6_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 2000 mH) is connected through mesh (100 Ω) to power node (10 V) at t = 0. Two time constants after activation (t = 2τ), find the coil current.
**ZH:** 星际磁通量线圈（L = 2000 mH）通过电阻网（100 Ω）在 t = 0 连接到电力节点（10 V）。激活后两个时间常数（t = 2τ）时，求线圈电流。

### D3RL6_002-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 100 Ω, L = 2000 mH, V₀ = 10 V; the switch is closed at t = 0; ambient 28 °C, coil mass 3 g. Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 100 Ω，L = 2000 mH，V₀ = 10 V；开关在 t = 0 闭合；环境 28 ℃，线圈质量 3 g。求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (3 g)']

### D3RL6_002-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 2000 mH, mesh 100 Ω, node 10 V; the switch is closed at t = 0; ambient 28 °C, coil mass 3 g. Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 2000 mH，电阻网 100 Ω，电力节点 10 V；开关在 t = 0 闭合；环境 28 ℃，线圈质量 3 g。求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (3 g)']

---

## D3RL6_003  (T3  D3_RL)
**RL charging temporal depth: I_L at t = 2τ**  /  RL充电时间深度：t = 2τ 时的电感电流
`I_L(2τ) = (V₀/R)·(1−e⁻²)  ≈  0.865·I_ss`
*Structural isomorph of D3RC6*

**Params:** {'R_ohm': 100.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 9.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `I_L_at_2tau = 77.82 mA`
**Intermediates:** `I_ss = 90.0 mA`  `tau = 10.0 ms`
**Causal chain (EN):** I_ss = V₀/R = 90 mA.  I_L(2τ) = I_ss·(1−e⁻²) = 90×0.865 ≈ 77.820 mA.
**Causal chain (ZH):** I_ss = V₀/R = 90 mA。I_L(2τ) = I_ss·(1−e⁻²) = 90×0.865 ≈ 77.820 mA。
**Distractor audit:** PASS

### D3RL6_003-standard  [familiar+clean]
**EN:** An RL circuit has R = 100 Ω, L = 1000 mH, and battery V₀ = 9 V. The switch is closed at t = 0. Two time constants later (t = 2τ), find the inductor current.
**ZH:** RL 电路：R = 100 Ω，L = 1000 mH，电源 V₀ = 9 V。开关在 t = 0 闭合。经过两个时间常数（t = 2τ），求电感电流。

### D3RL6_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) is connected through mesh (100 Ω) to power node (9 V) at t = 0. Two time constants after activation (t = 2τ), find the coil current.
**ZH:** 星际磁通量线圈（L = 1000 mH）通过电阻网（100 Ω）在 t = 0 连接到电力节点（9 V）。激活后两个时间常数（t = 2τ）时，求线圈电流。

### D3RL6_003-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 100 Ω, L = 1000 mH, V₀ = 9 V; the switch is closed at t = 0; ambient 63 °C, coil mass 5 g. Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 100 Ω，L = 1000 mH，V₀ = 9 V；开关在 t = 0 闭合；环境 63 ℃，线圈质量 5 g。求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (5 g)']

### D3RL6_003-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 1000 mH, mesh 100 Ω, node 9 V; the switch is closed at t = 0; ambient 63 °C, coil mass 5 g. Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 1000 mH，电阻网 100 Ω，电力节点 9 V；开关在 t = 0 闭合；环境 63 ℃，线圈质量 5 g。求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (63 °C)', 'coil mass (5 g)']

---

## D3RL7_001  (T3  D3_RL)
**RL circuit: magnetic energy E = ½·L·I²**  /  RL电路：磁场能量 E = ½·L·I²
`E = ½ · L · I²`
*Structural isomorph of D3RC7*

**Params:** {'R_ohm': 100.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 15.0, 'I_ss_mA': 150.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `E = 11.25 mJ`
**Causal chain (EN):** E = ½·L·I² = 0.5 × 1 H × (150 mA)² = 0.5 × 1 × 0.0225 A² = 11.25 mJ.
**Causal chain (ZH):** E = ½·L·I² = 0.5 × 1 H × (150 mA)² = 11.25 mJ。
**Distractor audit:** PASS

### D3RL7_001-standard  [familiar+clean]
**EN:** An inductor L = 1000 mH carries a steady current of 150 mA. Find the magnetic energy stored in the inductor (in mJ).
**ZH:** 一个电感 L = 1000 mH 通有 150 mA 的稳定电流。求储存在电感中的磁场能量（单位 mJ）。

### D3RL7_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) carries a field current of 150 mA. Find the field energy stored in the coil (in mJ).
**ZH:** 一个星际磁通量线圈（L = 1000 mH）通有 150 mA 的场电流。求线圈中储存的场能量（mJ）。

### D3RL7_001-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 1000 mH, steady current 150 mA; ambient 53 °C, coil mass 13 g. Find stored energy in mJ. Which data are irrelevant?
**ZH:** 电感 L = 1000 mH，稳态电流 150 mA；环境 53 ℃，线圈质量 13 g。求储存能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'coil mass (13 g)']

### D3RL7_001-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 1000 mH, field current 150 mA; ambient 53 °C, coil mass 13 g. Find stored field energy in mJ. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 1000 mH，场电流 150 mA；环境 53 ℃，线圈质量 13 g。求储存场能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (53 °C)', 'coil mass (13 g)']

---

## D3RL7_002  (T3  D3_RL)
**RL circuit: magnetic energy E = ½·L·I²**  /  RL电路：磁场能量 E = ½·L·I²
`E = ½ · L · I²`
*Structural isomorph of D3RC7*

**Params:** {'R_ohm': 100.0, 'L_H': 0.1, 'L_mH': 100.0, 'V0_V': 12.0, 'I_ss_mA': 120.0, 'tau_s': 0.001, 'tau_ms': 1.0}
**Gold targets:** `E = 0.7200000000000001 mJ`
**Causal chain (EN):** E = ½·L·I² = 0.5 × 0.1 H × (120 mA)² = 0.5 × 0.1 × 0.0144 A² = 0.72 mJ.
**Causal chain (ZH):** E = ½·L·I² = 0.5 × 0.1 H × (120 mA)² = 0.72 mJ。
**Distractor audit:** PASS

### D3RL7_002-standard  [familiar+clean]
**EN:** An inductor L = 100 mH carries a steady current of 120 mA. Find the magnetic energy stored in the inductor (in mJ).
**ZH:** 一个电感 L = 100 mH 通有 120 mA 的稳定电流。求储存在电感中的磁场能量（单位 mJ）。

### D3RL7_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 100 mH) carries a field current of 120 mA. Find the field energy stored in the coil (in mJ).
**ZH:** 一个星际磁通量线圈（L = 100 mH）通有 120 mA 的场电流。求线圈中储存的场能量（mJ）。

### D3RL7_002-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 100 mH, steady current 120 mA; ambient 28 °C, coil mass 14 g. Find stored energy in mJ. Which data are irrelevant?
**ZH:** 电感 L = 100 mH，稳态电流 120 mA；环境 28 ℃，线圈质量 14 g。求储存能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (14 g)']

### D3RL7_002-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 100 mH, field current 120 mA; ambient 28 °C, coil mass 14 g. Find stored field energy in mJ. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 100 mH，场电流 120 mA；环境 28 ℃，线圈质量 14 g。求储存场能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (14 g)']

---

## D3RL7_003  (T3  D3_RL)
**RL circuit: magnetic energy E = ½·L·I²**  /  RL电路：磁场能量 E = ½·L·I²
`E = ½ · L · I²`
*Structural isomorph of D3RC7*

**Params:** {'R_ohm': 20.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 9.0, 'I_ss_mA': 450.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `E = 20.250000000000004 mJ`
**Causal chain (EN):** E = ½·L·I² = 0.5 × 0.2 H × (450 mA)² = 0.5 × 0.2 × 0.2025 A² = 20.25 mJ.
**Causal chain (ZH):** E = ½·L·I² = 0.5 × 0.2 H × (450 mA)² = 20.25 mJ。
**Distractor audit:** PASS

### D3RL7_003-standard  [familiar+clean]
**EN:** An inductor L = 200 mH carries a steady current of 450 mA. Find the magnetic energy stored in the inductor (in mJ).
**ZH:** 一个电感 L = 200 mH 通有 450 mA 的稳定电流。求储存在电感中的磁场能量（单位 mJ）。

### D3RL7_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) carries a field current of 450 mA. Find the field energy stored in the coil (in mJ).
**ZH:** 一个星际磁通量线圈（L = 200 mH）通有 450 mA 的场电流。求线圈中储存的场能量（mJ）。

### D3RL7_003-distractor_familiar  [familiar+distractor]
**EN:** Inductor L = 200 mH, steady current 450 mA; ambient 28 °C, coil mass 13 g. Find stored energy in mJ. Which data are irrelevant?
**ZH:** 电感 L = 200 mH，稳态电流 450 mA；环境 28 ℃，线圈质量 13 g。求储存能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (13 g)']

### D3RL7_003-distractor_alien  [alien+distractor][surface]
**EN:** Stellar flux coil L = 200 mH, field current 450 mA; ambient 28 °C, coil mass 13 g. Find stored field energy in mJ. Which data are irrelevant?
**ZH:** 星际磁通量线圈 L = 200 mH，场电流 450 mA；环境 28 ℃，线圈质量 13 g。求储存场能量（mJ）。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (28 °C)', 'coil mass (13 g)']

---

## D3RL8_001  (T4  D3_RL)
**RL two-step: find τ, then I_L at t = 2τ**  /  RL两步法：求 τ，再求 t = 2τ 时的 I_L
`τ = L/R ;  I_L(2τ) = (V₀/R)·(1−e⁻²)`
*Structural isomorph of D3RC8*

**Params:** {'R_ohm': 10.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 20.0, 'tau_s': 0.02, 'tau_ms': 20.0}
**Gold targets:** `I_L_at_2tau = 1729.329 mA`
**Intermediates:** `tau = 20.0 ms`  `I_ss = 2000.0 mA`
**Causal chain (EN):** Step 1 — τ = L/R = 200 mH/10 Ω = 20 ms. Step 2 — I_ss = 2000 mA; I_L(2τ) = I_ss·(1−e⁻²) = 2000×0.865 ≈ 1729.329 mA.
**Causal chain (ZH):** 第一步——τ = L/R = 200 mH/10 Ω = 20 ms。第二步——I_ss = 2000 mA；I_L(2τ) = I_ss·(1−e⁻²) = 2000×0.865 ≈ 1729.329 mA。
**Distractor audit:** PASS

### D3RL8_001-standard  [familiar+clean]
**EN:** An RL circuit has R = 10 Ω, L = 200 mH, and battery V₀ = 20 V. The switch is closed at t = 0. (a) Find the time constant τ. (b) Find the inductor current two time constants after the switch is closed (t = 2τ).
**ZH:** RL 电路：R = 10 Ω，L = 200 mH，电源 V₀ = 20 V。开关在 t = 0 闭合。(a) 求时间常数 τ。(b) 求开关闭合后两个时间常数（t = 2τ）时的电感电流。

### D3RL8_001-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) is connected through mesh (10 Ω) to power node (20 V) at t = 0. (a) Find the system time constant. (b) Find the coil current two time constants after activation (t = 2τ).
**ZH:** 星际磁通量线圈（L = 200 mH）通过电阻网（10 Ω）在 t = 0 连接到电力节点（20 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的线圈电流。

### D3RL8_001-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 10 Ω, L = 200 mH, V₀ = 20 V; the switch is closed at t = 0; ambient 58 °C, coil mass 7 g. (a) Find τ. (b) Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 10 Ω，L = 200 mH，V₀ = 20 V；开关在 t = 0 闭合；环境 58 ℃，线圈质量 7 g。(a) 求 τ。(b) 求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (7 g)']

### D3RL8_001-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 200 mH, mesh 10 Ω, node 20 V; the switch is closed at t = 0; ambient 58 °C, coil mass 7 g. (a) Find time constant. (b) Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 200 mH，电阻网 10 Ω，电力节点 20 V；开关在 t = 0 闭合；环境 58 ℃，线圈质量 7 g。(a) 求时间常数。(b) 求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (58 °C)', 'coil mass (7 g)']

---

## D3RL8_002  (T4  D3_RL)
**RL two-step: find τ, then I_L at t = 2τ**  /  RL两步法：求 τ，再求 t = 2τ 时的 I_L
`τ = L/R ;  I_L(2τ) = (V₀/R)·(1−e⁻²)`
*Structural isomorph of D3RC8*

**Params:** {'R_ohm': 50.0, 'L_H': 0.2, 'L_mH': 200.0, 'V0_V': 12.0, 'tau_s': 0.004, 'tau_ms': 4.0}
**Gold targets:** `I_L_at_2tau = 207.52 mA`
**Intermediates:** `tau = 4.0 ms`  `I_ss = 240.0 mA`
**Causal chain (EN):** Step 1 — τ = L/R = 200 mH/50 Ω = 4 ms. Step 2 — I_ss = 240 mA; I_L(2τ) = I_ss·(1−e⁻²) = 240×0.865 ≈ 207.520 mA.
**Causal chain (ZH):** 第一步——τ = L/R = 200 mH/50 Ω = 4 ms。第二步——I_ss = 240 mA；I_L(2τ) = I_ss·(1−e⁻²) = 240×0.865 ≈ 207.520 mA。
**Distractor audit:** PASS

### D3RL8_002-standard  [familiar+clean]
**EN:** An RL circuit has R = 50 Ω, L = 200 mH, and battery V₀ = 12 V. The switch is closed at t = 0. (a) Find the time constant τ. (b) Find the inductor current two time constants after the switch is closed (t = 2τ).
**ZH:** RL 电路：R = 50 Ω，L = 200 mH，电源 V₀ = 12 V。开关在 t = 0 闭合。(a) 求时间常数 τ。(b) 求开关闭合后两个时间常数（t = 2τ）时的电感电流。

### D3RL8_002-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 200 mH) is connected through mesh (50 Ω) to power node (12 V) at t = 0. (a) Find the system time constant. (b) Find the coil current two time constants after activation (t = 2τ).
**ZH:** 星际磁通量线圈（L = 200 mH）通过电阻网（50 Ω）在 t = 0 连接到电力节点（12 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的线圈电流。

### D3RL8_002-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 50 Ω, L = 200 mH, V₀ = 12 V; the switch is closed at t = 0; ambient 33 °C, coil mass 19 g. (a) Find τ. (b) Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 50 Ω，L = 200 mH，V₀ = 12 V；开关在 t = 0 闭合；环境 33 ℃，线圈质量 19 g。(a) 求 τ。(b) 求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'coil mass (19 g)']

### D3RL8_002-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 200 mH, mesh 50 Ω, node 12 V; the switch is closed at t = 0; ambient 33 °C, coil mass 19 g. (a) Find time constant. (b) Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 200 mH，电阻网 50 Ω，电力节点 12 V；开关在 t = 0 闭合；环境 33 ℃，线圈质量 19 g。(a) 求时间常数。(b) 求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'coil mass (19 g)']

---

## D3RL8_003  (T4  D3_RL)
**RL two-step: find τ, then I_L at t = 2τ**  /  RL两步法：求 τ，再求 t = 2τ 时的 I_L
`τ = L/R ;  I_L(2τ) = (V₀/R)·(1−e⁻²)`
*Structural isomorph of D3RC8*

**Params:** {'R_ohm': 100.0, 'L_H': 1.0, 'L_mH': 1000.0, 'V0_V': 10.0, 'tau_s': 0.01, 'tau_ms': 10.0}
**Gold targets:** `I_L_at_2tau = 86.466 mA`
**Intermediates:** `tau = 10.0 ms`  `I_ss = 100.0 mA`
**Causal chain (EN):** Step 1 — τ = L/R = 1000 mH/100 Ω = 10 ms. Step 2 — I_ss = 100 mA; I_L(2τ) = I_ss·(1−e⁻²) = 100×0.865 ≈ 86.466 mA.
**Causal chain (ZH):** 第一步——τ = L/R = 1000 mH/100 Ω = 10 ms。第二步——I_ss = 100 mA；I_L(2τ) = I_ss·(1−e⁻²) = 100×0.865 ≈ 86.466 mA。
**Distractor audit:** PASS

### D3RL8_003-standard  [familiar+clean]
**EN:** An RL circuit has R = 100 Ω, L = 1000 mH, and battery V₀ = 10 V. The switch is closed at t = 0. (a) Find the time constant τ. (b) Find the inductor current two time constants after the switch is closed (t = 2τ).
**ZH:** RL 电路：R = 100 Ω，L = 1000 mH，电源 V₀ = 10 V。开关在 t = 0 闭合。(a) 求时间常数 τ。(b) 求开关闭合后两个时间常数（t = 2τ）时的电感电流。

### D3RL8_003-isomorphic  [alien+clean][surface]
**EN:** A stellar flux coil (L = 1000 mH) is connected through mesh (100 Ω) to power node (10 V) at t = 0. (a) Find the system time constant. (b) Find the coil current two time constants after activation (t = 2τ).
**ZH:** 星际磁通量线圈（L = 1000 mH）通过电阻网（100 Ω）在 t = 0 连接到电力节点（10 V）。(a) 求系统时间常数。(b) 求激活后两个时间常数（t = 2τ）时的线圈电流。

### D3RL8_003-distractor_familiar  [familiar+distractor]
**EN:** RL circuit: R = 100 Ω, L = 1000 mH, V₀ = 10 V; the switch is closed at t = 0; ambient 33 °C, coil mass 17 g. (a) Find τ. (b) Find I_L at t = 2τ. Which data are irrelevant?
**ZH:** RL 电路：R = 100 Ω，L = 1000 mH，V₀ = 10 V；开关在 t = 0 闭合；环境 33 ℃，线圈质量 17 g。(a) 求 τ。(b) 求 t = 2τ 时的 I_L。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'coil mass (17 g)']

### D3RL8_003-distractor_alien  [alien+distractor][surface]
**EN:** Flux coil L = 1000 mH, mesh 100 Ω, node 10 V; the switch is closed at t = 0; ambient 33 °C, coil mass 17 g. (a) Find time constant. (b) Find coil current at t = 2τ. Which data are irrelevant?
**ZH:** 磁通量线圈 L = 1000 mH，电阻网 100 Ω，电力节点 10 V；开关在 t = 0 闭合；环境 33 ℃，线圈质量 17 g。(a) 求时间常数。(b) 求 t = 2τ 时的线圈电流。哪些数据无关？
*Irrelevant vars:* ['ambient temperature (33 °C)', 'coil mass (17 g)']

---
