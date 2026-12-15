from src.controllers.csv_extractor import RawExtractor


def main() -> None:
    extractor = RawExtractor()
    added_cities, added_records = extractor.write_data_to_db(
        extractor.get_data_from_csv()
    )
    print(f"Added {added_cities} cities and {added_records} weather records.")


if __name__ == "__main__":
    main()
