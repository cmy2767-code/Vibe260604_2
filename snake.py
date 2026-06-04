import random
import tkinter as tk


WIDTH = 400
HEIGHT = 400
CELL_SIZE = 20
SPEED = 120


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Snake Game")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#111827", highlightthickness=0)
        self.canvas.pack()

        self.canvas.create_text(WIDTH // 2, 18, text="Snake Game", fill="white", font=("Malgun Gothic", 12, "bold"))

        self.score_label = self.canvas.create_text(WIDTH - 55, 18, text="Score: 0", fill="#BFDBFE", font=("Malgun Gothic", 10, "bold"))

        self.direction = "Right"
        self.next_direction = "Right"
        self.snake = [(6, 6), (5, 6), (4, 6)]
        self.food = None
        self.score = 0
        self.running = True

        self.spawn_food()
        self.draw()

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.after(SPEED, self.update)

    def on_key_press(self, event):
        key = event.keysym
        if key in ("Up", "Down", "Left", "Right"):
            opposite = {
                "Up": "Down",
                "Down": "Up",
                "Left": "Right",
                "Right": "Left",
            }
            if opposite[key] != self.direction:
                self.next_direction = key

    def spawn_food(self):
        while True:
            x = random.randint(0, (WIDTH // CELL_SIZE) - 1)
            y = random.randint(0, (HEIGHT // CELL_SIZE) - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#111827", outline="")
        self.canvas.create_text(WIDTH // 2, 18, text="Snake Game", fill="white", font=("Malgun Gothic", 12, "bold"))
        self.canvas.itemconfig(self.score_label, text=f"Score: {self.score}")

        for x, y in self.snake:
            self.canvas.create_rectangle(
                x * CELL_SIZE,
                y * CELL_SIZE,
                x * CELL_SIZE + CELL_SIZE - 1,
                y * CELL_SIZE + CELL_SIZE - 1,
                fill="#22C55E",
                outline="#14532D",
            )

        fx, fy = self.food
        self.canvas.create_oval(
            fx * CELL_SIZE,
            fy * CELL_SIZE,
            fx * CELL_SIZE + CELL_SIZE - 1,
            fy * CELL_SIZE + CELL_SIZE - 1,
            fill="#F472B6",
            outline="#9D174D",
        )

        if not self.running:
            self.canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2,
                text="게임 오버!\n다시 실행해 주세요.",
                fill="white",
                font=("Malgun Gothic", 14, "bold"),
            )

    def update(self):
        if not self.running:
            return

        self.direction = self.next_direction

        head_x, head_y = self.snake[0]
        if self.direction == "Up":
            new_head = (head_x, head_y - 1)
        elif self.direction == "Down":
            new_head = (head_x, head_y + 1)
        elif self.direction == "Left":
            new_head = (head_x - 1, head_y)
        else:
            new_head = (head_x + 1, head_y)

        if (
            new_head[0] < 0
            or new_head[0] >= WIDTH // CELL_SIZE
            or new_head[1] < 0
            or new_head[1] >= HEIGHT // CELL_SIZE
            or new_head in self.snake
        ):
            self.running = False
            self.draw()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.spawn_food()
        else:
            self.snake.pop()

        self.draw()
        self.root.after(SPEED, self.update)


if __name__ == "__main__":
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()
