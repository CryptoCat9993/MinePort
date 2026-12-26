import time
import requests
import tarfile
import os
import shutil
import subprocess
from pathlib import Path
from mcuuid import MCUUID
import uuid
import json
from packaging.version import Version
import tkinter as tk
from tkinter import messagebox
import webbrowser
import glob

BASE_DIR = Path("~/.local/share/MinePort").expanduser()
JAVA_LOCATION = Path (BASE_DIR / "Java" / "java" / "bin" / "java").expanduser()
PLAYIT_DOWNLOAD_URL = "https://github.com/playit-cloud/playit-agent/releases/download/v0.17.0-rc2/playit-linux-amd64"
PLAYIT_COMMAND = f'"./playit-linux-amd64"; exec bash'
ServerPath = os.path.join(BASE_DIR, "Servers")
dashedline = "-------------------------------------------"
terminals_that_exist_lol = [
        "gnome-terminal",
        "konsole",
        "xfce4-terminal",
        "alacritty",
        "kitty",
        "xterm",
        "foot" ,
    ]

def serverexit():
    os.system("clear")
    os.system("pkill -f playit-linux-amd64")
    print("The Server Has Stopped")
    input("press enter key to return to the menu")
    menu()


def menu():
    os.system("clear")
    print("WELCOME TO:")
    print("  __  __ _            _____           _   ")
    time.sleep(0.1)
    print(" |  \/  (_)          |  __ \         | |  ")
    time.sleep(0.1)
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    time.sleep(0.1)
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    time.sleep(0.1)
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    time.sleep(0.1)
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    time.sleep(1)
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
    print("press 1 to create a new vanilla server")
    print("press 2 to create a new modded server")
    print("press 3 to start a server")
    print("press 4 to quit")
    selection = input(":> ")

    if selection == "1":
        servermaking()
    if selection == "2":
        moddedserverselection()
    if selection == "3":
        startserver()
    if selection == "4":
        raise SystemExit


def moddedserverselection():
    os.system("clear")
    print("what mod/plugin loader do you wish to install with your server")
    print("--------------------------------------------------------------")
    print("MOD:")
    print("--------------------------------------------------------------")
    print("Press 1 for Fabric")
    print("Press 2 for Forge")
    print("Press 3 for NeoForge")
    print("--------------------------------------------------------------")
    print("PLUGIN:")
    print("--------------------------------------------------------------")
    print("Press 4 for Paper")
    selection = input(":> ")
    if selection == "1":
        FabricMaker()
    if selection == "2":
        ForgeMaker()
    if selection == "3":
        NeoForgeMaker()
    if selection == "4":
        PaperMaker()

