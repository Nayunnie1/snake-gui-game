import pygame
from snake import Snake
from food import Food

class Game:
    def __init__(self, width, height, scoreboard_height=40):
        self.width = width
        self.height = height
        self.scoreboard_height = scoreboard_height
        self.snake = Snake()
        self.food = Food(width, height)
        self.food.spawn_food(self.snake.get_body())
        self.score = 0
        self.is_running = True
        self.clock = pygame.time.Clock()
        # Increase window height for scoreboard
        self.screen = pygame.display.set_mode((width, height + scoreboard_height))
        pygame.display.set_caption("🐍 Friendly Snake Game")
        self.move_delay = 3
        self.frame_count = 0

    def update(self):
        self.frame_count += 1
        if self.frame_count >= self.move_delay:
            self.snake.move()
            self.frame_count = 0

            if self.snake.check_collision(self.width, self.height, border=6):
                self.is_running = False
            if self.food.check_if_eaten(self.snake):
                self.score += 1
                self.snake.grow()
                self.food.spawn_food(self.snake.get_body())

    def draw(self):
        # Fill background
        self.screen.fill((200, 255, 200))
        # Draw scoreboard area
        pygame.draw.rect(self.screen, (180, 230, 180), (0, 0, self.width, self.scoreboard_height))
        # Draw border for game area below scoreboard
        pygame.draw.rect(self.screen, (100, 200, 100), (0, self.scoreboard_height, self.width, self.height), 6)
        # Draw snake
        for i, pos in enumerate(self.snake.get_body()):
            color = (0, 100, 0) if i == 0 else (34, 139, 34)
            # Offset snake drawing by scoreboard_height
            pygame.draw.rect(self.screen, color, (pos[0], pos[1] + self.scoreboard_height, 10, 10))
        # Draw food
        food_x, food_y = self.food.position
        pygame.draw.circle(self.screen, (255, 99, 71), (food_x + 5, food_y + 5 + self.scoreboard_height), 7)
        # Draw score in scoreboard area
        font = pygame.font.SysFont("Comic Sans MS", 24, bold=True)
        score_text = font.render(f"Score: {self.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, (self.scoreboard_height - score_text.get_height()) // 2))
        pygame.display.flip()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.snake.change_direction((0, -10))
                elif event.key == pygame.K_DOWN:
                    self.snake.change_direction((0, 10))
                elif event.key == pygame.K_LEFT:
                    self.snake.change_direction((-10, 0))
                elif event.key == pygame.K_RIGHT:
                    self.snake.change_direction((10, 0))

    def show_game_over(self):
        font_big = pygame.font.SysFont("Comic Sans MS", 36, bold=True)
        font_small = pygame.font.SysFont("Comic Sans MS", 24, bold=True)
        game_over_text = font_big.render("Game Over!", True, (255, 0, 0))
        score_text = font_small.render(f"Score: {self.score}", True, (0, 0, 0))

        # Button settings
        button_width, button_height = 160, 50
        margin = 20
        play_again_rect = pygame.Rect(
            self.width // 2 - button_width - margin // 2,
            self.height // 2 + 40,
            button_width,
            button_height
        )
        quit_rect = pygame.Rect(
            self.width // 2 + margin // 2,
            self.height // 2 + 40,
            button_width,
            button_height
        )

        while True:
            self.screen.fill((200, 255, 200))
            # Draw border
            pygame.draw.rect(self.screen, (100, 200, 100), (0, 0, self.width, self.height), 6)
            # Draw texts
            self.screen.blit(game_over_text, (self.width // 2 - game_over_text.get_width() // 2, self.height // 2 - 60))
            self.screen.blit(score_text, (self.width // 2 - score_text.get_width() // 2, self.height // 2 - 10))

            # Draw buttons
            pygame.draw.rect(self.screen, (100, 200, 100), play_again_rect, border_radius=10)
            pygame.draw.rect(self.screen, (255, 99, 71), quit_rect, border_radius=10)

            play_again_text = font_small.render("Play Again", True, (255, 255, 255))
            quit_text = font_small.render("Quit", True, (255, 255, 255))
            self.screen.blit(
                play_again_text,
                (play_again_rect.centerx - play_again_text.get_width() // 2, play_again_rect.centery - play_again_text.get_height() // 2)
            )
            self.screen.blit(
                quit_text,
                (quit_rect.centerx - quit_text.get_width() // 2, quit_rect.centery - quit_text.get_height() // 2)
            )

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    if play_again_rect.collidepoint(mouse_pos):
                        self.__init__(self.width, self.height)
                        return
                    elif quit_rect.collidepoint(mouse_pos):
                        pygame.quit()
                        exit()
            self.clock.tick(30)

    def run(self):
        while True:
            self.is_running = True
            while self.is_running:
                self.handle_events()
                self.update()
                self.draw()
                self.clock.tick(30)
            self.show_game_over()