

import tkinter as tk
import random
import time

class ShellSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("希尔排序可视化")
        
        # 参数设置
        self.width = 800
        self.height = 400
        self.data_count = 50  # 柱子数量
        self.data = [random.randint(10, 350) for _ in range(self.data_count)]
        
        # UI 组件
        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="white")
        self.canvas.pack(pady=20)
        
        self.btn_start = tk.Button(self.root, text="开始希尔排序", command=self.run_sort)
        self.btn_start.pack(side=tk.LEFT, padx=20)
        
        self.label_gap = tk.Label(self.root, text="当前增量 (Gap): -", font=("Arial", 12))
        self.label_gap.pack(side=tk.RIGHT, padx=20)
        
        self.draw_bars()

    def draw_bars(self, highlight_indices=None, color="skyblue"):
        """绘制柱状图"""
        self.canvas.delete("all")
        bar_width = self.width / self.data_count
        for i, val in enumerate(self.data):
            x0 = i * bar_width
            y0 = self.height - val
            x1 = (i + 1) * bar_width
            y1 = self.height
            
            
            current_color = "red" if highlight_indices and i in highlight_indices else color
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=current_color, outline="white")
        self.root.update()

    def run_sort(self):
        """希尔排序核心算法 + 动画"""
        n = len(self.data)
        gap = n // 2
        
        while gap > 0:
            self.label_gap.config(text=f"当前增量 (Gap): {gap}")
            for i in range(gap, n):
                temp = self.data[i]
                j = i
                
                
                while j >= gap and self.data[j - gap] > temp:
                    self.data[j] = self.data[j - gap]
                    j -= gap
                    self.draw_bars(highlight_indices=[j, j + gap])
                    time.sleep(0.05)  
                
                self.data[j] = temp
                self.draw_bars(highlight_indices=[j])
            
            gap //= 2
        
        self.label_gap.config(text="排序完成！")
        self.draw_bars(color="lightgreen")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShellSortVisualizer(root)
    root.mainloop()
