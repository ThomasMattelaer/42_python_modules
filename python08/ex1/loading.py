import importlib.util
import importlib.metadata


def check_sentence(dependency: str) -> str:
    if (dependency == "pandas"):
        return "Data manipulation ready"
    elif (dependency == 'numpy'):
        return "Numerical computation ready"
    elif (dependency == 'requests'):
        return "Network access ready"
    elif (dependency == 'matplotlib'):
        return "Visualization ready"
    else:
        return "is ready"


if __name__ == "__main__":

    packages = ["pandas", "numpy", "matplotlib"]
    missings = []
    installed = []
    for package in packages:
        spec = importlib.util.find_spec(package)
        if (spec):
            installed.append(spec.name)
        else:
            missings.append(package)
    if (len(missings) > 0):
        for missing in missings:
            print(f"[MISSING] {missing} - not installed")
        print("\n=== Installing Pip ===")
        print("$> pip install -r requirements.txt\n$> python3 loading.py")
        print("\n=== Installing Poetry ===")
        print("$> poetry install\n$> poetry run python loading.py")
    else:
        try:
            import numpy as np
            import pandas as pd
            import matplotlib.pyplot as plt
        except ImportError as e:
            print(f"{e}")
        print("\nLOADING STATUS: Loading programs...\n")
        print("Checking dependencies:")
        for dependency in installed:
            print(f"[OK] {dependency}" +
                  f" ({importlib.metadata.version(dependency)})" +
                  f" - {check_sentence(dependency)}")
        print("\nAnalyzing Matrix data...")
        x = np.random.randn(1000)
        print("Processing 1000 data points...")
        data = pd.DataFrame(x, columns=["matrix_value"])
        print("Generating visualization...")
        plt.hist(data)
        print("\nAnalysis complete!")
        plt.savefig('matrix_analysis.png')
        print("Results saved to: matrix_analysis.png")
        plt.show()
