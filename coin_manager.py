
import json, argparse, os
COIN_LIST_FILE = "coin_list.json"

def load_coin_list():
    if not os.path.exists(COIN_LIST_FILE):
        with open(COIN_LIST_FILE, "w") as f:
            json.dump([], f)
    with open(COIN_LIST_FILE, "r") as f:
        return json.load(f)

def save_coin_list(coin_list):
    with open(COIN_LIST_FILE, "w") as f:
        json.dump(coin_list, f, indent=2)

def add_coin(coin):
    coin = coin.upper()
    coin_list = load_coin_list()
    if coin not in coin_list:
        coin_list.append(coin)
        save_coin_list(coin_list)
        print(f"{coin} eklendi.")
    else:
        print(f"{coin} zaten listede.")

def remove_coin(coin):
    coin = coin.upper()
    coin_list = load_coin_list()
    if coin in coin_list:
        coin_list.remove(coin)
        save_coin_list(coin_list)
        print(f"{coin} çıkarıldı.")
    else:
        print(f"{coin} listede yok.")

def list_coins():
    for coin in load_coin_list():
        print(f"- {coin}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("action", choices=["add","remove","list"])
    p.add_argument("coin", nargs="?")
    args = p.parse_args()
    if args.action == "add" and args.coin:
        add_coin(args.coin)
    elif args.action == "remove" and args.coin:
        remove_coin(args.coin)
    elif args.action == "list":
        list_coins()
    else:
        print("Kullanım: add/remove/list [COIN]")
