# Make all import
import serial, time
import cControlBrazo
import tools
import cv2
import gameai as ai
from checkers import Piece
from checkers import Board
from matplotlib import pyplot as plt
from pruebaCamara import leerTablero
###########################################################
#
# Computer Project  Use AI to play checkers.
#
# Define all the functions
#   indexify(position):
#       ascii to convert alphabetic and numeric strings into coordinates.
#       return tuple
#   deindexify(row, col):
#       Use ascii tables to convert coordinates to strings.
#       return string
#   initialize(board):
#       Make a checkerboard.
#   count_pieces(board):
#       Counts the total number of negro and blanco pieces on the board.
#       return tuple of negro and blanco
#   get_all_moves(board, color, is_sorted = False):
#       Get all the positions of all the pieces on the board that can be moved.
#       return list of all mover
#   sort_captures(all_captures,is_sorted=False):
#       Returns a sorted captures
#   get_all_captures(board, color, is_sorted = False):
#       Get the probability that all the pieces on the board can jump.
#       return sort_captures list
#   apply_move(board, mover):
#       Performs actual operations and moves that mover the specified pieces.
#       No return
#   apply_capture(board, capture_path):
#       Performs actual operations and jumps to mover the specified pieces.
#       No return
#   get_hints(board, color, is_sorted = False):
#       Use movement and jump to get all the possibilities.
#       return tuple of mover and jump
#   get_winner(board, is_sorted = False):
#       Judge the outcome of the game.
#       return the negro blanco and draw
#   is_game_finished(board, is_sorted = False):
#       Just decide if the game is over.
#       return true or flase
#
# Define the main function
#   it is game_play_ai()
#       This is the main mechanism of the human vs. ai game play. You need to
#       implement this function by taking helps from the game_play_human() 
#       function.
#      
###########################################################

def indexify(position):
    """
Use ascii tables to convert alphabetic and numeric strings into coordinates.
    use the ord and int
return tuple
    """

    return (ord(position[0])-ord('a'),int(position[1:])-1)

def deindexify(row, col):
    """
Use ascii tables to convert coordinates to strings.
    use the ord and str
return string
    """
    return chr(row+97)+str(col+1)

