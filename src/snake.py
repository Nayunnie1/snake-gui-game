class Snake:
    def __init__(self):
        grid = 10
        self.body = [(100, 100), (90, 100), (80, 100), (70, 100)]
        self.direction = (grid, 0)
        self.grow_flag = False

    def move(self):
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        self.body.insert(0, new_head)
        if not self.grow_flag:
            self.body.pop()
        else:
            self.grow_flag = False

    def grow(self):
        self.grow_flag = True

    def check_collision(self, width, height, border=6):
        head = self.body[0]
        # Die if touching or crossing the border line
        if (
            head[0] < border or
            head[0] >= width - border - 10 or
            head[1] < border or
            head[1] >= height - border - 10
        ):
            return True
        return head in self.body[1:]

    def change_direction(self, new_direction):
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction

    def get_head_position(self):
        return self.body[0]

    def get_body(self):
        return self.body