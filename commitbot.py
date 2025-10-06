"""
Add progressbar2 and also make the function more modular.
Add tkinter gui as well and add date time change options.
Add descriptions on commandline and package the entire thing
Lets see where we can take this.
P.S. Made by Devansh. 
"""
from time import sleep
import os

count=1

def update():
    if 'a.txt' in os.listdir():
        os.system('rename a.txt b.txt')  #Renames file
    elif 'b.txt' in os.listdir():
        os.system('rename b.txt a.txt')  #Renames file
    else:
        listdir=os.listdir()
        for list in listdir:
            if list != '.git':
                os.system('del '+ list)
        os.system('type nul > a.txt')


def pull(repo, url, branch="main"):
    if not os.path.exists(repo):
        os.system(f'git clone -b {branch} {url}')
    dirname = os.path.dirname(__file__)
    filename = os.path.join(dirname, repo)
    os.chdir(filename)

def push(branch="main"):
    global count
    os.system('git add . && git commit -m "commit ' + str(count) + '"')
    os.system(f'git push origin {branch}')
    count += 1

def main():
    repo = input("Enter Git Repository name: ")
    url = input("Enter Git Repository URL: ")
    branch = input("Enter Branch name (default: main): ") or "main"
    comm = int(input("Enter Number Of Commits To Perform: "))
    pull(repo, url, branch)
    for _ in range(comm):
        update()
        push(branch)

if __name__ == '__main__':
    main()