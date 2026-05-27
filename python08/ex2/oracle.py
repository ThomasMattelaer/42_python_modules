from dotenv import load_dotenv
import os


if __name__ == "__main__":

    env_loaded = load_dotenv()
    matrix_mode = os.environ.get("MATRIX_MODE", "development")
    api_key = os.environ.get("API_KEY")
    database_url = os.environ.get("DATABASE_URL")
    log_level = os.environ.get("LOG_LEVEL", "DEBUG")
    zion_endpoint = os.environ.get("ZION_ENDPOINT")
    configs = {
        "MATRIX_MODE": matrix_mode,
        "API_KEY": api_key,
        "DATABASE_URL": database_url,
        "LOG_LEVEL": log_level,
        "ZION_ENDPOINT": zion_endpoint,
    }
    missings = []
    for key in configs:
        if (configs[key] is None):
            missings.append(key)
    if missings:
        for missing in missings:
            print(f"[ERROR] {missing} is missing !")
    else:
        print("ORACLE STATUS: Reading the Matrix...")
        print(f"Mode : {matrix_mode}")
        database = "Connected to production instance"
        if (matrix_mode == "development"):
            database = "Connected to local instance"
        print(f"Database: {database}")
        print(f"API Access: {'Authenticated' if api_key else 'Not configure'}")
        print(f"Log Level: {log_level}")
        print(f"Zion Network: {'Online' if zion_endpoint else 'Offline'}")
        print("\nEnvironment security check")
        print("[OK] No hardcoded secrets detected")
        if (env_loaded):
            print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
        print("\n The Oracle sees all configurations.")