def initialize(board):
    """
    This function puts blanco and negro pieces according to the checkers
    game positions. The negro pieces will be on the top three rows and
    the blanco pieces will be on the bottom three rows (for an 8x8 board).
    The first row for the negro pieces will be placed as a2, a4, a6, ...
    etc. and the next rows will be b1, b3, b5, ... etc. For the blanco
    rows, the placement patterns will be opposite of those of blacks.
    This must work for any even length board size.
    """
    row = col = board.get_length()
    initrows = (row // 2) - 1
    for r in range(row - 1, row - (initrows + 1), -1):
        for c in range(0 if r % 2 == 1 else 1, col, 2):
            board.place(r, c, Piece('blanco'))
    for r in range(0, initrows):
        for c in range(0 if r % 2 == 1 else 1, col, 2):
            board.place(r, c, Piece())

def count_pieces(board):
    """
Counts the total number of negro and blanco pieces on the board.
    use two for loop and three if
return tuple of negro and blanco
    """
    row = col = board.get_length()
    negro, blanco = 0, 0
    for r in range(row):
        for c in range(col):
            piece = board.get(r, c)
            if piece:
                if piece.is_black():
                    negro += 1
                if piece.is_white():
                    blanco += 1
    return (negro, blanco)

def get_all_moves(board, color, is_sorted = False):
    """
Get all the positions of all the pieces on the board that can be moved.
    use three for loop and three if
return list of all mover
    """
    row = col = board.get_length()
    final_list = []
    for r in range(row):
        for c in range(col):
            piece = board.get(r, c)
            if piece:
                if piece.color() == color:
                    path_list = tools.get_moves(board, r, c, is_sorted)
                    path_start = deindexify(r, c)
                    for path in path_list:
                        final_list.append((path_start, path))
    
    if is_sorted == True:
        final_list.sort()
    return final_list

def sort_captures(all_captures,is_sorted=False):
    '''If is_sorted flag is True then the final list will be sorted by 
    the length of each sub-list and the sub-lists with the same length 
    will be sorted again with respect to the first item in corresponding 
    the sub-list, alphabetically.'''
    
    return sorted(all_captures, key = lambda x: (-len(x), x[0]))\
    if is_sorted else all_captures

def get_all_captures(board, color, is_sorted = False):
    """
Get the probability that all the pieces on the board can jump.
    use three for loop and two if
return sort_captures list
    """
    row = col = board.get_length()
    final_list = []
    for r in range(row):
        for c in range(col):
            piece = board.get(r, c)
            if piece:
                if piece.color() == color:
                    path_list = tools.get_captures(board, r, c, is_sorted)
                    for path in path_list:
                        final_list.append(path) 
    return sort_captures(final_list, is_sorted)

def apply_move(board, mover):
    """
Performs actual operations and moves that mover the specified pieces.
    use the if and piece and board class
No return
    
    Raise this exception below:
        raise RuntimeError("Invalid mover, please type" \
                         + " \'hints\' to get suggestions.") 
    If,
        a. there is no mover from mover[0], i.e. use tools.get_moves() function
        to get all the moves from mover[0]
        b. the destination position mover[1] is not in the moves list found
            from tools.get_moves() function.            
    """
    row,col = indexify(mover[0])
    row_end,col_end = indexify(mover[1])
    path_list = tools.get_moves(board, row, col, is_sorted = False)
    
    if mover[1] in path_list:
        piece = board.get(row, col)
        if piece.is_black() and row_end == board.get_length()-1 \
        or piece.is_white() and row_end == 0:
            piece.turn_king()
        board.remove(row, col)
        board.place(row_end, col_end, piece)
    else:
        raise RuntimeError("Invalid mover, please type" \
                         + " \'hints\' to get suggestions.")

def apply_capture(board, capture_path):
    """
Performs actual operations and jumps to mover the specified pieces.
    use one while loop and one if
No return
    
    Raise this exception below:
        raise RuntimeError("Invalid jump/capture, please type" \
                         + " \'hints\' to get suggestions.") 
    If,
        a. there is no jump found from any position in capture_path, i.e. use 
            tools.get_jumps() function to get all the jumps from a certain
            position in capture_path
        b. the destination position from a jump is not in the jumps list found
            from tools.get_jumps() function.            
    """
    counter = 0
    while counter < len(capture_path)-1:
        path = [capture_path[counter], capture_path[counter + 1]]
        counter += 1
        row,col = indexify(path[0])
        row_end,col_end = indexify(path[1])
        path_list = tools.get_jumps(board, row, col, is_sorted = False)
        
        if path[1] in path_list:
            piece = board.get(row, col)
            if piece.is_black() and row_end == board.get_length()-1 \
            or piece.is_white() and row_end == 0:
                piece.turn_king()
            board.remove(row, col)
            row_eat, col_eat = max(row, row_end)-1, max(col, col_end)-1
            board.remove(row_eat, col_eat)
            board.place(row_end, col_end, piece)
        else:
            raise RuntimeError("Invalid jump/capture, please type" \
                             + " \'hints\' to get suggestions.")
            
def get_hints(board, color, is_sorted = False):
    """
Use movement and jump to get all the possibilities.
    use the get_all_moves and get_all_captures
return tuple of mover and jump
    """
    mover = get_all_moves(board, color, is_sorted)
    jump = get_all_captures(board, color, is_sorted)
    if jump:
        return ([], jump)
    else:
        return (mover, jump)
        
def get_winner(board, is_sorted = False):
    """
Judge the outcome of the game.
    use if and elif to judge and two for loop
return the negro blanco and draw
    """
    black_hint = get_hints(board, 'negro', is_sorted)
    white_hint = get_hints(board, 'blanco', is_sorted)
    if black_hint != ([],[]) and white_hint == ([],[]):
        return 'negro'
    elif black_hint == ([],[]) and white_hint != ([],[]):
        return 'blanco'
    else:
        black_king,white_king = 0,0
        negro, blanco = 0,0
        row = col = board.get_length()
        for r in range(row):
            for c in range(col):
                piece = board.get(r, c)
                if piece:
                    if piece.is_black():
                        negro += 1
                        if piece.is_king():
                            black_king += 1
                    else:
                        blanco += 1
                        if piece.is_king():
                            white_king += 1
        if white_king == 1 and black_king == 1 and blanco == 1 and negro == 1:
            return 'draw'
        else:
            if blanco > negro:
                return 'blanco'
            elif negro > blanco:
                return 'negro'
            else:
                return 'draw'
                        
def is_game_finished(board, is_sorted = False):
    """
Just decide if the game is over.
    use one if
return true or flase
    """
    black_hint = get_hints(board, 'negro', is_sorted)
    white_hint = get_hints(board, 'blanco', is_sorted)
    if black_hint == ([],[]) or white_hint == ([],[]):
        return True
    else:
        return False

# Some error messages to save lines.
move_error = "Invalid mover, please type \'hints\' to get suggestions."
hasjump_error = "You have jumps, please type \'hints\' to get suggestions."
jump_error = "Invalid jump, please type \'hints\' to get suggestions."
hint_error = "Invalid hint number."
cmd_error = "Invalid command."

def game_play_human():
    """
    This is the main mechanism of the human vs. human game play.
    Use this function to write the game_play_ai() function.
    """    
    Piece.symbols = ['n', 'b']
    Piece.symbols_king = ['N', 'B']
    
    prompt = "[{:s}'s turn] :> "
    print(tools.banner)
   
    # Choose the color here
    (my_color, opponent_color) = tools.choose_color()
    
    # Take a board of size 8x8
    board = Board(8)
    initialize(board)

    # Decide on whose turn, use a variable called 'turn'.
    turn = my_color if my_color == 'negro' else opponent_color
    print("negro always plays first.\n")
    
    # loop until the game is finished
    while not is_game_finished(board):
        try:
            # Count the pieces and assign into piece_count
            piece_count = count_pieces(board)
            
            print("Current board:")
            board.display(piece_count)
            
            # Get the command from user using input
            command = input(prompt.format(turn)).strip().lower()
            
            # Now decide on different commands
            if command == 'pass':
                break
            elif command == 'exit':
                break
            elif command == 'hints':
                (moves, captures) = get_hints(board, turn, True)
                if moves:
                    print("You have moves:")
                    for i, mover in enumerate(moves):
                        print("\t{:d}: {:s} --> {:s}"\
                                  .format(i + 1, mover[0], mover[1]))
                if captures:
                    print("You have captures:")
                    for i, path in enumerate(captures):
                        print("\t{:d}: {:s}".format(i + 1, str(path)))
            else:
                command = [s.strip().lower() for s in command.split()]
                (moves, captures) = get_hints(board, turn, True)
                action = None
                if command and command[0] == 'mover' and len(command) == 3:
                    if not captures:
                        action = (command[1], command[2])
                        if action in moves:
                            apply_move(board, action)
                        else:
                            raise RuntimeError(move_error)
                    else:
                        raise RuntimeError(hasjump_error)
                elif command and command[0] == 'saltar' and len(command) >= 3:
                    action = command[1:]
                    if action in captures:
                        apply_capture(board, action)
                    else:
                        raise RuntimeError(jump_error)
                elif command and command[0] == 'apply' and len(command) == 2:
                    id_hint = int(command[1])
                    if moves and (1 <= id_hint <= len(moves)):
                        action = moves[id_hint - 1]
                        apply_move(board, action)
                    elif captures and (1 <= id_hint <= len(captures)):
                        action = captures[id_hint - 1]
                        apply_capture(board, action)
                    else:
                        raise ValueError(hint_error)
                else:
                    raise RuntimeError(cmd_error + tools.usage)
                print("\t{:s} played {:s}.".format(turn, str(action)))
                turn = my_color if turn == opponent_color else opponent_color
        except Exception as err:
            print("Error:", err)
    
    # The loop is over.
    piece_count = count_pieces(board)
    print("Current board:")
    board.display(piece_count)
    if command != 'pass':
        winner = get_winner(board)
        if winner != 'draw':
            diff = abs(piece_count[0] - piece_count[1])
            print("\'{:s}\' wins by {:d}! yay!!".format(winner, diff))
        else:
            print("This game ends in a draw.")
    else:
        winner = opponent_color if turn == my_color else my_color
        print("{:s} gave up! {:s} is the winner!! yay!!!".format(turn,winner))
    # --- end of game play human ---
    
def game_play_ai():
    ip = "192.168.43.102:8080"
    #-------------------------
    ser = serial.Serial()
    ser.port = "COM5"
    ser.baudrate = 9600
    #-------------------------
    print("asdfasdfasdfasdf")
    control=cControlBrazo.control_brazo(ser)
    """
    This is the main mechanism of the human vs. ai game play. You need to
    implement this function by taking helps from the game_play_human() 
    function.
    
    For a given board situation/state, you can call the ai function to get
    the next best mover, like this:
        
        mover = ai.get_next_move(board, turn)
        
    where the turn variable is a color 'negro' or 'blanco', also you need to 
    import ai module as 'import gameai as ai' at the beginning of the file.
    This function will be very similar to game_play_human().
    """
    Piece.symbols = ['n', 'b']
    Piece.symbols_king = ['N', 'B']
    prompt = "[{:s}'s turn] :> "
    print(tools.banner)
   
    # Choose the color here
    (my_color, opponent_color) = tools.choose_color()
    
    # Take a board of size 8x8
    ##board = Board(8)
    ##initialize(board)
    (board,imagen) = leerTablero(ip)
    cv2.imshow("imagen recortada", imagen)

    # Decide on whose turn, use a variable called 'turn'.
    turn = my_color if my_color == 'negro' else opponent_color
    print(turn)
    print("negro juega primero.\n")
    
    # loop until the game is finished
    while not is_game_finished(board):
        try:
            ##tablero actual
            
            (board,imagen) = leerTablero(ip)
            

            # Count the pieces and assign into piece_count
            ##########################################################################################
            ## set nuevo tablero
            ##########################################################################################
            ##leer tablero
            piece_count = count_pieces(board)
            print("Current board:")
            board.display(piece_count)
            
            ##########################################################################################
            ##########################################################################################
            ##########################################################################################
            ##########################################################################################
            if turn == my_color: # if Turn of machine
                
                ##plt.imshow(imagen, interpolation="nearest")  
                ##plt.show()
                cv2.imshow("imagen recortada", imagen)
                jugadas = []
                mover = ai.get_next_move(board, turn)
                
                if type(mover) == list: # mover is a mover
                    apply_capture(board, mover)
                    for jugada in mover:
                        x,y=indexify(jugada)
                        x=7-x
                        y=7-y
                        jugadas.append((x,y))
                        
                if type(mover) == tuple: # mover is a jump
                    apply_move(board, mover)
                    for jugada in mover:
                        x,y=indexify(jugada)
                        x=7-x
                        y=7-y
                        jugadas.append((x,y))
                
                print(jugadas)
            ##########################################################################################
            ######################            MOVIDAS DEL BRAZO         ##############################
            ##########################################################################################
                for i in range(len(jugadas)-1):
                    control.getMover(jugadas[i][0],jugadas[i][1],jugadas[i+1][0],jugadas[i+1][1])

            ##########################################################################################
            ##########################################################################################
                print("\t{:s} played {:s}.".format(turn, str(mover)))
                turn = opponent_color # change the turn
                continue
            ##########################################################################################
            ##########################################################################################
            ##########################################################################################
            ##########################################################################################
            cv2.waitKey(0)
            #command = input(prompt.format(turn)).strip().lower()
            turn = my_color if turn == opponent_color else opponent_color
            
            '''
            # Get the command from user using input
            command = input(prompt.format(turn)).strip().lower()
            
            # Now decide on different commands
            if command == 'pass':
                break
            elif command == 'exit':
                break
            elif command == 'hints':
                (moves, captures) = get_hints(board, turn, True)
                if moves:
                    print("You have moves:")
                    for i, mover in enumerate(moves):
                        print("\t{:d}: {:s} --> {:s}"\
                                  .format(i + 1, mover[0], mover[1]))
                if captures:
                    print("You have captures:")
                    for i, path in enumerate(captures):
                        print("\t{:d}: {:s}".format(i + 1, str(path)))
            else:
                command = [s.strip().lower() for s in command.split()]
                (moves, captures) = get_hints(board, turn, True)
                action = None
                if command and command[0] == 'mover' and len(command) == 3:
                    if not captures:
                        action = (command[1], command[2])
                        if action in moves:
                            apply_move(board, action)
                        else:
                            raise RuntimeError(move_error)
                    else:
                        raise RuntimeError(hasjump_error)
                elif command and command[0] == 'saltar' and len(command) >= 3:
                    action = command[1:]
                    if action in captures:
                        apply_capture(board, action)
                    else:
                        raise RuntimeError(jump_error)
                elif command and command[0] == 'apply' and len(command) == 2:
                    id_hint = int(command[1])
                    if moves and (1 <= id_hint <= len(moves)):
                        action = moves[id_hint - 1]
                        apply_move(board, action)
                    elif captures and (1 <= id_hint <= len(captures)):
                        action = captures[id_hint - 1]
                        apply_capture(board, action)
                    else:
                        raise ValueError(hint_error)
                else:
                    raise RuntimeError(cmd_error + tools.usage)
                print("\t{:s} played {:s}.".format(turn, str(action)))
                turn = my_color if turn == opponent_color else opponent_color'''
        except Exception as err:
            print("Error:", err)
    
    # The loop is over.
    piece_count = count_pieces(board)
    print("Current board:")
    board.display(piece_count)
    winner = opponent_color if turn == my_color else my_color
    print("{:s} es el ganador!!!!!".format(winner))
    control.ganar()
    # --- end of game play ai ---

def main():

    # game_play_human()
    game_play_ai()

# main function, the program's entry point
if __name__ == "__main__":
    main()
