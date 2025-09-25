import json

def LoadData():
    try :
        with open("youtube.txt",'r') as file:
            content = file.read()
            if not content:
                return[]
            return json.loads(content)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Youtube contain invalid jason retur []")

def SaveHelper(videos):
    with open("youtube.txt","w") as file:
        json.dump(videos,file)

def listAllVideos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video["name"]}, Duration : {video["time"]}")
    print("\n")
    print("*" * 70)

def AddVideo(videos):
    name = input("Enter Video Name : ")
    time = input("Enter Video time: ")
    videos.append({"name":name, "time":time})
    SaveHelper(videos)
    

def UpdateVideo(videos):
    listAllVideos(videos)
    index=int(input("enter the numbe of the video to the update: "))
    if 1 <= index <= len(videos):
        name = input("Enter the new video name: ")
        time = input("Enter the new video time: ")
        videos[index-1]={'name':name, 'time':time}
        SaveHelper(videos)
    else:
        print("Invalid index Selected")

def DeleteVideo(videos):
    listAllVideos(videos)
    index = int(input("enter the number to the deleted: "))

    if 1<= index <= len(videos):
        del videos[index-1]
        SaveHelper(videos)
    else:
        print("Invalid Video Index Selected !! ")

def main():
    videos = LoadData()
    while True:
        print("\n Youtube Manager | Choose a Opetion ")
        print("1. List All Youtube Videos:  ")
        print("2. Add youtube Video:  ")
        print("3. Update Youtube Video details:  ")
        print("4. Delete a Youtube Video:  ")
        print("5. Exit The App:  ")

        choice = input("Enter Your Choice : ")
        # print(videos)

        match choice:
            case "1":
                listAllVideos(videos)
            case "2":
                AddVideo(videos)
            case "3":
                UpdateVideo(videos)
            case "4":
                DeleteVideo(videos)
            case "5":
                break
            case _:
                print("Invalid Choice ")


if __name__ ==  "__main__":
    main()


        





