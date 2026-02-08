from QA import answer_Q
from name_management import name_change
from name_management import check_name_change, confirm_name, save_name, get_all_saved_names, \
    get_current_name, save_new_name
from name_management import name_response
from small_talk import talk_response 
from spell_check import correct
from small_talk import time_response
import datetime

# context = {
#     "last_user_intent": None,
#     "last_question": None,
#     "steps_completed": 0
# }


def time_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning!"
    elif hour < 18:
        return "Good afternoon!"
    return "Good evening!"

# Function to book a single flight
def book_flight(origin, destination, date, email):
    return f"Single flight booked! From {origin} to {destination} on {date}. Confirmation sent to {email}."

# Function to book a return flight
def book_return(origin, destination, departure_date, return_date, email):
    return f"Return flight booked! From {origin} to {destination} on {departure_date} and return on {return_date}. Confirmation sent to {email}."

def detect_mood(text):
    positives = ["good", "great", "amazing", "happy", "fantastic"]
    negatives = ["sad", "bad", "terrible", "upset", "angry"]

    if any(p in text.lower() for p in positives):
        return "positive"
    if any(n in text.lower() for n in negatives):
        return "negative"
    return "neutral"

def marker(stage):
    markers = {
        "start": "Let's get started!",
        "processing": "Alright, give me a moment...",
        "halfway": "We're halfway there...",
        "almost_done": "Only one more thing!",
        "done": "All done!"
    }
    return markers.get(stage, "")

def validate(text):
    if text.strip() == "":
        return "empty"
    if text.isdigit():
        return "number"
    return "ok"


