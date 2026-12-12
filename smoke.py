import json
from urllib.request import Request, urlopen

car = dict(Make="Chrysler", Type="C300", Year=2018, Origin="Saudi",
           Color="Black", Options="Full", Engine_Size=5.7, Fuel_Type="Gas",
           Gear_Type="Automatic", Mileage=103000, Region="Riyadh")


def check(post):
    price = post("/predict_price", car)
    print(price)
    assert isinstance(price["price_sar"], (float, int))
    for target in ["Gear_Type", "Options"]:
        features = car.copy()
        features.pop(target)
        result = post("/predict_class", dict(target=target, features=features))
        print(result)
        assert result["target"] == target and result["prediction"]


def post_http(route, body):
    url = "http://127.0.0.1:5001" + route
    request = Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


if __name__ == "__main__":
    check(post_http)
