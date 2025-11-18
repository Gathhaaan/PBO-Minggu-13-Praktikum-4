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
    # --- PERUBAHAN BLOK 1: Modifikasi __init__ ---
    def __init__(self):
        pygame.init() 
        self.frame_size_x = 720
        self.frame_size_y = 480
        self.game_window = pygame.display.set_mode(
            (self.frame_size_x, self.frame_size_y))
        pygame.display.set_caption("Snake Game - Tugas")
        self.fps_controller = pygame.time.Clock()
        
        # Pindahkan setup game ke metode reset
        self.reset() 
        
        # Muat suara (hanya perlu sekali)
        try:
            self.eat_sound = pygame.mixer.Sound("sound/eat.mp3") 
        except (pygame.error, FileNotFoundError): # Menangkap kedua error
            print("Peringatan: File 'sound/eat.mp3' tidak ditemukan. Game akan berjalan tanpa suara.")
            self.eat_sound = None
    
    # --- PERUBAHAN BLOK 2: Metode reset() BARU ---
    def reset(self):
        """Mengatur ulang game ke status awal."""
        self.snake = Snake([100, 50])
        self.apple = Apple(self.frame_size_x, self.frame_size_y)
        self.special_apple = SpecialApple(self.frame_size_x, self.frame_size_y)
        self.score = 0

    # --- PERUBAHAN BLOK 3: Modifikasi game_over() ---
    def game_over(self):
        """Menampilkan layar 'YOU DIED' dan tombol 'Play Again'."""
        
        # Setup teks 'YOU DIED'
        my_font = pygame.font.SysFont('Arial', 90)
        game_over_surface = my_font.render('YOU DIED', True, pygame.Color(255, 0, 0))
        game_over_rect = game_over_surface.get_rect()
        game_over_rect.midtop = (self.frame_size_x / 2, self.frame_size_y / 4)

        # Setup tombol 'Play Again'
        button_font = pygame.font.SysFont('Arial', 30)
        button_surface = button_font.render('Play Again', True, pygame.Color(255, 255, 255))
        
        # Tentukan Rect (posisi dan ukuran) untuk tombol
        button_rect = pygame.Rect(
            (self.frame_size_x / 2) - 100,  # x (pusat - setengah lebar)
            (self.frame_size_y / 2) + 20,   # y (di bawah 'YOU DIED')
            200,                           # lebar tombol
            50                             # tinggi tombol
        )
        
        # Pusatkan teks di dalam tombol
        button_text_rect = button_surface.get_rect()
        button_text_rect.center = button_rect.center

        # Loop baru HANYA untuk layar game over
        while True:
            self.game_window.fill(pygame.Color(0, 0, 0)) # Latar hitam
            
            # Gambar 'YOU DIED'
            self.game_window.blit(game_over_surface, game_over_rect)
            
            # Gambar tombol (persegi abu-abu)
            pygame.draw.rect(self.game_window, pygame.Color(100, 100, 100), button_rect)
            # Gambar teks di atas tombol
            self.game_window.blit(button_surface, button_text_rect)

            pygame.display.flip() # Update layar

            # Cek input
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    # Jika user klik 'X', keluar
                    return 'QUIT' 
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # Jika user klik mouse
                    if button_rect.collidepoint(event.pos):
                        # Dan kliknya di dalam tombol
                        return 'PLAY_AGAIN' # Kembali untuk main lagi
            
            self.fps_controller.tick(15) # Hemat CPU

    def show_score(self):
        # ... (Metode show_score() Anda tidak perlu diubah) ...
        score_font = pygame.font.SysFont('Arial', 20)
        score_surface = score_font.render(f"Score : {self.score}", True, pygame.Color(0, 0, 0))
        score_rect = score_surface.get_rect()
        score_rect.midtop = (72, 15)
        self.game_window.blit(score_surface, score_rect)

    # --- PERUBAHAN BLOK 4: Modifikasi run() ---
    def run(self):
        # Loop utama aplikasi (tetap berjalan)
        while True: 
            
            # --- Mulai Sesi Game Baru ---
            self.reset() # Reset game setiap kali loop ini dimulai
            game_running = True
            
            # Loop sesi game (berjalan sampai nabrak)
            while game_running:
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

                self.snake.move()

                eaten_food = False 
                if self.snake.position == self.apple.position:
                    self.score += 1
                    self.apple.respawn(self.frame_size_x, self.frame_size_y)
                    eaten_food = True
                elif self.snake.position == self.special_apple.position:
                    self.score += 5 
                    self.special_apple.respawn(self.frame_size_x, self.frame_size_y)
                    eaten_food = True
                
                if eaten_food and self.eat_sound:
                    self.eat_sound.play()

                if not eaten_food:
                    self.snake.shrink()

                # Cek tabrakan
                if self.snake.check_collision(self.frame_size_x, self.frame_size_y):
                    game_running = False # Hentikan loop sesi game
                    
                    # Tampilkan layar 'Game Over' dan tunggu hasilnya
                    result = self.game_over() 
                    
                    if result == 'QUIT':
                        # Jika user klik 'X' di layar game over, keluar
                        pygame.quit()
                        sys.exit()
                    
                    # Jika hasilnya 'PLAY_AGAIN', loop utama akan
                    # otomatis berlanjut dan memanggil self.reset()

                # Gambar layar
                self.game_window.fill(pygame.Color(255, 255, 255))
                self.snake.draw(self.game_window)
                self.apple.draw(self.game_window)
                self.special_apple.draw(self.game_window)
                self.show_score()

                pygame.display.update()
                self.fps_controller.tick(10)

if __name__ == "__main__":
    Game().run()