import pygame
import sys

pygame.init()
pygame.mixer.init()

# Tambahkan Suara
pygame.mixer.music.load("sound/tabolabale.mp3")
pygame.mixer.music.play(-1)   # -1 artinya looping terus

image = pygame.image.load("img/unesa-logo.png")

# Ukuran jendela
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Menampilkan Gambar + BackSound")

# (Opsional) Ubah ukuran gambar
image = pygame.transform.scale(image, (300, 150))

# Posisi gambar di tengah
x = (width // 2) - (image.get_width() // 2)
y = (height // 2) - (image.get_height() // 2)

# Loop utama
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((255, 255, 255))     # background putih
    screen.blit(image, (x, y))       # tampilkan gambar
    pygame.display.update()
