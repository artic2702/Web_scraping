# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# import requests

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/120.0.0.0 Safari/537.36",
#     "Accept-Language": "en-IN,en;q=0.9"
# }
# url = 'https://www.flipkart.com/search?q=controller&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off'
# webpage = requests.get(url , headers=headers)

# print(webpage.status_code)

# soup = BeautifulSoup(webpage.text , 'lxml')
# big_box = soup.select_one("div" , class_="QSCKDh dLgFEE")

# main_blocks = big_box.find_all("div", class_="lvJbLV col-12-12")
# print(f"Main blocks found: {len(main_blocks)}")

# controller = big_box.find_all("div", class_="RGLWAk")
# print(f"Product cards found: {len(controller)}")

# names = []
# ratings = []

# for i in controller:
#     # if i.find("div" ,  class_="lWX0_T")://image try
#         tag = i.find("a", class_="pIpigb")
#         rating = i.find("div" , class_= "MKiFS6")
#         if tag:
#             names.append(tag["title"])
#         if rating:
#             ratings.append(rating.get_text(strip=True))

# print(f"Total products: {len(names)}")
# for n in names:
#     print(n)

# print(f"Total rating: {len(ratings)}")
# for n in ratings:
#     print(n)


#second try
# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
#     "Accept-Language": "en-IN,en;q=0.9"
# }

# url = "https://www.flipkart.com/search?q=controller&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off"
# response = requests.get(url, headers=headers)
# print(response.status_code)

# soup = BeautifulSoup(response.text, "lxml")

# controller = soup.select("div.RGLWAk")
# print(f"Product cards found: {len(controller)}")

# names = []
# ratings = []

# for i in controller:
#     name_tag = i.find("a", class_="pIpigb")
#     rating_tag = i.find("div", class_="MKiFS6")

#     if name_tag:
#         names.append(name_tag.get("title"))

#     if rating_tag:
#         ratings.append(rating_tag.get_text(strip=True))

# print(f"Total products: {len(names)}")
# print(f"Total ratings: {len(ratings)}")

#3rd try
# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# import requests

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/120.0.0.0 Safari/537.36",
#     "Accept-Language": "en-IN,en;q=0.9"
# }
# url = 'https://www.flipkart.com/search?q=controller&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off'
# webpage = requests.get(url , headers=headers)

# print(webpage.status_code)
# soup = BeautifulSoup(webpage.text, "lxml")

# big_box = soup.select_one("div.QSCKDh.dLgFEE")

# controller = big_box.find_all("div", class_="RGLWAk")
# print(f"Product cards found: {len(controller)}")

# names = []
# ratings = []

# for i in controller:
#     tag = i.find("a", class_="pIpigb")   # ✅ stable check
#     rating_tag = i.find("div", class_="MKiFS6")

#     if not tag:
#         continue   # skip invalid cards

#     names.append(tag.get("title"))

#     ratings.append(
#         rating_tag.get_text(strip=True) if rating_tag else None
#     )

# print(f"Total products: {len(names)}")
# print(f"Total ratings: {len(ratings)}")

#4th try
# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
#     "Accept-Language": "en-IN,en;q=0.9"
# }

# url = "https://www.flipkart.com/search?q=controller"
# res = requests.get(url, headers=headers)
# print(res.status_code)

# soup = BeautifulSoup(res.text, "lxml")

# controller = soup.select("a.pIpigb")
# print(f"Products found: {len(controller)}")

# data = []

# for tag in controller:
#     name = tag.get("title")

#     # find rating near the product name
#     product_block = tag.find_parent("div")
#     rating_tag = product_block.find("div", class_="MKiFS6") if product_block else None

#     rating = rating_tag.get_text(strip=True) if rating_tag else None

#     data.append({
#         "name": name,
#         "rating": rating
#     })

# df = pd.DataFrame(data)
# df.drop_duplicates(subset="name", inplace=True)

# print(df)

#5th try 
# import requests
# from bs4 import BeautifulSoup
# import pandas as pd
# import time, random
# import os


# def get_headers():
#     return {
#         "User-Agent": random.choice([
#             "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",

#             "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",

#             "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
#         ]),
#         "Accept-Language": "en-IN,en;q=0.9",
#         "Referer": "https://www.flipkart.com/",
#         "Connection": "keep-alive"
#     }


# # def fetch(url, headers, retries=2):
# #     for attempt in range(retries):
# #         response = requests.get(url, headers=headers)
# #         if response.status_code == 200:
# #             return response
# #         time.sleep(random.uniform(3, 5))
# #     return response

# session = requests.Session()
# session.headers.update(get_headers())

# data = []

# for page in range(11, 26):
#     url = f"https://www.flipkart.com/search?q=controller&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page}"

#     session.headers.update(get_headers())
#     try:
#         response = session.get(url, timeout=15)
#     except requests.exceptions.RequestException as e:
#         print("Request failed:", e)
#         break

#     print(f"Page {page} -> Status {response.status_code}")

#     if response.status_code != 200:
#         print("Blocked by Flipkart. Stopping pagination.")
#         break

#     soup = BeautifulSoup(response.text, "lxml")

#     cards = soup.find_all("div", class_="RGLWAk")
#     print(f"  Products found: {len(cards)}")

#     if not cards:
#         break

#     for card in cards:
#         name_tag = card.find("a", class_="pIpigb")
#         name = name_tag.get("title") if name_tag else None

#         rating_tag = card.find("div", class_="MKiFS6")
#         rating = rating_tag.get_text(strip=True) if rating_tag else None

#         price_tag = card.find("div", class_="hZ3P6w")
#         price = (price_tag.get_text(strip=True).replace("₹", "").replace(",", "")if price_tag else None )

#         percent_off_tag = card.find("div", class_="HQe8jr")
#         percent_off = (percent_off_tag.get_text(strip=True).replace("off", "").strip()if percent_off_tag else None)

#         if name:
#             data.append({
#                 "name": name,
#                 "rating": rating,
#                 "price": price,
#                 "percent_off": percent_off
#             })

#     time.sleep(random.uniform(8, 15))


# df = pd.DataFrame(data)

# df.drop_duplicates(subset="name", inplace=True)
# print(f"\nTotal unique products: {len(df)}")
# df.to_csv("flipkart_controllers5.csv", index=False, encoding="utf-8-sig")

# df_new = pd.DataFrame(data)

# file_name = "flipkart_controllers.csv"

# # Load old data if file exists
# if os.path.exists(file_name):
#     df_old = pd.read_csv(file_name)
#     final_df = pd.concat([df_old, df_new], ignore_index=True)
# else:
#     final_df = df_new

# # Remove duplicates across old + new
# final_df.drop_duplicates(subset="name", inplace=True)

# print(f"\nTotal unique products: {len(final_df)}")

# final_df.to_csv(file_name, index=False, encoding="utf-8-sig")


import pandas as pd

file_10 = "flipkart_controllers10.csv"
file_11 = "flipkart_controllers11.csv"
final_file = "flipkart_controllers.csv"

df_10 = pd.read_csv(file_10)
df_11 = pd.read_csv(file_11)

final_df = pd.concat([df_10, df_11], ignore_index=True)

final_df.drop_duplicates(subset="name", inplace=True)

final_df.to_csv(final_file, index=False, encoding="utf-8-sig")

print(f"Final total products: {len(final_df)}")
print("Saved as", final_file)
