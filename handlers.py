import asyncio

from aiogram import types, F, Router
from aiogram.enums import ParseMode
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from bot import bot
from config import CHANEL_LINK, VPN_LINK, ADMIN_IDS

router = Router()


@router.chat_join_request()
async def handle_join_request(join_request: types.ChatJoinRequest) -> None:
    user = join_request.from_user

    await bot.send_message(
        chat_id=user.id,
        text='''
Приветствуем!



Отправьте сюда скриншот c 77.

После этого в течении минуты бот выдаст дальнейшую инструкцию.        
        '''
    )


@router.message(F.photo)
async def handle_photo(message: types.Message):
    await asyncio.sleep(15)
    try:
        text = f'''
💚 УСЛОВИЯ ВЫПОЛНЕНЫ, ЗАБИРАЙ СВОЙ ПРИЗ! Информация в <a href="{CHANEL_LINK}">крайнем посте</a>        
        '''
        await message.answer(text, parse_mode=ParseMode.HTML)
        for admin in ADMIN_IDS:
            try:
                await message.forward(admin)
            except:
                pass
    except:
        pass
    try:
        text = f'''
❤️ БОНУСОМ ОТДАЕМ ПОЛНОСТЬЮ БЕСПЛАТНЫЙ И НАДЕЖНЫЙ VPN! Обходит все блокировки, и даже там где глушат интернет! Просто подключайся и пользуйся  
                '''
        button = InlineKeyboardButton(text='ПОЛУЧИТЬ БЕСПЛАТНЫЙ VPN', url=VPN_LINK)
        kb = InlineKeyboardMarkup(inline_keyboard=[[button]])
        await message.answer(text, parse_mode=ParseMode.HTML, reply_markup=kb)
    except:
        pass


@router.message(F.text)
async def handle_text(message: types.Message):
    for admin in ADMIN_IDS:
        try:
            await message.forward(admin)
        except:
            pass
