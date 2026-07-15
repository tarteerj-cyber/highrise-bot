from highrise import BaseBot, User

class MyBot(BaseBot):
    EMOTES = {
        "1": "emote-dancing",          
        "2": "dance-single-ladies",    
        "3": "dance-tiktok",           
        "4": "emote-wave",             
        "5": "emote-think",            
        "6": "emote-laughing"          
    }

    async def on_chat(self, user: User, message: str) -> None:
        clean_message = message.strip()

        if clean_message in self.EMOTES:
            emote_id = self.EMOTES[clean_message]
            try:
                await self.highrise.send_emote(emote_id, user.id)
            except Exception as e:
                print(f"Error: {e}")

        if clean_message.lower() in ["menu", "الرقصات", "help"]:
            await self.highrise.send_whisper(
                user.id, 
                "قائمة الرقصات بالأرقام:\n1: رقصة 1\n2: رقصة 2\n3: رقصة 3\nاكتب الرقم لتجربتها!"
            )
