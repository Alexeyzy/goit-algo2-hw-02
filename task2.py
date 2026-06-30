from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:

    jobs = [PrintJob(**job) for job in print_jobs]
    limits = PrinterConstraints(**constraints)

    # Спочатку за пріоритетом
    jobs.sort(key=lambda x: x.priority)

    groups = []
    current_group = []
    current_volume = 0

    for job in jobs:

        if (
            len(current_group) < limits.max_items
            and current_volume + job.volume <= limits.max_volume
        ):
            current_group.append(job)
            current_volume += job.volume

        else:
            groups.append(current_group)
            current_group = [job]
            current_volume = job.volume

    if current_group:
        groups.append(current_group)

    total_time = 0
    print_order = []

    for group in groups:
        total_time += max(job.print_time for job in group)

        for job in group:
            print_order.append(job.id)

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    print("Тест 1 (однаковий пріоритет):")
    result = optimize_printing(test1_jobs, constraints)
    print(result)

    print("\nТест 2 (різні пріоритети):")
    result = optimize_printing(test2_jobs, constraints)
    print(result)

    print("\nТест 3 (перевищення обмежень):")
    result = optimize_printing(test3_jobs, constraints)
    print(result)


if __name__ == "__main__":
    test_printing_optimization()