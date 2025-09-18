# pip install sr and setup tools etc  
import speech_recognition as sr   #to avoid using speech recognition full name.
import webbrowser
import pyttsx3      #for text to speech
import requests
import json
import google.generativeai as genai

newsapi= "b7e337503dcf425f89ad77e45df19a96"
ttsx=pyttsx3.init()

music={
         "yellow": "https://youtu.be/yKNxeF4KMsY?feature=shared",
         "Fix You": "https://open.spotify.com/track/7LVHVU3tWfcxj5aiPFEW4Q",
         "dance monkey": "https://open.spotify.com/track/2XU0oxnq2qxCpomAAuJY8K", 
         "Alvida ": "https://open.spotify.com/track/7EjatvVN2Y2GjpvKSyWJR4",       
         "Laapata ": "https://open.spotify.com/track/7yeX47tbVWhdlUUFUwFBmu"       
}


def speak(text):
    ttsx.say(text)
    ttsx.runAndWait()

def aiProcess(command):
    # Your Gemini API key here
    genai.configure(api_key="AIzaSyBp2EeVv-GtLehGHz___xiJoyYdcYUWD4A")

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")  # You can also use "gemini-1.5-pro"
        response = model.generate_content(f"Answer in no more than 20 words: {command}")
        raw_response = response.text
        trimmed_response = ' '.join(raw_response.split()[:20])
          
          


        return trimmed_response

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn't get a response from Gemini."

def processcommand(c):
     if(c.lower()=="open google"):
          webbrowser.open("https://www.google.com/")
     elif(c.lower()=="open linkedin"):
          webbrowser.open("https://in.linkedin.com/")
     elif(c.lower()=="open instagram"):
          webbrowser.open("https://www.instagram.com/")
     elif(c.lower()=="open youtube"):
          webbrowser.open("https://www.youtube.com/")
     elif(c.lower()=="open spotify"):
          webbrowser.open("https://open.spotify.com/")
     elif c.lower().startswith("play"):
          song = c.lower().replace("play", "").strip()
          song_link = music.get(song)
          if(song_link):
                webbrowser.open(song_link) 
          else:
                speak ("Sorry, I couldn't find that song.")
     elif("news" in c):
          url=f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
          response=requests.get(url)  #requests api for response
          if(response.status_code==200):
               data=response.json()  #parse json data
               speak("Top Headlines from america are... ")
               articles= data.get("articles", [])
               if not articles:
                    speak("Sorry, I couldn't fetch the news right now.")
               for index,article in enumerate (articles[:2], 1):
                    title = article.get("title", "No title available")
                    speak(f"Number {index}: News is {title}")

                   # speak(f"Number {index}: News is {article['title']}")

     else:
          #OpenAI Intergration  
          output=aiProcess(c)
          speak(output)


if __name__ =="__main__":
        speak("Initializing Alexa... ")
        #listen for the wake word.
        # obtain audio from the microphone
        while True:
            r = sr.Recognizer()
            # recognize speech using Sphinx
            print("Recognizing...")
            try:
                with sr.Microphone() as source:
                    print("Waiting for you to speak...")
                    audio = r.listen(source, timeout=2, phrase_time_limit=1)
                word=r.recognize_google(audio)
                print(f"Jarvis thinks you said : {word}")
                if(word.lower()=="alexa"):
                    speak("hello pal")
                    #listening to command 
                    with sr.Microphone() as source:
                         print("Alexa Active...")
                         audio = r.listen(source, timeout=7, phrase_time_limit=3)
                         command=r.recognize_google(audio)
                         print(command)
                         processcommand(command)
            except sr.WaitTimeoutError:
                print("You took too long to start speaking!")
            except sr.UnknownValueError:
                print("I could'nt understand your audio")
            except sr.RequestError as e:
                print("Jarvis error; {0}".format(e))
 
