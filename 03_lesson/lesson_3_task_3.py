from address import Address
from mailing import Mailing

sender_address = Address(
    index="500600",
    city="Волгоград",
    street="Мира",
    house="1",
    flat="5"
)

recipient_address = Address(
    index="800300",
    city="Пермь",
    street="Пушкина",
    house="2",
    flat="1"
)

mailing = Mailing(
    to_address=recipient_address,
    from_address=sender_address,
    cost=12.00,
    track="123456"
)

print(f"Отправление {mailing.track} из {mailing.from_address.index}, "
      f"{mailing.from_address.city}, {mailing.from_address.street}, "
      f"{mailing.from_address.house} - {mailing.from_address.flat} "
      f"в {mailing.to_address.index}, {mailing.to_address.city}, "
      f"{mailing.to_address.street}, {mailing.to_address.house} -"
      f"{mailing.to_address.flat}. Стоимость {mailing.cost} рублей.")