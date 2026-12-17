"""Các hàm nghiệp vụ bán hàng và thống kê ca Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000),
            "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả về (tên món, tổng số ly của món trong ca)."""
    code = str(code_text).strip().upper()

    if code not in menu:
        raise ValueError(f"Không có món {code}")

    try:
        quantity = int(str(qty_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số ly phải từ 1 đến 20")

    if not 1 <= quantity <= 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    sales[code] = sales.get(code, 0) + quantity
    return menu[code][0], sales[code]


def shift_report(menu, sales):
    """Trả các dòng thống kê theo thứ tự thực đơn và tổng doanh thu."""
    lines = []
    total_revenue = 0

    for code, (name, price) in menu.items():
        quantity = sales.get(code, 0)
        if quantity > 0:
            revenue = quantity * price
            total_revenue += revenue
            lines.append(f"{name}: {quantity} ly, {money(revenue)}đ")

    lines.append(f"Tổng doanh thu: {money(total_revenue)}đ")
    return lines


def best_sellers(menu, sales):
    """Trả về (danh sách tên món đồng hạng, số ly cao nhất)."""
    if not sales or max(sales.values(), default=0) <= 0:
        raise ValueError("Ca này chưa bán món nào")

    highest_quantity = max(sales.values())

    names = [
        name
        for code, (name, _price) in menu.items()
        if sales.get(code, 0) == highest_quantity
    ]
    return names, highest_quantity
