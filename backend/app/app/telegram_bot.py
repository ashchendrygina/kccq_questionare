"""
Telegram бот, взаимодействующий с пациентами.
"""
import logging
from telegram import Update
from telegram.ext import (
    filters,
    MessageHandler,
    ApplicationBuilder,
    ContextTypes,
    CommandHandler,
)

from app import crud
from app.db.session import SessionLocal
from app.crud.crud_patient import InviteCodeInvalid, AlreadyAuthenticated
from app.core.celery_app import celery_app
from app.core.config import settings
from app.models.patient import PatientLanguage

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Ответ на запуск бота.
    """
    if update.effective_chat is None:
        return
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Добрый день! Пожалуйста, отправьте код приглашения.",
    )


async def not_found(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Ответ на неизвестную команду.
    """
    if update.effective_user is None or update.effective_chat is None:
        return
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text="Команда не найдена"
    )


async def auth(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Ответ на код приглашения.
    """
    if update.effective_user is None or update.effective_chat is None:
        return
    user_id = update.effective_user.id
    if update.message is None or update.message.text is None:
        return
    db = SessionLocal()
    try:
        patient = crud.patient.use_invite_code(
            db=db,
            telegram_id=str(user_id),
            invite_code=update.message.text,
        )
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="Вы успешно вошли в систему."
            if patient.language == PatientLanguage.RU
            else "You are logged in.",
        )
        patient = crud.patient.generate_access_token(db=db, id=patient.id)
        if patient is not None:
            celery_app.send_task(
                "app.worker.send_survey_in_telegram",
                args=[
                    patient.telegram_id,
                    patient.survey_access_code,
                    patient.language.value,
                ],
            )
        else:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text="Не удалось сгенерировать код доступа к анкете",
            )
    except InviteCodeInvalid:
        await context.bot.send_message(
            chat_id=update.effective_chat.id, text="Неверный код приглашения"
        )
    except AlreadyAuthenticated:
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="Вы уже авторизованы, ожидайте анкету",
        )


if __name__ == "__main__":
    application = ApplicationBuilder().token(settings.TELEGRAM_BOT_TOKEN).build()

    start_handler = CommandHandler("start", start)

    # Обработка сообщений длиной в 6 цифр: код приглашения
    auth_handler = MessageHandler(filters.Regex(r"^\d{6}$"), auth)

    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), not_found)

    application.add_handler(start_handler)
    application.add_handler(auth_handler)
    application.add_handler(echo_handler)

    application.run_polling()
