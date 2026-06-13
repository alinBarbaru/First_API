from os import truncate

from fastapi import FastAPI
import sqlite3

games_browser = FastAPI()

@games_browser.get('/search_game/{game_name}') # API stuff
def show_game(game_name):
    connection = sqlite3.connect('games.db') # Connect to the database
    cursor = connection.cursor()

    cursor.execute(f"SELECT * FROM games WHERE name = '{game_name}' COLLATE NOCASE")

    game = cursor.fetchall()# Get the info from the database
    
    connection.close()
    
    if len(game) == 0:
        return 'Game not in database'
    
    return game

@games_browser.get('/search_games/{game_rating}')
def show_games(game_rating):
    try:
        game_rating = int(game_rating)
    except ValueError:
        return 'Invalid adress'
    
    connection = sqlite3.connect('games.db') # Connect to the database
    cursor = connection.cursor()

    try:
        cursor.execute(f"SELECT * FROM games WHERE  personal_rating >= {game_rating}")
    except sqlite3.OperationalError:
        return 'Game not in database'

    games= cursor.fetchall()# Get the info from the database
    
    connection.close()
    
    return games

@games_browser.get('/delete_game/{game_name}')
def delete_game(game_name):
    connection = sqlite3.connect('games.db')
    cursor = connection.cursor()

    cursor.execute(f"SELECT * FROM games WHERE name = '{game_name}' COLLATE NOCASE")
    game = cursor.fetchall()

    if len(game) == 0:
        return 'Game not in database'

    cursor.execute(f"DELETE FROM games WHERE name = '{game_name}' COLLATE NOCASE")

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