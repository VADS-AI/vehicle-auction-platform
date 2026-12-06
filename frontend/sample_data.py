from dataclasses import dataclass


@dataclass(frozen=True)
class Vehicle:
    id: str
    year: int
    model: str
    trim: str
    auction: str
    mileage: int
    bid: int
    resale: int
    low: int
    high: int
    buyer_fee: int
    transport: int
    reconditioning: int
    target_profit: int
    comps: tuple[tuple[int, int], ...]

    @property
    def name(self):
        return f"{self.year} {self.model} {self.trim}"

    @property
    def costs(self):
        return self.buyer_fee + self.transport + self.reconditioning

    @property
    def max_bid(self):
        return max(0, self.resale - self.costs - self.target_profit)

    @property
    def profit(self):
        return self.resale - self.costs - self.bid

    @property
    def decision(self):
        if self.profit >= self.target_profit:
            return "GO"
        if self.profit >= self.target_profit * 0.7:
            return "CAUTION"
        return "PASS"


# Fixed demo estimates and comparable sales.
VEHICLES = (
    Vehicle("camry", 2021, "Toyota Camry", "SE", "OKC Auto Auction",
            54000, 12500, 18750, 17500, 20000, 700, 300, 1500, 3000,
            ((52000, 18600), (56000, 18900), (59000, 17500))),
    Vehicle("accord", 2020, "Honda Accord", "LX", "OKC Auto Auction",
            62000, 11800, 17900, 16600, 19100, 750, 350, 1400, 3000,
            ((58000, 18500), (63000, 17900), (69000, 17000))),
    Vehicle("altima", 2022, "Nissan Altima", "SV", "Tulsa Auto Auction",
            43000, 13900, 18500, 17100, 19600, 750, 350, 1400, 3000,
            ((40000, 19100), (45000, 18400), (49000, 17500))),
    Vehicle("f150", 2019, "Ford F-150", "XLT", "OKC Auto Auction",
            89000, 17000, 24000, 21900, 26000, 950, 450, 900, 3500,
            ((84000, 25100), (91000, 23700), (98000, 22200))),
    Vehicle("elantra", 2021, "Hyundai Elantra", "SEL", "Tulsa Auto Auction",
            58000, 12400, 15900, 14600, 17000, 650, 350, 1000, 3000,
            ((55000, 16400), (58000, 15900), (64000, 15000))),
)
