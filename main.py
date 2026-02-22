from pyscript import document, window
import time, random

def checkEligible(): # checks the username and password fields
    username = document.getElementById("username").value
    password = document.getElementById("password").value

    if username == '': # if there is no username or password it will give an error
        result = f"ⓘ Please fill out all fields"
        document.getElementById("signup").innerText = 'Sign Up'

    elif password == '':
        result = f"ⓘ Please fill out all fields"
        document.getElementById("signup").innerText = 'Sign Up'

    else: # if both username and password fields are filled it will show a welcome text
        result = f"Welcome, {username}!"
    
    document.getElementById("result").innerHTML = result

def checkTeam():
    grade = document.getElementById("grade").value # it checks what section the user inputted then it will use the sections dictionary to find the team
    section = document.getElementById("section").value
    rubyDictionary = {"7": 'Red', "8": 'Yellow', "9": 'Green', "10": 'Blue'}
    emeraldDictionary = {"7": 'Yellow', "8": 'Green', "9": 'Blue', "10": 'Red'}
    sapphireDictionary = {"7": 'Green', "8": 'Blue', "9": 'Red', "10": 'Yellow'}
    topazDictionary = {"7": 'Blue', "8": 'Red', "9": 'Yellow', "10": 'Green'}
    result = document.getElementById("team")
    
    match section:
        case 'R':
            teamcolor = rubyDictionary.get(grade)
        case 'E':
            teamcolor = emeraldDictionary.get(grade)
        case 'S':
            teamcolor = sapphireDictionary.get(grade)
        case 'T':
            teamcolor = topazDictionary.get(grade)

    result.innerText = f"Your team color is {teamcolor}!"
# checks if user responded with yes on both questions
    registered = document.querySelector('input[name="registered"]:checked').value
    medical = document.querySelector('input[name="medical"]:checked').value
# if not checked it will not print the team
    if medical != "yes":
        result.innerText = "Please secure medical clearance"
        print('no meds')

    if registered != "yes":
        result.innerText = "Please complete the online registration"
        print('no regis')
# when button is pressed it will show a list of names
def showPlayers():
    document.getElementById("listContainer").style = "opacity: 100%;"
    players = document.getElementById("players")
    players.innerText = '''1. Nathan Abaca
2. Thea Alavado
3. Maiah Arenal
4. Anxela Aventajado
5. Gab Buhain
6. Joo Carpio
7. Athena Cruz
8. Caiomey Cenon
9. Nikolo De Leon
10. Chelsea De Peralta
11. Jercey Del Barrio
12. Sittie Dida-Agun
13. Jarett Dumlao
14. Jakob Estapia
15. Chloe Galope
16. Uriel Galura
17. Aaron Guevarra
18. Gelo Gurango
19. Ezra Lazo
20. Jacob Liwag
21. Trisha Magpantay
22. Kaila Moyaen
23. Xander Panuncialman
24. Samantha Prowel
25. Pio Ramos
26. Katelyn Sannino
27. Andrei Tecson
28. Hans Ulit'''

window.checkEligible = checkEligible
window.checkTeam = checkTeam
window.showPlayers = showPlayers