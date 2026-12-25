"""Draws a duel: the field of lights, both rivals and what they are doing."""
import pygame

from duel import FULL, GUARD, RECOVERY, STRIKE, WINDUP
from panel import BLACK, RED, WHITE, YELLOW, Panel

BLUE, GREEN = (90, 170, 255), (90, 230, 130)
BLUE_LINE = (90, 120, 160)
ZONE_MARKS = {"low": "LOW", "high": "HIGH", "lower": "LOWER",
              "middle": "MIDDLE", "upper": "UPPER"}


class Arena(Panel):
    WORDS = {"quick": "QUICK", "power": "POWER", "long": "LONG",
             "fast": "FAST", "feint": "FEINT"}
    wide, high = 100, 60                     # between two lights

    def spot(self, game, place: tuple) -> tuple[int, int]:
        """Where a square is in the picture."""
        sport = game.sport
        return (round(600 + (place[0] - (sport.columns - 1) / 2) * self.wide),
                round(370 - (place[1] - (sport.rows - 1) / 2) * self.high))

    def draw(self, surface, game, names=("YOU", "RIVAL")) -> None:
        self.top(surface, game, names)
        self.field(surface, game)
        for who in (1, 0):
            self.fighter(surface, game, who)
        for who in (0, 1):
            self.status(surface, game, who)

    def top(self, surface, game, names) -> None:
        for who, x in ((0, 170), (1, 1030)):
            label = names[who].upper()
            self.window(surface, (x, 24), label, f"{game.score[who]:2d}", 28)
        if game.practice:
            self.text(surface, "PRACTICE", (600, 72), 44)
            return
        left = int(game.clock + 0.99)
        text = f"{left // 60}:{left % 60:02d}"
        self.window(surface, (540, 24), "TIME", text, 28)
        self.window(surface, (700, 24), "ROUND", str(game.round), 28)
        if game.rules.rounds > 1:            # rounds won, as small lights
            for who, x, turn in ((0, 260, 1), (1, 940, -1)):
                for n in range(game.rules.rounds // 2 + 1):
                    self.light(surface, (x + turn * n * 34, 72), "diamond"
                               if n < game.rounds[who] else "off",
                               YELLOW, 12)

    def field(self, surface, game) -> None:
        sport = game.sport
        a = self.spot(game, (0, sport.rows - 1))
        b = self.spot(game, (sport.columns - 1, 0))
        box = pygame.Rect(a[0] - self.wide // 2, a[1] - self.high // 2,
                          b[0] - a[0] + self.wide, b[1] - a[1] + self.high)
        pygame.draw.rect(surface, WHITE if self.contrast else BLUE_LINE, box,
                         4, border_radius=8)
        for column in range(sport.columns):
            for row in range(sport.rows):
                self.light(surface, self.spot(game, (column, row)), "off")
        middle = self.spot(game, (sport.columns // 2, sport.rows // 2))
        pygame.draw.circle(surface, WHITE if self.contrast else BLUE_LINE,
                           middle, 24, 2)

    def fighter(self, surface, game, who: int) -> None:
        fighter = game.fighters[who]
        place = self.spot(game, fighter.place)
        self.light(surface, place, "dot" if who == 0 else "square",
                   RED if who == 0 else BLUE, 17)
        if fighter.phase == WINDUP:          # a ring that closes in
            part = fighter.left / game.windup_time(fighter.action)
            pygame.draw.circle(surface, YELLOW, place, round(24 + 26 * part),
                               5)
        elif fighter.phase == STRIKE:
            self.light(surface, place, "cross", YELLOW, 28)
        elif fighter.phase == GUARD:
            box = pygame.Rect(0, 0, 56, 56)
            box.center = place
            pygame.draw.rect(surface, WHITE if self.contrast else GREEN, box,
                             5)
        elif fighter.phase == RECOVERY:
            self.text(surface, "...", (place[0], place[1] - 32), 30)

    def status(self, surface, game, who: int) -> None:
        """Energy, and what this one is doing, in words and as a bar."""
        fighter = game.fighters[who]
        x = 90 if who == 0 else 1110
        self.bar(surface, (x - 20, 200, 40, 330),
                 round(fighter.energy / FULL * 10), 10, label="ENERGY")
        left = 80 if who == 0 else 760
        word, part = "", 0.0
        if fighter.phase in (WINDUP, STRIKE) and fighter.action:
            word = self.WORDS[fighter.action.name]
            part = 1.0 if fighter.phase == STRIKE else 1 - (
                fighter.left / game.windup_time(fighter.action))
        elif fighter.phase == GUARD:
            word, part = "GUARD", fighter.left / game.sport.guard_time
        elif fighter.phase == RECOVERY:
            word = "RECOVERING"
        if game.zones:
            word = f"{ZONE_MARKS[game.zones[fighter.zone]]}  {word}"
        box = pygame.Rect(left, 636, 360, 20)
        pygame.draw.rect(surface, (46, 46, 52), box)
        color = GREEN if fighter.phase == GUARD else YELLOW
        pygame.draw.rect(surface, color,
                         (box.x, box.y, round(box.w * part), box.h))
        pygame.draw.rect(surface, WHITE, box, 2)
        self.text(surface, word, (box.centerx, 616), 24, YELLOW)


def two_figures(big: pygame.Surface, case: tuple) -> None:
    """The start of every duel's icon: two lights that face each other."""
    pygame.draw.rect(big, case, (0, 0, 1024, 1024), border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    pygame.draw.circle(big, RED, (330, 620), 120)
    pygame.draw.rect(big, BLUE, (580, 500, 230, 230))
