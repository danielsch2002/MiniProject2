import pandas as pd
import numpy as np
import warnings
import matplotlib.pyplot as plt


# Constants
NUM_OF_FINGERS = 5
MS_BEFORE_START = 200
MS_AFTER_START = 1000
NUM_OF_SAMPLES_IN_TRAIL = MS_BEFORE_START + 1 + MS_AFTER_START


def calc_mean_erp(trials_data, ecog_data):

    # Prepare print window
    plt.figure(figsize=(10, 6))

    # Load trails file
    try:
        trials = pd.read_csv(trials_data)
    except FileNotFoundError:
        print(f"Error: The file '{trials_data}' was not found.")
        return None

    # Enforce type int
    try:
        trials = trials.astype(int)
    except ValueError:
        raise ValueError("Not all the provided data can be casted to an integer")

    # Load ecog signal file and flatten it into single array
    try:
        ecog_signal = pd.read_csv(ecog_data, header=None).values.flatten()
    except FileNotFoundError:
        print(f"Error: The file '{ecog_data}' was not found.")
        return None

    # Initialize the output matrix: 5 fingers x 1201 samples
    fingers_erp_mean = np.zeros((NUM_OF_FINGERS, NUM_OF_SAMPLES_IN_TRAIL))

    # Iterate each finger
    for finger_idx in range(1, NUM_OF_FINGERS+1):

        # Initialize trials array
        finger_trials = []

        # Find all start points for the current finger
        finger_starts = trials[trials.iloc[:, 2] == finger_idx].iloc[:, 0].values
        for start_time in finger_starts:

            # Extract 200ms before, 1ms at start, 1000ms after = 1201 samples
            window_start_idx = start_time - MS_BEFORE_START
            window_end_idx = start_time + 1 + MS_AFTER_START
            trial_signal = ecog_signal[window_start_idx:window_end_idx]

            # Ensure we got enough ecog samples
            if len(trial_signal) == NUM_OF_SAMPLES_IN_TRAIL:
                finger_trials.append(trial_signal)
            else:
                warnings.warn("Not enough ecog samples have been provided for this trail")

        # Calculate the mean across all trials for this finger
        mean_signal = np.mean(finger_trials, axis=0)

        # Store in the output matrix
        fingers_erp_mean[finger_idx - 1, :] = mean_signal

        # Plot the averaged response
        plt.plot(mean_signal, label=f'Finger {finger_idx}')

    # Formatting the plot
    plt.title('Mean ERP per Finger Movement')
    plt.xlabel('Time in ms relative to start')
    plt.ylabel('Response in voltage')
    plt.legend()
    plt.show()

    return fingers_erp_mean
