#!/usr/bin/env python3
"""
A minimal terminal‑based shooter game built with curses.

Controls:
  - Use the left and right arrow keys (or 'a' and 'd') to move your ship.
  - Press the spacebar to fire bullets.

Enemies descend from the top of the screen. If an enemy reaches the bottom
row or collides with you, the game ends. Shoot enemies to increase your
score. This prototype demonstrates how a simple shooter could be built
without external libraries like Pygame. It is not a full COD‑style game,
but serves as a starting point within the constraints of this environment.
"""

import curses
import random
import time
from typing import List, Tuple


class Game:
    def __init__(self, stdscr: curses.window) -> None:
        self.stdscr = stdscr
        self.height, self.width = stdscr.getmaxyx()
        self.player_x = self.width // 2
        self.bullets: List[Tuple[int, int]] = []  # list of (y, x)
        self.enemies: List[Tuple[int, int]] = []  # list of (y, x)
        self.score = 0
        self.frame_delay = 0.05  # control game speed
        self.spawn_interval = 0.5  # time between enemy spawns
        self.last_spawn_time = time.time()

    def spawn_enemy(self) -> None:
        # Spawn a new enemy at random x coordinate at top row (y=0)
        x = random.randint(1, self.width - 2)
        self.enemies.append((0, x))

    def move_player(self, direction: int) -> None:
        # Move player left (-1) or right (+1)
        new_x = self.player_x + direction
        if 1 <= new_x < self.width - 1:
            self.player_x = new_x

    def fire_bullet(self) -> None:
        # Fire a bullet from player's current position
        # Bullets start just above the player
        y = self.height - 2
        self.bullets.append((y, self.player_x))

    def update_bullets(self) -> None:
        # Move bullets upward and remove out-of-bounds bullets
        new_bullets = []
        for y, x in self.bullets:
            new_y = y - 1
            if new_y >= 0:
                new_bullets.append((new_y, x))
        self.bullets = new_bullets

    def update_enemies(self) -> None:
        # Move enemies downward and remove those off-screen
        new_enemies = []
        for y, x in self.enemies:
            new_y = y + 1
            if new_y < self.height:
                new_enemies.append((new_y, x))
        self.enemies = new_enemies

    def check_collisions(self) -> bool:
        # Check bullet-enemy collisions
        bullet_set = set(self.bullets)
        new_enemies = []
        for y, x in self.enemies:
            if (y, x) in bullet_set:
                self.score += 1
                # remove bullet too
                self.bullets = [(by, bx) for by, bx in self.bullets if (by, bx) != (y, x)]
            else:
                new_enemies.append((y, x))
        self.enemies = new_enemies

        # Check enemy-player collisions or if enemies reach bottom row
        for y, x in self.enemies:
            if y >= self.height - 1 or (y == self.height - 2 and x == self.player_x):
                return True  # game over
        return False

    def draw(self) -> None:
        self.stdscr.clear()
        # Draw bullets
        for y, x in self.bullets:
            if 0 <= y < self.height and 0 <= x < self.width:
                self.stdscr.addch(y, x, '|')
        # Draw enemies
        for y, x in self.enemies:
            if 0 <= y < self.height and 0 <= x < self.width:
                self.stdscr.addch(y, x, 'X')
        # Draw player ship
        self.stdscr.addch(self.height - 1, self.player_x, '^')
        # Draw score at top
        score_text = f"Score: {self.score}"
        try:
            self.stdscr.addstr(0, 0, score_text)
        except curses.error:
            pass  # ignore if score drawing fails due to screen width
        self.stdscr.refresh()

    def run(self) -> None:
        self.stdscr.nodelay(True)
        self.stdscr.keypad(True)
        curses.curs_set(0)
        game_over = False
        while not game_over:
            start_time = time.time()
            # Handle input
            try:
                key = self.stdscr.getch()
            except curses.error:
                key = -1
            if key != -1:
                if key in (curses.KEY_LEFT, ord('a')):
                    self.move_player(-1)
                elif key in (curses.KEY_RIGHT, ord('d')):
                    self.move_player(1)
                elif key in (ord(' '),):
                    self.fire_bullet()
                elif key in (ord('q'), ord('Q')):
                    # quit early
                    break

            # Spawn enemies periodically
            if time.time() - self.last_spawn_time >= self.spawn_interval:
                self.spawn_enemy()
                self.last_spawn_time = time.time()

            # Update positions
            self.update_bullets()
            self.update_enemies()
            # Check collisions
            if self.check_collisions():
                game_over = True
            # Draw everything
            self.draw()
            # Control frame rate
            elapsed = time.time() - start_time
            time_to_sleep = max(self.frame_delay - elapsed, 0)
            time.sleep(time_to_sleep)

        # Display game over message
        self.stdscr.nodelay(False)
        self.stdscr.clear()
        msg = f"Game Over! Final Score: {self.score}\nPress any key to exit."
        self.stdscr.addstr(self.height // 2, max(0, (self.width - len(msg)) // 2), msg)
        self.stdscr.refresh()
        self.stdscr.getch()


def main(stdscr: curses.window) -> None:
    game = Game(stdscr)
    game.run()


if __name__ == "__main__":
    curses.wrapper(main)