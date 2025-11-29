import json
def load_videos():
    try:
        with open('videos.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']}, Duration: {video['time']} ")
    print("\n")
    print("*" * 70)

def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)

def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to update"))
    if 1 <= index <= len(videos):
        name = input("Enter the new video name")
        time = input("Enter the new video time")
        videos[index-1] = {'name':name, 'time': time}
        save_data_helper(videos)
    else:
        print("Invalid index selected")


def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to be deleted"))
    
    if 1<= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid video index selected")

def exit_program():
    print("Exiting the program. Goodbye!")
    exit()

def main():
    videos = load_videos()
    while True:
        print("\nYoutube manager | choose an option:")
        print("1. list all youtube videos:")
        print("2. add a youtube video:")
        print("3. update a youtube video deatails:")
        print("4. delete a youtube video:")
        print("5. exit:")
        choice = input("Enter your choice: ")

        match choice:       
            case "1":
                list_all_videos(videos)
            case "2":
                add_video(videos)
            case "3":
                update_video(videos)    
            case "4":
                delete_video(videos)
            case "5":
                exit_program()
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()