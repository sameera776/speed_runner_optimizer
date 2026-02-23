import os
import time
import json
import argparse
from multiprocessing import Pool, cpu_count

# -------------------------
# Decorator
# -------------------------
def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return result, round(end - start, 2)
    return wrapper


# -------------------------
# Generator (chunk reader)
# -------------------------
def read_file_generator(filepath):
    with open(filepath, "r") as f:
        next(f)  # skip header
        for line in f:
            yield int(line.strip())


# -------------------------
# File Processing Logic
# -------------------------
def process_file(filepath):
    total = 0
    for value in read_file_generator(filepath):
        total += value
    return total


# -------------------------
# Baseline (Single Process)
# -------------------------
@time_it
def baseline_mode(folder):
    results = []
    for file in os.listdir(folder):
        filepath = os.path.join(folder, file)
        results.append(process_file(filepath))
    return results


# -------------------------
# Optimized (Multiprocessing)
# -------------------------
@time_it
def optimized_mode(folder):
    filepaths = [os.path.join(folder, f) for f in os.listdir(folder)]
    with Pool(cpu_count()) as pool:
        results = pool.map(process_file, filepaths)
    return results


# -------------------------
# Main Execution
# -------------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["baseline", "optimized"])
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    if args.mode == "baseline":
        results, time_taken = baseline_mode(args.input)
        baseline_time = time_taken
        optimized_time = None

    elif args.mode == "optimized":
        results, time_taken = optimized_mode(args.input)
        optimized_time = time_taken
        baseline_time = None

    # If optimized mode, also compute baseline for comparison
    if args.mode == "optimized":
        _, baseline_time = baseline_mode(args.input)

        performance = {
            "filesProcessed": len(results),
            "baselineSeconds": baseline_time,
            "optimizedSeconds": optimized_time,
            "speedupX": round(baseline_time / optimized_time, 2),
            "methodUsed": "multiprocessing"
        }

        with open(os.path.join(args.output, "performance_results.json"), "w") as f:
            json.dump(performance, f, indent=4)

        print("✅ Performance results generated!")

    else:
        print(f"Baseline completed in {baseline_time} seconds")


if __name__ == "__main__":
    main()