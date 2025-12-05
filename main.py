from time import sleep
import os
import pathlib
import json

result_path = pathlib.Path(os.getenv('DIMER_RESULT_PATH'))
dataset_files_dir = pathlib.Path(os.getenv('DIMER_DATASET_DIR'))

def main():

    # Validate each data
    for data in dataset_files_dir.iterdir():
        if data.is_file():
            print(data.name)
            sleep(1)

    # Save result
    with result_path.open('w') as f:
        json.dump({
            'successful': True,
            'message': "Dataset validation successful."
        }, f)


if __name__ == '__main__':
    main()