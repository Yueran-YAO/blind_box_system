# import_data.py
import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blind_box_system.settings')
django.setup()

from user.models import Customer

CUSTOMERS_DATA = [
    # Common (1-12)
    (1, "Varsity Tommy", "The town's golden boy who loves to cook. Way too charming and optimistic, almost annoying.", "common", "customers/01.jpg"),
    (2, "Rich Girl Cher", "A spoiled and clueless socialite. Once paid $20 for a banana.", "common", "customers/02.jpg"),
    (3, "Husky Sota", "A writer working on a novel about space cowboys. Only drinks bubble tea with O% sugar.", "common", "customers/03.jpg"),
    (4, "Kid Kipper", "A cheeky kid who loves to prank the town folks. Loves taro boba.", "common", "customers/04.jpg"),
    (5, "Granny Hong", "A former actress who traded fame for a quiet life. Easily annoyed by the sounds of fun.", "common", "customers/05.jpg"),
    (6, "Piggy Sean", "A curious piglet who loves to explore the outdoors.", "common", "customers/06.jpg"),
    (7, "Bonnie & Clyde", "An odd couple. They like to argue about almost anything.", "common", "customers/07.jpg"),
    (8, "Bunny Chloe", "An introverted bunny who loves to read. Tommy's math tutor.", "common", "customers/08.jpg"),
    (9, "Girl Jessica", "A peppy kid who loves plants. Dislikes Kipper with a passion.", "common", "customers/09.jpg"),
    (10, "Housewife Anna", """A busy housewife who loves to shop. Considers herself a "cool mom"!""", "common", "customers/10.jpg"),
    (11, "Sheep Sue", "A secretary for the mayor's office. The town's gossip who loves juicy drama.", "common", "customers/11.jpg"),
    (12, "Grizzly Joe", "A bear who owns a construction business. Family built the town.", "common", "customers/12.jpg"),

    # Rare (13-18)
    (13, "Froggy Sam", "A fabulous frog who works part-time at the local market.", "rare", "customers/13.jpg"),
    (14, "Monkey Jeju", "A part-time salesman with questionable connections.", "rare", "customers/04.jpg"),
    (15, "Duck Bill", "A laid-back duck who loves to exercise and collects stickers.", "rare", "customers/15.jpg"),
    (16, "Fox Pippy", "A corporate worker who recently moved from Sydney.", "rare", "customers/16.jpg"),
    (17, "Moo Soon Park", "A sassy teacher who likes to give unsolicited fashion advice.", "rare", "customers/17.jpg"),
    (18, "Shiba Ken", "An optimistic shiba who's on a mission. What's the mission? No one knows.", "rare", "customers/18.jpg"),

    # Unique (19-22)
    (19, "Idol Jihyo", "A famous teen pop sensation who loves bubble tea.", "unique", "customers/19.jpg"),
    (20, "Mayor Teddy", "The town's inept mayor who is secretly a ranked #1 game streamer.", "unique", "customers/20.jpg"),
    (21, "Panda Bao", "A lazy and chubby panda with a boba addiction.", "unique", "customers/21.jpg"),
    (22, "Marco Polar", "A former banker who now runs a bakery in town. Grizzly Joe's childhood friend.", "unique", "customers/22.jpg"),

    # Chaotic (23-24)
    (23, "Miss Karen", "The town's meanie #1 who loves to complain and gives bad reviews.", "chaotic", "customers/23.jpg"),
    (24, "Boo Bagley", "The town's meanie #2 who is literally a plastic bag drifting through the wind.", "chaotic", "customers/24.jpg"),
]

# 先清空现有数据（谨慎！）
Customer.objects.all().delete()

for id, name, description, rarity, image_path in CUSTOMERS_DATA:
    Customer.objects.get_or_create(
        id=id,
        defaults={
            'name': name,
            'description': description,
            'rarity': rarity,
            'image': image_path,  # 包含图片路径
            'is_unlocked': False
        }
    )

print("数据导入完成！共导入", Customer.objects.count(), "个顾客")