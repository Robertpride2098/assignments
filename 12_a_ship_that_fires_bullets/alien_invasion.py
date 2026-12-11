import sys
from pathlib import Path
from time import sleep

import pygame


class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ship_limit):
        self.ship_limit = ship_limit
        self.high_score = 0  # Kept between rounds
        self.reset_stats()

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.ship_limit
        self.score = 0
        self.level = 1


class Alien(pygame.sprite.Sprite):
    """A single alien in the fleet."""

    def __init__(self, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.x = 0.0  # Exact position, so fractional speeds work


class AlienInvasion:
    """Manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Alien Invasion")
        self.bg_color = (0, 0, 0)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 48)

        self.ship_speed = 5
        self.ship_limit = 3
        self.ship_max_height = 100  # Lower this to make Luigi smaller
        self.alien_max_height = 60  # Smaller Koopas mean a bigger fleet
        self.bullet_speed = 8
        self.bullet_color = (255, 255, 0)
        self.bullets = []

        self.alien_points = 50
        self.start_fleet_speed = 1.0
        self.speedup_scale = 1.1  # How much faster each level gets
        self.fleet_speed = self.start_fleet_speed
        self.fleet_direction = 1
        self.fleet_drop_speed = 20

        self.stats = GameStats(self.ship_limit)
        self.game_active = False

        self.ship = self._load_image("luigi.png", self.ship_max_height)
        self.ship_rect = self.ship.get_rect()
        self._center_ship()
        self._stop_moving()

        self.alien_image = self._load_image("koopa.png", self.alien_max_height)
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        self.play_button = pygame.Rect(0, 0, 200, 60)
        self.play_button.center = self.screen.get_rect().center
        self.play_button.y += 80

    def _load_image(self, filename, max_height):
        """Load an image stored next to this file and shrink it if needed."""
        image_path = Path(__file__).with_name(filename)
        image = pygame.image.load(str(image_path)).convert_alpha()
        width, height = image.get_size()
        if height > max_height:
            new_width = round(width * max_height / height)
            image = pygame.transform.smoothscale(image, (new_width, max_height))
        return image

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            if self.game_active:
                self._update()
            self._update_screen()
            self.clock.tick(60)

    def _create_fleet(self):
        """Create several rows of aliens."""
        alien_width, alien_height = self.alien_image.get_size()
        screen_width, screen_height = self.screen.get_size()

        current_y = alien_height
        # Stop early enough to leave room above the ship.
        while current_y < screen_height - 5 * alien_height:
            current_x = alien_width
            while current_x < screen_width - 2 * alien_width:
                new_alien = Alien(self.alien_image)
                new_alien.x = float(current_x)
                new_alien.rect.x = current_x
                new_alien.rect.y = current_y
                self.aliens.add(new_alien)
                current_x += 2 * alien_width
            current_y += 2 * alien_height

        self.fleet_direction = 1

    def _check_events(self):
        """Respond to keypresses and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._check_play_button(event.pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        if not self.game_active and self.play_button.collidepoint(mouse_pos):
            self._start_game()

    def _start_game(self):
        """Reset the game and start a new round."""
        self.stats.reset_stats()
        self.fleet_speed = self.start_fleet_speed
        self._reset_round()
        self._stop_moving()
        self.game_active = True
        pygame.mouse.set_visible(False)

    def _reset_round(self):
        """Clear the screen, make a new fleet, and center the ship."""
        self.bullets.clear()
        self.aliens.empty()
        self._create_fleet()
        self._center_ship()

    def _stop_moving(self):
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def _check_keydown_events(self, event):
        """Respond to key presses."""
        if event.key == pygame.K_RIGHT:
            self.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.moving_left = True
        elif event.key == pygame.K_UP:
            self.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.moving_down = True
        elif event.key in (pygame.K_q, pygame.K_ESCAPE):
            sys.exit()
        elif event.key == pygame.K_SPACE and self.game_active:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.moving_left = False
        elif event.key == pygame.K_UP:
            self.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.moving_down = False

    def _update(self):
        """Update the ship, bullets, and aliens."""
        self._update_ship()
        self._update_bullets()
        self._update_aliens()

    def _update_ship(self):
        """Move the ship while keeping it inside the screen."""
        if self.moving_right:
            self.ship_rect.x += self.ship_speed
        if self.moving_left:
            self.ship_rect.x -= self.ship_speed
        if self.moving_down:
            self.ship_rect.y += self.ship_speed
        if self.moving_up:
            self.ship_rect.y -= self.ship_speed
        self.ship_rect.clamp_ip(self.screen.get_rect())

    def _center_ship(self):
        """Put the ship at the bottom center of the screen."""
        self.ship_rect.midbottom = self.screen.get_rect().midbottom

    def _update_bullets(self):
        """Move bullets, score hits, and start new levels."""
        for bullet in self.bullets[:]:
            bullet.y -= self.bullet_speed
            if bullet.bottom < 0:
                self.bullets.remove(bullet)
                continue

            for alien in self.aliens.sprites():
                if bullet.colliderect(alien.rect):
                    alien.kill()
                    self.bullets.remove(bullet)
                    self.stats.score += self.alien_points
                    self.stats.high_score = max(
                        self.stats.high_score, self.stats.score
                    )
                    break

        if not self.aliens:
            self.bullets.clear()
            self._create_fleet()
            self.fleet_speed *= self.speedup_scale
            self.stats.level += 1

    def _update_aliens(self):
        """Move the fleet, then check whether the player has been hit."""
        bounds = self.screen.get_rect()
        edge_reached = any(
            (self.fleet_direction > 0 and alien.rect.right >= bounds.right)
            or (self.fleet_direction < 0 and alien.rect.left <= bounds.left)
            for alien in self.aliens.sprites()
        )

        if edge_reached:
            self.fleet_direction *= -1
            for alien in self.aliens.sprites():
                alien.rect.y += self.fleet_drop_speed
        else:
            for alien in self.aliens.sprites():
                alien.x += self.fleet_speed * self.fleet_direction
                alien.rect.x = round(alien.x)

        # An alien touching the ship or reaching the bottom costs a life.
        for alien in self.aliens.sprites():
            if (alien.rect.colliderect(self.ship_rect)
                    or alien.rect.bottom >= bounds.bottom):
                self._ship_hit()
                break

    def _ship_hit(self):
        """Take away a life and reset, or end the game."""
        self.stats.ships_left -= 1

        if self.stats.ships_left <= 0:
            self.game_active = False
            pygame.mouse.set_visible(True)  # So Play Again can be clicked
            return

        # Show the hit, pause, then start a fresh round.
        self._update_screen()
        sleep(0.5)
        self._reset_round()

    def _fire_bullet(self):
        """Create a bullet above the ship."""
        bullet = pygame.Rect(0, 0, 4, 15)
        bullet.midbottom = self.ship_rect.midtop
        self.bullets.append(bullet)

    def _draw_text(self, text, **position):
        """Draw white text at a position such as topleft=(20, 20)."""
        image = self.font.render(text, True, (255, 255, 255))
        self.screen.blit(image, image.get_rect(**position))

    def _update_screen(self):
        """Draw the current frame."""
        self.screen.fill(self.bg_color)
        for bullet in self.bullets:
            pygame.draw.rect(self.screen, self.bullet_color, bullet)
        self.screen.blit(self.ship, self.ship_rect)
        self.aliens.draw(self.screen)

        width = self.screen.get_width()
        self._draw_text(f"Lives: {self.stats.ships_left}", topleft=(20, 10))
        self._draw_text(f"High: {self.stats.high_score}",
                        midtop=(width // 2, 10))
        self._draw_text(f"Score: {self.stats.score}  Level: {self.stats.level}",
                        topright=(width - 20, 10))

        if not self.game_active:
            if self.stats.ships_left <= 0:
                message_text = "Game Over - press Q to quit"
                button_text = "Play Again"
            else:
                message_text = "Alien Invasion"
                button_text = "Start"

            self._draw_text(message_text,
                            center=self.screen.get_rect().center)
            pygame.draw.rect(
                self.screen, (0, 135, 0), self.play_button, border_radius=10
            )
            self._draw_text(button_text, center=self.play_button.center)

        pygame.display.flip()


if __name__ == "__main__":
    ai = AlienInvasion()
    ai.run_game()