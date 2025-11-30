#'''
#1
#rom playsound import playsound 
#playsound(r'C:\Users\pc123\OneDrive\Desktop\sound2\V_Pr5BP08Ug.wav')

#'''


#2
from gtts import gTTS
from playsound import playsound
mytext = 'Hello Mostafa Anwar'

myjob = gTTS(text=mytext)

myjob.save('Welcome.mp3')

playsound('Welcome.mp3')




#3
from cgitb import text
import pyttsx3
engine = pyttsx3.init()

text = 'Mostafa Anawar'
                   
engine.say(text)
engine.runAndWait()


#4
import winsound
winsound.Beep(372,2000)






