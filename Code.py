#9am -5pm
#Water-water.mp3(3.5 lit) - Drank - log
#Eye - eye.mp3(every30 min.) - Done - log
#Excercise -excercise.mp3(1 hr) - Full -log

# Rules = using pygame module of python to play audio 


from pygame import mixer
from datetime import datetime
from time import time

def musiconloop(file, stopper):
    mixer.init()
    mixer.music.load(file)
    mixer.music.play()
    while True:
        a = input()
        if a == stopper:
            mixer.music.stop()
            break
def log_now(msg):
    with open("mylog.txt","a") as f:
        f.write(f"{msg} {datetime.now()}\n")

if  __name__ == '__main__':
    #musiconloop("water.mp3.wav","Stop")
    init_water = time()
    init_eyes = time()
    init_exercise = time()
    watersecs =5
    exsecs = 10
    eyessecs = 20
    
    
    while True:
        if time() - init_water > watersecs:
            print("Water Drinking time . Enter 'Drank' to stap the alarm.")
            musiconloop('water.mp3.',"Drank")
            init_water = time()
            log_now("Drank water at")
            
        if time() - init_exercise > exsecs:
                    print("Physical Excercise time . Enter 'Full' to stap the alarm.")
                    musiconloop('excercise.mp3',"Full")
                    init_exercise = time()
                    log_now("Physical Excercise at")
        
        if time() - init_eyes > eyessecs:
                    print("Eye Excersice time . Enter 'Done' to stap the alarm.")
                    musiconloop('eye.mp3',"Done")
                    init_eyes = time()
                    log_now("Eye Relaxed at")