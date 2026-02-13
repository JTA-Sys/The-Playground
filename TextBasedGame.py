def main_menu():
    # Print instructions and intro
    print('Welcome to The Playgrounds!')
    print('Collect all 6 items in order to defeat the Game Master and be free!')
    print('or you will turn into dust and become non existent!')
    print('You can only go North, South, East, West, or input "Leave" to leave the game.')
    print('To take an item input "get" and include the item name.')
    print('Make sure when choosing a direction to move, input "Go" in order to move in the direction you choose.')
    print('Good luck!')
    print('')


def move_between_rooms(current_room, move, rooms):
    # move to corresponding room
    current_room = rooms[current_room][move]
    return current_room


def get_item(current_room, move, rooms, inventory):
    # add item to inventory and remove it from the room
    inventory.append(rooms[current_room]['item'])
    del rooms[current_room]['item']


def main():
    # dictionary of connecting rooms with items
    rooms = {
        'The Astral Plane': {'South': 'Heavens World'},
        'Heavens World': {'West': 'The Unknown', 'North': 'The Astral Plane', 'item': 'Divine Sword'},
        'The Unknown': {'North': 'Saints Domain', 'West': 'Hells Land', 'South': 'Lower Demons Dominion'},
        'Saints Domain': {'South': 'The Unknown', 'East': 'Sinners Paradise', 'item': 'Stoics Helmet'},
        'Sinners Paradise': {'West': 'Saints Domain', 'item': 'Swiftness Boots'},
        'Hells Land': {'East': 'The Unknown', 'item': 'Defenders Shield'},
        'Lower Demons Dominion': {'North': 'The Unknown', 'East': 'Upper Demons Providence',
                                  'item': 'Health Regeneration'},
        'Archangels Realm': {'West': 'Upper Demons Providence', 'North': 'Immortals Adobe',
                             'item': 'King of Flames Breastplate'},
        'Immortals Adobe': {'South': 'Archangels Realm'}  # The Creator
    }
    s = ' '
    # list for storing player inventory
    inventory = []
    # starting room
    current_room = "The Astral Plane"
    # show the player the main menu
    main_menu()

    while True:
        # handle the case when player encounters the 'villain'
        if current_room == 'Immortals Adobe':
            # winning case
            if len(inventory) == 6:
                print('The Game Master has appeared! You used all the tools you have gathered to defeat it. You gained energy, transferred the source to your sword, and slashed multiple times against the Game Master. The Game Master could not stop your power and was defeated! You have transcendent into a god and now have been free from the amusement of the gods')
                print('Thank you for playing!')
                break
            # losing case
            else:
                print('\nTo win any battle, you must fight as if you are already dead.” — Miyamoto Musashi, you did not collect all of the items!')
                print('The Game Master has appeared! You are not ready. GAME OVER!')
                print('Thank you for playing!')
                break
        # Tell the user their current room, inventory and prompt for a move, ignores case
        print('You are in the ' + current_room)
        print(inventory)
        # tell the user if there is an item in the room
        if current_room != 'Immortals Adobe' and 'item' in rooms[current_room].keys():
            print('You see the {}'.format(rooms[current_room]['item']))
        print('------------------------------')
        move = input('Enter your move: ').title().split()

        # handle if the user enters a command to move to a new room
        if len(move) >= 2 and move[1] in rooms[current_room].keys():
            current_room = move_between_rooms(current_room, move[1], rooms)
            continue
        # handle if the user enter a command to get an item
        elif len(move[0]) == 3 and move[0] == 'Get' and ' '.join(move[1:]) in rooms[current_room]['item']:
            print('You pick up the {}'.format(rooms[current_room]['item']))
            print('------------------------------')
            get_item(current_room, move, rooms, inventory)
            continue
        # handle if the user enters an invalid command
        else:
            print('Invalid move, please try again')
            continue


main()