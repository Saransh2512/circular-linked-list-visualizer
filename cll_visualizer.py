import tkinter as tk
import math

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            new.next = self.head
            return
        temp = self.head
        while temp.next != self.head:
            temp = temp.next
        temp.next = new
        new.next = self.head

    def delete_head(self):
        if not self.head:
            return
        if self.head.next == self.head:
            self.head = None
            return
        last = self.head
        while last.next != self.head:
            last = last.next
        self.head = self.head.next
        last.next = self.head

    def get_nodes(self):
        nodes = []
        if not self.head:
            return nodes
        temp = self.head
        while True:
            nodes.append(temp)
            temp = temp.next
            if temp == self.head:
                break
        return nodes


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Circular Linked List - Pro Visualizer")

        self.cll = CircularLinkedList()
        self.current = 0
        self.running = False
        self.direction = 1
        self.step_count = 0

        self.canvas = tk.Canvas(root, width=950, height=650, bg="#0f172a")
        self.canvas.pack()

        panel = tk.Frame(root, bg="#0f172a")
        panel.pack(pady=10)

        self.entry = tk.Entry(panel, width=8, font=("Arial", 12))
        self.entry.pack(side="left", padx=5)

        tk.Button(panel, text="Insert", command=self.insert,
                  bg="#22c55e", fg="white").pack(side="left", padx=5)

        tk.Button(panel, text="Delete Head", command=self.delete,
                  bg="#ef4444", fg="white").pack(side="left", padx=5)

        tk.Button(panel, text="Clear", command=self.clear,
                  bg="#64748b", fg="white").pack(side="left", padx=5)

        tk.Button(panel, text="▶ Play", command=self.start,
                  bg="#3b82f6", fg="white").pack(side="left", padx=5)

        tk.Button(panel, text="⏸ Pause", command=self.stop,
                  bg="#f59e0b", fg="white").pack(side="left", padx=5)

        tk.Button(panel, text="Reverse", command=self.reverse,
                  bg="#a855f7", fg="white").pack(side="left", padx=5)

        self.speed = tk.Scale(panel, from_=200, to=1500,
                              orient="horizontal", label="Speed",
                              bg="#0f172a", fg="white")
        self.speed.set(700)
        self.speed.pack(side="left", padx=10)

    def insert(self):
        val = self.entry.get()
        if val.isdigit():
            self.cll.insert_end(int(val))
            self.entry.delete(0, tk.END)
            self.draw()

    def delete(self):
        self.cll.delete_head()
        self.draw()

    def clear(self):
        self.cll = CircularLinkedList()
        self.draw()

    def start(self):
        if not self.running:
            self.running = True
            self.animate()

    def stop(self):
        self.running = False

    def reverse(self):
        self.direction *= -1

    def animate(self):
        if not self.running:
            return

        nodes = self.cll.get_nodes()
        if not nodes:
            return

        self.draw(pointer=self.current)

        self.current = (self.current + self.direction) % len(nodes)
        self.step_count += 1

        self.root.after(self.speed.get(), self.animate)

    def draw(self, pointer=None):
        self.canvas.delete("all")
        nodes = self.cll.get_nodes()
        n = len(nodes)

        if n == 0:
            self.canvas.create_text(475, 320, text="List is Empty",
                                    fill="white", font=("Arial", 18))
            return

        cx, cy, r = 475, 320, 230
        pos = []

        for i in range(n):
            angle = 2 * math.pi * i / n
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            pos.append((x, y))

        # Draw edges
        for i in range(n):
            x1, y1 = pos[i]
            x2, y2 = pos[(i + 1) % n]
            self.canvas.create_line(x1, y1, x2, y2,
                                    fill="#64748b", width=2, arrow=tk.LAST)

        # Draw nodes
        for i, node in enumerate(nodes):
            x, y = pos[i]

            color = "#38bdf8"
            if i == 0:
                color = "#fbbf24"
            if pointer == i:
                color = "#ef4444"

            self.canvas.create_oval(x-40, y-40, x+40, y+40,
                                    fill=color, outline="white", width=2)
            self.canvas.create_text(x, y, text=str(node.data),
                                    fill="white", font=("Arial", 14, "bold"))

        # Pointer arrow
        if pointer is not None:
            x, y = pos[pointer]
            self.canvas.create_line(x, y-90, x, y-40,
                                    fill="#ef4444", width=3, arrow=tk.LAST)
            self.canvas.create_text(x, y-110, text="Current",
                                    fill="#ef4444")

        # Labels
        hx, hy = pos[0]
        self.canvas.create_text(hx, hy+70, text="Head",
                                fill="#fbbf24")

        self.canvas.create_text(475, 40,
            text="Circular Linked List Visualizer",
            fill="white", font=("Arial", 20, "bold"))

        self.canvas.create_text(475, 80,
            text=f"Steps: {self.step_count}",
            fill="#94a3b8", font=("Arial", 12))


root = tk.Tk()
app = App(root)
root.mainloop()