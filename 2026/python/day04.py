from pathlib import Path

here = Path(__file__).resolve().parent
file_path = here.parent / "data" / "day04_input.txt"
test_path = here.parent / "test" / "day04_test01.txt"

def read_input_day04(filepath : Path):
    ''''''

    with open(filepath) as f:
        barcodes = f.readlines()
    barcodes = [barcode.strip() for barcode in barcodes]
    return barcodes

test_barcodes = read_input_day04(test_path)
print(test_barcodes)