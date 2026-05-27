from abc import ABC, abstractmethod
from typing import Any, Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self._processors:
            collected = []
            for i in range(nb):
                try:
                    collected.append(processor.output())
                except IndexError:
                    break
            plugin.process_output(collected)


class CSVExport():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = [value for rank, value in data]
        content = ",".join(values)
        print(f"CSV Output:\n{content}")


class JSONExport():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = [f'"item_{rank}": "{value}"' for rank, value in data]
        content = "{" + ", ".join(pairs) + "}"
        print(f"JSON Output:\n{content}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...\n")
    stream = DataStream()
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()
    stream.print_processors_stats()
    print("\nRegistering Processors\n")
    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(log)
    data_stream = ['Hello world', [3.14, -1, 2.71],
                   [{'log_level': 'WARNING', 'log_message': 'Telnet access! '
                    'Use ssh instead'}, {'log_level': 'INFO', 'log_message':
                                         'User wil isconnected'}],
                   42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {data_stream}\n")
    stream.process_stream(data_stream)
    stream.print_processors_stats()
    print("\nSend 3 processed data from each processor to a CSV plugin:")
    csv_plugin = CSVExport()
    stream.output_pipeline(3, csv_plugin)
    print("\n")
    stream.print_processors_stats()
    data_stream = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
                   [{'log_level': 'ERROR', 'log_message': '500 server crash'},
                    {'log_level': 'NOTICE', 'log_message': 'Certificateexpires'
                    ' in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']
    print(f"\nSend another batch of data: {data_stream}\n")
    stream.process_stream(data_stream)
    stream.print_processors_stats()
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    json_plugin = JSONExport()
    stream.output_pipeline(5, json_plugin)
    print("\n")
    stream.print_processors_stats()
