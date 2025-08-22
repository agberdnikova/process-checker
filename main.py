import os
import re
import json
import psutil

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_json(filename="processes.json"):
    regex = os.getenv("PROCESS_FILTER", ".*")
    pattern = re.compile(regex)

    processes = []
    for proc in psutil.process_iter(attrs=["pid", "name"]):
        try:
            pid = proc.info["pid"]
            name = proc.info["name"]
            if not pattern.search(name):
                continue
            processes.append({
                "Process Name": name,
                "Process ID": pid,
                "Is Prime": is_prime(pid)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(processes, f, indent=4, ensure_ascii=False)

def check_json(filename="processes.json"):
    with open(filename, "r", encoding="utf-8") as f:
        processes = json.load(f)

    errors = 0
    for p in processes:
        pid = p["Process ID"]
        expected = is_prime(pid)
        if p["Is Prime"] != expected:
            errors += 1
            print(f"Ошибка в процессе {p['Process Name']}: "
                  f"PID {pid} {'простое' if expected else 'составное'}, "
                  f"а в файле указано {'простое' if p['Is Prime'] else 'составное'}.")

    print(f"\nВ файле найдено ошибок: {errors}")

if __name__ == "__main__":
    mode = os.getenv("MODE", "generate")  # generate | check
    if mode == "generate":
        generate_json()
    elif mode == "check":
        check_json()
