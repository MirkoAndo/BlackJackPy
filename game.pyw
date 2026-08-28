import pygame
import random
import os

## Fatto con Pygame, un gioco di blackjack con animazioni delle carte e gestione dei punteggi.
## Local Test funzioni python: python game.pyw
pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
CARD_WIDTH, CARD_HEIGHT = 100, 150
FPS = 1

GREEN = (0, 128, 0)
WHITE = (255, 255, 255)

def load_card_images():
    card_images = {}
    suits = ['H', 'D', 'C', 'S']
    values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    for suit in suits:
        for value in values:
            card_name = f"{value}{suit}"
            image_path = os.path.join('images', f"{card_name}.png")
            card_image = pygame.image.load(image_path)
            card_image = pygame.transform.scale(card_image, (CARD_WIDTH, CARD_HEIGHT))
            card_images[card_name] = card_image
    card_images['back'] = pygame.image.load(os.path.join('images', 'back.png'))
    card_images['back'] = pygame.transform.scale(card_images['back'], (CARD_WIDTH, CARD_HEIGHT))
    return card_images

def create_deck():
    suits = ['H', 'D', 'C', 'S']
    values = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = [f"{value}{suit}" for suit in suits for value in values]
    random.shuffle(deck)
    return deck

def calculate_hand_value(hand):
    value = 0
    aces = 0
    for card in hand:
        card_value = card[:-1]
        if card_value in ['J', 'Q', 'K']:
            value += 10
        elif card_value == 'A':
            aces += 1
            value += 11
        else:
            value += int(card_value)
    
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value

def animate_card(screen, card_image, start_pos, end_pos, card_images, player_hand, dealer_hand, reveal_dealer_card, background):
    steps = 10
    x_step = (end_pos[0] - start_pos[0]) / steps
    y_step = (end_pos[1] - start_pos[1]) / steps
    for i in range(steps):
        screen.fill(GREEN)
        draw_cards(screen, card_images, player_hand, dealer_hand, reveal_dealer_card, background)
        screen.blit(card_image, (start_pos[0] + i * x_step, start_pos[1] + i * y_step))
        pygame.display.flip()
        pygame.time.delay(50)

def draw_cards(screen, card_images, player_hand, dealer_hand, reveal_dealer_card, background):
    screen.blit(background, (0, 0))
    for i, card in enumerate(player_hand):
        screen.blit(card_images[card], (50 + i * (CARD_WIDTH + 10), SCREEN_HEIGHT - CARD_HEIGHT - 50))
    for i, card in enumerate(dealer_hand):
        if i == 0 and not reveal_dealer_card:
            screen.blit(card_images['back'], (50 + i * (CARD_WIDTH + 10), 50))
        else:
            screen.blit(card_images[card], (50 + i * (CARD_WIDTH + 10), 50))
    pygame.display.flip()

class Button:
    def __init__(self, text, pos, size, color, text_color):
        self.text = text
        self.pos = pos
        self.size = size
        self.color = color
        self.text_color = text_color
        self.font = pygame.font.Font(None, 36)
        self.rect = pygame.Rect(pos, size)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False

def display_result(screen, result_text):
    font = pygame.font.Font(None, 74)
    text = font.render(result_text, True, WHITE)
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text, text_rect)
    pygame.display.flip()

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Blackjack")
    clock = pygame.time.Clock()
    card_images = load_card_images()
    deck = create_deck()
    player_hand = []
    dealer_hand = []
    reveal_dealer_card = False
    game_over = False
    result_text = ""

    background = pygame.image.load(os.path.join('images', 'table.jpg'))
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

    hit_button = Button("Hit", (50, SCREEN_HEIGHT - 40), (100, 30), WHITE, GREEN)
    stand_button = Button("Stand", (200, SCREEN_HEIGHT - 40), (100, 30), WHITE, GREEN)
    restart_button = Button("Restart", (350, SCREEN_HEIGHT - 40), (100, 30), WHITE, GREEN)

    player_hand.append(deck.pop())
    player_hand.append(deck.pop())
    dealer_hand.append(deck.pop())
    dealer_hand.append(deck.pop())

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if hit_button.is_clicked(event) and not game_over:
                new_card = deck.pop()
                player_hand.append(new_card)
                animate_card(screen, card_images[new_card], (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), (50 + (len(player_hand) - 1) * (CARD_WIDTH + 10), SCREEN_HEIGHT - CARD_HEIGHT - 50), card_images, player_hand, dealer_hand, reveal_dealer_card, background)
                if calculate_hand_value(player_hand) > 21:
                    game_over = True
                    result_text = "You Lose!"
            if stand_button.is_clicked(event) and not game_over:
                reveal_dealer_card = True
                while calculate_hand_value(dealer_hand) < 17:
                    new_card = deck.pop()
                    dealer_hand.append(new_card)
                    animate_card(screen, card_images[new_card], (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), (50 + (len(dealer_hand) - 1) * (CARD_WIDTH + 10), 50), card_images, player_hand, dealer_hand, reveal_dealer_card, background)
                game_over = True
                player_value = calculate_hand_value(player_hand)
                dealer_value = calculate_hand_value(dealer_hand)
                if dealer_value > 21 or player_value > dealer_value:
                    result_text = "You Win!"
                elif player_value < dealer_value:
                    result_text = "You Lose!"
                else:
                    result_text = "Draw!"
            if restart_button.is_clicked(event):
                deck = create_deck()
                player_hand = []
                dealer_hand = []
                reveal_dealer_card = False
                game_over = False
                result_text = ""
                player_hand.append(deck.pop())
                player_hand.append(deck.pop())
                dealer_hand.append(deck.pop())
                dealer_hand.append(deck.pop())

        draw_cards(screen, card_images, player_hand, dealer_hand, reveal_dealer_card, background)
        hit_button.draw(screen)
        stand_button.draw(screen)
        restart_button.draw(screen)
        if game_over:
            display_result(screen, result_text)
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()