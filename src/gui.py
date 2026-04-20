from tkinter import Tk, Canvas

class GameGUI:
    def __init__(self, width=600, height=400):
        self.root = Tk()
        self.root.title("Snake Game")
        self.canvas = Canvas(self.root, width=width, height=height, bg='black')
        self.canvas.pack()

    def draw_snake(self, snake_positions):
        self.canvas.delete("snake")
        for position in snake_positions:
            x, y = position
            self.canvas.create_rectangle(x, y, x + 10, y + 10, fill='green', tags="snake")

    def draw_food(self, food_position):
        self.canvas.delete("food")
        x, y = food_position
        self.canvas.create_oval(x, y, x + 10, y + 10, fill='red', tags="food")

    def update_display(self):
        self.root.update()

    def run(self):
        self.root.mainloop()