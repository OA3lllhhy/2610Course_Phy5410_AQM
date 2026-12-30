# PHY5410 第 1 至 6 章期末复习

- [宇称不守恒专题](../../output/pdf/PHY5410_Parity.pdf) 共 10 页，按 A4 双面打印需 5 张纸。第 1 页速查，第 2–3 页为极化核衰变，第 4–6 页为旋转、宇称与螺旋度，第 7–9 页为奇宇称微扰，第 10 页用角动量相加推导前后不对称。英文题干与中文解答均为自拟，页脚标注合订本印刷页码。
- [复习宝典](../../output/pdf/PHY5410_Final.pdf) 共 42 页。页脚可以跳回题型索引与作业表。A4 双面打印时，第 41 页与第 42 页分别是自测题和答案。
- [考场速查](../../output/pdf/PHY5410_Quick.pdf) 共 4 页。下方索引均指主册页码。速查第 4 页给出每道章末题的具体位置。
- [第五章算符与量子数](../../output/pdf/PHY5410_Ch5_Operators.pdf) 共 4 页。第 1 页区分算符、量子数与测量值，第 2 页用两个自旋解释换基，第 3 页从最高态计算 CG 系数，第 4 页对应 PS5 两道题。为便于辨认，合成角动量量子数记为小写 j，总投影量子数记为大写 M。

## 第五章补充资料

| 主题 | 页数 |
| --- | ---: |
| [换基与联合测量](../../output/pdf/PHY5410_Basis.pdf) | 6 |
| [角动量算符单页速查](../../output/pdf/PHY5410_Ch5_Quick.pdf) | 1 |
| [角动量算符作用详表](../../output/pdf/PHY5410_Ch5_Actions.pdf) | 6 |
| [习题 4，三个自旋与海森堡模型](../../output/pdf/PHY5410_Ch5_Q4.pdf) | 6 |
| [习题 4、5、9 合集](../../output/pdf/PHY5410_Ch5_Q4_5_9.pdf)，前六页与单独的习题 4 相同 | 10 |

## 材料定位

L 指 [合订本](../../lectures/PHY5410-Lecture-Note.pdf) 的 PDF 阅读器页码。C1 至 C5 分别指分章版。两个版本有分页和例题编号差异，查题请先按章末题号和题名匹配。

| 章 | 合订本正文与章末题 | 合订本章末题 | 分章版习题页 | 题数 | 主册中优先查阅 |
|---|---|---|---|---|---|
| 1 | 10–77 | 70–77 | [61–67](../../lectures/PHY5410_Chapter_1.pdf) | 20 | 36–40、24 |
| 2 | 78–123 | 116–123 | [38–45](../../lectures/PHY5410_Chapter_2.pdf) | 16 | 29–35、5 |
| 3 | 124–159 | 156–159 | [32–35](../../lectures/PHY5410_AY2627T1-Chap_III.pdf) | 8 | 25–28、37 |
| 4 | 160–188 | 187–188 | [28–29](../../lectures/PHY5410_AY2627T1-Chap4.pdf) | 9 | 21–24 |
| 5 | 189–236 | 234–236 | [39–41](../../lectures/PHY5410_AY2627T1-Chap5.pdf) | 9 | 3–12 |
| 6 | 237–264 | 261–264 | 使用合订本 | 12 | 13–20 |

手写稿为 [PS1](../../assignments/AQM_PS1_LiuHaoyun.pdf)、[PS2](../../assignments/AQM_PS2_LiuHaoyun.pdf)、[PS3](../../assignments/AQM_PS3_LiuHaoyun.pdf)、[PS4](../../assignments/AQM_PS4_LiuHaoyun.pdf)、[PS5](../../assignments/AQM_PS5_LiuHaoyun.pdf)、[PS6](../../assignments/AQM_PS6_LiuHaoyun.pdf)。主册中 PS5 和 PS6 的题号按讲义中标为 Problem Set 5 和 Problem Set 6 的题头确定。主册第 2 页按手写稿的实际内容整理了编号差异。第五章的降阶相位遵循合订本例 5.10。

关于期末与补考的归属，依据 L118–119、188、236、262–263 的题头。另有 [2025 年 3 月](../../solutions/exams/2025-03-Midterm-Solutions.pdf)和 [2025 年 10 月](../../solutions/exams/2025-10-Midterm-Solutions.pdf)两份期中卷解答。主册第 28、36 页分别说明 Landau 辅助升降算符和非正交归一化在旧答案中的问题。后两章不在本次复习范围内，微扰题 7 的跨章问题只写到相互作用绘景与形式极限。

## 编译与检查

从本目录执行以下命令。导出的四份 PDF 放在仓库根目录下的 output/pdf，临时文件放在 .build/final。另用 `sh build.sh supplements` 编译第五章的五份补充资料。只编译宇称专题可用 `sh build.sh parity`。

```sh
sh build.sh
```

使用 XeLaTeX、TeX Live 自带的 Fandol 与 Latin Modern 字体。已附四张矢量图，平常编译不需要 Python。修改图形后可用安装了 ReportLab 的 Python 执行 `python3 figures.py` 重新生成。

`python3 verify.py` 需要 SymPy 和 mpmath。用同一环境运行 `python3 verify_parity.py` 可单独检验宇称专题的半球积分、对易子、归一化旋量、复数耦合与角分布。主册脚本独立构造自旋、费米子与谐振子算符，检查 CG 相位、三角形交换与手征项、反向场简并微扰、三能级、受迫振子、Hubbard、Gram 归一化和部分密度算符。它检验选定的代数结果。修改习题编排后仍需核对 PDF 页码、公式排版和速查表。
