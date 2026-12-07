import time
import requests
import tarfile
import os
import shutil
import subprocess
from pathlib import Path

BASE_DIR = Path("~/.local/share/MinePort").expanduser()
JAVA_LOCATION = Path (BASE_DIR / "Java" / "java" / "bin" / "java").expanduser()
PLAYIT_DOWNLOAD_URL = "https://github.com/playit-cloud/playit-agent/releases/download/v0.17.0-rc2/playit-linux-amd64"
PLAYIT_COMMAND = f'"./playit-linux-amd64"; exec bash'
ServerPath = os.path.join(BASE_DIR, "Servers")

def menu():
    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    time.sleep(0.5)
    print(" |  \/  (_)          |  __ \         | |  ")
    time.sleep(0.5)
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    time.sleep(0.5)
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    time.sleep(0.5)
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    time.sleep(0.5)
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    time.sleep(3)
    print("LOADING.")
    time.sleep(0.5)
    


    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING..")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING...")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING.")
    time.sleep(0.5)
    
    
    
    
    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING..")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING...")
    time.sleep(0.5)
    os.system("clear")

    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING.")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING..")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING...")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING")
    time.sleep(0.5)
    
    
    
    
    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING.")
    time.sleep(0.5)





    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING..")
    time.sleep(0.5)
    os.system("clear")

    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("LOADING...")
    time.sleep(0.5)
    os.system("clear")


    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("-------------------------------------------")
    print("WELCOME TO MINEPORT Version 7")
    print("-----------------------------")
    print("press 1 to create a new server")
    print("press 2 to quit")
    selection = input(":> ")

    if selection == "1":
        servermaking()
    if selection == "2":
        pass


def servermaking():
    os.system("clear")
    print("making public server or local server?? (local means only the people on the same network as you can join, public means everyone with a certain ip can join)")
    print("type 'public' or 'private'")
    selection = input(":> ")
    if selection == "public":
        publicservermaking()
    if selection == "private":
        pass
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    response = requests.get("https://piston-data.mojang.com/v1/objects/33680f5f2ac32864d6d7cf5e56a705fdb3e05f4c/server.jar")
    with open ("server.jar", "wb") as file:
        file.write(response.content)
    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
    print("helloworld")




def quit():
    SystemExit

def setup():
    print("Welcome to MinePort, Before we start we have to set a few things up...")
    print("please wait...")
    time.sleep(3)
    os.makedirs(BASE_DIR, exist_ok=True)
    os.chdir(BASE_DIR)
    api = requests.get (
    "https://api.adoptium.net/v3/info/available_releases"
    )
    with open("releases.json", "w") as file:
        file.write(api.text)
    data = api.json()
    version = data["most_recent_feature_release"]
    java_download_url = f"https://api.adoptium.net/v3/binary/latest/{version}/ga/linux/x64/jdk/hotspot/normal/adoptium"
    response = requests.get(java_download_url, stream=True)
    with open("java.tar.gz", "wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                file.write(chunk)
    os.makedirs("Java", exist_ok=True)
    with tarfile.open("java.tar.gz", "r:*") as tar:
        tar.extractall(path="Java", filter="data")
    os.chdir("Java")
    for item in os.listdir():
        if os.path.isdir(item):
            os.rename(item, "java")
    os.makedirs(ServerPath)
    os.chdir(BASE_DIR)
    response = requests.get(PLAYIT_DOWNLOAD_URL)
    with open("playit-linux-amd64", "wb") as file:
        file.write(response.content)
        os.chmod("playit-linux-amd64", 0o755)
        os.system("clear")
    print("Welcome to MinePort Setup")
    print("We need to setup playit which is a software that we use for port forwarding.")
    time.sleep(3)
    terminals_that_exist_lol = [
        "gnome-terminal",
        "konsole",
        "xfce4-terminal",
        "alacritty",
        "kitty",
        "xterm",
        "foot" ,
    ]
    os.chdir(BASE_DIR)
    os.system("dir")
    for term in terminals_that_exist_lol:
        if shutil.which(term):
            if term == "gnome-terminal":
                subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
            else:
                subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
            break
    os.system("clear")
    print("You should have noticed a new terminal window opened up")
    print("Follow these steps:")
    print("--------------------------------------------------------")
    print("1. copy and paste the https link from the other terminal into the broswer. it should show after 'approve program at:' or 'visit link to setup:'")
    print("")
    print("2. the broswer page should say if you want to login or signup, if you already have an account on playit then press login, if you have never used this before, then press signup")
    print("")
    print("3. after signin/signup you should see something like 'waiting for agent'")
    print("")
    print("4. now you should see claim agent, please press continue.")
    print("")
    print("5. if you have multiple computers you want to use for mineport, please consider making a specific name for your agent. if your only planning to use this system then press add agent and dont worry about the agent name.")
    print("")
    print("6. please wait for your agent to connect on the website, it may say sometimes that your agent is offline, dont worry as it is not.")
    print("")
    print("7. once it is done, press create a tunnel.")
    print("")
    print("8. under 'what are you hosting' select minecraft java. then scroll down to the orange continue button.")
    print("")
    print("9. you do not need to name the tunnel, so press continue")
    print("")
    print("10. we are going with the free version of playit, select automatic, then press use automatic, then so press create tunnel.")
    print("")
    print("11. it is now going to give you your ip address so please wait, when it is done it will show a public address of your tunnel, please copy your ip and paste somewhere you will know.")
    print("")
    print("12. Done!!! have fun using MinePort. Press any key to finish.")
    print("")
    input("Press any key to continue ")
    os.system("clear")
    menu()

def publicservermaking():
    pass




def main():
    if JAVA_LOCATION.is_file():
        menu()
    else:
        setup()

if __name__ == "__main__":
    main()