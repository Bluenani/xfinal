import random
from datetime import datetime


def main():

    print("You dont feel like it, me neither but lets try to make it less strainfull\n")
    # print("")

    task = select_task()
    if task in ["friends", "social", "family"]:
        comfort = emotions_check(task)
        suggestions = advise_tips(task, comfort)

    else:
        comfort = None
        suggestions =advise_tips(task)

    print(f"\n{suggestions}")
    print("\n To make it easy lets take a short 10min break.")

    #later ask user to continue either afte game or break then reminf them of their task

    log_information = collect_shared_info(task, comfort, suggestions)

    show_summary = input("Do you wish to see your summary. yes/no\n").strip().lower()

    if show_summary == "yes":
        summary_pdf(log_information)



def select_task():

    print("Hi!, what category is your task in today?")
    print("\n Options: work, school, friends, family, social")


    while True:

        ask = input("Type in your choice: ").strip().lower()

        if ask in ["work", "school", "friends","social", "family"]:
            return ask

        else:
            print("Hmmm, I didn't catch that.Try picking from the options")



def process_closeness(user_input):

    positives = ["yes", "very close", "close", "good", "best", "tight", "bond"]
    negatives = ["no", "not", "don't", "hate", "never", "avoid", "distant"]

    input_lower = user_input.lower()

    if any(word in input_lower for word in positives):

        return random.choice([

            "Closeness is a beautiful thing. Protect that bond, even as you care for your own peace.",
            "You're emotionally invested keep this gentle and meaningful.",
            "Understanding a person and being kind, goes a long way"
        ])
    elif any(word in input_lower for word in negatives):

        return random.choice([

            "Distance isn't failure, it's sometimes safety. Your boundaries matter too.",
            "This doesn’t sound easy. Let's tread lightly and keep the load light.",
            "You don't need to fix everything to move forward."
        ])
    else:

        return "Thanks for sharing your connection. Let's find a way forward from where you stand."




def interpret_emotions(feeling_input, mood_input=None):

    emotion_quotes = { #advise be general
        "happy": "Let that warmth fuel your next small step — joy creates momentum.",
        "energized": "Channel that spark into something tiny but meaningful.",
        "anxious": "Uncertainty is okay. Let’s try a single, safe action to ground yourself.",
        "drained": "You’ve been holding a lot. It’s okay to move slowly and gently.",
        "unsure": "You don’t need all the answers. You only need a starting point.",
        "calm": "Peace is a resource — bring that energy into what comes next.",
        "angry": "Frustration is valid. Let’s find a soft outlet before jumping in.",
        "overwhelmed": "Too much doesn’t mean you’re weak — it just means you need one simple thing."
    }

    responses = []


    if feeling_input:
        feeling = feeling_input.strip().lower()

        if feeling in emotion_quotes:

            responses.append(f" About this person: {emotion_quotes[feeling]}")

    # Current feeling
    if mood_input and "i feel" in mood_input.lower():

        mood_text = mood_input.lower().split("i feel")[-1].strip()
        moods = [m.strip() for m in mood_text.split("and")]

        for mood in moods:

            if mood in emotion_quotes:

                responses.append(f" Right now: {emotion_quotes[mood]}")

    if not responses:
        responses.append("Thanks for sharing how you feel — let’s move from awareness to ease.")

    return "\n".join(responses)



def emotions_check(task):

    print(f"\nLet’s check in about your {task} task.")
    print("\n")

    closeness = input("How close are you to this person? ").strip()
    emotional_effect = input("How do they usually make you feel? (e.g., calm, anxious, happy): ").strip()
    current_feeling = input("Type how you feel now like this → I feel anxious and unsure\n = ").strip()

    closeness_response = process_closeness(closeness)
    emotion_response = interpret_emotions(emotional_effect, current_feeling)

    full_response = f"{closeness_response}\n{emotion_response}"

    return full_response



def advise_tips(task, comfort=None):

    if task in ["friends", "social", "family"]:
        return comfort

    elif task in ["work", "school"]:
        return support_academic_and_work_tasks(task)

    else:
        return "Just take a breath. Even a tiny step forward is forward."


