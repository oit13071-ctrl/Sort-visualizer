import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sorting Visualizer")

arr = [random.randint(10, 500) for _ in range(50)]
bar_width = WIDTH // len(arr)
is_sorted = False

font = pygame.font.SysFont("arial", 20)


def generate_array():
    global arr, is_sorted
    is_sorted = False
    arr = [random.randint(10, 500) for _ in range(50)]


def draw_array(highlight=None):
    screen.fill((30, 30, 30))

    for i, val in enumerate(arr):
        if is_sorted:
            color = (100, 255, 100)
        elif highlight and i in highlight:
            color = (255, 100, 100)
        else:
            color = (100, 200, 255)

        pygame.draw.rect(
            screen,
            color,
            (i * bar_width, HEIGHT - val, bar_width, val)
        )

    text = font.render("B-Bubble(Gum)  I-Insertion(meh)  S-Selection(between)  R-Random(to mix up everythng)", True, (255, 255, 255))
    
    screen.blit(text, (10, 10))

    pygame.display.update()


def finish_sorting():
    global is_sorted
    for i in range(len(arr)):
        draw_array(list(range(i + 1)))
        pygame.time.delay(5)
    is_sorted = True


def bubble_sort():
    global is_sorted
    is_sorted = False
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            draw_array([j, j + 1])
            pygame.time.delay(10)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    finish_sorting()


def insertion_sort():
    global is_sorted
    is_sorted = False
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            draw_array([j, j + 1])
            pygame.time.delay(10)
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    finish_sorting()


def selection_sort():
    global is_sorted
    is_sorted = False
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            draw_array([min_idx, j])
            pygame.time.delay(10)
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    finish_sorting()


def main():
    running = True
    draw_array()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_b:
                    bubble_sort()
                if event.key == pygame.K_i:
                    insertion_sort()
                if event.key == pygame.K_s:
                    selection_sort()
                if event.key == pygame.K_r:
                    generate_array()

        draw_array()

    pygame.quit()


main()
