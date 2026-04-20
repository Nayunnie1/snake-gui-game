import random

class Food:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.position = (0, 0)

    def spawn_food(self, snake_body=None):
        while True:
            x = random.randint(1, (self.width // 10) - 2) * 10
            y = random.randint(1, (self.height // 10) - 2) * 10
            pos = (x, y)
            if snake_body is None or pos not in snake_body:
                self.position = pos
                return self.position

    def check_if_eaten(self, snake):
        head_pos = snake.get_head_position()
        return head_pos == self.position