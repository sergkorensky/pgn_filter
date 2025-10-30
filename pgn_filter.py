print('По имени pgn-файла и имени игрока извлекает его партии и записывает в txt-файл.')
print('Файл берется из папки скрипта.')
pgn_file = input('Введите имя для pgn_file: ')
nick_name = input('Введите имя игрока для поиска партий: ')

full_script_name = __file__
parts = full_script_name.split('/')
print(__file__)
parts.pop()
if len(parts) != 0:
    dirname = '/'.join(parts) + '/'
else:
    dirname = './'

pgn_file = dirname + pgn_file

with open(pgn_file, encoding='utf-8') as file_in:
    lines = file_in.readlines()

all_games = []
current_game = ''
flag_game_begin = False

for line in lines:
    if line.find('[Event ') == 0:
        all_games.append(current_game)
        current_game = line
    else:
        current_game += line
else:
    all_games.append(current_game)
       
white_token = f'[White "{nick_name}"]'
black_token = f'[Black "{nick_name}"]'
my_games = [game for game in all_games if (game.find(white_token) >= 0) or (game.find(black_token) >= 0)]
my_games_text = '\n'.join(my_games)
# print([all_games])
newfile_name = pgn_file.rstrip('.pgn') + '_' + nick_name + '.txt'
if len(my_games) > 0:
    with open(newfile_name, 'w', encoding='utf-8') as file_out:
        print(my_games_text, file=file_out)
    print(f'Записано {len(my_games)} партий в {newfile_name}') 
else:
    print('Партий не найдено')
   
