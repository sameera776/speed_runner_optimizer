# Speed Runner Optimizer

## Run Baseline

python speed_runner.py --mode baseline --input bulk_data --output output

## Run Optimized

python speed_runner.py --mode optimized --input bulk_data --output output

## Why Multiprocessing?

Multiprocessing was chosen because it bypasses Python's GIL and provides better performance improvements for CPU-bound tasks compared to threading.