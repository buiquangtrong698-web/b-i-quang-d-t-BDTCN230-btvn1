from datetime import datetime

from geo_calculator import calculate_distance
from time_estimator import predict_eta
from file_helper import create_log_dir


shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]


def main():

    print( "====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======" )

    create_log_dir("logs")

    print("-" * 70)

    for shipment in shipments:

        distance = calculate_distance(
            shipment["from_lat"],
            shipment["from_lon"],
            shipment["to_lat"],
            shipment["to_lon"]
        )

        eta = predict_eta(["depart"],distance  )

        deadline = datetime.strptime( shipment["deadline"],"%Y-%m-%d %H:%M:%S" )

        print(f"\n[CHUYẾN XE {shipment['id']}]")

        print(  f" + Khoảng cách vận chuyển: "
            f"{distance:.2f} km" )

        print(f" + Thời gian khởi hành: "
            f"{shipment['depart']}" )

        print(f" + Dự kiến cập bến (ETA): "
            f"{eta}")

        if eta <= deadline:
            print( " + Trạng thái:  AN TOÀN "
                "(Kịp tiến độ trước deadline)" )
        else:
            print( f" + Trạng thái:  CẢNH BÁO "
                f"(Trễ hạn! Deadline yêu cầu lúc "
                f"{deadline.time()})" )

    print("\n" + "=" * 55)

main()