# TODO: Save times to csv or database or something?

import time
from rich.progress import Progress

# Define length of a second.
sec = 1.0 / 60

def main():
    status = 0

    while status != 1:
        choice = prompt_user()

        while choice not in ["c", "concentrate", "p", "pause", "e", "exit"]:
            print("Please choose one of the options below")
            choice = prompt_user()

        if choice == "c" or choice =="concentrate":
            concentrate()
        elif choice == "p" or choice == "pause":
            pause()
        elif choice == "e" or choice =="exit":
            print("Bye bye.")
            status = 1    # indicate termination


def prompt_user() -> str:
    value = input("What do you want to do? \n" \
    "c: concentrate \n" \
    "p: pause \n" \
    "e: exit \n").lower()
    print("")
    return value


def concentrate() -> None:
    minutes = get_time("How long do you want to concentrate for (in minutes)? ")
    run_progress("Concentrating...", minutes)
    print("Well done. You achieved your goal of concentration. You should take a break now.\n")


def pause() -> None:
    minutes = get_time("How long do you want to pause for (in minutes)? ")
    run_progress("Resting...", minutes)
    print("Welcome back. I hope you are well-rested.\n")


def run_progress(taskname: str, timelength: int) -> None:
    with Progress() as p:
        t = p.add_task(taskname, total=timelength)
        while not p.finished:
            time.sleep(1)
            p.update(t, advance=sec)


def get_time(prompt: str) -> int:
    minutes = input(prompt)

    try:
        minutes = int(minutes)
    except Exception as e: 
        raise ValueError("Please insert a positive integer.")
    
    return minutes


if __name__ == "__main__":
    main()