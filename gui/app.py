import tkinter as tk
from tkinter import messagebox
from core.graph_engine import load_graph, run_dijkstra, run_mst
from core.visualization import visualize_graph

def run_app():
    G = load_graph("data/sample_graph.txt")

    root = tk.Tk()
    root.title("Smart Traffic Optimization System")
    root.geometry("500x400")

    tk.Label(root, text="Smart Traffic Optimization",
             font=("Arial", 16)).pack(pady=20)

    def dijkstra_action():
        dist, t = run_dijkstra(G, 0)
        messagebox.showinfo("Dijkstra",
                            f"Distances: {dist}\nTime: {t}")

    def mst_action():
        mst, t = run_mst(G)
        visualize_graph(mst)
        messagebox.showinfo("MST",
                            f"Time: {t}")

    tk.Button(root, text="Run Dijkstra",
              command=dijkstra_action).pack(pady=10)

    tk.Button(root, text="Run MST",
              command=mst_action).pack(pady=10)

    tk.Button(root, text="Exit",
              command=root.quit).pack(pady=20)

    root.mainloop()