from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self):
        self._storage = []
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
    def __init__(self):
        super().__init__()
        self._name = "Numeric Processor"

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
    def __init__(self):
        super().__init__()
        self._name = "Text Processor"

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
    def __init__(self):
        super().__init__()
        self._name = "Log Processor"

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


class DataStream():
    def __init__(self):
        self._processors = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            handled = False
            for processor in self._processors:
                if processor.validate(element):
                    processor.ingest(element)
                    handled = True
                    break
            if not handled:
                print("DataStream error - Can't process element in stream:" +
                      f"{element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if (len(self._processors) == 0):
            print("No processor found, no data")
            return
        for processor in self._processors:
            print(f"{processor._name} : total {processor._rank} items proce" +
                  f"ssed, remaining {len(processor._storage)} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    stream = DataStream()
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()
    stream.print_processors_stats()
    print("\nRegistering Numeric Processor\n")
    stream.register_processor(numeric)
    data_stream = ['Hello world', [3.14, -1, 2.71],
                   [{'log_level': 'WARNING', 'log_message': 'Telnet access! '
                    'Use ssh instead'}, {'log_level': 'INFO', 'log_message':
                                         'User wil isconnected'}],
                   42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {data_stream}")
    stream.process_stream(data_stream)
    stream.print_processors_stats()
    print("\nRegistering other data processors")
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(data_stream)
    stream.print_processors_stats()
    print("\nConsume some elements: Numeric 3, Text 2, Log 1")
    for i in range(3):
        numeric.output()
    for i in range(2):
        text.output()
    log.output()
    stream.print_processors_stats()
