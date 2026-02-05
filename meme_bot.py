import discord
import requests
import json
import random

def get_meme():
    response = requests.get('https://api.imgflip.com/get_memes') ##пиздим мемы отсюда
    json_data = json.loads(response.text)
    if json_data['success']:
        memes = json_data['data']['memes']
        selected_meme = random.choice(memes) ##выбираем случайно, не забываем импорт random
        return selected_meme['url']
    else:
        return "Не удалось получить мем" 
    
class MyClient(discord.Client):
    async def on_ready(self):
      print(f'Logged on as {self.user}!')

    async def on_message(self, message):
      if message.author == self.user:
        return

      if message.content.startswith('$hello'):
        await message.channel.send('Hello World!')

      if message.content.startswith('$meme'):
        await message.channel.send(get_meme())
intents = discord.Intents.default()
intents.message_content = True 

client = MyClient(intents=intents)
client.run("Input your token instead this") ##ключ получаем через сайт дискорда ресет токен