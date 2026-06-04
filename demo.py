import tkinter as tk


class BreakoutGame:
    def __init__(self, root):
        self.root = root
        self.root.title("블럭깨기")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=480, height=420, bg="#111827")
        self.canvas.pack()

        self.canvas.create_text(240, 30, text="블럭깨기 게임", fill="white", font=("Malgun Gothic", 14, "bold"))

        self.paddle = self.canvas.create_rectangle(190, 380, 290, 395, fill="#60A5FA", outline="")
        self.ball = self.canvas.create_oval(235, 360, 245, 370, fill="#F472B6", outline="")

        self.bricks = []
        self.create_bricks()

        self.dx = 3
        self.dy = -3
        self.running = True
        self.left_pressed = False
        self.right_pressed = False

        self.canvas.focus_set()
        self.canvas.bind("<KeyPress-Left>", self.on_key_press)
        self.canvas.bind("<KeyRelease-Left>", self.on_key_release)
        self.canvas.bind("<KeyPress-Right>", self.on_key_press)
        self.canvas.bind("<KeyRelease-Right>", self.on_key_release)

        self.update()

    def create_bricks(self):
        colors = ["#FCA5A5", "#FCD34D", "#86EFAC", "#93C5FD", "#C4B5FD"]
        for row in range(5):
            for col in range(8):
                x1 = 20 + col * 56
                y1 = 70 + row * 25
                x2 = x1 + 50
                y2 = y1 + 18
                brick = self.canvas.create_rectangle(x1, y1, x2, y2, fill=colors[row % len(colors)], outline="")
                self.bricks.append(brick)

    def on_key_press(self, event):
        if event.keysym == "Left":
            self.left_pressed = True
        elif event.keysym == "Right":
            self.right_pressed = True

    def on_key_release(self, event):
        if event.keysym == "Left":
            self.left_pressed = False
        elif event.keysym == "Right":
            self.right_pressed = False

    def update(self):
        if not self.running:
            return

        x1, y1, x2, y2 = self.canvas.coords(self.ball)

        if x1 <= 0 or x2 >= 480:
            self.dx *= -1
        if y1 <= 50:
            self.dy *= -1

        if self.left_pressed:
            x1, y1, x2, y2 = self.canvas.coords(self.paddle)
            if x1 > 0:
                self.canvas.move(self.paddle, -12, 0)

        if self.right_pressed:
            x1, y1, x2, y2 = self.canvas.coords(self.paddle)
            if x2 < 480:
                self.canvas.move(self.paddle, 12, 0)

        paddle_x1, paddle_y1, paddle_x2, paddle_y2 = self.canvas.coords(self.paddle)
        if y2 >= paddle_y1 and x2 >= paddle_x1 and x1 <= paddle_x2 and y1 < paddle_y1:
            self.dy = -abs(self.dy)
            offset = (x1 + x2) / 2 - (paddle_x1 + paddle_x2) / 2
            self.dx = offset / 25

        self.canvas.move(self.ball, self.dx, self.dy)

        hit = self.canvas.find_overlapping(x1 + self.dx, y1 + self.dy, x2 + self.dx, y2 + self.dy)
        for item in hit:
            if item in self.bricks:
                self.canvas.delete(item)
                self.bricks.remove(item)
                self.dy *= -1
                break

        x1, y1, x2, y2 = self.canvas.coords(self.ball)
        if y2 > 420:
            self.running = False
            self.canvas.create_text(240, 200, text="게임 오버! 다시 실행해 주세요.", fill="white", font=("Malgun Gothic", 14, "bold"))
            return

        if not self.bricks:
            self.running = False
            self.canvas.create_text(240, 200, text="축하합니다! 모든 블럭을 깨셨습니다!", fill="#86EFAC", font=("Malgun Gothic", 14, "bold"))
            return

        self.root.after(16, self.update)


if __name__ == "__main__":
    root = tk.Tk()
    BreakoutGame(root)
    root.mainloop()

