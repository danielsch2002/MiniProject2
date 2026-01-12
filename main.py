from fingers_erp import calc_mean_erp


def main():
    trial_points_file_path = 'events_file_ordered.csv'
    ecog_data_file_path = 'brain_data_channel_one.csv'

    try:
        calc_mean_erp(trial_points_file_path, ecog_data_file_path)

    except FileNotFoundError:
        print("Error: CSV files not found in the directory.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()