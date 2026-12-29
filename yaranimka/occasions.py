"""Дни рождения участников и праздники сообщества."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Birthday:
    month: int
    day: int
    screen_name: str
    name: str

@dataclass(frozen=True)
class Holiday:
    month: int
    day: int
    title: str
    description: str
    image: str | None = None

    @property
    def image_path(self) -> Path | None:
        return Path(__file__).parent / self.image if self.image else None


# Даты без года повторяются ежегодно. Порядок сохранён по календарю.
BIRTHDAYS = (
    Birthday(1, 10, "lobastov", "Дмитрий Лобастов"),
    Birthday(1, 13, "rochnyakpumpum", "Дарья Резвова"),
    Birthday(1, 15, "ledrako", "Валерия Драко"),
    Birthday(1, 15, "sup345", "Александр Ершов"),
    Birthday(1, 20, "kucakucy", "Кот Котишка"),
    Birthday(1, 27, "dro_oid", "Евгений Лаугасон"),
    Birthday(1, 29, "id252679500", "Вита Киян"),
    Birthday(2, 4, "qwzs_dasha", "Даша Гуйван"),
    Birthday(2, 4, "id30392165", "Иван Шуляк"),
    Birthday(2, 8, "akimotonya", "Vlad Akimov"),
    Birthday(2, 9, "ddk1800", "Дмитрий Клюев"),
    Birthday(3, 7, "dont_lose_your_way_in_your_mind", "Люда Минакова"),
    Birthday(3, 10, "i_am_not_mateo", "Николай Травкин"),
    Birthday(3, 10, "karelean", "Иван Карелин"),
    Birthday(3, 12, "arikate", "Екатерина Овсянникова"),
    Birthday(3, 18, "vegase_nna", "Егор Пшонкин"),
    Birthday(3, 24, "koshka_koshka_koshka_koshka", "Кошка Кошка Кошка Кошка"),
    Birthday(3, 25, "imesun1", "Саша Имесан"),
    Birthday(3, 30, "havryk", "Radmila Havry"),
    Birthday(4, 9, "hurmanas", "Александр Борисов"),
    Birthday(4, 12, "warheit88", "Бьёрн Асгейр"),
    Birthday(4, 13, "somakun", "Андрей Богачёв"),
    Birthday(4, 20, "nghost_hp", "Никита Кленков"),
    Birthday(4, 21, "shadoustar", "Александр Волков"),
    Birthday(4, 22, "alexakinfiev", "Алекс Акинфиев"),
    Birthday(4, 24, "tr_toto", "Тома Григорьева"),
    Birthday(4, 26, "greyyar", "Сергей Спасский"),
    Birthday(5, 6, "mel__fox", "Melissa Sm"),
    Birthday(5, 20, "u0nlywish111", "Лиза Дергалева"),
    Birthday(5, 23, "archlalka", "Сергей Перовский"),
    Birthday(6, 9, "vse__90", "Володий Ефимычев"),
    Birthday(6, 11, "mirzacharlie", "Константин Яковлев"),
    Birthday(6, 17, "elfgk", "Глеб Колчунов"),
    Birthday(6, 17, "id160635751", "Аня Юдина"),
    Birthday(6, 19, "itsmesail", "Sail Impious"),
    Birthday(6, 30, "katerinartem", "Артём Катерин"),
    Birthday(7, 1, "ka_aoi", "Дария Соловьева"),
    Birthday(7, 17, "zhizhko_zh", "Женя Жижко"),
    Birthday(7, 24, "kideki", "Мария Балакина"),
    Birthday(7, 26, "amayako", "Юлия Витальевна"),
    Birthday(8, 12, "kurchishvili", "Нина Курчишвили"),
    Birthday(8, 15, "id26615648", "Михаил Борисов"),
    Birthday(9, 4, "mshtakan", "Константин Сосновкин"),
    Birthday(9, 4, "id262476646", "Анастасия Буглова"),
    Birthday(9, 12, "r_12_00", "Полина Ежкова"),
    Birthday(9, 15, "id173939291", "Надя Тхан"),
    Birthday(9, 16, "id466515151", "Коля Ткачев"),
    Birthday(9, 28, "elgreenka", "Любовь Максимовна"),
    Birthday(11, 2, "abldjad", "Анна Клюева"),
    Birthday(11, 15, "andrey_shipin", "Андрей Шипин"),
    Birthday(11, 16, "piskun1611", "Ольга Пискун"),
    Birthday(11, 21, "rocklink", "Александр Касаткин"),
    Birthday(11, 21, "id178461950", "Гуллинбурсти Острозубый"),
    Birthday(12, 3, "artem1stm", "Артём Чуркин"),
    Birthday(12, 8, "kayn1", "Александр Шалаев"),
    Birthday(12, 15, "id1056780702", "Александр Ноговицин"),
    Birthday(12, 25, "mangaovakado", "Алексей Денисенко"),
    Birthday(12, 27, "slim95", "Вячеслав Смирнов"),
    Birthday(12, 29, "hulk_krushit", "Александра Савичева"),
    Birthday(12, 30, "vikulovmax", "Максим Викулов"),
)

HOLIDAYS = (
    Holiday(1, 1, "Новый год", "Еще один совместный год позади, а впереди - больше возможностей провести время с друзьями! Пусть год принесёт радость, вдохновение и побольше годного аниме! 🌸"),
    Holiday(4, 11, "День анимешника", "Анимуем во всю и без остановки! Сегодня празднуем со всем РУ интернетом и поздравляем друг-друга за анимешность."),
    Holiday(4, 15, "День аниме", "Восхваляем наше хобби! Сегодня празднуем со всем англоязычным интернетом само существование аниме и поздравляем всех причастных или сочувствующих."),
    Holiday(10, 22, "День аниме в Японии", "Восхваляем наше хобби вместе с японским сегментом интернета! Праздник связан с выходом „Легенды о белой змее“ (Hakujaden) в 1958 году. Дата упоминается в материалах Японского патентного ведомства."),
    Holiday(11, 14, "День основания нашего аниме-клуба „yarАнимkа“", "Празднуем день рождения нашего клуба! Клуб основан в 2019 году. Без накамычей клуба никогда бы не было, поэтому аригатоха всем кто был, есть и будет с нами!\n\nЖизнь анимешная подружит нас с тобою, и эта дружба будет длиться долгие года (с)", "assets/club_foundation.jpg"),
    Holiday(12, 15, "День отаку", "Отакуем во всю и без остановки! Сегодня празднуем со всем интернетом и поздравляем своих задротов."),
)


def birthdays_on(day: date) -> list[Birthday]:
    return [person for person in BIRTHDAYS if (person.month, person.day) == (day.month, day.day)]


def holidays_on(day: date) -> list[Holiday]:
    return [holiday for holiday in HOLIDAYS if (holiday.month, holiday.day) == (day.month, day.day)]


def holiday_image(day: date) -> Path | None:
    return next((holiday.image_path for holiday in holidays_on(day) if holiday.image_path), None)


def greeting_image(day: date) -> Path | None:
    if birthdays_on(day):
        return Path(__file__).parent / "assets" / "birthday_greeting.jpg"
    return holiday_image(day)


def greeting_post(birthdays: list[Birthday], holidays: list[Holiday]) -> str:
    """Одно общее поздравление на все события сегодняшнего дня."""
    blocks = []
    if birthdays:
        names = ", ".join(
            f"{person.name} (@{person.screen_name})" for person in birthdays
        )
        birthday_head = (
            "🎂 Сегодня день рождения празднует наш накамыч:"
            if len(birthdays) == 1
            else "🎂 Сегодня день рождения празднует несколько накамычей:"
        )
        blocks.append(
            f"{birthday_head} {names}!\n"
            "Обязательно напишите поздравление с праздником и пожелайте самого лучшего "
            "и анимешного! 🌸"
        )
    if holidays:
        lines = [f"• {holiday.title} — {holiday.description}" for holiday in holidays]
        blocks.append("🎉 Сегодня также отмечаем:\n" + "\n".join(lines))
    return "\n\n".join(blocks)
