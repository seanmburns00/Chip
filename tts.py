
#? This script sends TTS request to Uberduck and plays TTS to discord voice channel

# imports
import requests
import discord
import tempfile
import nacl
import os
import aiohttp

import pyttsx3 # pip install pyttsx3 # pip install pypiwin32
from gtts import gTTS #pip install gTTS

from discord import FFmpegOpusAudio
from dotenv import load_dotenv

# load env file for tokens
load_dotenv("Tokens.env")

# Your Uberduck API key and API secret.
# Create one at https://app.uberduck.ai/account/manage (currently need paid tier :/ )
API_KEY = os.environ['API_KEY']
API_SECRET = os.environ['API_SECRET']
API_ROOT = "https://api.uberduck.ai"

ffmpeg_exe = r"ffmpeg\bin\ffmpeg.exe"

#gTTS
async def play_gtts(ctx, text, pace=1):
    
    # show bot is typing while tts generates
    async with ctx.typing():
        # get TTS 
        response = gTTS(text, tld='com.au', slow=True)
        
        # Save TTS to file
        file_path = "audio_files/voice_message/message.mp3"
        response.save(file_path)

        # Play audio file in the voice channel
        audio_source = discord.FFmpegPCMAudio(file_path)
        ctx.guild.voice_client.play(audio_source, after=None)

# pyttsx3
async def play_pyttsx(ctx, text, pace=150):
    # show bot is typing while tts generates
    async with ctx.typing():
        # Initialize the Pyttsx3 engine
        engine = pyttsx3.init()

        file_path = "pyttsx3.mp3"
        engine.setProperty('rate', pace)
        engine.setProperty('volume', 2.0)

        #leave commented out
        voices = engine.getProperty('voices')
        #print (voices)
        engine.setProperty('voice', voices[2].id) # 0 , 1, 2

        engine.save_to_file(text, 'pyttsx3.mp3')
        engine.runAndWait()

        # Play audio file in the voice channel
        audio_source = discord.FFmpegPCMAudio(file_path)
        ctx.guild.voice_client.play(audio_source, after=None)


#uberduck
async def play_tts(ctx, text, pace=1):

    # show bot is typing while tts generates
    async with ctx.typing():

        url = f"{API_ROOT}/speak-synchronous"
        auth=aiohttp.BasicAuth(API_KEY, API_SECRET) #! currently not working get basic AUTH from Uberduck api documentation

        # set uberduck args
        payload = {"voice": "claptrap", "pace": pace, "speech": text} #todo make pace changeable
        headers = {
            "accept": "application/json",
            "uberduck-id": "anonymous",
            "content-type": "application/json",
            #"authorizaton": f"{auth}", #! (not working, found basic auth on uberduck api documentation and used below.)
            "authorization": os.environ['UBERDUCK'],
        }

        # get TTS 
        response = requests.post(url, json=payload, headers=headers)

    # create temp .wav file
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as audio:
        # show bot is typing while tts generates
        async with ctx.typing():
            # write data to file
            audio.write(response.content)
            audio.flush()
            audio.seek(0)

            # if you get an error saying ffmpeg isn't defined, please go back to startup and install ffmpeg
            prepared_audio = discord.FFmpegOpusAudio(audio.name, executable=ffmpeg_exe)

        # play audio file in discord voice channel
        ctx.guild.voice_client.play(prepared_audio, after=None)

        #close temp file
        audio.close