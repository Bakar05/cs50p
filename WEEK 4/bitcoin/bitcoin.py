import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    url = "https://rest.coincap.io/v3/assets/bitcoin"
    headers = {
        "Authorization": "Bearer 68451a527061be3d0f546134df5361b52d5901563cc1b68d397ae28f2a1c249e"
    }

    response = requests.get(url, headers=headers)

    data = response.json()
    bitcoin_price = float(data["data"]["priceUsd"])
    total = bitcoin_price * n
    print(f"${total:,.4f}")

except requests.RequestException:
    sys.exit("Error fetching Bitcoin price.")
