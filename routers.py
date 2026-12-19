from aiogram import Router, types
from aiogram.filters import Command, CommandObject

import asyncio

router = Router(name="commands_args")


@router.message(Command("set_timer"))
async def cmd_set_timer(
        message: types.Message,
        command: CommandObject
) -> None:

    if command.args is None:
        await message.answer("Ошибка: не переданы аргументы")
        return
    try:
        delay_time, text_to_send = command.args.split(" ", maxsplit=1)
    except ValueError:
        await message.answer(
            "Ошибка: неправильный формат команды. \n"
            "Правильный формат: /set_timer ВРЕМЯ ТЕКСТ \n"
            "Например: /set_timer 5m таймер на пять минут"
        )
        return
    await message.answer(
        "Таймер добавлен! \n"
        f"Время: {delay_time} \n"
        f"Текст: {text_to_send}"
    )