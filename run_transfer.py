import time

from src.controllers.csv_extractor import RawExtractor


def fill_raw_db():
    extractor = RawExtractor()
    added_cities, added_records = extractor.write_data_to_db(
        extractor.get_data_from_csv()
    )
    print(f"\tAdded {added_cities} cities and {added_records} weather records to RawDB.")

def fill_dds():
    pass

def fill_dm():
    pass


def main() -> None:
    print("\n\n")
    print("="*60)

    print(f"1. Starting data transition from .csv to Raw layout...")
    raw_transition_start_time = time.perf_counter_ns()
    fill_raw_db()
    raw_transition_end_time = time.perf_counter_ns()

    raw_time_delta = round((raw_transition_end_time - raw_transition_start_time) / 10**6, 3)

    print(f"Transition completed in {raw_time_delta} ms")

    print("\n")
    print("="*60)
    print("\n")

    print(f"2. Starting data transition from Raw layout to DDS...")
    dds_transition_start_time = time.perf_counter_ns()
    fill_dds()
    dds_transition_end_time = time.perf_counter_ns()

    dds_time_delta = round((dds_transition_end_time - dds_transition_start_time) / 10**6, 3)

    print(f"Transition completed in {dds_time_delta} ms")

    print("\n")
    print("="*60)
    print("\n")

    print(f"3. Starting data transition from DDS to DM...")
    dm_transition_start_time = time.perf_counter_ns()
    fill_dm()
    dm_transition_end_time = time.perf_counter_ns()

    dm_time_delta = round((dm_transition_end_time - dm_transition_start_time) / 10**6, 3)

    print(f"Transition completed in {dm_time_delta} ms")

    print("\n")
    print("="*60)
    print("\n")

    print(f"Total program execution time: {round(raw_time_delta + dds_time_delta + dm_time_delta, 3)} ms")


if __name__ == "__main__":
    main()
