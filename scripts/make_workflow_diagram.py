"""Draw the AI-driven three-stage workflow graphic embedded in README.md."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

ROOT = Path(r"D:\AEDT_project\tianxian")
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

REG = FontProperties(fname=r"C:\Windows\Fonts\msyh.ttc")
BOLD = FontProperties(fname=r"C:\Windows\Fonts\msyhbd.ttc")

fig, ax = plt.subplots(figsize=(15.5, 10.3), dpi=220)
fig.patch.set_facecolor("#F8FAFC")
ax.set_facecolor("#F8FAFC")
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

def box(x, y, w, h, fc, ec, lw=1.5, r=1.25, z=1):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}",
                       facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z)
    ax.add_patch(p)
    return p

def text(x, y, s, size=12, color="#172033", weight="regular", ha="left", va="center", z=5):
    ax.text(x, y, s, fontproperties=(BOLD if weight == "bold" else REG),
            fontsize=size, color=color, ha=ha, va=va, zorder=z)

# Title.
text(50, 97.1, "AI 驱动的微带贴片天线与空心天线罩三阶段仿真验证流程",
     size=22.5, color="#10233F", weight="bold", ha="center")
text(50, 93.8, "统一执行主体：Codex × deepseek-4.1-flash-1214 ｜ 自主规划 · 工具调用 · 物理反馈诊断 · 校验与归档",
     size=11.5, color="#4B5D73", ha="center")

# AI agent rail spanning all stages.
box(3.0, 9.0, 17.2, 82.2, "#172A46", "#172A46", lw=1.8, r=1.5, z=2)
text(11.6, 86.1, "AI 执行代理", size=15, color="#FFFFFF", weight="bold", ha="center")
text(11.6, 81.0, "Codex", size=17, color="#76D7F2", weight="bold", ha="center")
text(11.6, 77.5, "×", size=13, color="#C7D6E6", weight="bold", ha="center")
text(11.6, 73.3, "deepseek-4.1-flash-1214", size=10.2, color="#FFFFFF", weight="bold", ha="center")
ax.plot([5.4, 17.8], [68.9, 68.9], color="#55708F", lw=1.0, zorder=4)
for yy, label in [(63.8, "任务拆解与规划"), (57.3, "MCP 工具调用"), (50.8, "代码生成与修正"),
                  (44.3, "物理反馈诊断"), (37.8, "独立交叉校验"), (31.3, "数值结果归档"), (24.8, "报告生成")]:
    ax.add_patch(Circle((6.1, yy), 0.38, facecolor="#76D7F2", edgecolor="none", zorder=5))
    text(7.1, yy, label, size=9.5, color="#E8F1FA")
text(11.6, 15.2, "三阶段均由同一\nAI 代理闭环驱动", size=10.4, color="#B8D4EE", weight="bold", ha="center", va="center")

stages = [
    dict(n="01", y=69.0, h=21.2, fc="#EAF3FE", ec="#2463A8", c="#164E8A",
         title="阶段一｜AI 驱动的闭环天线设计",
         tools="工具：AEDT 2023.1 / HFSS · PyAEDT-MCP 0.6.1 · Codex × deepseek-4.1-flash-1214",
         action="A0_Patch_NoRadome：真实求解 → 复 S11 / 输入阻抗诊断 → 物理导向参数迭代 → 严格网格加密",
         result="G1 通过｜S11@9.4 GHz −19.85 dB｜9.3–9.5 GHz 最差 −13.02 dB｜实现增益 7.037 dBi｜辐射效率 99.87%"),
    dict(n="02", y=39.4, h=21.2, fc="#E8F7F2", ec="#16836F", c="#0C6D5C",
         title="阶段二｜参数化空心半球罩建模与独立 STL 验证",
         tools="工具：Sculta 0.4.7 · Python / NumPy / SciPy · Codex × deepseek-4.1-flash-1214",
         action="dome.sculta：同心球布尔差 → 上半球 1.5 mm 薄壁空心壳 → dome.stl → 独立拓扑 / 射线测厚 / 自相交校验",
         result="G2 通过｜70 × 70 × 35 mm｜9,216 三角面｜单一连通 · 水密 · 0 自相交｜实际径向壁厚 1.498–1.500 mm"),
    dict(n="03", y=9.8, h=21.2, fc="#FFF1E4", ec="#C9620A", c="#A84B05",
         title="阶段三｜有罩 HFSS 装配、严格求解与定量对照",
         tools="工具：AEDT / HFSS · PyAEDT-MCP · Python 后处理 · Codex × deepseek-4.1-flash-1214",
         action="A1_Patch_WithDome：mm STL 实际导入 → εr = 3.2 / tanδ = 0.008 → 双频扫 → 增益 / 效率 / E·H / 极坐标",
         result="G3 通过｜S11@9.4 GHz −8.67 dB｜实现增益 6.580 dBi｜辐射效率 96.15%｜总效率 83.83%｜方向图定量对比"),
]

for st in stages:
    y, h = st["y"], st["h"]
    box(24.0, y, 72.0, h, st["fc"], st["ec"], lw=1.7, r=1.15, z=2)
    # Stage number badge.
    ax.add_patch(Circle((28.0, y + h - 4.5), 2.05, facecolor=st["ec"], edgecolor="none", zorder=4))
    text(28.0, y + h - 4.47, st["n"], size=10.5, color="white", weight="bold", ha="center")
    text(31.5, y + h - 4.45, st["title"], size=14.2, color=st["c"], weight="bold")
    text(27.0, y + h - 9.3, st["tools"], size=9.65, color="#41556B")
    text(27.0, y + h - 13.0, st["action"], size=10.15, color="#1C2D42")
    # Result pill inside card.
    box(26.0, y + 1.45, 68.0, 4.25, "#FFFFFF", st["ec"], lw=1.0, r=0.75, z=3)
    text(60.0, y + 3.58, st["result"], size=9.85, color=st["c"], weight="bold", ha="center")
    # AI rail dashed connector to each stage.
    arrow = FancyArrowPatch((20.3, y + h / 2), (23.8, y + h / 2), arrowstyle="-|>",
                            mutation_scale=13, linewidth=1.8, color="#49637E",
                            linestyle=(0, (3, 2)), zorder=4)
    ax.add_patch(arrow)
    ax.add_patch(Circle((20.3, y + h / 2), 0.48, facecolor="#76D7F2", edgecolor="#172A46", lw=0.8, zorder=6))

# Stage-to-stage hand-off arrows and labels.
def flow_arrow(y1, y2, label):
    arrow = FancyArrowPatch((60.0, y1), (60.0, y2), arrowstyle="-|>",
                            mutation_scale=18, linewidth=2.4, color="#344E69", zorder=5)
    ax.add_patch(arrow)
    text(61.5, (y1 + y2) / 2, label, size=9.4, color="#344E69", weight="bold")

flow_arrow(69.0, 60.8, "最终无罩基准数据（保持只读）")
flow_arrow(39.4, 31.2, "实际导出 dome.stl｜mm 坐标｜SHA-256 可追溯")

# Footer strip.
box(24.0, 2.4, 72.0, 4.3, "#E8EDF3", "#AAB8C7", lw=1.0, r=0.85, z=2)
text(60.0, 4.55, "可复现交付：可重跑源码 · AEDT 工程 · dome.sculta / dome.stl · 原始 CSV / JSON · 图表 · 自动校验脚本 · 综合报告",
     size=9.7, color="#31465E", weight="bold", ha="center")

fig.savefig(OUT / "ai_driven_workflow.png", dpi=220, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=0.12)
fig.savefig(OUT / "ai_driven_workflow.svg", facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=0.12)
plt.close(fig)
print(OUT / "ai_driven_workflow.png")
