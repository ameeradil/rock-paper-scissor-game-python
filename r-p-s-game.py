from random import randint

# Display function - return nothing - take nothing
def display():
    print('Welcome to rock,paper,scissor - Game')


# Computer_move function - return computer move - take nothing
def computer_move():

    computer_move=''
    
    random_int= randint(1,4)
    if random_int == 1:
        computer_move = 'rock'
    elif random_int == 2:
        computer_move = 'paper'
    elif random_int == 3:
        computer_move = 'scissor'

    return computer_move

# Player_move function - return player move - take nothing
def player_move():
    
    player_move=''

    while player_move not in ['rock', 'paper', 'scissor']:
        player_move = input("choose rock or paper or scissor only!!")
    

    return player_move

# function_to_compare the two move - return result - take returns from computer_move() & player_move()
def check_result(player_choosen_move, computer_choosen_move):
    result=''

    if player_choosen_move == computer_choosen_move:
        result = 'tie'
    if player_choosen_move == 'rock':
        if computer_choosen_move == 'scissor':
            result = 'win'
        elif computer_choosen_move == 'paper':
            result = 'lose'

            
    if player_choosen_move == 'paper':
        if computer_choosen_move == 'rock':
            result = 'win'
        elif computer_choosen_move == 'scissor':
            result = 'lose'

    
    if player_choosen_move == 'scissor':
        if computer_choosen_move == 'paper':
            result = 'win'
        elif computer_choosen_move == 'rock':
            result = 'lose'

    return result

# function to update the display screen - return(print screen) - take returns from computer_move() & player_move() & check_result() 
def update_display(computer_choosen_move, player_choosen_move, final_result):
    

    print('computer choosed: {}| You choosed: {}| the result is: {}'.format(computer_choosen_move,player_choosen_move,final_result))
    
# function to ask if the player want to continue -  return answer - take nothing
def game_continue():
    answer = 'I don\'t Know'
    
    while answer not in ['Y','N']:
        answer = input("Do you wish to continue the game? Y or N")

    if answer == 'Y':
        answer = True
    elif answer == 'N':
        answer = False

    return answer       
    


# !!!!! logic and function orders

while True:
    display()
    
    computer_choosen_move = computer_move()
    
    player_choosen_move = player_move()
    
    final_result = check_result(player_choosen_move, computer_choosen_move)
    
    update_display(computer_choosen_move, player_choosen_move, final_result)
    
    game_on = game_continue()

    if game_on == False:
        break   