def support_academic_and_work_tasks(task):

    if task == "school":

        print("Which subject are you working on?")
        print("\n")
        print("Options: sciences, history, geography, languages, arts, sports")
        print("\n")
        subject = input("Enter your subject: ").strip().lower()

        if subject == "sciences":

            print("Which science? (biology, chemistry, physics)")
            print("\n")
            sci = input("= ").strip().lower()

            return suggest_science_support(sci)

        school_tips = {

            "languages": "Read aloud or try summarizing the passage in your own words.",
            "history": "Sketch a quick timeline or draw stick-figure scenes of key events.",
            "geography": "Try drawing a messy map or labeling blank diagrams to jog memory.",
            "arts": "Give yourself 5 pressure-free minutes to create anything. Flow over perfection.",
            "sports": "Visualize the movement. Even mental practice boosts physical performance."
        }

        return school_tips.get(subject, "Start with something small — even skimming your notes counts.")

    elif task == "work":

        print("Are you focusing on work habits or preparing a presentation?")
        print("\n")
        focus = input("Type 'habits' or 'presentation': ").strip().lower()

        if focus == "habits":

            return random.choice([

                "Declutter your workspace — it clears the mind too.",
                "Set one realistic goal for now, even if it's just reading the file.",
                "Break your task into micro-steps. One ticked box is progress.",
                "Hydrate, stretch, then begin — your brain works best in flow.",
                "Ask a trusted colleague for a 5-min check-in if you're stuck."
            ])

        elif focus == "presentation":

            return random.choice([

                "Sketch out a mind map.",
                "Speak aloud while walking — movement boosts memory recall.",
                "Simple visuals + confident tone = lasting impression.",
                "Use sticky notes to rearrange ideas.",
                "Rehearse once with a silly voice. It reduces anxiety."
            ])
        else:
            return "Try choosing either 'habits' or 'presentation' — I’ve got ideas for both."

    else:
        return "Hmm, I’m not sure how to support that just yet — but I bet starting small always helps."


def science_support(science):

    fun_facts = {

        "biology": [
            "There are more bacteria in your mouth than people on Earth.",
            "Your body makes millions of red blood cells every second.",
            "Some plants 'talk' using chemical signals through their roots.",
            "The human nose can detect over 1 trillion scents.",
            "Octopuses have three hearts, and blue blood!"
        ],

        "chemistry": [
            "Water is the only substance that exists naturally in all 3 states on Earth.",
            "Dry ice is just solid carbon dioxide — cool, right?",
            "The smell of rain? That’s a chemical reaction with soil bacteria.",
            "Some metals are so reactive they explode in water.",
            "You can compress gases into liquids — that’s how fridges work!"
        ],

        "physics": [
            "Light travels 299,792 kilometers per second — blink and it's gone.",
            "Time slows down the faster you move. That’s real physics!",
            "Magnets don’t just stick — they distort space around them.",
            "You weigh slightly less at the equator."
        ]
    }

    study_tips = {
        "biology": "Use diagrams. Teach a concept like you’re explaining it to a curious 5-year-old.",
        "chemistry": "Visualize the reactions like scenes in your imagination. Mnemonics help too!",
        "physics": "Find real-world examples of the concept,motion, energy, resistance. Storytelling helps."
    }

    if science in fun_facts and science in study_tips:

        fact = random.choice(fun_facts[science])
        tip = study_tips[science]

        return f" {fact}\n Study tip: {tip}"

    else:
        return "Let’s go back to basics. A clear diagram or summary might be the perfect start."



def collect_shared_info(task, emotion_log, suggestions):

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log = {
        "task_category": task,
        "emotional_notes": emotion_log,
        "suggestion_given": suggestions,
        "timestamp": time
    }

    return log



def summary_pdf(log_info): #able to make .txt that records the log properly, so user can have a clean summary of the session

    with open("session_summary.txt", "w") as record:
        record.write(" Session Summary \n\n")

        for i, j in log_info.items():
            label = i.replace("_", " ").capitalize()
            record.write(f"{label}: {j}\n\n")

    print("Summary saved as 'session_summary.txt'. You can open it with any text editor.")



if __name__ == "__main__":
    main()
