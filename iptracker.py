import requests
from rich.console import Console
from rich.table import Table
from banner import show_banner

console = Console()
show_banner()

ip = input("\n[+] Enter IP Address (leave blank for your IP): ").strip()

url = f"http://ip-api.com/json/{ip}"
data = requests.get(url).json()

if data["status"] != "success":
    console.print("[bold red]Invalid IP or API Error[/bold red]")
    exit()

table = Table(title="IP Tracking Result")

table.add_column("Field", style="cyan")
table.add_column("Value", style="green")

info = {
    "IP": data["query"],
    "Country": data["country"],
    "Region": data["regionName"],
    "City": data["city"],
    "ZIP": data["zip"],
    "ISP": data["isp"],
    "Latitude": str(data["lat"]),
    "Longitude": str(data["lon"]),
    "Google Maps": f"https://maps.google.com/?q={data['lat']},{data['lon']}"
}

for k, v in info.items():
    table.add_row(k, v)

console.print(table)
