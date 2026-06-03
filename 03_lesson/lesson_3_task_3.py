from mailing import Mailing
from address import Address

from_address = 100200, "Волгоград", "Мира", 7, 8
to_address = 800600, "Тамбов", "Победы", 2, 3
track = "123456"
cost = "120"

mailing = Mailing(to_address, from_address, cost, track)
print(mailing)