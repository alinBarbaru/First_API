from fastapi import FastAPI
import sqlite3

games_browser = FastAPI()

@games_browser.get('/search_game/{game_name}') # API stuff
def show_game(game_name):
    connection = sqlite3.connect('games.db') # Connect to the database
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
    )

    game = cursor.fetchall()# Get the info from the database
    
    connection.close()
    
    if len(game) == 0:
        return 'Game not in database'
    
    return game

@games_browser.get('/search_games/{game_rating}')
def show_games(game_rating: int):
    connection = sqlite3.connect('games.db') # Connect to the database
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM games WHERE  personal_rating >= ?",
        (game_rating,)
    )

    games= cursor.fetchall()# Get the info from the database
    
    connection.close()

    if len(games) == 0:
        return 'No games found with that rating or higher'
    
    return games

@games_browser.get('/delete_game/{game_name}')
def delete_game(game_name):
    connection = sqlite3.connect('games.db')
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
    )
    game = cursor.fetchall()

    if len(game) == 0:
        return 'Game not in database'

    cursor.execute(
        "DELETE FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
        )

    connection.commit()

    cursor.close()
    connection.close()

    return 'Game perished from existence'

@games_browser.get('/see_all_games')
def see_all_games():
    connection = sqlite3.connect('games.db')
    cursor = connection.cursor()

    cursor.execute("SELECT name FROM games")

    games = cursor.fetchall()

    cursor.close()
    connection.close()

    return games

@games_browser.get('/change_game_rating/{game_name}/{new_rating}')
def change_rating(game_name, new_rating):
    try:
        new_rating = int(new_rating)
    except ValueError:
        return 'New rating has to be a real number'

    connection = sqlite3.connect('games.db')
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
    )

    game = cursor.fetchall()

    if len(game) == 0:
        return 'Game not in database'

    if game[0][1] == new_rating:
        return 'That rating is already set for that game'

    cursor.execute(
        "UPDATE games SET personal_rating = ? WHERE name = ? COLLATE NOCASE",
        (new_rating, game_name)
    )

    connection.commit()

    connection.close()

    return f'Rating has been changed succesfully from {game[0][1]} to {new_rating}'

@games_browser.get('/add_game/{game_name}/{personal_rating}/{hours_played}/{description}/{cool_factor}/{genre}')
def add_game(game_name: str, personal_rating: float, hours_played: int, description: str, cool_factor: float, genre: str):
    connection = sqlite3.connect('games.db')
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
    )

    game = cursor.fetchall()

    if len(game) != 0:
        return "Game already in database"

    cursor.execute(
        "INSERT INTO games (name, personal_rating, hours_played, one_word_description, cool_factor, genre) VALUES (?, ?, ?, ?, ?, ?)",
        (game_name, personal_rating, hours_played, description, cool_factor, genre)
    )

    connection.commit()

    cursor.execute(
        "SELECT * FROM games WHERE name = ? COLLATE NOCASE",
        (game_name,)
    )

    game = cursor.fetchall()

    if len(game) != 0:
        return f'{game_name} has succesfully been added to the database'
    else:
        return f'{game_name} couldnt have been added to the database. Because of reasons'