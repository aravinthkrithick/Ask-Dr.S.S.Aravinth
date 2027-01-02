import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

SCHEMATICS = {
3: ("Chatbot Architecture", ["Student", "Chat UI", "NLP Engine", "Knowledge Base", "Response"]),
11: ("NLP Pipeline", ["Raw Text", "Tokenizer", "POS Tagger", "NER", "Intent"]),
21: ("ML Training System", ["Dataset", "Training", "ML Model", "Testing", "Prediction"]),
29: ("Intent Classification", ["Question", "TF-IDF", "Classifier", "Intent Label", "Answer"]),
32: ("Rule-Based Chatbot", ["Student", "Keyword Match", "If-Else Rules", "Fixed Answer", "Student"]),
39: ("Chatbot Deployment", ["Python Code", "GitHub", "Streamlit Cloud", "Public Link", "Student Mobile"]),
}

def draw_schematic(topic_no):
    title, parts = SCHEMATICS[topic_no]
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.2); ax.axis("off")
    ax.set_title(title, fontsize=15, fontweight="bold", color="#0b2a5b")
    colors = ["#ffe082", "#90caf9", "#a5d6a7", "#ffccbc", "#ce93d8"]
    for i, part in enumerate(parts):
        x = 0.3 + i * 1.92
        box = FancyBboxPatch((x, 1.0), 1.55, 1.25, boxstyle="round,pad=0.08", facecolor=colors[i], edgecolor="#0b2a5b", linewidth=2)
        ax.add_patch(box)
        ax.add_patch(Circle((x + 0.78, 2.45), 0.22, facecolor="#0b2a5b", edgecolor="white"))
        ax.text(x + 0.78, 2.45, str(i + 1), ha="center", va="center", color="white", fontweight="bold")
        ax.text(x + 0.78, 1.62, part, ha="center", va="center", fontsize=9, fontweight="bold", wrap=True)
        if i < len(parts) - 1:
            ax.add_patch(FancyArrowPatch((x + 1.58, 1.62), (x + 1.90, 1.62), arrowstyle="->", mutation_scale=18, linewidth=2, color="#0b2a5b"))
    plt.tight_layout()
    return fig
