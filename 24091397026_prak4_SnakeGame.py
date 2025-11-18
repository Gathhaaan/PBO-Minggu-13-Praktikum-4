import pygame 
import sys
import random
import time

# --- TAMBAHAN: Import mixer untuk suara ---
pygame.mixer.init()
# ------------------------------------------

class GameObject:
    def __init__(self, color, position):
        self.color = color      # Warna objek
        self.position = position # Posisi objek

    def draw(self, game_window):
        # Menggambar objek umum (10x10)
        pygame.draw.rect(game_window, self.color,
                         pygame.Rect(self.position[0], self.position[1], 10, 10))
        
class Snake(GameObject):
    def __init__(self, position):
        super().__init__(pygame.Color(0, 255, 0), position)
        self.body = [list(position), [position[0] - 10, position[1]], [position[0] - 20, position[1]]]
        self.direction = 'RIGHT'
        self.change_to = self.direction
    
    def change_direction(self, direction):
        if direction == 'UP' and self.direction != 'DOWN':
            self.change_to = 'UP'
        if direction == 'DOWN' and self.direction != 'UP':
            self.change_to = 'DOWN'
        if direction == 'LEFT' and self.direction != 'RIGHT':
            self.change_to = 'LEFT'
        if direction == 'RIGHT' and self.direction != 'LEFT':
            self.change_to = 'RIGHT'
    
    def move(self):
        self.direction = self.change_to

        if self.direction == 'UP':
            self.position[1] -= 10
        if self.direction == 'DOWN':
            self.position[1] += 10
        if self.direction == 'LEFT':
            self.position[0] -= 10
        if self.direction == 'RIGHT':
            self.position[0] += 10

        self.body.insert(0, list(self.position))

    def shrink(self):
        self.body.pop()
    
    def draw(self, game_window):
        for pos in self.body:
            pygame.draw.rect(game_window, self.color,
                             pygame.Rect(pos[0], pos[1], 10, 10))
    
    def check_collision(self, frame_size_x, frame_size_y):
        # Tabrak dinding
        if self.position[0] < 0 or self.position[0] > frame_size_x - 10:
            return True
        if self.position[1] < 0 or self.position[1] > frame_size_y - 10:
            return True
        # Tabrak tubuh sendiri
        if self.position in self.body[1:]:
            return True
        return False
    
class Apple(GameObject):
    def __init__(self, frame_size_x, frame_size_y):
        x = random.randrange(1, (frame_size_x // 10)) * 10
        y = random.randrange(1, (frame_size_y // 10)) * 10
        # Apel ini berwarna MERAH
        super().__init__(pygame.Color(255, 0, 0), [x, y])

    def respawn(self, frame_size_x, frame_size_y):
        self.position = [
            random.randrange(1, (frame_size_x // 10)) * 10,
            random.randrange(1, (frame_size_y // 10)) * 10
        ]

# --- TAMBAHAN: Kelas untuk Apple baru (Tugas Wajib) ---
class SpecialApple(GameObject):
    def __init__(self, frame_size_x, frame_size_y):
        x = random.randrange(1, (frame_size_x // 10)) * 10
        y = random.randrange(1, (frame_size_y // 10)) * 10
        # Apel ini berwarna BIRU (atau warna lain)
        super().__init__(pygame.Color(0, 0, 255), [x, y])

    def respawn(self, frame_size_x, frame_size_y):
        self.position = [
            random.randrange(1, (frame_size_x // 10)) * 10,
            random.randrange(1, (frame_size_y // 10)) * 10
        ]
# -----------------------------------------------------

class Game:
    def __init__(self):
        pygame.init() # init() utama sudah mencakup mixer, tapi ini praktik yang baik
        self.frame_size_x = 720
        self.frame_size_y = 480
        self.game_window = pygame.display.set_mode(
            (self.frame_size_x, self.frame_size_y))
        pygame.display.set_caption("Snake Game - Tugas")
        self.fps_controller = pygame.time.Clock()
        
        self.snake = Snake([100, 50])
        self.apple = Apple(self.frame_size_x, self.frame_size_y)
        
        # --- TAMBAHAN: Buat objek untuk apple baru ---
        self.special_apple = SpecialApple(self.frame_size_x, self.frame_size_y)
        # ----------------------------------------------
        
        self.score = 0
        
        # --- TAMBAHAN: Muat suara (Tugas Opsional) ---
        try:
            # GANTI 'eat_sound.mp3' dengan nama file suara Anda
            self.eat_sound = pygame.mixer.Sound("eat_sound.mp3") 
        except pygame.error:
            print("Peringatan: File 'eat_sound.mp3' tidak ditemukan. Game akan berjalan tanpa suara.")
            # Buat objek 'dummy' sound agar game tidak crash jika file tidak ada
            self.eat_sound = None
        # ----------------------------------------------

    def game_over(self):
        my_font = pygame.font.SysFont('Arial', 90)
        game_over_surface = my_font.render('YOU DIED', True, pygame.Color(255, 0, 0))
        game_over_rect = game_over_surface.get_rect()
        game_over_rect.midtop = (self.frame_size_x / 2, self.frame_size_y / 4)

        self.game_window.fill(pygame.Color(0, 0, 0))
        self.game_window.blit(game_over_surface, game_over_rect)
        pygame.display.flip()

        time.sleep(3)
        pygame.quit()
        sys.exit()

    def show_score(self):
        score_font = pygame.font.SysFont('Arial', 20)
        score_surface = score_font.render(f"Score : {self.score}", True, pygame.Color(0, 0, 0))
        score_rect = score_surface.get_rect()
        score_rect.midtop = (72, 15)
        self.game_window.blit(score_surface, score_rect)

    def run(self):
        while True:
            # Input event
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction('UP')
                    if event.key == pygame.K_DOWN:
                        self.snake.change_direction('DOWN')
                    if event.key == pygame.K_LEFT:
                        self.snake.change_direction('LEFT')
                    if event.key == pygame.K_RIGHT:
                        self.snake.change_direction('RIGHT')
                    if event.key == pygame.K_ESCAPE:
                        pygame.event.post(pygame.event.Event(pygame.QUIT))

            # Gerakkan ular
            self.snake.move()

            # --- MODIFIKASI: Logika makan apel ---
            eaten_food = False # Penanda apakah ular makan sesuatu
            
            # 1. Cek jika makan apel MERAH
            if self.snake.position == self.apple.position:
                self.score += 1
                self.apple.respawn(self.frame_size_x, self.frame_size_y)
                eaten_food = True
            
            # 2. Cek jika makan apel BIRU
            elif self.snake.position == self.special_apple.position:
                self.score += 5 # Apel spesial memberi skor lebih!
                self.special_apple.respawn(self.frame_size_x, self.frame_size_y)
                eaten_food = True
            
            # Jika ular makan (apapun itu), mainkan suara
            if eaten_food and self.eat_sound:
                self.eat_sound.play("sound/eat.mp3")

            # Jika tidak makan apapun, baru potong ekornya
            if not eaten_food:
                self.snake.shrink()
            # ------------------------------------------

            # Cek tabrakan
            if self.snake.check_collision(self.frame_size_x, self.frame_size_y):
                self.game_over()

            # Gambar layar
            self.game_window.fill(pygame.Color(255, 255, 255))
            self.snake.draw(self.game_window)
            self.apple.draw(self.game_window)
            
            # --- TAMBAHAN: Gambar apple baru ---
            self.special_apple.draw(self.game_window)
            # ---------------------------------
            
            self.show_score()

            pygame.display.update()
            self.fps_controller.tick(10)

if __name__ == "__main__":
    Game().run()