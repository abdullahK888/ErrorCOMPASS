import random
import time
import logging
import os
from datetime import datetime

# ── Setup ──────────────────────────────────────────────
log_dir = "/logs"
os.makedirs(log_dir, exist_ok=True)

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s %(message)s',
    handlers=[
        logging.FileHandler(f"{log_dir}/app.log"),
        logging.StreamHandler()  # also prints to terminal
    ]
)
logger = logging.getLogger("ErrorCOMPASS")

# ── Synthetic log templates ─────────────────────────────
ENDPOINTS = ["/api/users", "/api/orders", "/api/payment", "/api/health", "/api/login"]
SERVICES  = ["auth-service", "db-service", "payment-service", "cache-service"]
STATUS_CODES = [200, 200, 200, 201, 400, 401, 403, 404, 500, 503]  # weighted toward 200

INFO_TEMPLATES = [
    lambda: f"GET {random.choice(ENDPOINTS)} {random.choice([200,201])} - {random.randint(10,200)}ms",
    lambda: f"POST {random.choice(ENDPOINTS)} 200 - {random.randint(20,300)}ms",
    lambda: f"Service {random.choice(SERVICES)} is healthy",
    lambda: f"Cache hit ratio: {random.randint(70,99)}%",
]

WARN_TEMPLATES = [
    lambda: f"High memory usage: {random.randint(75,89)}%",
    lambda: f"Slow response on {random.choice(ENDPOINTS)} - {random.randint(800,2000)}ms",
    lambda: f"Retry attempt {random.randint(1,3)} for {random.choice(SERVICES)}",
    lambda: f"Rate limit approaching for /api/login - {random.randint(80,99)}% capacity",
]

ERROR_TEMPLATES = [
    lambda: f"Database connection failed on {random.choice(SERVICES)}",
    lambda: f"GET {random.choice(ENDPOINTS)} 500 - Internal Server Error",
    lambda: f"Timeout waiting for {random.choice(SERVICES)} after 30s",
    lambda: f"Authentication failed - invalid token from 192.168.{random.randint(1,255)}.{random.randint(1,255)}",
]

CRITICAL_TEMPLATES = [
    lambda: f"Service {random.choice(SERVICES)} is DOWN - no response",
    lambda: f"Disk usage at {random.randint(90,99)}% - immediate action required",
    lambda: f"Memory exhausted on {random.choice(SERVICES)} - OOM killed",
    lambda: f"BREACH DETECTED: multiple failed logins from 10.0.{random.randint(1,255)}.{random.randint(1,255)}",
]

# ── Log generator ───────────────────────────────────────
def generate_log():
    """Pick a log level based on realistic weighted probability."""
    roll = random.randint(1, 100)

    if roll <= 60:                          # 60% INFO
        logger.info(random.choice(INFO_TEMPLATES)())
    elif roll <= 80:                        # 20% WARN
        logger.warning(random.choice(WARN_TEMPLATES)())
    elif roll <= 95:                        # 15% ERROR
        logger.error(random.choice(ERROR_TEMPLATES)())
    else:                                   # 5% CRITICAL
        logger.critical(random.choice(CRITICAL_TEMPLATES)())

# ── Main loop ───────────────────────────────────────────
if __name__ == "__main__":
    logger.info("ErrorCOMPASS log generator started")
    while True:
        generate_log()
        time.sleep(random.uniform(0.5, 2.0))  # random delay between logs