def FabricMaker():
    os.system("clear")
    username = input("please enter your minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("touch whitelist.json")
    with open("whitelist.json") as file:
        content = file.read()
    whitelistchange = content.replace("[]", "")
    with open("whitelist.json", "w") as file:
        file.write(whitelistchange)
        whitelistdata = [
                    {
                        "uuid": formatteduuid,
                        "name": username,
                    }
            ]
    with open("whitelist.json", "w") as file:
        json.dump(whitelistdata, file, indent=2)
    os.system("clear")
    os.chdir(ServerPath)
    minecraftversion = input("enter the minecraft version, you cannot go down lower than 1.14: ")
    response = requests.get("https://maven.fabricmc.net/net/fabricmc/fabric-installer/1.1.2/fabric-installer-1.1.2.jar")
    with open ("fabric.jar", "wb") as file:
        file.write(response.content)
    os.chdir(ServerPath)
    subprocess.run([JAVA_LOCATION, "-jar", "fabric.jar", "server", "-mcversion", minecraftversion, "-loader", "0.20.0", "-downloadMinecraft", "-dir", servername])
    os.system("clear")
    os.remove("fabric.jar")
    os.chdir(servername)
    subprocess.run([JAVA_LOCATION, "-jar", "fabric-server-launch.jar"])
    with open("eula.txt") as file:
        content = file.read()
        eulatrue = content.replace("eula=false", "eula=true")    
        with open ("eula.txt", "w") as file:
            file.write(eulatrue)
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("MinePort", "You have successfully installed a server! the server will now start locally.")
    root.update()
    os.system("clear")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("-------------------------------------------")
    subprocess.run([JAVA_LOCATION, "-jar", "fabric-server-launch.jar"])
    serverexit()

def ForgeMaker():
    os.system("clear")
    username = input("please enter your minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("touch whitelist.json")
    with open("whitelist.json") as file:
        content = file.read()
        whitelistchange = content.replace("[]", "")
        with open("whitelist.json", "w") as file:
            file.write(whitelistchange)
            whitelistdata = [
                        {
                            "uuid": formatteduuid,
                            "name": username,
                        }
                ]
    with open("whitelist.json", "w") as file:
        json.dump(whitelistdata, file, indent=2)
        os.system("clear")
        os.chdir(ServerPath)
        minecraftversion = input("enter the minecraft version, you cannot go down lower than 1.5.2: ")
        webbrowser.open(f"https://files.minecraftforge.net/net/minecraftforge/forge/index_{minecraftversion}.html")
        os.system("clear")
        os.chdir(servername)
        print("step 1: press installer button")
        print("step 2: wait for advertisement timer to finish")
        print("step 3: press continue to file")
        print("step 4: wait for the file to download")
        print("step 5: rename the downloaded file to 'forge.jar'")
        print("step 6: place file into your documents folder")
        print(dashedline)
        input("press enter to finish")
        os.system("clear")
        src = os.path.expanduser("~/Documents/forge.jar")
        dst = os.path.expanduser(f"~/.local/share/MinePort/Servers/{servername}/forge.jar")
        shutil.move(src, dst)        
        subprocess.run([JAVA_LOCATION, "-jar", "forge.jar", "--installServer"])
        os.system("clear")
        jar = glob.glob("*[0-9]*.jar")
        jarfile = jar[0] if jar else None
        unknownforgedirectory = glob.glob("libraries/net/minecraftforge/forge/*")[0]
        subprocess.run(f'{JAVA_LOCATION} -jar {jarfile} --onlyCheckJava && {JAVA_LOCATION} @user_jvm_args.txt @{unknownforgedirectory}/unix_args.txt "$@"', shell=True)
        os.system("clear")
        with open("eula.txt") as file:
            content = file.read()
        eulatrue = content.replace("eula=false", "eula=true")    
        with open ("eula.txt", "w") as file:
            file.write(eulatrue)
            root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("MinePort", "You have successfully installed a server! the server will now start locally.")
        root.update()
        subprocess.run("echo  >> forge.txt", shell=True)
        subprocess.run(f'{JAVA_LOCATION} -jar {jarfile} --onlyCheckJava && {JAVA_LOCATION} @user_jvm_args.txt @{unknownforgedirectory}/unix_args.txt "$@"', shell=True)
        serverexit()

def NeoForgeMaker():
    os.system("clear")
    username = input("please enter your minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("touch whitelist.json")
    with open("whitelist.json") as file:
        content = file.read()
        whitelistchange = content.replace("[]", "")
        with open("whitelist.json", "w") as file:
            file.write(whitelistchange)
            whitelistdata = [
                        {
                            "uuid": formatteduuid,
                            "name": username,
                        }
                ]
    with open("whitelist.json", "w") as file:
        json.dump(whitelistdata, file, indent=2)
        os.system("clear")
        webbrowser.open("https://neoforged.net/")
        os.system("clear")
        print("Step 1: enter the minecraft version, and the neoforge version, you cannot go down lower than 1.20.1 for minecraft version, then press 'Click Here to Download Installer'")
        print("Step 2: wait for file to download")
        print("Step 3: rename the downloaded file to 'neoforge.jar'")
        print("Step 4: place file into your documents folder")
        print(dashedline)
        input("press enter to finish")
        os.system("clear")
        src = os.path.expanduser("~/Documents/neoforge.jar")
        dst = os.path.expanduser(f"~/.local/share/MinePort/Servers/{servername}/neoforge.jar")
        shutil.move(src, dst)
        subprocess.run([JAVA_LOCATION, "-jar", "neoforge.jar", "--installServer"])
        os.system("clear")
        unknownneoforgedirectory = glob.glob(f"libraries/net/neoforged/neoforge/*")[0]
        subprocess.run(f'exec {JAVA_LOCATION} @user_jvm_args.txt @{unknownneoforgedirectory}/unix_args.txt "$@"', shell=True)
        os.system("clear")
        with open("eula.txt") as file:
            content = file.read()
        eulatrue = content.replace("eula=false", "eula=true")    
        with open ("eula.txt", "w") as file:
            file.write(eulatrue)
            root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("MinePort", "You have successfully installed a server! the server will now start locally.")
        root.update()
        subprocess.run("echo  >> neoforge.txt", shell=True)
        subprocess.run(f'exec {JAVA_LOCATION} @user_jvm_args.txt @{unknownneoforgedirectory}/unix_args.txt "$@"', shell=True)
        serverexit()

def PaperMaker():
    os.system("clear")
    username = input("please enter your minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("touch whitelist.json")
    with open("whitelist.json") as file:
        content = file.read()
        whitelistchange = content.replace("[]", "")
        with open("whitelist.json", "w") as file:
            file.write(whitelistchange)
            whitelistdata = [
                        {
                            "uuid": formatteduuid,
                            "name": username,
                        }
                ]
    with open("whitelist.json", "w") as file:
        json.dump(whitelistdata, file, indent=2)
        os.system("clear")
        minecraftversion = input("enter the minecraft version, you cannot go down lower than 1.8: ")
        webbrowser.open(f"https://fill-ui.papermc.io/projects/paper/version/{minecraftversion}")
        os.system("clear")
        print("Step 1: press the paper text button next to projects")
        print("Step 2: press the minecraft version under versions")
        print("Step 3: Press the download icon under bulids")
        print("Step 4: rename the downloaded file to 'paper.jar'")
        print("Step 4: move file into documents folder")
        print(dashedline)
        input("press enter to continue")
        os.system("clear")
        src = os.path.expanduser("~/Documents/paper.jar")
        dst = os.path.expanduser(f"~/.local/share/MinePort/Servers/{servername}/paper.jar")
        shutil.move(src, dst)
        subprocess.run([JAVA_LOCATION, "-jar", "paper.jar"])
        with open("eula.txt") as file:
                    content = file.read()
                    eulatrue = content.replace("eula=false", "eula=true")    
                    with open ("eula.txt", "w") as file:
                        file.write(eulatrue)
        os.system("clear")
        subprocess.run("echo  >> paper.txt", shell=True)
        subprocess.run([JAVA_LOCATION, "-jar", "paper.jar"])
        serverexit()
def launcherserverpublically():
                    os.system("clear")
                    servername = input("enter server name: ")
                    os.chdir(servername)
                    print("your server is online") 
                    print(dashedline)
                    if os.path.isfile("fabric-server-launch.jar"):
                        for term in terminals_that_exist_lol:
                            if shutil.which(term):
                                if term == "gnome-terminal":
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    subprocess.run([JAVA_LOCATION, "-jar", "fabric-server-launch.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                                else:
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    subprocess.run([JAVA_LOCATION, "-jar", "fabric-server-launch.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                    if os.path.isfile("forge.txt"):
                        for term in terminals_that_exist_lol:
                            if shutil.which(term):
                                if term == "gnome-terminal":
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    jar = glob.glob("*[0-9]*.jar")
                                    jarfile = jar[0] if jar else None
                                    unknownforgedirectory = glob.glob("libraries/net/minecraftforge/forge/*")[0]
                                    subprocess.run(f'{JAVA_LOCATION} -jar {jarfile} --onlyCheckJava && {JAVA_LOCATION} @user_jvm_args.txt @{unknownforgedirectory}/unix_args.txt "$@"', shell=True)
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                                else:
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    jar = glob.glob("*[0-9]*.jar")
                                    jarfile = jar[0] if jar else None
                                    unknownforgedirectory = glob.glob("libraries/net/minecraftforge/forge/*")[0]
                                    subprocess.run(f'{JAVA_LOCATION} -jar {jarfile} --onlyCheckJava && {JAVA_LOCATION} @user_jvm_args.txt @{unknownforgedirectory}/unix_args.txt "$@"', shell=True)
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()

                    if os.path.isfile("neoforge.txt"):
                        for term in terminals_that_exist_lol:
                            if shutil.which(term):
                                if term == "gnome-terminal":
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    unknownneoforgedirectory = glob.glob("libraries/net/neoforged/neoforge/*")[0]
                                    subprocess.run(f'exec {JAVA_LOCATION} @user_jvm_args.txt @{unknownneoforgedirectory}/unix_args.txt "$@"', shell=True)
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                                else:
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    unknownneoforgedirectory = glob.glob("libraries/net/neoforged/neoforge/*")[0]
                                    subprocess.run(f'exec {JAVA_LOCATION} @user_jvm_args.txt @{unknownneoforgedirectory}/unix_args.txt "$@"', shell=True)
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()

                    if os.path.isfile("paper.txt"):
                        for term in terminals_that_exist_lol:
                            if shutil.which(term):
                                if term == "gnome-terminal":
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    subprocess.run([JAVA_LOCATION, "-jar", "paper.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                                else:
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    subprocess.run([JAVA_LOCATION, "-jar", "paper.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()

                    for term in terminals_that_exist_lol:
                        if shutil.which(term):
                            if term == "gnome-terminal":
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername).strip()
                                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                            else:
                                    os.chdir(BASE_DIR)
                                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                                    os.chdir(ServerPath)
                                    os.chdir(servername)
                                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                                    os.chdir(BASE_DIR)
                                    
                                    serverexit()
                            break
def startserver():
    os.system("clear")
    print("  __  __ _            _____           _   ")
    print(" |  \/  (_)          |  __ \         | |  ")
    print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
    print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
    print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
    print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
    print("-------------------------------------------")
    print("would you like to start your MinePort Server: 'publically' or 'locally'")
    print("please answer with: 'public' or 'local'")
    print("-------------------------------------------")
    os.chdir(ServerPath)
    selection = input(":> ")
    if selection == "public":
        launcherserverpublically()
    if selection == "local":
            os.system("clear")
            servername = input("enter server name: ")
            os.chdir(servername)
            if os.path.isfile("fabric-server-launch.jar"):
                os.system("clear")
                print("Your Server Is online")
                print("type 'exit' to stop")
                print("share your playit ip to your friends :D")
                print("your server is online")
                subprocess.run([JAVA_LOCATION, "-jar", "fabric-server-launch.jar"])
                serverexit()
            if os.path.isfile("forge.txt"):
                os.system("clear")
                jar = glob.glob("*[0-9]*.jar")        
                jarfile = jar[0] if jar else None
                unknownforgedirectory = glob.glob("libraries/net/minecraftforge/forge/*")[0]
                print("Your Server Is online")
                print("type 'exit' to stop")
                print("share your playit ip to your friends :D")
                print("your server is online")
                subprocess.run(f'{JAVA_LOCATION} -jar {jarfile} --onlyCheckJava && {JAVA_LOCATION} @user_jvm_args.txt @{unknownforgedirectory}/unix_args.txt "$@"', shell=True)
                serverexit()
            if os.path.isfile("neoforge.txt"):
                os.system("clear")
                unknownneoforgedirectory = glob.glob("libraries/net/neoforged/neoforge/*")[0]
                print("Your Server Is online")
                print("type 'exit' to stop")
                print("share your playit ip to your friends :D")
                print("your server is online")
                subprocess.run(f'exec {JAVA_LOCATION} @user_jvm_args.txt @{unknownneoforgedirectory}/unix_args.txt "$@"', shell=True)
                serverexit()
            if os.path.isfile("paper.txt"):
                os.system("clear")
                print("Your Server Is online")
                print("type 'exit' to stop")
                print("share your playit ip to your friends :D")
                print("your server is online")
                subprocess.run([JAVA_LOCATION, "-jar", "paper.jar"])
                serverexit()
                


            print("Your Server Is online")
            print("type 'exit' to stop")
            print("share your playit ip to your friends :D")
            print("your server is online")
            subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
            serverexit()

def publicservermaking():
    os.system("clear")
    username = input("please enter YOUR minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("clear")
    minecraftversion = input("enter minecraft version: ")
    if minecraftversion == "1.2.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d8321edc9470e56b8ad5c67bbd16beba25843336/server.jar"
        pass
    if minecraftversion == "1.3.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/82563ce498bfc1fc8a2cb5bf236f7da86a390646/server.jar"
        pass
    if minecraftversion == "1.3.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3de2ae6c488135596e073a9589842800c9f53bfe/server.jar"
        pass
    if minecraftversion == "1.4.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5be700523a729bb78ef99206fb480a63dcd09825/server.jar"
        pass 
    if minecraftversion == "1.4.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4215dcadb706508bf9d6d64209a0080b9cee9e71/server.jar"
        pass
    if minecraftversion == "1.4.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c12fd88a8233d2c517dbc8196ba2ae855f4d36ea/server.jar"
        pass
    if minecraftversion == "1.4.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a0aeb5709af5f2c3058c1cf0dc6b110a7a61278c/server.jar"
        pass
    if minecraftversion == "1.4.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2f0ec8efddd2f2c674c77be9ddb370b727dec676/server.jar"
        pass
    if minecraftversion == "1.5.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d07c71ee2767dabb79fb32dad8162e1b854d5324/server.jar"
        pass
    if minecraftversion == "1.5.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f9ae3f651319151ce99a0bfad6b34fa16eb6775f/server.jar"
        pass
    if minecraftversion == "1.6.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/0252918a5f9d47e3c6eb1dfec02134d1374a89b4/server.jar"
        pass
    if minecraftversion == "1.6.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/01b6ea555c6978e6713e2a2dfd7fe19b1449ca54/server.jar"
        pass
    if minecraftversion == "1.6.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/050f93c1f3fe9e2052398f7bd6aca10c63d64a87/server.jar"
        pass
    if minecraftversion == "1.7.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3716cac82982e7c2eb09f83028b555e9ea606002/server.jar"
        pass
    if minecraftversion == "1.7.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/707857a7bc7bf54fe60d557cca71004c34aa07bb/server.jar"
        pass
    if minecraftversion == "1.7.4":    
        versionvariable = "https://piston-data.mojang.com/v1/objects/61220311cef80aecc4cd8afecd5f18ca6b9461ff/server.jar"
        pass
    if minecraftversion == "1.7.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e1d557b2e31ea881404e41b05ec15c810415e060/server.jar"
        pass
    if minecraftversion == "1.7.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e1d557b2e31ea881404e41b05ec15c810415e060/server.jar"
        pass
    if minecraftversion == "1.7.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a6ffc1624da980986c6cc12a1ddc79ab1b025c62/server.jar"
        pass
    if minecraftversion == "1.7.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c69ebfb84c2577661770371c4accdd5f87b8b21d/server.jar"
        pass
    if minecraftversion == "1.7.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4cec86a928ec171fdc0c6b40de2de102f21601b5/server.jar"
        pass
    if minecraftversion == "1.7.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/952438ac4e01b4d115c5fc38f891710c4941df29/server.jar"
        pass
    if minecraftversion == "1.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a028f00e678ee5c6aef0e29656dca091b5df11c7/server.jar"
        pass
    if minecraftversion == "1.8.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/68bfb524888f7c0ab939025e07e5de08843dac0f/server.jar"
        pass
    if minecraftversion == "1.8.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a37bdd5210137354ed1bfe3dac0a5b77fe08fe2e/server.jar"
        pass
    if minecraftversion == "1.8.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/163ba351cb86f6390450bb2a67fafeb92b6c0f2f/server.jar"
        pass
    if minecraftversion == "1.8.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/dd4b5eba1c79500390e0b0f45162fa70d38f8a3d/server.jar"
        pass
    if minecraftversion == "1.8.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/ea6dd23658b167dbc0877015d1072cac21ab6eee/server.jar"
        pass
    if minecraftversion == "1.8.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2bd44b53198f143fb278f8bec3a505dad0beacd2/server.jar"
        pass
    if minecraftversion == "1.8.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/35c59e16d1f3b751cd20b76b9b8a19045de363a9/server.jar"
        pass
    if minecraftversion == "1.8.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5fafba3f58c40dc51b5c3ca72a98f62dfdae1db7/server.jar"
        pass
    if minecraftversion == "1.8.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b58b2ceb36e01bcd8dbf49c8fb66c55a9f0676cd/server.jar"
        pass
    if minecraftversion == "1.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b4d449cf2918e0f3bd8aa18954b916a4d1880f0d/server.jar"
        pass
    if minecraftversion == "1.9.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b4d449cf2918e0f3bd8aa18954b916a4d1880f0d/server.jar"
        pass
    if minecraftversion == "1.9.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2b95cc7b136017e064c46d04a5825fe4cfa1be30/server.jar"
        pass
    if minecraftversion == "1.9.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8e897b6b6d784f745332644f4d104f7a6e737ccf/server.jar"
        pass
    if minecraftversion == "1.9.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/edbb7b1758af33d365bf835eb9d13de005b1e274/server.jar"
        pass
    if minecraftversion == "1.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a96617ffdf5dabbb718ab11a9a68e50545fc5bee/server.jar"
        pass
    if minecraftversion == "1.10.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/cb4c6f9f51a845b09a8861cdbe0eea3ff6996dee/server.jar"
        pass
    if minecraftversion == "1.10.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3d501b23df53c548254f5e3f66492d178a48db63/server.jar"
        pass
    if minecraftversion == "1.11":
        versionvariable = "https://piston-data.mojang.com/v1/objects/48820c84cb1ed502cb5b2fe23b8153d5e4fa61c0/server.jar"
        pass
    if minecraftversion == "1.11.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/1f97bd101e508d7b52b3d6a7879223b000b5eba0/server.jar"
        pass
    if minecraftversion == "1.11.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f00c294a1576e03fddcac777c3cf4c7d404c4ba4/server.jar"
        pass
    if minecraftversion == "1.12":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8494e844e911ea0d63878f64da9dcc21f53a3463/server.jar"
        pass
    if minecraftversion == "1.12.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/561c7b2d54bae80cc06b05d950633a9ac95da816/server.jar"
        pass
    if minecraftversion == "1.12.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/886945bfb2b978778c3a0288fd7fab09d315b25f/server.jar"
        pass
    if minecraftversion == "1.13":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d0caafb8438ebd206f99930cfaecfa6c9a13dca0/server.jar"
        pass
    if minecraftversion == "1.13.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/fe123682e9cb30031eae351764f653500b7396c9/server.jar"
        pass
    if minecraftversion == "1.13.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3737db93722a9e39eeada7c27e7aca28b144ffa7/server.jar"
        pass
    if minecraftversion == "1.14":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f1a0073671057f01aa843443fef34330281333ce/server.jar"
        pass
    if minecraftversion == "1.14.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/ed76d597a44c5266be2a7fcd77a8270f1f0bc118/server.jar"
        pass
    if minecraftversion == "1.14.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/808be3869e2ca6b62378f9f4b33c946621620019/server.jar"
        pass
    if minecraftversion == "1.14.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d0d0fe2b1dc6ab4c65554cb734270872b72dadd6/server.jar"
        pass
    if minecraftversion == "1.14.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3dc3d84a581f14691199cf6831b71ed1296a9fdf/server.jar"
        pass
    if minecraftversion == "1.15":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e9f105b3c5c7e85c7b445249a93362a22f62442d/server.jar"
        pass
    if minecraftversion == "1.15.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4d1826eebac84847c71a77f9349cc22afd0cf0a1/server.jar"
        pass
    if minecraftversion == "1.15.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/bb2b6b1aefcd70dfd1892149ac3a215f6c636b07/server.jar"
        pass
    if minecraftversion == "1.16":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a0d03225615ba897619220e256a266cb33a44b6b/server.jar"
        pass
    if minecraftversion == "1.16.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a412fd69db1f81db3f511c1463fd304675244077/server.jar"
        pass
    if minecraftversion == "1.16.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c5f6fb23c3876461d46ec380421e42b289789530/server.jar"
        pass
    if minecraftversion == "1.16.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f02f4473dbf152c23d7d484952121db0b36698cb/server.jar"
        pass
    if minecraftversion == "1.16.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/35139deedbd5182953cf1caa23835da59ca3d7cd/server.jar"
        pass
    if minecraftversion == "1.16.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/1b557e7b033b583cd9f66746b7a9ab1ec1673ced/server.jar"
        pass
    if minecraftversion == "1.17":
        versionvariable = "https://piston-data.mojang.com/v1/objects/0a269b5f2c5b93b1712d0f5dc43b6182b9ab254e/server.jar"
        pass
    if minecraftversion == "1.17.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a16d67e5807f57fc4e550299cf20226194497dc2/server.jar"
        pass
    if minecraftversion == "1.18":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3cf24a8694aca6267883b17d934efacc5e44440d/server.jar"
        pass
    if minecraftversion == "1.18.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/125e5adf40c659fd3bce3e66e67a16bb49ecc1b9/server.jar"
        pass
    if minecraftversion == "1.18.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c8f83c5655308435b3dcf03c06d9fe8740a77469/server.jar"
        pass
    if minecraftversion == "1.19":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e00c4052dac1d59a1188b2aa9d5a87113aaf1122/server.jar"
        pass
    if minecraftversion == "1.19.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8399e1211e95faa421c1507b322dbeae86d604df/server.jar"
        pass
    if minecraftversion == "1.19.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f69c284232d7c7580bd89a5a4931c3581eae1378/server.jar"
        pass
    if minecraftversion == "1.19.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c9df48efed58511cdd0213c56b9013a7b5c9ac1f/server.jar"
        pass
    if minecraftversion == "1.19.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8f3112a1049751cc472ec13e397eade5336ca7ae/server.jar"
        pass
    if minecraftversion == "1.20":
        versionvariable = "https://piston-data.mojang.com/v1/objects/15c777e2cfe0556eef19aab534b186c0c6f277e1/server.jar"
        pass
    if minecraftversion == "1.20.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/84194a2f286ef7c14ed7ce0090dba59902951553/server.jar"
        pass
    if minecraftversion == "1.20.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5b868151bd02b41319f54c8d4061b8cae84e665c/server.jar"
        pass
    if minecraftversion == "1.20.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4fb536bfd4a83d61cdbaf684b8d311e66e7d4c49/server.jar"
        pass
    if minecraftversion == "1.20.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8dd1a28015f51b1803213892b50b7b4fc76e594d/server.jar"
        pass
    if minecraftversion == "1.20.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/79493072f65e17243fd36a699c9a96b4381feb91/server.jar"
        pass
    if minecraftversion == "1.20.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/145ff0858209bcfc164859ba735d4199aafa1eea/server.jar"
        pass
    if minecraftversion == "1.21":
        versionvariable = "https://piston-data.mojang.com/v1/objects/450698d1863ab5180c25d7c804ef0fe6369dd1ba/server.jar"
        pass
    if minecraftversion == "1.21.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/59353fb40c36d304f2035d51e7d6e6baa98dc05c/server.jar"
        pass
    if minecraftversion == "1.21.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/7bf95409b0d9b5388bfea3704ec92012d273c14c/server.jar"
        pass
    if minecraftversion == "1.21.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/45810d238246d90e811d896f87b14695b7fb6839/server.jar"
        pass
    if minecraftversion == "1.21.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4707d00eb834b446575d89a61a11b5d548d8c001/server.jar"
        pass
    if minecraftversion == "1.21.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e6ec2f64e6080b9b5d9b471b291c33cc7f509733/server.jar"
        pass
    if minecraftversion == "1.21.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/6e64dcabba3c01a7271b4fa6bd898483b794c59b/server.jar"
        pass
    if minecraftversion == "1.21.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/05e4b48fbc01f0385adb74bcff9751d34552486c/server.jar"
        pass
    if minecraftversion == "1.21.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/6bce4ef400e4efaa63a13d5e6f6b500be969ef81/server.jar"
        pass
    if minecraftversion == "1.21.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/11e54c2081420a4d49db3007e66c80a22579ff2a/server.jar"
        pass
    if minecraftversion == "1.21.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/95495a7f485eedd84ce928cef5e223b757d2f764/server.jar"
        pass
    if minecraftversion == "1.21.11":
        versionvariable = "https://piston-data.mojang.com/v1/objects/64bb6d763bed0a9f1d632ec347938594144943ed/server.jar"
        pass
    if minecraftversion == "26.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3872a7f07a1a595e651aef8b058dfc2bb3772f46/server.jar"
        pass
    if minecraftversion == "26.1.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/49c8195703ad0ba4f0a4efbccfd85a4a8ca57431/server.jar"
        pass
    if minecraftversion == "26.1.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/97ccd4c0ed3f81bbb7bfacddd1090b0c56f9bc51/server.jar"
        pass
    if minecraftversion == "26.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/823e2250d24b3ddac457a60c92a6a941943fcd6a/server.jar"
        pass
    if minecraftversion == "26.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/33680f5f2ac32864d6d7cf5e56a705fdb3e05f4c/server.jar"
        pass
    if minecraftversion == "26.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/61082a6d523bb729ae1e775a0c3c74bdee576c27/server.jar"
        pass
    if minecraftversion == "26.4.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/20079a472e74225dc17f924ae69eb7710b372f58/server.jar"
        pass
    if Version(minecraftversion) > Version("26.2"):
        print("WARNING: This Minecraft Version defaultly enforces whitelisting, which means that your going to have to enter your minecraft username so we can automatically put you in the whitelist. when you first login into your minecraft server your going to have to whitelist your friends too with '/whitelist add <friendsname>' but first you need to have operator permissions, make sure you do 'op <myusername>' into the server console.")
        print(dashedline)
        print("(TIP): whitelist is something you disable or enable on a minecraft server, that creates a list of people that can join a minecraft server, if your not on the list you cannot join the server. cracked minecraft accounts will be blocked as of this")
        print(dashedline)
        input("press enter to continue")
        os.system("clear")
    if Version(minecraftversion) < Version("1.7.6"):
        pass
    else:
        os.system("touch whitelist.json")
        with open("whitelist.json") as file:
            content = file.read()
            whitelistchange = content.replace("[]", "")
            with open("whitelist.json", "w") as file:
                    file.write(whitelistchange)
            whitelistdata = [
                {
                    "uuid": formatteduuid,
                    "name": username,
                }
            ]
            with open("whitelist.json", "w") as file:
                json.dump(whitelistdata, file, indent=2)
    response = requests.get(versionvariable)
    with open ("server.jar", "wb") as file:
        file.write(response.content)
    if Version(minecraftversion) < Version("1.7.10"):
        print("  __  __ _            _____           _   ")
        print(" |  \/  (_)          |  __ \         | |  ")
        print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
        print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
        print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
        print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
        print("-------------------------------------------")
        print("Your Server Is online")
        print("type 'exit' to stop")
        print("share your IPv4 address to your friends at your house :D")
        print("-------------------------------------------")
        for term in terminals_that_exist_lol:
            if shutil.which(term):
                if term == "gnome-terminal":
                    os.chdir(BASE_DIR)
                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                    os.chdir(ServerPath)
                    os.chdir(servername)
                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                    serverexit()
                else:
                    os.chdir(BASE_DIR)
                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                    os.chdir(ServerPath)
                    os.chdir(servername)
                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                    serverexit()
    else:
        subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
        with open("eula.txt") as file:
            content = file.read()
        eulatrue = content.replace("eula=false", "eula=true")    
        with open ("eula.txt", "w") as file:
            file.write(eulatrue)
        os.system("clear")
        print("  __  __ _            _____           _   ")
        print(" |  \/  (_)          |  __ \         | |  ")
        print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
        print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
        print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
        print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
        print("-------------------------------------------")
        print("Your Server Is online")
        print("type 'exit' to stop")
        print("share your IPv4 address to your friends at your house :D")
        print("-------------------------------------------")
        for term in terminals_that_exist_lol:
            if shutil.which(term):
                if term == "gnome-terminal":
                    os.chdir(BASE_DIR)
                    subprocess.Popen([term, "--", "bash", "-c", PLAYIT_COMMAND])
                    os.chdir(ServerPath)
                    os.chdir(servername)
                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                    serverexit()
                else:
                    os.chdir(BASE_DIR)
                    subprocess.Popen([term, "-e", "bash", "-c", PLAYIT_COMMAND])
                    os.chdir(ServerPath)
                    os.chdir(servername)
                    subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
                    serverexit()


def servermaking():
    os.system("clear")
    print("making public server or local server?? (local means only the people on the same network as you can join, public means everyone with a certain ip can join)")
    print("type 'public' or 'local'")
    selection = input(":> ")
    if selection == "public":
        publicservermaking()
    if selection == "local":
        pass
    os.system("clear")
    username = input("please enter YOUR minecraft username: ")
    findmcuuid = MCUUID(name=username)
    formatteduuid = str(uuid.UUID(findmcuuid.uuid))
    os.system("clear")
    servername = input("enter server name: ")
    os.chdir(ServerPath)
    os.makedirs(servername)
    os.chdir(servername)
    os.system("clear")
    minecraftversion = input("enter minecraft version: ")
    if minecraftversion == "1.2.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d8321edc9470e56b8ad5c67bbd16beba25843336/server.jar"
        pass
    if minecraftversion == "1.3.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/82563ce498bfc1fc8a2cb5bf236f7da86a390646/server.jar"
        pass
    if minecraftversion == "1.3.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3de2ae6c488135596e073a9589842800c9f53bfe/server.jar"
        pass
    if minecraftversion == "1.4.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5be700523a729bb78ef99206fb480a63dcd09825/server.jar"
        pass 
    if minecraftversion == "1.4.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4215dcadb706508bf9d6d64209a0080b9cee9e71/server.jar"
        pass
    if minecraftversion == "1.4.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c12fd88a8233d2c517dbc8196ba2ae855f4d36ea/server.jar"
        pass
    if minecraftversion == "1.4.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a0aeb5709af5f2c3058c1cf0dc6b110a7a61278c/server.jar"
        pass
    if minecraftversion == "1.4.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2f0ec8efddd2f2c674c77be9ddb370b727dec676/server.jar"
        pass
    if minecraftversion == "1.5.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d07c71ee2767dabb79fb32dad8162e1b854d5324/server.jar"
        pass
    if minecraftversion == "1.5.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f9ae3f651319151ce99a0bfad6b34fa16eb6775f/server.jar"
        pass
    if minecraftversion == "1.6.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/0252918a5f9d47e3c6eb1dfec02134d1374a89b4/server.jar"
        pass
    if minecraftversion == "1.6.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/01b6ea555c6978e6713e2a2dfd7fe19b1449ca54/server.jar"
        pass
    if minecraftversion == "1.6.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/050f93c1f3fe9e2052398f7bd6aca10c63d64a87/server.jar"
        pass
    if minecraftversion == "1.7.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3716cac82982e7c2eb09f83028b555e9ea606002/server.jar"
        pass
    if minecraftversion == "1.7.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/707857a7bc7bf54fe60d557cca71004c34aa07bb/server.jar"
        pass
    if minecraftversion == "1.7.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/61220311cef80aecc4cd8afecd5f18ca6b9461ff/server.jar"
        pass
    if minecraftversion == "1.7.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e1d557b2e31ea881404e41b05ec15c810415e060/server.jar"
        pass
    if minecraftversion == "1.7.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e1d557b2e31ea881404e41b05ec15c810415e060/server.jar"
        pass
    if minecraftversion == "1.7.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a6ffc1624da980986c6cc12a1ddc79ab1b025c62/server.jar"
        pass
    if minecraftversion == "1.7.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c69ebfb84c2577661770371c4accdd5f87b8b21d/server.jar"
        pass
    if minecraftversion == "1.7.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4cec86a928ec171fdc0c6b40de2de102f21601b5/server.jar"
        pass
    if minecraftversion == "1.7.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/952438ac4e01b4d115c5fc38f891710c4941df29/server.jar"
        pass
    if minecraftversion == "1.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a028f00e678ee5c6aef0e29656dca091b5df11c7/server.jar"
        pass
    if minecraftversion == "1.8.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/68bfb524888f7c0ab939025e07e5de08843dac0f/server.jar"
        pass
    if minecraftversion == "1.8.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a37bdd5210137354ed1bfe3dac0a5b77fe08fe2e/server.jar"
        pass
    if minecraftversion == "1.8.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/163ba351cb86f6390450bb2a67fafeb92b6c0f2f/server.jar"
        pass
    if minecraftversion == "1.8.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/dd4b5eba1c79500390e0b0f45162fa70d38f8a3d/server.jar"
        pass
    if minecraftversion == "1.8.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/ea6dd23658b167dbc0877015d1072cac21ab6eee/server.jar"
        pass
    if minecraftversion == "1.8.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2bd44b53198f143fb278f8bec3a505dad0beacd2/server.jar"
        pass
    if minecraftversion == "1.8.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/35c59e16d1f3b751cd20b76b9b8a19045de363a9/server.jar"
        pass
    if minecraftversion == "1.8.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5fafba3f58c40dc51b5c3ca72a98f62dfdae1db7/server.jar"
        pass
    if minecraftversion == "1.8.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b58b2ceb36e01bcd8dbf49c8fb66c55a9f0676cd/server.jar"
        pass
    if minecraftversion == "1.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b4d449cf2918e0f3bd8aa18954b916a4d1880f0d/server.jar"
        pass
    if minecraftversion == "1.9.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/b4d449cf2918e0f3bd8aa18954b916a4d1880f0d/server.jar"
        pass
    if minecraftversion == "1.9.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/2b95cc7b136017e064c46d04a5825fe4cfa1be30/server.jar"
        pass
    if minecraftversion == "1.9.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8e897b6b6d784f745332644f4d104f7a6e737ccf/server.jar"
        pass
    if minecraftversion == "1.9.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/edbb7b1758af33d365bf835eb9d13de005b1e274/server.jar"
        pass
    if minecraftversion == "1.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a96617ffdf5dabbb718ab11a9a68e50545fc5bee/server.jar"
        pass
    if minecraftversion == "1.10.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/cb4c6f9f51a845b09a8861cdbe0eea3ff6996dee/server.jar"
        pass
    if minecraftversion == "1.10.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3d501b23df53c548254f5e3f66492d178a48db63/server.jar"
        pass
    if minecraftversion == "1.11":
        versionvariable = "https://piston-data.mojang.com/v1/objects/48820c84cb1ed502cb5b2fe23b8153d5e4fa61c0/server.jar"
        pass
    if minecraftversion == "1.11.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/1f97bd101e508d7b52b3d6a7879223b000b5eba0/server.jar"
        pass
    if minecraftversion == "1.11.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f00c294a1576e03fddcac777c3cf4c7d404c4ba4/server.jar"
        pass
    if minecraftversion == "1.12":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8494e844e911ea0d63878f64da9dcc21f53a3463/server.jar"
        pass
    if minecraftversion == "1.12.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/561c7b2d54bae80cc06b05d950633a9ac95da816/server.jar"
        pass
    if minecraftversion == "1.12.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/886945bfb2b978778c3a0288fd7fab09d315b25f/server.jar"
        pass
    if minecraftversion == "1.13":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d0caafb8438ebd206f99930cfaecfa6c9a13dca0/server.jar"
        pass
    if minecraftversion == "1.13.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/fe123682e9cb30031eae351764f653500b7396c9/server.jar"
        pass
    if minecraftversion == "1.13.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3737db93722a9e39eeada7c27e7aca28b144ffa7/server.jar"
        pass
    if minecraftversion == "1.14":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f1a0073671057f01aa843443fef34330281333ce/server.jar"
        pass
    if minecraftversion == "1.14.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/ed76d597a44c5266be2a7fcd77a8270f1f0bc118/server.jar"
        pass
    if minecraftversion == "1.14.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/808be3869e2ca6b62378f9f4b33c946621620019/server.jar"
        pass
    if minecraftversion == "1.14.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/d0d0fe2b1dc6ab4c65554cb734270872b72dadd6/server.jar"
        pass
    if minecraftversion == "1.14.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3dc3d84a581f14691199cf6831b71ed1296a9fdf/server.jar"
        pass
    if minecraftversion == "1.15":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e9f105b3c5c7e85c7b445249a93362a22f62442d/server.jar"
        pass
    if minecraftversion == "1.15.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4d1826eebac84847c71a77f9349cc22afd0cf0a1/server.jar"
        pass
    if minecraftversion == "1.15.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/bb2b6b1aefcd70dfd1892149ac3a215f6c636b07/server.jar"
        pass
    if minecraftversion == "1.16":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a0d03225615ba897619220e256a266cb33a44b6b/server.jar"
        pass
    if minecraftversion == "1.16.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a412fd69db1f81db3f511c1463fd304675244077/server.jar"
        pass
    if minecraftversion == "1.16.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c5f6fb23c3876461d46ec380421e42b289789530/server.jar"
        pass
    if minecraftversion == "1.16.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f02f4473dbf152c23d7d484952121db0b36698cb/server.jar"
        pass
    if minecraftversion == "1.16.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/35139deedbd5182953cf1caa23835da59ca3d7cd/server.jar"
        pass
    if minecraftversion == "1.16.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/1b557e7b033b583cd9f66746b7a9ab1ec1673ced/server.jar"
        pass
    if minecraftversion == "1.17":
        versionvariable = "https://piston-data.mojang.com/v1/objects/0a269b5f2c5b93b1712d0f5dc43b6182b9ab254e/server.jar"
        pass
    if minecraftversion == "1.17.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/a16d67e5807f57fc4e550299cf20226194497dc2/server.jar"
        pass
    if minecraftversion == "1.18":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3cf24a8694aca6267883b17d934efacc5e44440d/server.jar"
        pass
    if minecraftversion == "1.18.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/125e5adf40c659fd3bce3e66e67a16bb49ecc1b9/server.jar"
        pass
    if minecraftversion == "1.18.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c8f83c5655308435b3dcf03c06d9fe8740a77469/server.jar"
        pass
    if minecraftversion == "1.19":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e00c4052dac1d59a1188b2aa9d5a87113aaf1122/server.jar"
        pass
    if minecraftversion == "1.19.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8399e1211e95faa421c1507b322dbeae86d604df/server.jar"
        pass
    if minecraftversion == "1.19.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/f69c284232d7c7580bd89a5a4931c3581eae1378/server.jar"
        pass
    if minecraftversion == "1.19.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/c9df48efed58511cdd0213c56b9013a7b5c9ac1f/server.jar"
        pass
    if minecraftversion == "1.19.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8f3112a1049751cc472ec13e397eade5336ca7ae/server.jar"
        pass
    if minecraftversion == "1.20":
        versionvariable = "https://piston-data.mojang.com/v1/objects/15c777e2cfe0556eef19aab534b186c0c6f277e1/server.jar"
        pass
    if minecraftversion == "1.20.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/84194a2f286ef7c14ed7ce0090dba59902951553/server.jar"
        pass
    if minecraftversion == "1.20.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/5b868151bd02b41319f54c8d4061b8cae84e665c/server.jar"
        pass
    if minecraftversion == "1.20.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4fb536bfd4a83d61cdbaf684b8d311e66e7d4c49/server.jar"
        pass
    if minecraftversion == "1.20.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/8dd1a28015f51b1803213892b50b7b4fc76e594d/server.jar"
        pass
    if minecraftversion == "1.20.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/79493072f65e17243fd36a699c9a96b4381feb91/server.jar"
        pass
    if minecraftversion == "1.20.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/145ff0858209bcfc164859ba735d4199aafa1eea/server.jar"
        pass
    if minecraftversion == "1.21":
        versionvariable = "https://piston-data.mojang.com/v1/objects/450698d1863ab5180c25d7c804ef0fe6369dd1ba/server.jar"
        pass
    if minecraftversion == "1.21.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/59353fb40c36d304f2035d51e7d6e6baa98dc05c/server.jar"
        pass
    if minecraftversion == "1.21.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/7bf95409b0d9b5388bfea3704ec92012d273c14c/server.jar"
        pass
    if minecraftversion == "1.21.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/45810d238246d90e811d896f87b14695b7fb6839/server.jar"
        pass
    if minecraftversion == "1.21.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/4707d00eb834b446575d89a61a11b5d548d8c001/server.jar"
        pass
    if minecraftversion == "1.21.5":
        versionvariable = "https://piston-data.mojang.com/v1/objects/e6ec2f64e6080b9b5d9b471b291c33cc7f509733/server.jar"
        pass
    if minecraftversion == "1.21.6":
        versionvariable = "https://piston-data.mojang.com/v1/objects/6e64dcabba3c01a7271b4fa6bd898483b794c59b/server.jar"
        pass
    if minecraftversion == "1.21.7":
        versionvariable = "https://piston-data.mojang.com/v1/objects/05e4b48fbc01f0385adb74bcff9751d34552486c/server.jar"
        pass
    if minecraftversion == "1.21.8":
        versionvariable = "https://piston-data.mojang.com/v1/objects/6bce4ef400e4efaa63a13d5e6f6b500be969ef81/server.jar"
        pass
    if minecraftversion == "1.21.9":
        versionvariable = "https://piston-data.mojang.com/v1/objects/11e54c2081420a4d49db3007e66c80a22579ff2a/server.jar"
        pass
    if minecraftversion == "1.21.10":
        versionvariable = "https://piston-data.mojang.com/v1/objects/95495a7f485eedd84ce928cef5e223b757d2f764/server.jar"
        pass
    if minecraftversion == "1.21.11":
        versionvariable = "https://piston-data.mojang.com/v1/objects/64bb6d763bed0a9f1d632ec347938594144943ed/server.jar"
        pass
    if minecraftversion == "26.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/3872a7f07a1a595e651aef8b058dfc2bb3772f46/server.jar"
        pass
    if minecraftversion == "26.1.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/49c8195703ad0ba4f0a4efbccfd85a4a8ca57431/server.jar"
        pass
    if minecraftversion == "26.1.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/97ccd4c0ed3f81bbb7bfacddd1090b0c56f9bc51/server.jar"
        pass
    if minecraftversion == "26.2":
        versionvariable = "https://piston-data.mojang.com/v1/objects/823e2250d24b3ddac457a60c92a6a941943fcd6a/server.jar"
        pass
    if minecraftversion == "26.3":
        versionvariable = "https://piston-data.mojang.com/v1/objects/33680f5f2ac32864d6d7cf5e56a705fdb3e05f4c/server.jar"
        pass
    if minecraftversion == "26.4":
        versionvariable = "https://piston-data.mojang.com/v1/objects/61082a6d523bb729ae1e775a0c3c74bdee576c27/server.jar"
        pass
    if minecraftversion == "26.4.1":
        versionvariable = "https://piston-data.mojang.com/v1/objects/20079a472e74225dc17f924ae69eb7710b372f58/server.jar"
        pass
    if Version(minecraftversion) > Version("26.2"):
        os.system("clear")
        print("WARNING: This Minecraft Version defaultly enforces whitelisting, which means that when you first login into your minecraft server your going to have to whitelist your friends too with '/whitelist add <friendsname>' but first you need to have operator permissions, make sure you do 'op <myusername>' into the server console.")
        print(dashedline)
        print("(TIP): whitelist is something you disable or enable on a minecraft server, that creates a list of people that can join a minecraft server, if your not on the list you cannot join the server. cracked minecraft accounts will be blocked as of this")
        print(dashedline)
        input("press enter to continue")
        os.system("clear")
    if Version(minecraftversion) < Version("1.7.6"):
        pass
    else:
        os.system("touch whitelist.json")
        with open("whitelist.json") as file:
            content = file.read()
            whitelistchange = content.replace("[]", "")
            with open("whitelist.json", "w") as file:
                    file.write(whitelistchange)
            whitelistdata = [
                {
                    "uuid": formatteduuid,
                    "name": username,
                }
            ]
            with open("whitelist.json", "w") as file:
                json.dump(whitelistdata, file, indent=2)
    response = requests.get(versionvariable)
    with open ("server.jar", "wb") as file:
        file.write(response.content)
    
    if Version(minecraftversion) < Version("1.7.10"):
        print("  __  __ _            _____           _   ")
        print(" |  \/  (_)          |  __ \         | |  ")
        print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
        print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
        print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
        print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
        print("-------------------------------------------")
        print("Your Server Is online")
        print("type 'exit' to stop")
        print("share your IPv4 address to your friends at your house :D")
        subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
        print("-------------------------------------------")
        serverexit()
    else:
        subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
        with open("eula.txt") as file:
            content = file.read()
        eulatrue = content.replace("eula=false", "eula=true")    
        with open ("eula.txt", "w") as file:
            file.write(eulatrue)
        os.system("clear")
        print("  __  __ _            _____           _   ")
        print(" |  \/  (_)          |  __ \         | |  ")
        print(" | \  / |_ _ __   ___| |__) |__  _ __| |_ ")
        print(" | |\/| | | '_ \ / _ \  ___/ _ \| '__| __|")
        print(" | |  | | | | | |  __/ |  | (_) | |  | |_ ")
        print(" |_|  |_|_|_| |_|\___|_|   \___/|_|   \__|")
        print("-------------------------------------------")
        print("Your Server Is online")
        print("type 'exit' to stop")
        print("share your IPv4 address to your friends at your house :D")
        print("-------------------------------------------")
        subprocess.run([JAVA_LOCATION, "-jar", "server.jar"])
    serverexit()

def quit():
    SystemExit

def setup():
    os.system("clear")
    input("press enter to begin setup")
    os.system("clear")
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




def main():
    if JAVA_LOCATION.is_file():
        menu()
    else:
        setup()
if __name__ == "__main__":
    main()
## one thousand lines yayyyy