if __name__ == "__main__":

    booking_confirmation = "" # Initialize variable for booking confirmation

    user = '(User)'

    bot = True
    print(time_greeting())
    print("- Bot: Hi, I'm Bot. I'm here help you book a flight ")
    print("          Please Enter 'bye' if you want to say good bye and exit.")
    print("          If you need assistance enter 'help'")
    print("          Can I have ur name?" )
    print('- %s: ' % user, end=" ")


    ui = input()

    mood = detect_mood(ui)
    if mood == "positive":
        print("I'm glad to hear that! 😊")
    elif mood == "negative":
        print("I'm sorry to hear that. Want to talk about it?")

    if ui == 'bye':
        bot = False
    else:
        # Extract the candidate name
        new_name = name_change(ui)

        # Load any existing saved name
        all_names = get_all_saved_names()
        current_name = get_current_name()

        # Extract new name typed by user
        new_name = name_change(ui)

        all_names = get_all_saved_names()
        current_name = get_current_name()

        # CASE 1 — name already exists in stored history
        if new_name in all_names:
            print(f"- Bot: You're {new_name}, I remember you! 😊")
            save_new_name(new_name)  # makes it the active name
            user = new_name


        # CASE 2 — name is *new*, but a current name already existed
        elif current_name and new_name not in all_names:
            print(f"- Bot: I remember you as {current_name}, but you typed '{new_name}'.")
            print("- Bot: Do you want me to update your name? (yes/no)")

            if confirm_name(new_name):
                save_new_name(new_name)
                print(f"- Bot: Great, I'll update your name to {new_name}! 😊")
                user = new_name
            else:
                print(f"- Bot: Okay, I'll keep calling you {current_name}.")
                user = current_name


        # CASE 3 — first time ever, no saved names
        else:
            if confirm_name(new_name):
                save_new_name(new_name)
                print(f"- Bot: Hi, {new_name}, nice to meet you! 😊")
                user = new_name
            else:
                print("- Bot: No worries — let's try again!")
                user = "(User)"

    while(bot == True):
        print('- %s: ' % user, end=" ")
        ui = input()
        ui = [correct(i) for i in ui.split(' ')]
        ui = (' ').join(ui)
        if(ui != 'bye'):

            # name management
            response = name_response(ui, threshold = 0.9)
            if response != 'NOT FOUND':
                print("- Bot: You're %s, I have a great memory!" % (user))
                continue

            if check_name_change(ui):
                user = name_change(ui)
                print("- Bot: Hi, %s" % (user))
                continue

            if ui.lower() in ["help", "what can you do", "options"]:
                print("You can ask me to:")
                print("- Book a Flight")
                print("- Answer questions")
                print("- Chat casually")
                print("- Let me guess your name")
                print("- Update your name")
                continue


            if ui == 'help':
                print("- Bot: My purpose is to help you book a flight. Try asking me to book you a flight from your origin to destination ")
                print("          For example: 'I would like to book a flight' ")
                print("          If your're looking edit flight details type 'edit flight' ")
                continue


           # Check if the user wants to book a flight
            if 'book' in ui and 'flight' in ui:
                print("- Bot: Sure, please provide the details for the flight.")
                print("-         From where do you want to depart?")
                origin = input("- %s: " % user)
                print("- Bot: Where is your destination?")
                destination = input("- %s: " % user)
                print("- Bot: When do you want to fly?")
                departure_date = input("- %s: " % user)
                print("- Bot: Is it a single or return flight?")
                flight_type = input("- %s: " % user)
                if 'single' in flight_type.lower():
                    email = input("- Bot: Please provide your email for confirmation: ")
                    booking_confirmation = book_flight(origin, destination, departure_date, email)

                elif 'return' in flight_type.lower():
                    print("- Bot: When do you want to return?")
                    return_date = input("- %s: " % user)
                    email = input("- Bot: Please provide your email for confirmation: ")
                    booking_confirmation = book_return(origin, destination, departure_date, return_date, email)

                else:
                    print("- Bot: I'm sorry, I didn't get that. Please specify if it's a single or return flight.")
                    continue

                print("- Bot:", booking_confirmation)
                continue

            if 'flight details' in ui:
                print("- Bot: Here are your flight details: ", booking_confirmation)
                continue

            




            # Allow users to modify flight details
            if 'edit' in ui and 'flight' in ui:
                print("- Bot: What would you like to change?")
                print("-         Choose from: origin, destination, departure_date or email")
                change_input = input("- %s: " % user)
                
                if 'origin' in change_input:
                    origin = input("- Bot: What's the new origin? ")
                elif 'destination' in change_input:
                    destination = input("- Bot: What's the new destination? ")
                elif 'departure' in change_input:
                    departure_date = input("- Bot: What's the new departure date? ")
                elif 'return' in change_input:
                    return_date = input("- Bot: What's the new return date? ")
                elif 'email' in change_input:
                    email = input("- Bot: What's the new email? ")
                
                if 'single' in flight_type.lower():
                    booking_confirmation = book_flight(origin, destination, departure_date, email)
                elif 'return' in flight_type.lower():
                    booking_confirmation = book_return(origin, destination, departure_date, return_date, email)

                else:
                    print("- Bot: I'm sorry, I couldn't understand the change request.")

                print("- Bot: Flight details updated!")
                continue
            
    
    

            # time and data -- a part of the small talk
            if 'time' in ui:
                time_response('time')
                continue

            if  'today' in ui:
                time_response('today')
                continue

            valid = validate(ui)
            if valid == "empty":
                print("Don't be shy — type something! 😊")
                continue
            if valid == "number":
                print("That looks like a number — can you phrase it as a question or statement?")
                continue

            # small talk
            response = talk_response(ui, threshold = 0.9)
            if response != 'NOT FOUND':
                print("- Bot: " + response + ' ')
                continue

            # Question Answering (QA)
            response = answer_Q(ui, threshold = 0.1)
            if response != 'NOT FOUND':
                print("- Bot: " + response + ' ')
            else:
                print("- Bot: I'm sorry, I don't quite understand. Try asking me to book you a flight from your origin to destination ")
                print("          For example: 'I would like to book a flight' ")
                print("          If your are looking edit flight details type 'edit flight' ")

        else:
            bot = False

    print("- Bot: Bye!")
