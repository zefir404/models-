import time
import random
import multiprocessing as mp


# =========================
# ИМИТАЦИОННАЯ МОДЕЛЬ СМО
# =========================

def simulate_queue(num_requests):
    """
    Имитация системы массового обслуживания.
    Возвращает среднее время обслуживания.
    """

    total_wait_time = 0

    for _ in range(num_requests):

        # Время поступления заявки
        arrival_time = random.expovariate(1 / 0.05)

        # Время обслуживания
        service_time = random.expovariate(1 / 0.08)

        wait_time = max(0, service_time - arrival_time)

        total_wait_time += wait_time

    return total_wait_time / num_requests


# =========================
# ПАРАЛЛЕЛЬНЫЙ ЗАПУСК
# =========================

def worker(requests_per_worker):
    return simulate_queue(requests_per_worker)


def run_distributed(total_requests, num_workers):

    requests_per_worker = total_requests // num_workers

    start_time = time.time()

    with mp.Pool(processes=num_workers) as pool:

        results = pool.map(
            worker,
            [requests_per_worker] * num_workers
        )

    end_time = time.time()

    execution_time = end_time - start_time

    average_result = sum(results) / len(results)

    return execution_time, average_result


# =========================
# ОСНОВНОЙ ЭКСПЕРИМЕНТ
# =========================

if __name__ == "__main__":

    TOTAL_REQUESTS = 1_000_000

    workers_list = [1, 2, 4, 8]

    baseline_time = None

    print("=" * 70)
    print("РАСПРЕДЕЛЕННАЯ СИСТЕМА ИМИТАЦИОННОГО МОДЕЛИРОВАНИЯ")
    print("=" * 70)

    for workers in workers_list:

        exec_time, avg = run_distributed(
            TOTAL_REQUESTS,
            workers
        )

        if baseline_time is None:
            baseline_time = exec_time

        speedup = baseline_time / exec_time
        efficiency = speedup / workers

        print(f"\nКоличество узлов: {workers}")
        print(f"Время выполнения: {exec_time:.3f} сек")
        print(f"Среднее время ожидания: {avg:.6f}")
        print(f"Ускорение (Speedup): {speedup:.2f}")
        print(f"Эффективность: {efficiency:.2f}")

    print("\nЭксперимент завершен.")