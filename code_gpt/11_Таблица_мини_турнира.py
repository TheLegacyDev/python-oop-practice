"""
ПРАКТИЧЕСКАЯ РАБОТА 11. ТАБЛИЦА МИНИ-ТУРНИРА
Тема: взаимодействие связанных объектов.

Идея:
- Team хранит статистику одной команды.
- Tournament хранит команды и записывает результаты матчей.

За победу даётся 3 очка, за ничью — по 1, за поражение — 0.
"""


class Team:
    def __init__(self, name):
        self.name = name
        self.games = 0
        self.points = 0


class Tournament:
    def __init__(self):
        self.teams = []

    def add_team(self, team):
        self.teams.append(team)

    def record_match(self, team1, team2, score1, score2):
        # У обеих команд становится на одну игру больше.
        team1.games += 1
        team2.games += 1

        if score1 > score2:
            team1.points += 3
        elif score2 > score1:
            team2.points += 3
        else:
            team1.points += 1
            team2.points += 1

    def show_table(self):
        # sorted() сохраняет исходный порядок при равенстве очков.
        sorted_teams = sorted(self.teams, key=lambda team: team.points, reverse=True)
        print("\nТурнирная таблица:")
        for team in sorted_teams:
            print(f"{team.name}: игр — {team.games}, очков — {team.points}")


# ДЕМОНСТРАЦИЯ
team_a = Team("Команда А")
team_b = Team("Команда Б")
team_c = Team("Команда В")

tournament = Tournament()
tournament.add_team(team_a)
tournament.add_team(team_b)
tournament.add_team(team_c)

tournament.record_match(team_a, team_b, 2, 1)  # А победила Б
tournament.record_match(team_a, team_c, 0, 0)  # А и В сыграли вничью

tournament.show_table()
# А: 2 игры и 4 очка; В: 1 игра и 1 очко; Б: 1 игра и 0 очков.
