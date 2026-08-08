# Candidate Qualitative Examples (verbatim)

Pulled automatically for the Discussion's error-analysis section. Pick 2–3 of the most striking and quote them verbatim. (On mock data these are synthetic placeholders.)

## Fatal Physical Fallacies (fpf = 1): 2 found

- **D3RC2_002-St** (standard, zh, gpt-4o); gold = [{"key": "Q", "value": 50.0, "unit": "μC", "tol_pct": 2}]
  > 要解答这个问题，我们可以按照以下步骤进行推理：

1. **判断电路工作状态（充电还是放电）**：
   - 题目中提到电容通过电阻被电源充满电，因此电路处于充电状态。

2. **计算时间常数 τ = R·C**：
   - 给定电阻 \( R = 100 \, \Omega \) 和电容 \( C = 5 \, \mu F = 5 \times 10^{-6} \, F \)。
   - 时间常数 \( \tau = R \cdot C = 100 \, \Omega \times 5 \times 10^{-6} \, F = 5 \times 10^{-4} \, s \)。

3. **说明适用公式及理由（因果链：V驱动I，I给C充电）**：
   - 在充电过程中，电容的电压 \( V(t) \) 随时间变化的公式为：
     \[
     V(t) = V_0 \left

- **D3RC2_002-Is** (isomorphic, zh, gpt-4o); gold = [{"key": "Q", "value": 50.0, "unit": "μC", "tol_pct": 2}]
  > 要解答这个问题，我们需要按照给定的步骤进行推理：

1. **判断电路工作状态（充电还是放电）**：
   - 题目中提到电容通过能量核心被充满电，因此电路处于充电状态。

2. **计算时间常数 τ = R·C**：
   - 电阻 \( R = 100 \, \Omega \)，电容 \( C = 5 \, \mu F = 5 \times 10^{-6} \, F \)。
   - 时间常数 \( \tau = R \cdot C = 100 \, \Omega \times 5 \times 10^{-6} \, F = 5 \times 10^{-4} \, s \)。

3. **说明适用公式及理由（因果链：V驱动I，I给C充电）**：
   - 在充电过程中，电容的电压 \( V(t) \) 随时间变化的公式为：
     \[
     V(t) = V_0 \left(1


## Contamination cases (con = 1): 62 found

- **D1F4_001-Di** (distractor_familiar, zh); irrelevant value entered the reasoning/answer.
  > 要计算箱子的加速度，我们可以使用牛顿第二定律。牛顿第二定律表述为：

\[ F_{\text{net}} = m \cdot a \]

其中：
- \( F_{\text{net}} \) 是净力，
- \( m \) 是物体的质量，
- \( a \) 是物体的加速度。

在这个问题中，箱子受到的推力是 34 N，摩擦力是 10 N。净力 \( F_{\text{net}} \) 可以通过推力减去摩擦力得到：

\[ F_{\text{net}} = 34 \, \text{N} - 10 \, \text{N} = 24 \, \text{N} \]

箱子的质量 \( m \) 是 8

- **D1F4_001-Di** (distractor_familiar, zh); irrelevant value entered the reasoning/answer.
  > 根据牛顿第二定律，合力 \( F_{\text{合}} \) 产生加速度 \( a \)，其公式为：

\[ F_{\text{合}} = m \cdot a \]

其中 \( m \) 是物体的质量，\( a \) 是加速度。

题目中给出的力有：
- 推力 \( F_{\text{推}} = 34 \, \text{N} \)
- 摩擦力 \( F_{\text{摩}} = 10 \, \text{N} \)

合力 \( F_{\text{合}} \) 可以通过推力和摩擦力的差来计算，因为摩擦力与推力方向相反：

\[ F_{\text{合}} = F_{\text{推}} - F_{

- **D1F4_001-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 要计算模块的加速度，我们可以使用牛顿第二定律：

\[ F_{\text{net}} = m \cdot a \]

其中，\( F_{\text{net}} \) 是净力，\( m \) 是质量，\( a \) 是加速度。

已知推力为 34 N，阻力为 10 N，因此净力为：

\[ F_{\text{net}} = 34 \, \text{N} - 10 \, \text{N} = 24 \, \text{N} \]

模块的质量 \( m = 8 \, \text{kg} \)。

根据牛顿第二定律，计算加速度 \( a \)：

\[ a = \frac{F_{\text{net}}

- **D1F4_002-Di** (distractor_familiar, zh); irrelevant value entered the reasoning/answer.
  > 要计算箱子的加速度，我们可以使用牛顿第二定律。牛顿第二定律表述为：

\[ F_{\text{net}} = m \cdot a \]

其中，\( F_{\text{net}} \) 是净力，\( m \) 是质量，\( a \) 是加速度。

在这个问题中，箱子受到的推力是 22 N，摩擦力是 4 N。净力 \( F_{\text{net}} \) 可以通过推力减去摩擦力得到：

\[ F_{\text{net}} = 22 \, \text{N} - 4 \, \text{N} = 18 \, \text{N} \]

箱子的质量 \( m \) 是 6 kg。将这些值代入牛顿第二定律公

- **D1F4_002-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 要计算加速度，我们可以使用牛顿第二定律：

\[ F_{\text{net}} = m \cdot a \]

其中，\( F_{\text{net}} \) 是净力，\( m \) 是质量，\( a \) 是加速度。

已知推力为 22 N，阻力为 4 N，因此净力为：

\[ F_{\text{net}} = 22 \, \text{N} - 4 \, \text{N} = 18 \, \text{N} \]

质量 \( m = 6 \, \text{kg} \)。

代入牛顿第二定律：

\[ 18 \, \text{N} = 6 \, \text{kg} \cdot a \]

解出

- **D1F4_002-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 在这道题中，我们需要计算模块的加速度。根据牛顿第二定律，合力等于质量乘以加速度，即：

\[ F_{\text{net}} = m \cdot a \]

其中：
- \( F_{\text{net}} \) 是合力，
- \( m \) 是质量，
- \( a \) 是加速度。

已知推力为 22 N，阻力为 4 N，因此合力为：

\[ F_{\text{net}} = 22 \, \text{N} - 4 \, \text{N} = 18 \, \text{N} \]

模块的质量 \( m = 6 \, \text{kg} \)。

根据牛顿第二定律，计算加速度 \( a \)：

\

- **D1F4_003-Di** (distractor_familiar, zh); irrelevant value entered the reasoning/answer.
  > 根据牛顿第二定律，合力 \( F_{\text{合}} \) 可以用来计算物体的加速度 \( a \)。合力是所有作用在物体上的力的矢量和。在这个问题中，箱子受到一个24 N的推力和一个8 N的摩擦力。

首先，我们计算合力：
\[ F_{\text{合}} = F_{\text{推}} - F_{\text{摩擦}} = 24 \, \text{N} - 8 \, \text{N} = 16 \, \text{N} \]

接下来，使用牛顿第二定律 \( F_{\text{合}} = m \cdot a \) 来求加速度 \( a \)：
\[ a = \frac{F_{\text{合}}}

- **D1F5_003-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 在这道题中，我们需要计算模块 A 对模块 B 的反作用力以及两个模块的加速度。根据牛顿第三定律，模块 A 对模块 B 的反作用力与模块 B 对模块 A 的作用力大小相等，方向相反。因此，模块 A 对模块 B 的反作用力也是 20 N。

接下来，我们计算两个模块的加速度。根据牛顿第二定律，力等于质量乘以加速度，即 \( F = ma \)。

1. 模块 A 的加速度：
   \[
   a_A = \frac{F}{m_A} = \frac{20 \, \text{N}}{5 \, \text{kg}} = 4 \, \text{m/s}^2
   \]

2. 模块 B 的加速度：

- **D1F6_001-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 要解决这个问题，我们需要使用牛顿第二定律，它表明合力等于物体的质量乘以加速度，即 \( F = m \cdot a \)。

首先，我们计算加速度 \( a \)。加速度是速度的变化量除以时间：

\[
a = \frac{\Delta v}{\Delta t} = \frac{10 \, \text{m/s} - 2 \, \text{m/s}}{2 \, \text{s}} = \frac{8 \, \text{m/s}}{2 \, \text{s}} = 4 \, \text{m/s}^2
\]

探测器的质量 \( m \) 是 8 kg。因此，合力 \( F \) 为：

\[
F

- **D1F6_001-Di** (distractor_alien, zh); irrelevant value entered the reasoning/answer.
  > 要解决这个问题，我们需要使用牛顿第二定律，它表明合力等于物体的质量乘以加速度，即 \( F = m \cdot a \)。

首先，我们计算加速度 \( a \)。加速度是速度的变化量除以时间：

\[
a = \frac{\Delta v}{\Delta t} = \frac{10 \, \text{m/s} - 2 \, \text{m/s}}{2 \, \text{s}} = \frac{8 \, \text{m/s}}{2 \, \text{s}} = 4 \, \text{m/s}^2
\]

探测器的质量 \( m \) 是 8 kg。因此，合力 \( F \) 为：

\[
F
