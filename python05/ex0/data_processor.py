from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._storage: list[Any] = []
        self._rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        ...

    def output(self) -> tuple[int, str]:
        return self._storage.pop(0)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif (isinstance(data, list)):
            error_type = False
            for element in data:
                if isinstance(element, (int, float)):
                    continue
                else:
                    error_type = True
            if (error_type):
                return False
            else:
                return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            print(f" Test invalid ingestion of string '{data}' "
                  + "without prior validation:")
            raise ValueError(" Got exception: Improper numeric data")
        if (isinstance(data, (int, float))):
            self._storage.append((self._rank, str(data)))
            self._rank += 1
        elif (isinstance(data, list)):
            for e in data:
                self._storage.append((self._rank, str(e)))
                self._rank += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if (isinstance(data, str)):
            return True
        elif (isinstance(data, list)):
            error_type = False
            for element in data:
                if isinstance(element, str):
                    continue
                else:
                    error_type = True
            if (error_type):
                return False
            else:
                return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError(" Got exception: Invalid data")
        if (isinstance(data, str)):
            self._storage.append((self._rank, data))
            self._rank += 1
        elif (isinstance(data, list)):
            for e in data:
                self._storage.append((self._rank, e))
                self._rank += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if (isinstance(data, dict)):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
            return True
        elif (isinstance(data, list)):
            for element in data:
                if not isinstance(element, dict):
                    return False
                for key, value in element.items():
                    if not isinstance(key, str) or not isinstance(value, str):
                        return False
            return True
        else:
            return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError(" Got exception: Invalid data")
        if (isinstance(data, dict)):
            self._storage.append((self._rank, str(data)))
            self._rank += 1
        elif (isinstance(data, list)):
            for e in data:
                formatted = f"{e['log_level']}: {e['log_message']}"
                self._storage.append((self._rank, formatted))
                self._rank += 1


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    data = 42
    print(f" Trying to validate input '{data}': {numeric.validate(data)}")
    data_str = 'foo'
    print(" Trying to validate input" +
          f"'{data_str}': {numeric.validate(data_str)}")
    # try:
    #     numeric.ingest("foo")
    # except ValueError as e:
    #     print(e)
    numeric_data: list[int | float] = [1, 2, 3, 4, 5]
    numeric.ingest(numeric_data)
    print(f" Processing data: {numeric_data}")
    print(" Extracting 3 values...")
    for i in range(3):
        rank, value = numeric.output()
        print(f" Numeric value {rank}: {value}")
    print("\nTesting Text Processor...")
    text = TextProcessor()
    data = 42
    print(f" Trying to validate input '{data}': {text.validate(data)}")
    text_data: list[str] = ['Hello', 'Nexus', 'World']
    text.ingest(text_data)
    print(f" Processing data: {text_data}")
    print(" Extracting 1 value...")
    rank, value = text.output()
    print(f" Text value {rank}: {value}")
    print("\nTesting Log Processor...")
    log = LogProcessor()
    data_str = 'Hello'
    print(f" Trying to validate input '{data_str}': {log.validate(data_str)}")
    log_data: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}
    ]
    log.ingest(log_data)
    print(f" Processing data: {log_data}")
    print(" Extracting 2 values...")
    for i in range(2):
        rank, value = log.output()
        print(f" Log entry {rank}: {value}")
